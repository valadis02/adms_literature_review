"""Step 2 - title, abstract and keyword screening, and the final screening decisions.

Usage
  python src/s02_screening.py make       data/interim/screening_sheet.xlsx: every record that passed the metadata
                                         criteria, with title, abstract and keywords, and empty columns to fill
                                         (decision, code, families, note). The criteria are in a second sheet.
                                         Once completed, it is saved as data/interim/screening.xlsx.
  python src/s02_screening.py finalize   checks the completed sheet and writes data/decisions/screening_final.csv
                                         (id, decision, code, families, note), the published decision file

The completed sheet stays in data/interim/ because it contains the abstracts, which the database terms of use do
not allow to redistribute. The published decisions identify each record by id; titles and DOIs are in
data/decisions/records_public.csv.
"""
import argparse

import pandas as pd

from common import DECISIONS, INTERIM, ROOT, parse_families, read_table

SHOW = ["id", "db", "title", "year", "source", "doctype", "abstract", "author_kw"]
FILL = ["decision", "code", "families", "note"]
CODES = {"E1", "E2", "E3", "E4", "E5"}


def make():
    rec = read_table(INTERIM / "records.csv")
    rec = rec[rec.meta_ok.str.lower() == "true"].sort_values("id")
    out = rec[SHOW].copy()
    for c in FILL:
        out[c] = ""
    path = INTERIM / "screening_sheet.xlsx"
    crit = (ROOT / "screening" / "criteria.md").read_text(encoding="utf-8").splitlines()
    with pd.ExcelWriter(path) as w:
        out.to_excel(w, index=False, sheet_name="screening")
        pd.DataFrame({"criteria (screening/criteria.md)": crit}).to_excel(w, index=False, sheet_name="criteria")
    print(f"{len(out)} records -> {path}; fill it and save it as data/interim/screening.xlsx")


def load_filled():
    for ext in (".xlsx", ".csv"):
        p = INTERIM / f"screening{ext}"
        if p.exists():
            return read_table(p)
    raise SystemExit(f"screening.xlsx/.csv not found in {INTERIM}")


def finalize():
    rec = read_table(INTERIM / "records.csv")
    expected = set(rec.loc[rec.meta_ok.str.lower() == "true", "id"])
    s = load_filled()
    s["decision"] = s["decision"].str.lower().str.strip()
    s["code"] = s["code"].str.upper().str.strip()
    s["families"] = s["families"].map(lambda x: ";".join(map(str, parse_families(x))))

    problems = {
        "missing ids": sorted(expected - set(s.id)),
        "unknown ids": sorted(set(s.id) - expected),
        "duplicate ids": sorted(s.id[s.id.duplicated()].unique()),
        "no valid decision": list(s.id[~s.decision.isin(["include", "exclude"])]),
        "exclusion without code E1-E5": list(s.id[(s.decision == "exclude") & ~s.code.isin(CODES)]),
        "inclusion without families": list(s.id[(s.decision == "include") & (s.families == "")]),
    }
    bad = {k: v for k, v in problems.items() if v}
    if bad:
        for k, v in bad.items():
            print(f"{k}: {len(v)}, e.g. {v[:10]}")
        raise SystemExit("Fix the screening sheet and run finalize again.")

    s.loc[s.decision == "include", "code"] = ""
    s.loc[s.decision == "exclude", "families"] = ""
    out = s[["id"] + FILL].sort_values("id")
    out.to_csv(DECISIONS / "screening_final.csv", index=False)
    print(out.decision.value_counts().to_dict(),
          out.loc[out.decision == "exclude", "code"].value_counts().to_dict(),
          "->", DECISIONS / "screening_final.csv")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["make", "finalize"])
    {"make": make, "finalize": finalize}[p.parse_args().cmd]()


if __name__ == "__main__":
    main()
