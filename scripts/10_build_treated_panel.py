#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv


TREATMENT_SITES = {
    "ML0049": "Farringdon Street",
    "ML0066": "Farringdon Road (near station)",
    "ML0073": "Gray's Inn Road (north)",
    "ML0189": "Greville Street",
    "ML0190": "Saffron Hill",
    "ML0206": "Warner Street",
    "ML0207": "Pakenham Street",
}

CYCLING_MODES = {
    "Private cycles",
    "Cycle hire bikes",
}

FIELDS = [
    "SiteID",
    "Location",
    "Wave",
    "Period",
    "PrivateCycles",
    "CycleHireBikes",
    "TotalCycles",
    "RawRows",
    "SurveyDateCount",
    "TimeIntervalCount",
    "DirectionCount",
]


def wave_key(wave: str):
    return (
        int(wave[:4]),
        int(wave.split()[1][1]),
    )


def period_for_wave(wave: str) -> str:
    year = int(wave[:4])

    if 2014 <= year <= 2017:
        return "clean_pre"

    if year == 2019:
        return "primary_post"

    raise ValueError(
        f"Wave outside frozen Stage 10 scope: {wave}"
    )


def build(project: Path, output: Path) -> None:

    raw_dir = project / "01_Source/raw/counts"

    raw_files = sorted(
        raw_dir.glob("*-Central.csv"),
        key=lambda p: wave_key(p.name),
    )

    if len(raw_files) != 20:
        raise RuntimeError(
            f"Expected 20 Central raw files; found {len(raw_files)}"
        )

    records = defaultdict(
        lambda: {
            "private": 0,
            "hire": 0,
            "raw_rows": 0,
            "dates": set(),
            "times": set(),
            "directions": set(),
            "modes": set(),
        }
    )

    for path in raw_files:

        with path.open(
            newline="",
            encoding="utf-8-sig",
        ) as f:

            reader = csv.DictReader(f)

            expected_header = [
                "Wave",
                "SiteID",
                "Date",
                "Weather",
                "Time",
                "Day",
                "Round",
                "Direction",
                "Path",
                "Mode",
                "Count",
            ]

            if reader.fieldnames != expected_header:
                raise RuntimeError(
                    f"Unexpected header in {path.name}: "
                    f"{reader.fieldnames}"
                )

            for row in reader:

                sid = row["SiteID"]

                if sid not in TREATMENT_SITES:
                    continue

                wave = row["Wave"]
                key = (sid, wave)
                rec = records[key]

                rec["raw_rows"] += 1
                rec["dates"].add(row["Date"])
                rec["times"].add(row["Time"])
                rec["directions"].add(row["Direction"])
                rec["modes"].add(row["Mode"])

                count = int(row["Count"])

                if row["Mode"] == "Private cycles":
                    rec["private"] += count

                elif row["Mode"] == "Cycle hire bikes":
                    rec["hire"] += count

                else:
                    raise RuntimeError(
                        f"{sid} {wave}: unexpected mode "
                        f"{row['Mode']!r}"
                    )

    if len(records) != 126:
        raise RuntimeError(
            f"Expected 126 treated site-wave pairs; "
            f"found {len(records)}"
        )

    rows = []

    for sid in sorted(TREATMENT_SITES):

        site_keys = sorted(
            [
                key
                for key in records
                if key[0] == sid
            ],
            key=lambda key: wave_key(key[1]),
        )

        for _, wave in site_keys:

            rec = records[(sid, wave)]

            if rec["raw_rows"] != 256:
                raise RuntimeError(
                    f"{sid} {wave}: expected 256 raw rows; "
                    f"found {rec['raw_rows']}"
                )

            if rec["modes"] != CYCLING_MODES:
                raise RuntimeError(
                    f"{sid} {wave}: unexpected mode set "
                    f"{sorted(rec['modes'])}"
                )

            if len(rec["times"]) != 64:
                raise RuntimeError(
                    f"{sid} {wave}: expected 64 time intervals; "
                    f"found {len(rec['times'])}"
                )

            if len(rec["directions"]) != 2:
                raise RuntimeError(
                    f"{sid} {wave}: expected 2 directions; "
                    f"found {len(rec['directions'])}"
                )

            private = rec["private"]
            hire = rec["hire"]

            rows.append({
                "SiteID": sid,
                "Location": TREATMENT_SITES[sid],
                "Wave": wave,
                "Period": period_for_wave(wave),
                "PrivateCycles": private,
                "CycleHireBikes": hire,
                "TotalCycles": private + hire,
                "RawRows": rec["raw_rows"],
                "SurveyDateCount": len(rec["dates"]),
                "TimeIntervalCount": len(rec["times"]),
                "DirectionCount": len(rec["directions"]),
            })

    period_counts = defaultdict(int)

    for row in rows:
        period_counts[row["Period"]] += 1

    if period_counts != {
        "clean_pre": 98,
        "primary_post": 28,
    }:
        raise RuntimeError(
            f"Unexpected period counts: {dict(period_counts)}"
        )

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
            fieldnames=FIELDS,
        )

        writer.writeheader()
        writer.writerows(rows)

    print("treated_site_wave_pairs=", len(rows))
    print("clean_pre_rows=", period_counts["clean_pre"])
    print("primary_post_rows=", period_counts["primary_post"])

    for sid in sorted(TREATMENT_SITES):
        n = sum(
            row["SiteID"] == sid
            for row in rows
        )

        print(
            sid,
            "| rows=", n,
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
