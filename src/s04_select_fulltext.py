"""Step 4 - selection of the full-text subset, the Q5 coverage check, and the supplementary searches Q6 and Q7.

Usage
  python src/s04_select_fulltext.py cited --k 3 --db Scopus
        all reviews + the k most cited records of each family x period cell, from Scopus records only
        (the first selection of the paper: 91 records)
  python src/s04_select_fulltext.py cited --k 3 --keep data/interim/fulltext_cited.csv
        repeats the selection on all included records (Scopus + IEEE Xplore) and ADDS the records that now
        enter the top k of their cell, without removing any record already selected (3 records in the paper)
  python src/s04_select_fulltext.py q5
        Q5 coverage check: overlap of the Q5 export with the Q1 records, system names in Q5 titles/abstracts/
        keywords, Q5 records per year, and the six Q5 records read in full (4 most cited, 2 most recent)
  python src/s04_select_fulltext.py q6   (or q7)
        supplementary searches (data/raw/q6_*.csv, q7_*.csv), kept out of the main sample. First run: counts and
        overlap with Q1, and a screening sheet. Complete it, save it as data/interim/q6_screening_done.csv and
        run again: checks the decisions and lists the relevant records to read in full (4 most cited, 2 most
        recent, as for Q5)

Output
  data/interim/fulltext_cited.csv   id, reason, cell
  data/interim/q5_fulltext.csv, outputs/numbers_q5.json
  data/interim/q6_screening.csv, data/interim/q6_fulltext.csv, data/decisions/q6_decisions.csv,
  outputs/numbers_q6.json (and the same for q7)
"""
import argparse
import json

import pandas as pd

from common import DECISIONS, ERAS, FAM, INTERIM, OUT, RAW, parse_families, read_table

SUPP_CODES = {"S1", "S2", "S3", "S4", "S5"}  # screening/criteria.md, supplementary searches


def cells(inc):
    inc = inc.copy()
    inc["fl"] = inc.families.map(parse_families)
    inc["cited_n"] = pd.to_numeric(inc.cited, errors="coerce").fillna(0)
    return inc


def select_cited(inc, k):
    rows = [(i, "review", "") for i in inc[inc.is_review.str.lower() == "true"].id]
    taken = {r[0] for r in rows}
    for e in ERAS:
        for f in FAM:
            cell = inc[(inc.era == e) & inc.fl.map(lambda L: f in L) & ~inc.id.isin(taken)]
            for i in cell.sort_values("cited_n", ascending=False).head(k).id:
                rows.append((i, f"top-{k} cited", f"{f}|{e}"))
                taken.add(i)
    return pd.DataFrame(rows, columns=["id", "reason", "cell"])


def cmd_cited(a, inc):
    out = INTERIM / "fulltext_cited.csv"
    if a.keep:
        prev = read_table(a.keep)
        new = select_cited(inc, a.k)
        add = new[~new.id.isin(prev.id)].assign(reason=lambda d: d.reason + " (added, all databases)")
        df = pd.concat([prev, add], ignore_index=True)
        print(f"kept {len(prev)}, added {len(add)}: {list(add.id)}")
    else:
        sub = inc[inc.db == a.db] if a.db else inc
        df = select_cited(sub, a.k)
    df.to_csv(out, index=False)
    print(df.reason.value_counts().to_dict(), "->", out)


def cmd_q5():
    from s01_merge_dedup import COLS, SYSTEM_NAMES, add_keys, pick
    files = sorted(RAW.glob("q5_*.csv"))
    if not files:
        raise SystemExit(f"No Q5 export in {RAW} (expected q5_*.csv; not scopus_*, so that it stays out of the sample)")
    q5 = pd.concat([pd.read_csv(p, dtype=str, keep_default_na=False, encoding="utf-8-sig") for p in files])
    q5 = add_keys(pd.DataFrame({k: pick(q5, k) for k in COLS})).drop_duplicates("key")
    rec = read_table(INTERIM / "records.csv")
    rec = add_keys(rec) if "title_n" not in rec else rec
    overlap = q5[q5.key.isin(rec.key) | q5.title_n.isin(rec.title_n)]
    text = (q5.title + " " + q5.abstract + " " + q5.author_kw + " " + q5.index_kw).str.lower()
    names = text.str.contains("|".join(SYSTEM_NAMES), regex=True)
    q5["cited_n"] = pd.to_numeric(q5.cited, errors="coerce").fillna(0)
    q5["y"] = pd.to_numeric(q5.year, errors="coerce")
    top = q5.sort_values("cited_n", ascending=False).head(4).assign(reason="most cited")
    recent = q5[~q5.key.isin(top.key)].sort_values(["y", "cited_n"], ascending=False).head(2) \
        .assign(reason="most recent")
    pick6 = pd.concat([top, recent])[["reason", "title", "year", "doi", "cited"]]
    pick6.to_csv(INTERIM / "q5_fulltext.csv", index=False)
    num = {"q5_records": int(len(q5)), "overlap_with_q1_records": int(len(overlap)),
           "q5_with_system_name": int(names.sum()),
           "per_year": q5.y.dropna().astype(int).value_counts().sort_index().to_dict()}
    (OUT / "numbers_q5.json").write_text(json.dumps(num, indent=2, default=str), encoding="utf-8")
    print(json.dumps(num, indent=2, default=str))
    print(pick6.to_string(index=False, max_colwidth=70))


def cmd_supplementary(q):
    """Q6 / Q7: counts and overlap with Q1, screening sheet, then the records to read in full."""
    from s01_merge_dedup import COLS, SYSTEM_NAMES, add_keys, pick
    files = sorted(RAW.glob(f"{q}_*.csv"))
    if not files:
        raise SystemExit(f"No {q.upper()} export in {RAW} (expected {q}_scopus.csv; see search/RUN_GUIDE.md)")
    df = pd.concat([pd.read_csv(p, dtype=str, keep_default_na=False, encoding="utf-8-sig") for p in files])
    retrieved = len(df)
    df = add_keys(pd.DataFrame({k: pick(df, k) for k in COLS})).drop_duplicates("key").drop_duplicates("title_n")
    rec = read_table(INTERIM / "records.csv")
    rec = add_keys(rec) if "title_n" not in rec else rec
    in_q1 = df.key.isin(rec.key) | df.title_n.isin(rec.title_n)
    text = (df.title + " " + df.abstract + " " + df.author_kw + " " + df.index_kw).str.lower()
    df["cited_n"] = pd.to_numeric(df.cited, errors="coerce").fillna(0)
    df["y"] = pd.to_numeric(df.year, errors="coerce")
    df["in_q1"] = in_q1
    num = {"records_retrieved": int(retrieved), "records_unique": int(len(df)), "overlap_with_q1_records": int(in_q1.sum()),
           "with_system_name": int(text.str.contains("|".join(SYSTEM_NAMES), regex=True).sum()),
           "per_year": {int(k): int(v) for k, v in df.y.dropna().value_counts().sort_index().items()}}
    if q == "q7":
        num["with_term_foundation_model"] = int(text.str.contains(r"foundation models?\b", regex=True).sum())

    done = INTERIM / f"{q}_screening_done.csv"
    if not done.exists():
        sheet = INTERIM / f"{q}_screening.csv"
        df.assign(decision="", code="")[["key", "decision", "code", "title", "year", "doctype", "language", "cited", "doi",
                                         "in_q1", "abstract", "author_kw"]].to_csv(sheet, index=False,
                                                                                   encoding="utf-8-sig")
        print(json.dumps(num, indent=2))
        print(f"Screen {sheet} and save it as {done.name}, then run this step again.")
    else:
        d = read_table(done)
        d["decision"] = d.decision.str.strip().str.lower()
        d["code"] = d.code.str.strip().str.upper()
        bad = d[~d.decision.isin(["include", "exclude"]) | ((d.decision == "exclude") & ~d.code.isin(SUPP_CODES))
                | ((d.decision == "include") & (d.code != ""))]
        if len(bad) or set(d.key) != set(df.key) or d.key.duplicated().any():
            raise SystemExit(f"{done.name}: {len(bad)} rows with a missing or invalid decision/code, "
                             f"{len(set(d.key) ^ set(df.key))} records that do not match the export, "
                             f"{int(d.key.duplicated().sum())} repeated")
        df = df.merge(d[["key", "decision", "code"]], on="key")
        inc = df[df.decision == "include"]
        top = inc.sort_values("cited_n", ascending=False, kind="stable").head(4).assign(reason="most cited")
        recent = inc[~inc.key.isin(top.key)].sort_values(["y", "cited_n"], ascending=False, kind="stable").head(2) \
            .assign(reason="most recent")
        sel = pd.concat([top, recent])[["reason", "title", "year", "doi", "cited"]]
        sel.to_csv(INTERIM / f"{q}_fulltext.csv", index=False)
        df[["doi", "title", "year", "decision", "code"]].to_csv(DECISIONS / f"{q}_decisions.csv", index=False)
        num.update({"relevant": int(len(inc)), "relevant_overlap_with_q1": int(inc.in_q1.sum()),
                    "excluded_by_code": {k: int(v) for k, v in
                                         df[df.decision == "exclude"].code.value_counts().sort_index().items()},
                    "to_read_in_full": int(len(sel))})
        print(json.dumps(num, indent=2))
        print(sel.to_string(index=False, max_colwidth=70))
    (OUT / f"numbers_{q}.json").write_text(json.dumps(num, indent=2), encoding="utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["cited", "q5", "q6", "q7"])
    p.add_argument("--k", type=int, default=3)
    p.add_argument("--db", choices=["Scopus", "IEEE Xplore"], help="cited: restrict to one database")
    p.add_argument("--keep", help="cited: earlier selection to extend without removing records")
    a = p.parse_args()
    if a.mode == "q5":
        cmd_q5()
        return
    if a.mode in ("q6", "q7"):
        cmd_supplementary(a.mode)
        return
    inc = cells(read_table(INTERIM / "included.csv"))
    cmd_cited(a, inc)


if __name__ == "__main__":
    main()
