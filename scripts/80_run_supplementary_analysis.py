#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv
import math


FULL_HISTORY_SECONDARY = (
    "ML0189",
    "ML0190",
)

SHORT_HISTORY_SECONDARY = (
    "ML0206",
    "ML0207",
)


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
        v / target_mean
        for v in target_values
    ]

    donor_norm = [
        v / donor_mean
        for v in donor_values
    ]

    tq = defaultdict(list)
    dq = defaultdict(list)

    for wave, value in zip(waves, target_norm):
        tq[quarter_of(wave)].append(value)

    for wave, value in zip(waves, donor_norm):
        dq[quarter_of(wave)].append(value)

    quarters = sorted(tq)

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
                slope(target_norm)
                - slope(donor_norm)
            ),
        "SeasonalRMSE":
            rmse(
                [
                    mean(tq[q])
                    for q in quarters
                ],
                [
                    mean(dq[q])
                    for q in quarters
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
            int(row[m + "Rank"])
            for m in metrics
        )

    return sorted(
        rows,
        key=lambda row: (
            int(row["CompositePreFitRank"]),
            float(row["NormalizedRMSE"]),
        ),
    )


def build(
    project: Path,
    supp_output: Path,
    short_diag_output: Path,
    short_summary_output: Path,
) -> None:

    treated_path = (
        project
        / "02_Data/treated_site_wave_panel.csv"
    )

    diagnostics_path = (
        project
        / "03_Analysis/pre_treatment_donor_diagnostics.csv"
    )

    pool_path = (
        project
        / "02_Data/admissible_donor_pool.csv"
    )

    raw_dir = (
        project
        / "01_Source/raw/counts"
    )

    # -----------------------------------------------------
    # Treated series
    # -----------------------------------------------------

    treated_pre = defaultdict(dict)
    treated_post = defaultdict(dict)
    location = {}

    with treated_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            sid = row["SiteID"]

            if sid not in (
                set(FULL_HISTORY_SECONDARY)
                | set(SHORT_HISTORY_SECONDARY)
            ):
                continue

            location[sid] = row["Location"]

            if row["Period"] == "clean_pre":
                treated_pre[sid][row["Wave"]] = int(
                    row["TotalCycles"]
                )

            elif row["Period"] == "primary_post":
                treated_post[sid][row["Wave"]] = int(
                    row["TotalCycles"]
                )

    for sid in FULL_HISTORY_SECONDARY:

        if len(treated_pre[sid]) != 16:
            raise RuntimeError(
                f"{sid}: expected 16 pre waves"
            )

        if len(treated_post[sid]) != 4:
            raise RuntimeError(
                f"{sid}: expected 4 post waves"
            )

    for sid in SHORT_HISTORY_SECONDARY:

        if len(treated_pre[sid]) != 9:
            raise RuntimeError(
                f"{sid}: expected 9 pre waves"
            )

        if len(treated_post[sid]) != 4:
            raise RuntimeError(
                f"{sid}: expected 4 post waves"
            )

    # -----------------------------------------------------
    # Admissible donor pool + raw donor series
    # -----------------------------------------------------

    with pool_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        pool = list(csv.DictReader(f))

    pool_ids = [
        row["SiteID"]
        for row in pool
    ]

    pool_meta = {
        row["SiteID"]: row
        for row in pool
    }

    if len(pool_ids) != 97:
        raise RuntimeError(
            "Expected 97 admissible donors"
        )

    donor = defaultdict(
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

                if sid not in pool_meta:
                    continue

                if row["Mode"] not in {
                    "Private cycles",
                    "Cycle hire bikes",
                }:
                    continue

                donor[sid][row["Wave"]] += int(
                    row["Count"]
                )

    # -----------------------------------------------------
    # Full-history secondary sites
    # -----------------------------------------------------

    full_rankings = defaultdict(list)

    with diagnostics_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            sid = row["TreatmentSiteID"]

            if sid in FULL_HISTORY_SECONDARY:
                full_rankings[sid].append(row)

    for sid in FULL_HISTORY_SECONDARY:

        full_rankings[sid].sort(
            key=lambda r: int(
                r["FinalPreFitRank"]
            )
        )

    supplementary = []

    for sid in FULL_HISTORY_SECONDARY:

        pre_waves = sorted(
            treated_pre[sid],
            key=wave_key,
        )

        post_waves = sorted(
            treated_post[sid],
            key=wave_key,
        )

        target_pre_mean = mean([
            treated_pre[sid][w]
            for w in pre_waves
        ])

        selected = [
            r["DonorSiteID"]
            for r in full_rankings[sid][:10]
        ]

        observed_post = [
            treated_post[sid][w]
            / target_pre_mean
            for w in post_waves
        ]

        cf_post = []

        for w in post_waves:

            vals = []

            for dsid in selected:

                dmean = mean([
                    donor[dsid][pw]
                    for pw in pre_waves
                ])

                vals.append(
                    donor[dsid][w]
                    / dmean
                )

            cf_post.append(mean(vals))

        obs_mean = mean(observed_post)
        cf_mean = mean(cf_post)

        supplementary.append({
            "SiteID": sid,
            "Location": location[sid],
            "AnalysisClass":
                "SECONDARY_FULL_HISTORY",
            "PreWaveN": 16,
            "DonorN": 10,
            "Observed2019MeanNormalized":
                obs_mean,
            "Counterfactual2019MeanNormalized":
                cf_mean,
            "AnnualProportionalGap":
                obs_mean / cf_mean - 1,
            "ShortHistoryPreRMSE": "",
            "ShortHistoryPreCorrelation": "",
        })

    # -----------------------------------------------------
    # Short-history treated sites
    # -----------------------------------------------------

    short_design = {}

    for sid in SHORT_HISTORY_SECONDARY:

        pre_waves = sorted(
            treated_pre[sid],
            key=wave_key,
        )

        target_raw = [
            treated_pre[sid][w]
            for w in pre_waves
        ]

        ranked_rows = []

        for dsid in pool_ids:

            donor_raw = [
                donor[dsid][w]
                for w in pre_waves
            ]

            metrics = pair_diagnostics(
                target_raw,
                donor_raw,
                pre_waves,
            )

            ranked_rows.append({
                "DonorSiteID": dsid,
                **metrics,
            })

        ranked = rank_candidates(
            ranked_rows
        )

        selected = [
            r["DonorSiteID"]
            for r in ranked[:10]
        ]

        target_mean = mean(target_raw)

        target_norm_pre = [
            v / target_mean
            for v in target_raw
        ]

        cf_pre = []

        for i, w in enumerate(pre_waves):

            vals = []

            for dsid in selected:

                dmean = mean([
                    donor[dsid][pw]
                    for pw in pre_waves
                ])

                vals.append(
                    donor[dsid][w]
                    / dmean
                )

            cf_pre.append(mean(vals))

        pre_rmse = rmse(
            target_norm_pre,
            cf_pre,
        )

        pre_corr = pearson(
            target_norm_pre,
            cf_pre,
        )

        post_waves = sorted(
            treated_post[sid],
            key=wave_key,
        )

        observed_post = [
            treated_post[sid][w]
            / target_mean
            for w in post_waves
        ]

        cf_post = []

        for w in post_waves:

            vals = []

            for dsid in selected:

                dmean = mean([
                    donor[dsid][pw]
                    for pw in pre_waves
                ])

                vals.append(
                    donor[dsid][w]
                    / dmean
                )

            cf_post.append(mean(vals))

        obs_mean = mean(observed_post)
        cf_mean = mean(cf_post)

        gap = obs_mean / cf_mean - 1

        supplementary.append({
            "SiteID": sid,
            "Location": location[sid],
            "AnalysisClass":
                "SECONDARY_SHORT_HISTORY",
            "PreWaveN": 9,
            "DonorN": 10,
            "Observed2019MeanNormalized":
                obs_mean,
            "Counterfactual2019MeanNormalized":
                cf_mean,
            "AnnualProportionalGap":
                gap,
            "ShortHistoryPreRMSE":
                pre_rmse,
            "ShortHistoryPreCorrelation":
                pre_corr,
        })

        short_design[sid] = {
            "pre_waves": pre_waves,
            "actual_gap": gap,
            "actual_rmse": pre_rmse,
            "actual_corr": pre_corr,
        }

    if len(supplementary) != 4:
        raise RuntimeError(
            "Expected four supplementary rows"
        )

    supp_fields = [
        "SiteID",
        "Location",
        "AnalysisClass",
        "PreWaveN",
        "DonorN",
        "Observed2019MeanNormalized",
        "Counterfactual2019MeanNormalized",
        "AnnualProportionalGap",
        "ShortHistoryPreRMSE",
        "ShortHistoryPreCorrelation",
    ]

    supp_output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with supp_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=supp_fields,
        )

        writer.writeheader()
        writer.writerows(supplementary)

    # -----------------------------------------------------
    # Short-history placebo diagnostics
    # -----------------------------------------------------

    short_placebos = []

    all_2019_waves = sorted(
        treated_post["ML0206"],
        key=wave_key,
    )

    for target_sid in SHORT_HISTORY_SECONDARY:

        pre_waves = short_design[
            target_sid
        ]["pre_waves"]

        for placebo_sid in pool_ids:

            placebo_pre_raw = [
                donor[placebo_sid][w]
                for w in pre_waves
            ]

            candidate_rows = []

            for donor_sid in pool_ids:

                if donor_sid == placebo_sid:
                    continue

                donor_pre_raw = [
                    donor[donor_sid][w]
                    for w in pre_waves
                ]

                metrics = pair_diagnostics(
                    placebo_pre_raw,
                    donor_pre_raw,
                    pre_waves,
                )

                candidate_rows.append({
                    "DonorSiteID":
                        donor_sid,
                    **metrics,
                })

            ranked = rank_candidates(
                candidate_rows
            )

            selected = [
                r["DonorSiteID"]
                for r in ranked[:10]
            ]

            placebo_mean = mean(
                placebo_pre_raw
            )

            placebo_norm_pre = [
                v / placebo_mean
                for v in placebo_pre_raw
            ]

            cf_pre = []

            for w in pre_waves:

                vals = []

                for donor_sid in selected:

                    dmean = mean([
                        donor[donor_sid][pw]
                        for pw in pre_waves
                    ])

                    vals.append(
                        donor[donor_sid][w]
                        / dmean
                    )

                cf_pre.append(mean(vals))

            p_rmse = rmse(
                placebo_norm_pre,
                cf_pre,
            )

            p_corr = pearson(
                placebo_norm_pre,
                cf_pre,
            )

            placebo_post = [
                donor[placebo_sid][w]
                / placebo_mean
                for w in all_2019_waves
            ]

            cf_post = []

            for w in all_2019_waves:

                vals = []

                for donor_sid in selected:

                    dmean = mean([
                        donor[donor_sid][pw]
                        for pw in pre_waves
                    ])

                    vals.append(
                        donor[donor_sid][w]
                        / dmean
                    )

                cf_post.append(mean(vals))

            gap = (
                mean(placebo_post)
                / mean(cf_post)
                - 1
            )

            short_placebos.append({
                "TargetDesignSiteID":
                    target_sid,
                "PlaceboSiteID":
                    placebo_sid,
                "PlaceboLocation":
                    pool_meta[
                        placebo_sid
                    ]["Location"],
                "PreRMSE":
                    p_rmse,
                "PreCorrelation":
                    p_corr,
                "Annual2019Gap":
                    gap,
                "AbsoluteAnnual2019Gap":
                    abs(gap),
            })

    if len(short_placebos) != 194:
        raise RuntimeError(
            f"Expected 194 short placebo rows; "
            f"found {len(short_placebos)}"
        )

    short_diag_fields = [
        "TargetDesignSiteID",
        "PlaceboSiteID",
        "PlaceboLocation",
        "PreRMSE",
        "PreCorrelation",
        "Annual2019Gap",
        "AbsoluteAnnual2019Gap",
    ]

    with short_diag_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=short_diag_fields,
        )

        writer.writeheader()
        writer.writerows(short_placebos)

    # -----------------------------------------------------
    # Fit-qualified short-history summaries
    # -----------------------------------------------------

    short_summary = []

    for sid in SHORT_HISTORY_SECONDARY:

        actual_gap = short_design[sid][
            "actual_gap"
        ]

        actual_rmse = short_design[sid][
            "actual_rmse"
        ]

        actual_corr = short_design[sid][
            "actual_corr"
        ]

        target_placebos = [
            row
            for row in short_placebos
            if row["TargetDesignSiteID"] == sid
        ]

        qualified = [
            row
            for row in target_placebos
            if float(row["PreRMSE"])
            <= actual_rmse
        ]

        extreme = [
            row
            for row in qualified
            if float(
                row["AbsoluteAnnual2019Gap"]
            ) >= abs(actual_gap)
        ]

        extremeness = (
            (len(extreme) + 1)
            / (len(qualified) + 1)
        )

        signed_percentile = (
            sum(
                float(row["Annual2019Gap"])
                <= actual_gap
                for row in qualified
            )
            / len(qualified)
        )

        short_summary.append({
            "SiteID":
                sid,
            "Location":
                location[sid],
            "ActualGap":
                actual_gap,
            "ActualPreRMSE":
                actual_rmse,
            "ActualPreCorrelation":
                actual_corr,
            "QualifiedPlaceboN":
                len(qualified),
            "PlacebosAtLeastAsExtreme":
                len(extreme),
            "TwoSidedPlaceboExtremeness":
                extremeness,
            "SignedPlaceboPercentile":
                signed_percentile,
        })

    short_summary_fields = [
        "SiteID",
        "Location",
        "ActualGap",
        "ActualPreRMSE",
        "ActualPreCorrelation",
        "QualifiedPlaceboN",
        "PlacebosAtLeastAsExtreme",
        "TwoSidedPlaceboExtremeness",
        "SignedPlaceboPercentile",
    ]

    with short_summary_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=short_summary_fields,
        )

        writer.writeheader()
        writer.writerows(short_summary)

    print(
        "supplementary_rows=",
        len(supplementary),
    )

    print(
        "short_placebo_rows=",
        len(short_placebos),
    )

    for row in short_summary:
        print(
            row["SiteID"],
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
        "--supp-output",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--short-diag-output",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--short-summary-output",
        required=True,
        type=Path,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.supp_output.expanduser().resolve(),
        args.short_diag_output.expanduser().resolve(),
        args.short_summary_output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
