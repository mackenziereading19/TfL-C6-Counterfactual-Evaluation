#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv


PRIMARY_TREATMENTS = (
    "ML0049",
    "ML0066",
    "ML0073",
)

ENSEMBLE_SIZES = (
    5,
    10,
    20,
)


def mean(xs):
    return sum(xs) / len(xs)


def wave_key(wave):
    return (
        int(wave[:4]),
        int(wave.split()[1][1]),
    )


def build(
    project: Path,
    results_output: Path,
    summary_output: Path,
) -> None:

    treated_path = (
        project
        / "02_Data/treated_site_wave_panel.csv"
    )

    diagnostics_path = (
        project
        / "03_Analysis/pre_treatment_donor_diagnostics.csv"
    )

    raw_dir = (
        project
        / "01_Source/raw/counts"
    )

    # -----------------------------------------------------
    # Frozen Stage-40 donor rankings
    # -----------------------------------------------------

    diagnostics = defaultdict(list)

    with diagnostics_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            sid = row["TreatmentSiteID"]

            if sid not in PRIMARY_TREATMENTS:
                continue

            diagnostics[sid].append(row)

    for sid in PRIMARY_TREATMENTS:

        diagnostics[sid].sort(
            key=lambda r: int(
                r["FinalPreFitRank"]
            )
        )

        if len(diagnostics[sid]) != 97:
            raise RuntimeError(
                f"{sid}: expected 97 ranked donors; "
                f"found {len(diagnostics[sid])}"
            )

    # -----------------------------------------------------
    # Treatment observations
    # -----------------------------------------------------

    treatment_pre = defaultdict(dict)
    treatment_post = defaultdict(dict)
    treatment_location = {}

    with treated_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            sid = row["SiteID"]

            if sid not in PRIMARY_TREATMENTS:
                continue

            treatment_location[sid] = row["Location"]

            if row["Period"] == "clean_pre":

                treatment_pre[sid][
                    row["Wave"]
                ] = int(
                    row["TotalCycles"]
                )

            elif row["Period"] == "primary_post":

                treatment_post[sid][
                    row["Wave"]
                ] = int(
                    row["TotalCycles"]
                )

    pre_waves = sorted(
        treatment_pre["ML0049"],
        key=wave_key,
    )

    post_waves = sorted(
        treatment_post["ML0049"],
        key=wave_key,
    )

    if len(pre_waves) != 16:
        raise RuntimeError(
            f"Expected 16 pre waves; "
            f"found {len(pre_waves)}"
        )

    if len(post_waves) != 4:
        raise RuntimeError(
            f"Expected 4 2019 waves; "
            f"found {len(post_waves)}"
        )

    for sid in PRIMARY_TREATMENTS:

        if set(
            treatment_pre[sid]
        ) != set(pre_waves):
            raise RuntimeError(
                f"{sid}: incomplete clean-pre history"
            )

        if set(
            treatment_post[sid]
        ) != set(post_waves):
            raise RuntimeError(
                f"{sid}: incomplete 2019 history"
            )

    treatment_pre_mean = {
        sid: mean([
            treatment_pre[sid][wave]
            for wave in pre_waves
        ])
        for sid in PRIMARY_TREATMENTS
    }

    # -----------------------------------------------------
    # Donor clean-pre + 2019 series
    # -----------------------------------------------------

    required_donors = {
        row["DonorSiteID"]
        for sid in PRIMARY_TREATMENTS
        for row in diagnostics[sid][:20]
    }

    donor_pre = defaultdict(
        lambda: defaultdict(int)
    )

    donor_post = defaultdict(
        lambda: defaultdict(int)
    )

    for path in sorted(
        raw_dir.glob("*-Central.csv")
    ):

        with path.open(
            newline="",
            encoding="utf-8-sig",
        ) as f:

            for row in csv.DictReader(f):

                sid = row["SiteID"]

                if sid not in required_donors:
                    continue

                if row["Mode"] not in {
                    "Private cycles",
                    "Cycle hire bikes",
                }:
                    continue

                wave = row["Wave"]
                count = int(row["Count"])

                if wave.startswith(
                    (
                        "2014 ",
                        "2015 ",
                        "2016 ",
                        "2017 ",
                    )
                ):
                    donor_pre[sid][wave] += count

                elif wave.startswith("2019 "):
                    donor_post[sid][wave] += count

    donor_pre_mean = {}

    for sid in required_donors:

        if set(
            donor_pre[sid]
        ) != set(pre_waves):
            raise RuntimeError(
                f"{sid}: incomplete donor clean-pre history"
            )

        if set(
            donor_post[sid]
        ) != set(post_waves):
            raise RuntimeError(
                f"{sid}: incomplete donor 2019 history"
            )

        donor_pre_mean[sid] = mean([
            donor_pre[sid][wave]
            for wave in pre_waves
        ])

    # -----------------------------------------------------
    # Quarter-level primary estimates
    # -----------------------------------------------------

    results = []

    for tsid in PRIMARY_TREATMENTS:

        observed_mean = (
            treatment_pre_mean[tsid]
        )

        ranked_donors = [
            row["DonorSiteID"]
            for row in diagnostics[tsid]
        ]

        for k in ENSEMBLE_SIZES:

            selected = ranked_donors[:k]

            for wave in post_waves:

                observed_raw = (
                    treatment_post[
                        tsid
                    ][wave]
                )

                observed_normalized = (
                    observed_raw
                    / observed_mean
                )

                counterfactual_normalized = mean([
                    donor_post[
                        dsid
                    ][wave]
                    / donor_pre_mean[dsid]
                    for dsid in selected
                ])

                absolute_gap = (
                    observed_normalized
                    - counterfactual_normalized
                )

                proportional_gap = (
                    observed_normalized
                    / counterfactual_normalized
                    - 1
                )

                results.append({
                    "TreatmentSiteID":
                        tsid,
                    "TreatmentLocation":
                        treatment_location[tsid],
                    "Wave":
                        wave,
                    "EnsembleSize":
                        k,
                    "ObservedRawCycles":
                        observed_raw,
                    "ObservedNormalized":
                        observed_normalized,
                    "CounterfactualNormalized":
                        counterfactual_normalized,
                    "AbsoluteNormalizedGap":
                        absolute_gap,
                    "ProportionalGap":
                        proportional_gap,
                })

    if len(results) != 36:
        raise RuntimeError(
            f"Expected 36 primary quarter rows; "
            f"found {len(results)}"
        )

    result_fields = [
        "TreatmentSiteID",
        "TreatmentLocation",
        "Wave",
        "EnsembleSize",
        "ObservedRawCycles",
        "ObservedNormalized",
        "CounterfactualNormalized",
        "AbsoluteNormalizedGap",
        "ProportionalGap",
    ]

    results_output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with results_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=result_fields,
        )

        writer.writeheader()
        writer.writerows(results)

    # -----------------------------------------------------
    # Site / ensemble summaries
    # -----------------------------------------------------

    summaries = []

    for tsid in PRIMARY_TREATMENTS:

        for k in ENSEMBLE_SIZES:

            rr = [
                row
                for row in results
                if (
                    row["TreatmentSiteID"]
                    == tsid
                    and row["EnsembleSize"]
                    == k
                )
            ]

            if len(rr) != 4:
                raise RuntimeError(
                    f"{tsid} k={k}: expected "
                    f"4 quarterly rows"
                )

            obs_mean = mean([
                row["ObservedNormalized"]
                for row in rr
            ])

            cf_mean = mean([
                row["CounterfactualNormalized"]
                for row in rr
            ])

            annual_gap = (
                obs_mean / cf_mean - 1
            )

            mean_quarterly_gap = mean([
                row["ProportionalGap"]
                for row in rr
            ])

            q2q4 = [
                row
                for row in rr
                if not row["Wave"].startswith(
                    "2019 Q1"
                )
            ]

            obs_q2q4 = mean([
                row["ObservedNormalized"]
                for row in q2q4
            ])

            cf_q2q4 = mean([
                row["CounterfactualNormalized"]
                for row in q2q4
            ])

            q2q4_gap = (
                obs_q2q4 / cf_q2q4 - 1
            )

            summaries.append({
                "TreatmentSiteID":
                    tsid,
                "TreatmentLocation":
                    treatment_location[tsid],
                "EnsembleSize":
                    k,
                "Observed2019MeanNormalized":
                    obs_mean,
                "Counterfactual2019MeanNormalized":
                    cf_mean,
                "AnnualProportionalGap":
                    annual_gap,
                "MeanQuarterlyProportionalGap":
                    mean_quarterly_gap,
                "Q2Q4ProportionalGap":
                    q2q4_gap,
            })

    if len(summaries) != 9:
        raise RuntimeError(
            f"Expected 9 summary rows; "
            f"found {len(summaries)}"
        )

    summary_fields = [
        "TreatmentSiteID",
        "TreatmentLocation",
        "EnsembleSize",
        "Observed2019MeanNormalized",
        "Counterfactual2019MeanNormalized",
        "AnnualProportionalGap",
        "MeanQuarterlyProportionalGap",
        "Q2Q4ProportionalGap",
    ]

    with summary_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=summary_fields,
        )

        writer.writeheader()
        writer.writerows(summaries)

    print(
        "primary_treatment_n=",
        len(PRIMARY_TREATMENTS),
    )

    print(
        "ensemble_sizes=",
        ",".join(
            str(k)
            for k in ENSEMBLE_SIZES
        ),
    )

    print(
        "quarter_level_rows=",
        len(results),
    )

    print(
        "site_summary_rows=",
        len(summaries),
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--results-output",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--summary-output",
        required=True,
        type=Path,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.results_output.expanduser().resolve(),
        args.summary_output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
