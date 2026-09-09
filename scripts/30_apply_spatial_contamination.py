#!/usr/bin/env python3

from pathlib import Path
from math import radians, sin, cos, asin, sqrt
import argparse
import csv


TREATED_IDS = {
    "ML0049",
    "ML0066",
    "ML0073",
    "ML0189",
    "ML0190",
    "ML0206",
    "ML0207",
}

CONNECTED_TERMS = (
    "blackfriars bridge",
    "blackfriars road",
    "blackfriars junction",
)

PRIMARY_BUFFER_M = 1000
SENSITIVITY_LOW_M = 500
SENSITIVITY_HIGH_M = 1500


def haversine_m(lat1, lon1, lat2, lon2):

    radius = 6371000.0

    p1 = radians(lat1)
    p2 = radians(lat2)

    dp = radians(lat2 - lat1)
    dl = radians(lon2 - lon1)

    a = (
        sin(dp / 2) ** 2
        +
        cos(p1)
        * cos(p2)
        * sin(dl / 2) ** 2
    )

    return 2 * radius * asin(sqrt(a))


def build(
    project: Path,
    screen_output: Path,
    pool_output: Path,
) -> None:

    donor_path = (
        project / "02_Data/structural_donor_universe.csv"
    )

    loc_path = (
        project / "01_Source/raw/1_Monitoring_locations.csv"
    )

    # -----------------------------------------------------
    # Treatment coordinates
    # -----------------------------------------------------

    treated = {}

    with loc_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        for row in csv.DictReader(f):

            sid = row["Site ID"]

            if sid not in TREATED_IDS:
                continue

            treated[sid] = {
                "lat": float(row["Latitude"]),
                "lon": float(row["Longitude"]),
            }

    if set(treated) != TREATED_IDS:
        raise RuntimeError(
            f"Missing treatment coordinates: "
            f"{TREATED_IDS - set(treated)}"
        )

    # -----------------------------------------------------
    # Frozen structural donors
    # -----------------------------------------------------

    with donor_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:

        donors = list(csv.DictReader(f))

    if len(donors) != 134:
        raise RuntimeError(
            f"Expected 134 structural donors; "
            f"found {len(donors)}"
        )

    screen_rows = []
    admissible = []

    for row in donors:

        lat = float(row["Latitude"])
        lon = float(row["Longitude"])

        distances = {
            sid: haversine_m(
                lat,
                lon,
                coord["lat"],
                coord["lon"],
            )
            for sid, coord in treated.items()
        }

        nearest_sid = min(
            distances,
            key=distances.get,
        )

        nearest_m = distances[nearest_sid]

        name_lower = row["Location"].lower()

        connected_flag = any(
            term in name_lower
            for term in CONNECTED_TERMS
        )

        within_500 = (
            nearest_m < SENSITIVITY_LOW_M
        )

        within_1000 = (
            nearest_m < PRIMARY_BUFFER_M
        )

        within_1500 = (
            nearest_m < SENSITIVITY_HIGH_M
        )

        reasons = []

        if within_1000:
            reasons.append(
                "WITHIN_1000M_OF_TREATMENT"
            )

        if connected_flag:
            reasons.append(
                "CONNECTED_C6_PHASE1_CORRIDOR"
            )

        excluded = bool(reasons)

        screen_row = dict(row)

        screen_row.update({
            "NearestTreatmentSite": nearest_sid,
            "NearestTreatmentDistanceM":
                f"{nearest_m:.1f}",
            "Within500m":
                int(within_500),
            "Within1000m":
                int(within_1000),
            "Within1500m":
                int(within_1500),
            "ConnectedPhase1Corridor":
                int(connected_flag),
            "PrimarySpatialExclusion":
                int(excluded),
            "ExclusionReason":
                ";".join(reasons),
        })

        screen_rows.append(screen_row)

        if not excluded:
            admissible.append(row)

    if len(screen_rows) != 134:
        raise RuntimeError(
            f"Expected 134 screen rows; "
            f"found {len(screen_rows)}"
        )

    if len(admissible) != 97:
        raise RuntimeError(
            f"Expected 97 admissible donors; "
            f"found {len(admissible)}"
        )

    screen_output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    screen_fields = list(
        screen_rows[0].keys()
    )

    with screen_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=screen_fields,
        )

        writer.writeheader()
        writer.writerows(screen_rows)

    pool_fields = list(
        donors[0].keys()
    )

    with pool_output.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=pool_fields,
        )

        writer.writeheader()
        writer.writerows(admissible)

    print("screen_rows=", len(screen_rows))

    print(
        "within_500m_n=",
        sum(
            r["Within500m"] == 1
            for r in screen_rows
        ),
    )

    print(
        "within_1000m_n=",
        sum(
            r["Within1000m"] == 1
            for r in screen_rows
        ),
    )

    print(
        "within_1500m_n=",
        sum(
            r["Within1500m"] == 1
            for r in screen_rows
        ),
    )

    print(
        "connected_phase1_n=",
        sum(
            r["ConnectedPhase1Corridor"] == 1
            for r in screen_rows
        ),
    )

    print(
        "primary_excluded_n=",
        len(screen_rows) - len(admissible),
    )

    print(
        "admissible_primary_n=",
        len(admissible),
    )


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--screen-output",
        required=True,
        type=Path,
    )

    parser.add_argument(
        "--pool-output",
        required=True,
        type=Path,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.screen_output.expanduser().resolve(),
        args.pool_output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
