#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv
import math


def mean(xs):
    return sum(xs) / len(xs)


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


def rmse(x, y):

    return math.sqrt(
        sum(
            (a - b) ** 2
            for a, b in zip(x, y)
        )
        / len(x)
    )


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


def build(project: Path, output: Path) -> None:

    treated_path = (
        project / "02_Data/treated_site_wave_panel.csv"
    )

    donor_path = (
        project / "02_Data/admissible_donor_pool.csv"
    )

    raw_dir = (
        project / "01_Source/raw/counts"
    )

    # -----------------------------------------------------
    # Treatment pre-period series
    # -----------------------------------------------------

    treated_series = defaultdict(dict)
    treated_meta = {}

    with treated_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            if row["Period"] != "clean_pre":
                continue

            sid = row["SiteID"]

            treated_series[sid][row["Wave"]] = int(
                row["TotalCycles"]
            )

            treated_meta[sid] = {
                "Location": row["Location"],
            }

    primary_treated = {
        sid: series
        for sid, series in treated_series.items()
        if len(series) == 16
    }

    if len(primary_treated) != 5:
        raise RuntimeError(
            f"Expected 5 full-pre treatment sites; "
            f"found {len(primary_treated)}"
        )

    waves = sorted(
        next(iter(primary_treated.values())).keys(),
        key=wave_key,
    )

    if len(waves) != 16:
        raise RuntimeError(
            f"Expected 16 clean pre waves; "
            f"found {len(waves)}"
        )

    # -----------------------------------------------------
    # Donor metadata
    # -----------------------------------------------------

    donor_meta = {}

    with donor_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):
            donor_meta[row["SiteID"]] = row

    donor_ids = set(donor_meta)

    if len(donor_ids) != 97:
        raise RuntimeError(
            f"Expected 97 donors; found {len(donor_ids)}"
        )

    # -----------------------------------------------------
    # Donor clean-pre totals
    # -----------------------------------------------------

    donor_series = defaultdict(
        lambda: defaultdict(int)
    )

    for path in sorted(raw_dir.glob("*-Central.csv")):

        with path.open(
            newline="",
            encoding="utf-8-sig",
        ) as f:

            for row in csv.DictReader(f):

                sid = row["SiteID"]

                if sid not in donor_ids:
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

    for sid in donor_ids:

        if len(donor_series[sid]) != 16:
            raise RuntimeError(
                f"{sid}: expected 16 pre waves; "
                f"found {len(donor_series[sid])}"
            )

    # -----------------------------------------------------
    # Pair diagnostics
    # -----------------------------------------------------

    rows = []

    for tsid, tdict in sorted(
        primary_treated.items()
    ):

        tx = [
            tdict[w]
            for w in waves
        ]

        tmean = mean(tx)

        tnorm = [
            value / tmean
            for value in tx
        ]

        tslope = slope(tnorm)

        tq = defaultdict(list)

        for wave, value in zip(
            waves,
            tnorm,
        ):
            tq[quarter_of(wave)].append(value)

        t_season = {
            q: mean(values)
            for q, values in tq.items()
        }

        for dsid in sorted(donor_ids):

            ddict = donor_series[dsid]

            dx = [
                ddict[w]
                for w in waves
            ]

            dmean = mean(dx)

            dnorm = [
                value / dmean
                for value in dx
            ]

            dslope = slope(dnorm)

            pre_corr = pearson(tx, dx)

            normalized_rmse = rmse(
                tnorm,
                dnorm,
            )

            level_ratio = (
                dmean / tmean
                if tmean
                else float("nan")
            )

            dq = defaultdict(list)

            for wave, value in zip(
                waves,
                dnorm,
            ):
                dq[quarter_of(wave)].append(value)

            d_season = {
                q: mean(values)
                for q, values in dq.items()
            }

            seasonal_rmse = rmse(
                [
                    t_season[q]
                    for q in (
                        "Q1",
                        "Q2",
                        "Q3",
                        "Q4",
                    )
                ],
                [
                    d_season[q]
                    for q in (
                        "Q1",
                        "Q2",
                        "Q3",
                        "Q4",
                    )
                ],
            )

            trend_diff = abs(
                tslope - dslope
            )

            rows.append({
                "TreatmentSiteID": tsid,
                "TreatmentLocation":
                    treated_meta[tsid]["Location"],
                "DonorSiteID": dsid,
                "DonorLocation":
                    donor_meta[dsid]["Location"],
                "DonorBorough":
                    donor_meta[dsid]["Borough"],
                "DonorRoadType":
                    donor_meta[dsid]["RoadType"],
                "PreCorrelation":
                    pre_corr,
                "NormalizedRMSE":
                    normalized_rmse,
                "MeanLevelRatio":
                    level_ratio,
                "NormalizedTrendDifference":
                    trend_diff,
                "SeasonalRMSE":
                    seasonal_rmse,
                "RoadTypeMatch": "",
            })

    if len(rows) != 485:
        raise RuntimeError(
            f"Expected 485 diagnostic pairs; "
            f"found {len(rows)}"
        )

    # -----------------------------------------------------
    # Frozen composite ranking
    # -----------------------------------------------------

    metrics = {
        "PreCorrelation": True,
        "NormalizedRMSE": False,
        "NormalizedTrendDifference": False,
        "SeasonalRMSE": False,
    }

    by_treatment = defaultdict(list)

    for row in rows:
        by_treatment[
            row["TreatmentSiteID"]
        ].append(row)

    for tsid, group in by_treatment.items():

        for metric, higher_better in metrics.items():

            ordered = sorted(
                group,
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

        for row in group:

            row["CompositePreFitRank"] = sum(
                int(row[metric + "Rank"])
                for metric in metrics
            )

        ordered = sorted(
            group,
            key=lambda row: (
                int(row["CompositePreFitRank"]),
                float(row["NormalizedRMSE"]),
            ),
        )

        for final_rank, row in enumerate(
            ordered,
            start=1,
        ):
            row["FinalPreFitRank"] = final_rank

    fields = [
        "TreatmentSiteID",
        "TreatmentLocation",
        "DonorSiteID",
        "DonorLocation",
        "DonorBorough",
        "DonorRoadType",
        "PreCorrelation",
        "NormalizedRMSE",
        "MeanLevelRatio",
        "NormalizedTrendDifference",
        "SeasonalRMSE",
        "PreCorrelationRank",
        "NormalizedRMSERank",
        "NormalizedTrendDifferenceRank",
        "SeasonalRMSERank",
        "CompositePreFitRank",
        "FinalPreFitRank",
    ]

    output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields,
            extrasaction="ignore",
        )

        writer.writeheader()

        writer.writerows(
            sorted(
                rows,
                key=lambda row: (
                    row["TreatmentSiteID"],
                    int(row["FinalPreFitRank"]),
                ),
            )
        )

    print(
        "primary_full_pre_treatment_n=",
        len(primary_treated),
    )

    print(
        "admissible_donor_n=",
        len(donor_ids),
    )

    print(
        "diagnostic_pairs=",
        len(rows),
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--output",
        required=True,
        type=Path,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
