#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict
import argparse
import csv


TREATMENT_IDS = {
    "ML0049",
    "ML0066",
    "ML0073",
    "ML0189",
    "ML0190",
    "ML0206",
    "ML0207",
}

FROZEN_DONOR_EXCLUSIONS = {
    "ML0132",  # Charterhouse Street
    "ML0095",  # King's Cross Road
    "ML0092",  # Gray's Inn Road south
}

EXPECTED_MODES = {
    "Private cycles",
    "Cycle hire bikes",
}

FIELDS = [
    "SiteID",
    "Location",
    "Borough",
    "FunctionalArea",
    "RoadType",
    "Latitude",
    "Longitude",
    "CleanPreWaves",
    "Post2019Waves",
    "MeasurementClass",
]


def wave_key(wave: str):
    return (
        int(wave[:4]),
        int(wave.split()[1][1]),
    )


def is_clean_pre(wave: str) -> bool:
    return wave.startswith(
        ("2014 ", "2015 ", "2016 ", "2017 ")
    )


def is_post_2019(wave: str) -> bool:
    return wave.startswith("2019 ")


def build(project: Path, output: Path) -> None:

    locations_path = (
        project / "01_Source/raw/1_Monitoring_locations.csv"
    )

    raw_dir = project / "01_Source/raw/counts"

    # -----------------------------------------------------
    # Monitoring-location metadata
    # -----------------------------------------------------

    metadata = {}

    with locations_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        reader = csv.DictReader(f)

        expected_header = [
            "Site ID",
            "Location description",
            "Borough",
            "Functional area for monitoring",
            "Road type",
            "Is it on the strategic CIO panel?",
            "Old site ID (legacy)",
            "Easting (UK Grid)",
            "Northing (UK Grid)",
            "Latitude",
            "Longitude",
        ]

        if reader.fieldnames != expected_header:
            raise RuntimeError(
                f"Unexpected monitoring-location header: "
                f"{reader.fieldnames}"
            )

        for row in reader:

            sid = row["Site ID"]

            if row["Functional area for monitoring"] != "01 Central":
                continue

            if row["Is it on the strategic CIO panel?"] != "1":
                continue

            if sid in TREATMENT_IDS:
                continue

            if sid in FROZEN_DONOR_EXCLUSIONS:
                continue

            metadata[sid] = row

    if len(metadata) != 199:
        raise RuntimeError(
            f"Expected 199 Central candidate donors; "
            f"found {len(metadata)}"
        )

    # -----------------------------------------------------
    # Raw measurement architecture
    # -----------------------------------------------------

    structure = defaultdict(
        lambda: {
            "rows": 0,
            "times": set(),
            "directions": set(),
            "modes": set(),
            "rounds": set(),
            "paths": set(),
        }
    )

    raw_files = sorted(
        raw_dir.glob("*-Central.csv"),
        key=lambda p: wave_key(p.name),
    )

    if len(raw_files) != 20:
        raise RuntimeError(
            f"Expected 20 Central count files; "
            f"found {len(raw_files)}"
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
                    f"Unexpected raw header in {path.name}: "
                    f"{reader.fieldnames}"
                )

            for row in reader:

                sid = row["SiteID"]

                if sid not in metadata:
                    continue

                wave = row["Wave"]

                rec = structure[(sid, wave)]

                rec["rows"] += 1
                rec["times"].add(row["Time"])
                rec["directions"].add(row["Direction"])
                rec["modes"].add(row["Mode"])
                rec["rounds"].add(row["Round"])
                rec["paths"].add(row["Path"])

    # -----------------------------------------------------
    # Strict treated-like structural gate
    # -----------------------------------------------------

    eligible = []

    for sid in sorted(metadata):

        keys = [
            key
            for key in structure
            if key[0] == sid
        ]

        pre_waves = sorted(
            {
                wave
                for _, wave in keys
                if is_clean_pre(wave)
            },
            key=wave_key,
        )

        post_waves = sorted(
            {
                wave
                for _, wave in keys
                if is_post_2019(wave)
            },
            key=wave_key,
        )

        if len(pre_waves) != 16:
            continue

        if len(post_waves) != 4:
            continue

        required_waves = pre_waves + post_waves

        valid = True

        for wave in required_waves:

            rec = structure[(sid, wave)]

            if rec["rows"] != 256:
                valid = False
                break

            if len(rec["times"]) != 64:
                valid = False
                break

            if len(rec["directions"]) != 2:
                valid = False
                break

            if rec["modes"] != EXPECTED_MODES:
                valid = False
                break

            if rec["rounds"] != {"A"}:
                valid = False
                break

            if rec["paths"] != {"n/a"}:
                valid = False
                break

        if not valid:
            continue

        meta = metadata[sid]

        eligible.append({
            "SiteID": sid,
            "Location": meta["Location description"],
            "Borough": meta["Borough"],
            "FunctionalArea":
                meta["Functional area for monitoring"],
            "RoadType": meta["Road type"],
            "Latitude": meta["Latitude"],
            "Longitude": meta["Longitude"],
            "CleanPreWaves": 16,
            "Post2019Waves": 4,
            "MeasurementClass": "TREATED_LIKE_STRICT",
        })

    if len(eligible) != 134:
        raise RuntimeError(
            f"Expected 134 strict structural donors; "
            f"found {len(eligible)}"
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
        writer.writerows(eligible)

    print("central_candidates=", len(metadata))
    print("strict_structural_donors=", len(eligible))
    print(
        "structural_rejections=",
        len(metadata) - len(eligible),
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
