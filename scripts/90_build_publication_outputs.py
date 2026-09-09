#!/usr/bin/env python3

from pathlib import Path
import argparse
import csv
import matplotlib.pyplot as plt


def build(project: Path, output_root: Path) -> None:

    figdir = output_root / "figures"
    tabdir = output_root / "tables"

    figdir.mkdir(parents=True, exist_ok=True)
    tabdir.mkdir(parents=True, exist_ok=True)

    primary_path = (
        project / "03_Analysis/primary_2019_site_summary.csv"
    )
    placebo_path = (
        project / "03_Analysis/placebo_counterfactual_diagnostics.csv"
    )
    placebo_sum_path = (
        project / "03_Analysis/placebo_extremeness_summary.csv"
    )
    supp_path = (
        project / "03_Analysis/supplementary_treated_site_results.csv"
    )
    short_path = (
        project / "03_Analysis/short_history_placebo_summary.csv"
    )
    prefit_path = (
        project / "03_Analysis/pre_treatment_ensemble_validation.csv"
    )

    primary = []

    with primary_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        for r in csv.DictReader(f):
            if int(r["EnsembleSize"]) == 10:
                primary.append(r)

    with supp_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        supp = list(csv.DictReader(f))

    with placebo_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        placebos = list(csv.DictReader(f))

    placebo_summary = {}

    with placebo_sum_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        for r in csv.DictReader(f):
            placebo_summary[r["TreatmentSiteID"]] = r

    short_summary = {}

    with short_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        for r in csv.DictReader(f):
            short_summary[r["SiteID"]] = r

    prefit = []

    with prefit_path.open(
        newline="",
        encoding="utf-8-sig",
    ) as f:
        for r in csv.DictReader(f):
            if int(r["EnsembleSize"]) == 10:
                prefit.append(r)

    # -----------------------------------------------------
    # Seven-site results table
    # -----------------------------------------------------

    rows = []

    for r in primary:

        sid = r["TreatmentSiteID"]
        p = placebo_summary[sid]

        rows.append({
            "SiteID": sid,
            "Location": r["TreatmentLocation"],
            "EvidenceClass": "Primary full-history",
            "PreWaveN": 16,
            "AnnualGapPercent":
                100 * float(r["AnnualProportionalGap"]),
            "PlaceboExtremeness":
                float(p["TwoSidedPlaceboExtremeness"]),
            "InterpretiveStatus": "Primary",
        })

    for r in supp:

        sid = r["SiteID"]

        if sid in {"ML0189", "ML0190"}:
            extreme = ""
            status = "Secondary: weak primary pre-fit"
        else:
            extreme = float(
                short_summary[sid][
                    "TwoSidedPlaceboExtremeness"
                ]
            )
            status = "Secondary: short-history"

        rows.append({
            "SiteID": sid,
            "Location": r["Location"],
            "EvidenceClass": r["AnalysisClass"],
            "PreWaveN": int(r["PreWaveN"]),
            "AnnualGapPercent":
                100 * float(r["AnnualProportionalGap"]),
            "PlaceboExtremeness": extreme,
            "InterpretiveStatus": status,
        })

    order = {
        "ML0049": 1,
        "ML0066": 2,
        "ML0189": 3,
        "ML0190": 4,
        "ML0206": 5,
        "ML0207": 6,
        "ML0073": 7,
    }

    rows.sort(key=lambda r: order[r["SiteID"]])

    table_path = (
        tabdir / "treated_site_results_summary.csv"
    )

    fields = [
        "SiteID",
        "Location",
        "EvidenceClass",
        "PreWaveN",
        "AnnualGapPercent",
        "PlaceboExtremeness",
        "InterpretiveStatus",
    ]

    with table_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    # -----------------------------------------------------
    # Figure 1
    # -----------------------------------------------------

    labels = [
        r["TreatmentLocation"]
        for r in primary
    ]

    values = [
        100 * float(r["AnnualProportionalGap"])
        for r in primary
    ]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(labels, values)
    ax.axhline(0, linewidth=1)

    ax.set_ylabel(
        "2019 gap relative to counterfactual (%)"
    )

    ax.set_title(
        "Cycleway 6 section b: primary site-level "
        "counterfactual estimates"
    )

    ax.tick_params(
        axis="x",
        rotation=20,
    )

    for i, v in enumerate(values):
        ax.text(
            i,
            v + (1 if v >= 0 else -2.5),
            f"{v:+.1f}%",
            ha="center",
            va="bottom" if v >= 0 else "top",
        )

    fig.tight_layout()

    fig.savefig(
        figdir / "01_primary_site_effects.png",
        dpi=300,
    )

    plt.close(fig)

    # -----------------------------------------------------
    # Figure 2
    # -----------------------------------------------------

    gaps = [
        100 * float(r["Annual2019Gap"])
        for r in placebos
    ]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(gaps, bins=20)
    ax.axvline(0, linewidth=1)

    for r in primary:

        gap = (
            100
            * float(r["AnnualProportionalGap"])
        )

        ax.axvline(
            gap,
            linestyle="--",
            linewidth=1,
        )

    ax.set_xlabel(
        "Placebo 2019 proportional gap (%)"
    )

    ax.set_ylabel(
        "Number of placebo sites"
    )

    ax.set_title(
        "Distribution of placebo counterfactual gaps"
    )

    fig.tight_layout()

    fig.savefig(
        figdir / "02_placebo_distribution.png",
        dpi=300,
    )

    plt.close(fig)

    # -----------------------------------------------------
    # Figure 3
    # -----------------------------------------------------

    labels = [
        f'{r["SiteID"]}\n{r["Location"]}'
        for r in rows
    ]

    values = [
        float(r["AnnualGapPercent"])
        for r in rows
    ]

    fig, ax = plt.subplots(figsize=(11, 6))

    ax.bar(labels, values)
    ax.axhline(0, linewidth=1)

    ax.set_ylabel(
        "2019 comparison-adjusted gap (%)"
    )

    ax.set_title(
        "Observed heterogeneity across seven C6 "
        "section-b monitoring sites"
    )

    ax.tick_params(
        axis="x",
        rotation=35,
    )

    for i, v in enumerate(values):
        ax.text(
            i,
            v + (2 if v >= 0 else -3),
            f"{v:+.1f}%",
            ha="center",
            va="bottom" if v >= 0 else "top",
            fontsize=8,
        )

    fig.tight_layout()

    fig.savefig(
        figdir / "03_all_treated_site_results.png",
        dpi=300,
    )

    plt.close(fig)

    # -----------------------------------------------------
    # Figure 4
    # -----------------------------------------------------

    fig, ax = plt.subplots(figsize=(8, 5))

    for r in prefit:

        x = float(r["PreRMSE"])
        y = float(r["PreCorrelation"])

        ax.scatter(x, y)

        ax.annotate(
            r["TreatmentSiteID"],
            (x, y),
            xytext=(5, 5),
            textcoords="offset points",
        )

    ax.set_xlabel(
        "Top-10 pre-treatment RMSE"
    )

    ax.set_ylabel(
        "Top-10 pre-treatment correlation"
    )

    ax.set_title(
        "Pre-treatment reconstruction quality"
    )

    fig.tight_layout()

    fig.savefig(
        figdir / "04_primary_prefit_validation.png",
        dpi=300,
    )

    plt.close(fig)


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--project",
        type=Path,
        required=True,
    )

    parser.add_argument(
        "--output",
        type=Path,
        required=True,
    )

    args = parser.parse_args()

    build(
        args.project.expanduser().resolve(),
        args.output.expanduser().resolve(),
    )


if __name__ == "__main__":
    main()
