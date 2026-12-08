"""Step 5 - full-text analysis: maturity per family (Fig. 7), data inputs, standards, stated gaps,
triangulation table (Table 10), with exact (Clopper-Pearson) 95% confidence intervals
of the field shares.

Input : data/decisions/extraction.csv (one row per full text; columns in extraction/extraction_form.md)
        outputs/numbers_abstract.json (from step 3, for the triangulation table)
Output: outputs/figures/maturity.pdf
        outputs/numbers_fulltext.json
        outputs/maturity_per_family.csv     n, counts per level, field count, share and 95% CI
        outputs/triangulation.csv

Usage : python src/s05_fulltext_analysis.py
"""
import json

import pandas as pd

from common import C3, DECISIONS, FAM, FIELD, FIG, MATURITY, OUT, clopper_pearson, parse_families, plot_style, \
    read_table

DATA_TERMS = {"SCADA": "scada", "AMI/smart meter": "ami|smart meter", "GIS": r"\bgis\b", "PMU/µPMU": "pmu",
              "DER telemetry": "der telemetry|inverter", "weather": "weather"}
STD_TERMS = {"CIM (IEC 61968/61970)": r"\bcim\b|61968|61970", "IEC 61850": "61850", "DNP3": "dnp3|1815",
             "IEEE 1547": "1547", "IEEE 2030.5": r"2030\.5", "OpenADR": "openadr", "IEC 62351": "62351",
             "ICCP/TASE.2": "iccp|tase"}


def count_terms(series, terms):
    t = series.fillna("").str.lower()
    return {k: int(t.str.contains(p, regex=True).sum()) for k, p in terms.items()}


def main():
    plt = plot_style()

    ex = read_table(DECISIONS / "extraction.csv")
    ex["fl"] = ex.families.map(parse_families)
    ex["maturity"] = ex.maturity.str.lower().str.strip()
    bad = ex.loc[(ex.unit != "review") & ~ex.maturity.isin(MATURITY), ["id", "maturity"]]
    if len(bad):
        print("WARNING: unknown maturity labels:\n", bad.to_string(index=False))

    num = {"fulltexts": int(len(ex)), "unit": ex.unit.value_counts().to_dict()}
    nr = ex[ex.unit != "review"].copy()
    num["non_review"] = int(len(nr))
    num["maturity_overall"] = nr.maturity.value_counts().reindex(MATURITY).fillna(0).astype(int).to_dict()
    k_field = int(nr.maturity.isin(FIELD).sum())
    lo, hi = clopper_pearson(k_field, len(nr))
    num["field_overall"] = {"n": k_field, "of": int(len(nr)),
                            "pct": round(100 * k_field / len(nr), 0) if len(nr) else None,
                            "ci95": f"{100 * lo:.0f}-{100 * hi:.0f}%" if len(nr) else None}

    rows = []
    for f in FAM:
        s = nr[nr.fl.map(lambda L: f in L)]
        c = s.maturity.value_counts()
        row = {"family": f"{f} {FAM[f]}", "n": len(s), **{m: int(c.get(m, 0)) for m in MATURITY}}
        row["field_n"] = int(sum(c.get(m, 0) for m in FIELD))
        row["field_pct"] = round(100 * row["field_n"] / len(s), 0) if len(s) else None
        lo, hi = clopper_pearson(row["field_n"], len(s))
        row["field_ci95"] = f"{100 * lo:.0f}-{100 * hi:.0f}%" if len(s) else None
        rows.append(row)
    mat = pd.DataFrame(rows)
    mat.to_csv(OUT / "maturity_per_family.csv", index=False)
    num["maturity_per_family"] = mat.set_index("family").to_dict(orient="index")

    # Fig. 7
    fig, ax = plt.subplots(figsize=(6.5, 2.9))
    colors = ["#cfd8e3", "#9bbcd9", "#5b8db8", C3, "#8a4b10"]
    labels = ["Concept", "Simulation", "Lab / HIL", "Field pilot", "Deployed"]
    ylab = [f"{r.family} (n={r.n})" for r in mat.itertuples()]
    left = pd.Series(0, index=mat.index)
    for m, col, lab in zip(MATURITY, colors, labels):
        ax.barh(ylab, mat[m], left=left, color=col, label=lab)
        left += mat[m]
    ax.invert_yaxis()
    ax.set_xlabel("Non-review full-text studies addressing the family")
    ax.legend(frameon=False, ncol=5, loc="lower center", bbox_to_anchor=(0.4, 1.0), fontsize=7)
    fig.tight_layout(); fig.savefig(FIG / "maturity.pdf"); plt.close(fig)

    num["data_inputs"] = count_terms(ex.data_inputs, DATA_TERMS)
    num["standards"] = count_terms(ex.standards, STD_TERMS)
    num["no_standard_named"] = int((ex.standards.str.strip().str.lower().isin(["", "none", "not stated"])).sum())
    gaps = ex.gap_themes.str.split(";").explode().str.strip()
    num["studies_with_gap"] = int((ex.gap_themes.str.strip() != "").sum())
    num["gap_themes"] = gaps[gaps != ""].value_counts().to_dict()

    # Table 10: growth (abstract level) + field share + stated gaps
    ab_path = OUT / "numbers_abstract.json"
    if ab_path.exists():
        ab = json.loads(ab_path.read_text())
        share = ab["family_share_pct"]
        tri = []
        for f in FAM:
            r = mat[mat.family == f"{f} {FAM[f]}"].iloc[0]
            tri.append({"family": f"{f} {FAM[f]}", "share_2010_19": share["2010-19"][str(f)]
                        if str(f) in share["2010-19"] else share["2010-19"].get(f),
                        "share_2020_26": share["2020-26"][str(f)] if str(f) in share["2020-26"]
                        else share["2020-26"].get(f),
                        "field": f"{r.field_n}/{r.n}", "field_pct": r.field_pct,
                        "field_ci95": r.field_ci95})
        pd.DataFrame(tri).to_csv(OUT / "triangulation.csv", index=False)

    (OUT / "numbers_fulltext.json").write_text(json.dumps(num, indent=2, default=str), encoding="utf-8")
    print(json.dumps(num, indent=2, default=str))


if __name__ == "__main__":
    main()
