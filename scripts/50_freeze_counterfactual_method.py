#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv
import math


ENSEMBLE_SIZES = (5, 10, 20)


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


def wave_key(wave):
    return (
        int(wave[:4]),
        int(wave.split()[1][1]),
    )


def build(
    project: Path,
    donor_output: Path,
    validation_output: Path,
) -> None:

    diagnostics_path = (
        project
        / "03_Analysis/pre_treatment_donor_diagnostics.csv"
    )

    treated_path = (
        project
        / "02_Data/treated_site_wave_panel.csv"
    )

    raw_dir = (
        project
        / "01_Source/raw/counts"
    )

    # -----------------------------------------------------
    # Frozen Stage-40 rankings
    # -----------------------------------------------------

    diagnostics = defaultdict(list)

    with diagnostics_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):
            diagnostics[
                row["TreatmentSiteID"]
            ].append(row)

    if set(diagnostics) != {
        "ML0049",
        "ML0066",
        "ML0073",
        "ML0189",
        "ML0190",
    }:
        raise RuntimeError(
            "Unexpected Stage-40 treatment set"
        )

    for sid in diagnostics:

        diagnostics[sid].sort(
            key=lambda r: int(
                r["FinalPreFitRank"]
            )
        )

        if len(diagnostics[sid]) != 97:
            raise RuntimeError(
                f"{sid}: expected 97 ranked donors"
            )

    # -----------------------------------------------------
    # Frozen top-10 donor-set artifact
    # -----------------------------------------------------

    donor_rows = []

    donor_fields = [
        "TreatmentSiteID",
        "TreatmentLocation",
        "DonorRank",
        "DonorSiteID",
        "DonorLocation",
        "DonorBorough",
        "DonorRoadType",
        "PreCorrelation",
        "NormalizedRMSE",
        "MeanLevelRatio",
        "NormalizedTrendDifference",
        "SeasonalRMSE",
        "Weight",
    ]

    for tsid in sorted(diagnostics):

        for rank, row in enumerate(
            diagnostics[tsid][:10],
            start=1,
        ):

            donor_rows.append({
                "TreatmentSiteID":
                    row["TreatmentSiteID"],
                "TreatmentLocation":
                    row["TreatmentLocation"],
                "DonorRank":
                    rank,
                "DonorSiteID":
                    row["DonorSiteID"],
                "DonorLocation":
                    row["DonorLocation"],
                "DonorBorough":
                    row["DonorBorough"],
                "DonorRoadType":
                    row["DonorRoadType"],
                "PreCorrelation":
                    row["PreCorrelation"],
                "NormalizedRMSE":
                    row["NormalizedRMSE"],
                "MeanLevelRatio":
                    row["MeanLevelRatio"],
                "NormalizedTrendDifference":
                    row["NormalizedTrendDifference"],
                "SeasonalRMSE":
                    row["SeasonalRMSE"],
                "Weight":
                    0.1,
            })

    if len(donor_rows) != 50:
        raise RuntimeError(
            f"Expected 50 frozen donor rows; "
            f"found {len(donor_rows)}"
        )

    donor_output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with donor_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=donor_fields,
        )

        writer.writeheader()
        writer.writerows(donor_rows)

    # -----------------------------------------------------
    # Treatment clean-pre normalized series
    # -----------------------------------------------------

    treated = defaultdict(dict)

    with treated_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            if row["Period"] != "clean_pre":
                continue

            sid = row["SiteID"]

            if sid not in diagnostics:
                continue

            treated[sid][row["Wave"]] = int(
                row["TotalCycles"]
            )

    waves = sorted(
        treated["ML0049"],
        key=wave_key,
    )

    if len(waves) != 16:
        raise RuntimeError(
            "Expected 16 clean-pre waves"
        )

    for sid in diagnostics:

        if set(treated[sid]) != set(waves):
            raise RuntimeError(
                f"{sid}: incomplete clean-pre history"
            )

    # -----------------------------------------------------
    # Donor clean-pre cycling series
    # -----------------------------------------------------

    required_donor_ids = {
        row["DonorSiteID"]
        for group in diagnostics.values()
        for row in group[:20]
    }

    donor_series = defaultdict(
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

                if sid not in required_donor_ids:
                    continue

                wave = row["Wave"]

                if not wave.startswith(
                    (
                        "2014 ",
                        "2015 ",
                        "2016 ",
                        "2017 ",
                    )
                ):
                    continue

                if row["Mode"] not in {
                    "Private cycles",
                    "Cycle hire bikes",
                }:
                    continue

                donor_series[sid][wave] += int(
                    row["Count"]
                )

    for sid in required_donor_ids:

        if set(donor_series[sid]) != set(waves):
            raise RuntimeError(
                f"{sid}: incomplete donor pre-history"
            )

    # -----------------------------------------------------
    # Normalize every site to its own clean-pre mean
    # -----------------------------------------------------

    treated_norm = {}

    for sid in sorted(diagnostics):

        values = [
            treated[sid][wave]
            for wave in waves
        ]

        m = mean(values)

        treated_norm[sid] = [
            value / m
            for value in values
        ]

    donor_norm = {}

    for sid in required_donor_ids:

        values = [
            donor_series[sid][wave]
            for wave in waves
        ]

        m = mean(values)

        donor_norm[sid] = [
            value / m
            for value in values
        ]

    # -----------------------------------------------------
    # Top-5 / 10 / 20 pre-treatment ensemble validation
    # -----------------------------------------------------

    validation_rows = []

    for tsid in sorted(diagnostics):

        observed = treated_norm[tsid]

        ranked_donors = [
            row["DonorSiteID"]
            for row in diagnostics[tsid]
        ]

        for k in ENSEMBLE_SIZES:

            selected = ranked_donors[:k]

            counterfactual = [
                mean([
                    donor_norm[dsid][i]
                    for dsid in selected
                ])
                for i in range(len(waves))
            ]

            gaps = [
                observed_value - cf_value
                for observed_value, cf_value
                in zip(
                    observed,
                    counterfactual,
                )
            ]

            validation_rows.append({
                "TreatmentSiteID": tsid,
                "EnsembleSize": k,
                "PreRMSE":
                    rmse(
                        observed,
                        counterfactual,
                    ),
                "PreCorrelation":
                    pearson(
                        observed,
                        counterfactual,
                    ),
                "MeanAbsoluteGap":
                    mean(
                        [abs(g) for g in gaps]
                    ),
                "MaxAbsoluteGap":
                    max(
                        abs(g)
                        for g in gaps
                    ),
            })

    if len(validation_rows) != 15:
        raise RuntimeError(
            f"Expected 15 validation rows; "
            f"found {len(validation_rows)}"
        )

    validation_fields = [
        "TreatmentSiteID",
        "EnsembleSize",
        "PreRMSE",
        "PreCorrelation",
        "MeanAbsoluteGap",
        "MaxAbsoluteGap",
    ]

    with validation_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=validation_fields,
        )

        writer.writeheader()
        writer.writerows(validation_rows)

    print(
        "full_history_treatment_n=",
        len(diagnostics),
    )

    print(
        "frozen_top10_donor_rows=",
        len(donor_rows),
    )

    print(
        "ensemble_validation_rows=",
        len(validation_rows),
    )

    print(
        "ensemble_sizes=",
        ",".join(
            str(k)
            for k in ENSEMBLE_SIZES
        ),
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--donor-output",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--validation-output",
        required=True,
        type=Path,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.donor_output.expanduser().resolve(),
        args.validation_output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
