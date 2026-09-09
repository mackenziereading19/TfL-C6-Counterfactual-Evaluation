#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv
import math


def mean(xs):
    return sum(xs) / len(xs)


def rmse(x, y):
    return math.sqrt(
        sum(
            (a - b) ** 2
            for a, b in zip(x, y)
        )
        / len(x)
    )


def pearson(x, y):

    mx = mean(x)
    my = mean(y)

    num = sum(
        (a - mx) * (b - my)
        for a, b in zip(x, y)
    )

    denx = math.sqrt(
        sum((a - mx) ** 2 for a in x)
    )

    deny = math.sqrt(
        sum((b - my) ** 2 for b in y)
    )

    if denx == 0 or deny == 0:
        return float("nan")

    return num / (denx * deny)


def slope(y):

    x = list(range(len(y)))

    mx = mean(x)
    my = mean(y)

    num = sum(
        (a - mx) * (b - my)
        for a, b in zip(x, y)
    )

    den = sum(
        (a - mx) ** 2
        for a in x
    )

    return num / den if den else 0.0


def quarter_of(wave):
    return wave.split()[1]


def wave_key(wave):
    return (
        int(wave[:4]),
        int(wave.split()[1][1]),
    )


def pair_diagnostics(
    target_values,
    donor_values,
    waves,
):

    target_mean = mean(target_values)
    donor_mean = mean(donor_values)

    target_norm = [
        value / target_mean
        for value in target_values
    ]

    donor_norm = [
        value / donor_mean
        for value in donor_values
    ]

    target_slope = slope(target_norm)
    donor_slope = slope(donor_norm)

    target_q = defaultdict(list)
    donor_q = defaultdict(list)

    for wave, value in zip(
        waves,
        target_norm,
    ):
        target_q[
            quarter_of(wave)
        ].append(value)

    for wave, value in zip(
        waves,
        donor_norm,
    ):
        donor_q[
            quarter_of(wave)
        ].append(value)

    target_season = {
        q: mean(target_q[q])
        for q in (
            "Q1",
            "Q2",
            "Q3",
            "Q4",
        )
    }

    donor_season = {
        q: mean(donor_q[q])
        for q in (
            "Q1",
            "Q2",
            "Q3",
            "Q4",
        )
    }

    return {
        "PreCorrelation":
            pearson(
                target_values,
                donor_values,
            ),
        "NormalizedRMSE":
            rmse(
                target_norm,
                donor_norm,
            ),
        "NormalizedTrendDifference":
            abs(
                target_slope
                - donor_slope
            ),
        "SeasonalRMSE":
            rmse(
                [
                    target_season[q]
                    for q in (
                        "Q1",
                        "Q2",
                        "Q3",
                        "Q4",
                    )
                ],
                [
                    donor_season[q]
                    for q in (
                        "Q1",
                        "Q2",
                        "Q3",
                        "Q4",
                    )
                ],
            ),
    }


def rank_candidates(rows):

    metrics = {
        "PreCorrelation": True,
        "NormalizedRMSE": False,
        "NormalizedTrendDifference": False,
        "SeasonalRMSE": False,
    }

    for metric, higher_better in metrics.items():

        ordered = sorted(
            rows,
            key=lambda row: (
                -float(row[metric])
                if higher_better
                else float(row[metric])
            ),
        )

        for rank, row in enumerate(
            ordered,
            start=1,
        ):
            row[metric + "Rank"] = rank

    for row in rows:

        row["CompositePreFitRank"] = sum(
            int(row[metric + "Rank"])
            for metric in metrics
        )

    ordered = sorted(
        rows,
        key=lambda row: (
            int(row["CompositePreFitRank"]),
            float(row["NormalizedRMSE"]),
        ),
    )

    return ordered


def build(
    project: Path,
    diag_output: Path,
    summary_output: Path,
) -> None:

    pool_path = (
        project
        / "02_Data/admissible_donor_pool.csv"
    )

    raw_dir = (
        project
        / "01_Source/raw/counts"
    )

    primary_summary_path = (
        project
        / "03_Analysis/primary_2019_site_summary.csv"
    )

    prefit_path = (
        project
        / "03_Analysis/pre_treatment_ensemble_validation.csv"
    )

    # -----------------------------------------------------
    # Frozen 97-site admissible placebo universe
    # -----------------------------------------------------

    with pool_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        pool = list(csv.DictReader(f))

    if len(pool) != 97:
        raise RuntimeError(
            f"Expected 97 admissible sites; "
            f"found {len(pool)}"
        )

    pool_ids = [
        row["SiteID"]
        for row in pool
    ]

    pool_meta = {
        row["SiteID"]: row
        for row in pool
    }

    # -----------------------------------------------------
    # Raw pre + 2019 cycling series for all 97 sites
    # -----------------------------------------------------

    pre = defaultdict(
        lambda: defaultdict(int)
    )

    post = defaultdict(
        lambda: defaultdict(int)
    )

    pool_set = set(pool_ids)

    for path in sorted(
        raw_dir.glob("*-Central.csv")
    ):

        with path.open(
            newline="",
            encoding="utf-8-sig",
        ) as f:

            for row in csv.DictReader(f):

                sid = row["SiteID"]

                if sid not in pool_set:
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
                    pre[sid][wave] += count

                elif wave.startswith("2019 "):
                    post[sid][wave] += count

    pre_waves = sorted(
        pre[pool_ids[0]],
        key=wave_key,
    )

    post_waves = sorted(
        post[pool_ids[0]],
        key=wave_key,
    )

    if len(pre_waves) != 16:
        raise RuntimeError(
            f"Expected 16 pre waves; "
            f"found {len(pre_waves)}"
        )

    if len(post_waves) != 4:
        raise RuntimeError(
            f"Expected four 2019 waves; "
            f"found {len(post_waves)}"
        )

    pre_mean = {}

    normalized_pre = {}
    normalized_post = {}

    for sid in pool_ids:

        if set(pre[sid]) != set(pre_waves):
            raise RuntimeError(
                f"{sid}: incomplete pre history"
            )

        if set(post[sid]) != set(post_waves):
            raise RuntimeError(
                f"{sid}: incomplete 2019 history"
            )

        pv = [
            pre[sid][wave]
            for wave in pre_waves
        ]

        m = mean(pv)

        pre_mean[sid] = m

        normalized_pre[sid] = [
            value / m
            for value in pv
        ]

        normalized_post[sid] = [
            post[sid][wave] / m
            for wave in post_waves
        ]

    # -----------------------------------------------------
    # 97 placebo analyses
    # -----------------------------------------------------

    placebo_rows = []

    for placebo_sid in pool_ids:

        target_pre_raw = [
            pre[placebo_sid][wave]
            for wave in pre_waves
        ]

        candidate_rows = []

        for donor_sid in pool_ids:

            if donor_sid == placebo_sid:
                continue

            donor_pre_raw = [
                pre[donor_sid][wave]
                for wave in pre_waves
            ]

            metrics = pair_diagnostics(
                target_pre_raw,
                donor_pre_raw,
                pre_waves,
            )

            candidate_rows.append({
                "DonorSiteID": donor_sid,
                **metrics,
            })

        if len(candidate_rows) != 96:
            raise RuntimeError(
                f"{placebo_sid}: expected "
                f"96 placebo donor candidates"
            )

        ranked = rank_candidates(
            candidate_rows
        )

        selected = [
            row["DonorSiteID"]
            for row in ranked[:10]
        ]

        target_pre_norm = (
            normalized_pre[placebo_sid]
        )

        cf_pre = [
            mean([
                normalized_pre[
                    donor_sid
                ][i]
                for donor_sid in selected
            ])
            for i in range(16)
        ]

        placebo_pre_rmse = rmse(
            target_pre_norm,
            cf_pre,
        )

        placebo_pre_corr = pearson(
            target_pre_norm,
            cf_pre,
        )

        target_post_norm = (
            normalized_post[placebo_sid]
        )

        cf_post = [
            mean([
                normalized_post[
                    donor_sid
                ][i]
                for donor_sid in selected
            ])
            for i in range(4)
        ]

        observed_2019_mean = mean(
            target_post_norm
        )

        cf_2019_mean = mean(
            cf_post
        )

        annual_gap = (
            observed_2019_mean
            / cf_2019_mean
            - 1
        )

        placebo_rows.append({
            "PlaceboSiteID":
                placebo_sid,
            "PlaceboLocation":
                pool_meta[
                    placebo_sid
                ]["Location"],
            "PlaceboBorough":
                pool_meta[
                    placebo_sid
                ]["Borough"],
            "PreRMSE":
                placebo_pre_rmse,
            "PreCorrelation":
                placebo_pre_corr,
            "Annual2019Gap":
                annual_gap,
            "AbsoluteAnnual2019Gap":
                abs(annual_gap),
        })

    if len(placebo_rows) != 97:
        raise RuntimeError(
            f"Expected 97 placebo rows; "
            f"found {len(placebo_rows)}"
        )

    diag_fields = [
        "PlaceboSiteID",
        "PlaceboLocation",
        "PlaceboBorough",
        "PreRMSE",
        "PreCorrelation",
        "Annual2019Gap",
        "AbsoluteAnnual2019Gap",
    ]

    diag_output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with diag_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=diag_fields,
        )

        writer.writeheader()
        writer.writerows(placebo_rows)

    # -----------------------------------------------------
    # Real-treatment top-10 estimates + pre-fit
    # -----------------------------------------------------

    actual_gap = {}
    treatment_location = {}

    with primary_summary_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            if row["EnsembleSize"] != "10":
                continue

            sid = row["TreatmentSiteID"]

            actual_gap[sid] = float(
                row["AnnualProportionalGap"]
            )

            treatment_location[sid] = (
                row["TreatmentLocation"]
            )

    actual_prefit = {}

    with prefit_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            if row["EnsembleSize"] != "10":
                continue

            sid = row["TreatmentSiteID"]

            if sid in actual_gap:
                actual_prefit[sid] = float(
                    row["PreRMSE"]
                )

    expected_treatments = {
        "ML0049",
        "ML0066",
        "ML0073",
    }

    if set(actual_gap) != expected_treatments:
        raise RuntimeError(
            "Unexpected actual primary treatment set"
        )

    if set(actual_prefit) != expected_treatments:
        raise RuntimeError(
            "Missing actual pre-fit values"
        )

    # -----------------------------------------------------
    # Fit-qualified extremeness
    # -----------------------------------------------------

    summary_rows = []

    for sid in sorted(actual_gap):

        gap = actual_gap[sid]
        fit = actual_prefit[sid]

        qualified = [
            row
            for row in placebo_rows
            if float(row["PreRMSE"]) <= fit
        ]

        extreme = [
            row
            for row in qualified
            if float(
                row["AbsoluteAnnual2019Gap"]
            ) >= abs(gap)
        ]

        # Frozen plus-one descriptive extremeness statistic.
        extremeness = (
            (len(extreme) + 1)
            / (len(qualified) + 1)
        )

        # Empirical signed percentile among fit-qualified placebos.
        signed_percentile = (
            sum(
                float(row["Annual2019Gap"])
                <= gap
                for row in qualified
            )
            / len(qualified)
        )

        summary_rows.append({
            "TreatmentSiteID":
                sid,
            "TreatmentLocation":
                treatment_location[sid],
            "ActualAnnualGap":
                gap,
            "ActualPreRMSE":
                fit,
            "QualifiedPlaceboN":
                len(qualified),
            "PlacebosAtLeastAsExtreme":
                len(extreme),
            "TwoSidedPlaceboExtremeness":
                extremeness,
            "SignedPlaceboPercentile":
                signed_percentile,
        })

    if len(summary_rows) != 3:
        raise RuntimeError(
            f"Expected three treatment summaries; "
            f"found {len(summary_rows)}"
        )

    summary_fields = [
        "TreatmentSiteID",
        "TreatmentLocation",
        "ActualAnnualGap",
        "ActualPreRMSE",
        "QualifiedPlaceboN",
        "PlacebosAtLeastAsExtreme",
        "TwoSidedPlaceboExtremeness",
        "SignedPlaceboPercentile",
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
        writer.writerows(summary_rows)

    print(
        "placebo_site_n=",
        len(placebo_rows),
    )

    for row in summary_rows:

        print(
            row["TreatmentSiteID"],
            "| qualified_n=",
            row["QualifiedPlaceboN"],
            "| extreme_n=",
            row["PlacebosAtLeastAsExtreme"],
            "| extremeness=",
            row["TwoSidedPlaceboExtremeness"],
        )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--diagnostics-output",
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
        args.diagnostics_output.expanduser().resolve(),
        args.summary_output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
