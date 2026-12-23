"""Build new homes finished in Ireland by council, type and quarter since 2011, from six Central Statistics
Office (CSO) tables read through its open PxStat API:

  NDQ06   New dwelling completions by council and type of house, each quarter
  NDQ05   The same totals by council, used as a cross-check
  NDQ01   National completions by type, plain and seasonally adjusted
  NDQ04   Domestic electricity connections by kind, including the ones left out of the new homes count
  PEA01   April population estimates, for national homes per 1,000 people
  FY003A  2022 census population by council, for council homes per 1,000 people

Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import time
import urllib.error
import urllib.request
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/{}/CSV/1.0/en"
TYPES = {"Single house": "single_houses", "Scheme house": "scheme_houses", "Apartment": "apartments",
         "All house types": "total"}
PARTS = ["single_houses", "scheme_houses", "apartments"]
LINKS = {"Unfinished": "homes_in_unfinished_estates", "Reconnection": "reconnections", "Non-Dwelling": "non_dwellings"}
KEEP = {"Cork City Council": "Cork City", "Cork County Council": "Cork County", "Galway City Council": "Galway City",
        "Galway County Council": "Galway County", "Dublin City Council": "Dublin City",
        "D\u00fan Laoghaire Rathdown County Council": "D\u00fan Laoghaire-Rathdown"}
DUBLIN = {"Dublin City", "Fingal", "South Dublin", "D\u00fan Laoghaire-Rathdown"}


def table(code, need):
    req = urllib.request.Request(API.format(code), headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(5):
        try:
            raw = urllib.request.urlopen(req, timeout=180).read()
            break
        except urllib.error.HTTPError:
            raise  # the server answered: do not retry a refusal
        except OSError:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    assert rows and not set(need) - set(rows[0]), (code, "columns changed", rows[:1])
    return rows


def pivot(rows, *dims):
    """{(dim values...): integer value or None}"""
    out = {}
    for r in rows:
        assert r["UNIT"] == "Number", r
        k = tuple(" ".join(r[d].split()) for d in dims)
        assert k not in out, ("duplicate", k)
        out[k] = None if r["VALUE"] == "" else int(r["VALUE"])
    return out


def council(name):
    if name in KEEP:
        return KEEP[name]
    for end in (" City & County Council", " County Council"):
        if name.endswith(end):
            return name[:-len(end)]
    raise AssertionError(("unknown council", name))


def county(name):
    return "Dublin" if name in DUBLIN else name.replace(" City", "").replace(" County", "")


def when(q):
    """2011Q1 -> date of the first day, year, quarter"""
    y, n = int(q[:4]), int(q[5])
    assert q == f"{y}Q{n}" and 1 <= n <= 4, q
    return {"date": f"{y}-{3 * n - 2:02d}-01", "year": y, "quarter": n}


def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows({k: "" if v is None else v for k, v in r.items()} for r in rows)
    print(f"{name}: {len(rows)} rows, {rows[0]['year']}-{rows[-1]['year']}")


def main():
    # Councils by type
    c6 = pivot(table("NDQ06", ["Quarter", "Local Authority", "Type of House", "UNIT", "VALUE"]),
               "Quarter", "Local Authority", "Type of House")
    quarters = sorted({k[0] for k in c6})
    first, last = when(quarters[0]), when(quarters[-1])
    assert quarters[0] == "2011Q1" and len(quarters) >= 63, quarters
    assert len(quarters) == (last["year"] - first["year"]) * 4 + last["quarter"], "a quarter is missing"
    names = {n: council(n) for n in {k[1] for k in c6} - {"Ireland"}}
    assert len(names) == len(set(names.values())) == 31, names
    assert {k[2] for k in c6} == set(TYPES) and len(c6) == len(quarters) * 32 * 4 and None not in c6.values()
    cell = {(q, a): {col: c6[q, a, t] for t, col in TYPES.items()} for q in quarters for a in [*names, "Ireland"]}
    for k, v in cell.items():
        assert sum(v[p] for p in PARTS) == v["total"], (k, "types do not add to total")
    for q in quarters:
        for col in TYPES.values():
            assert sum(cell[q, a][col] for a in names) == cell[q, "Ireland"][col], (q, col, "councils do not add up")
    assert pivot(table("NDQ05", ["Quarter", "Local Authority", "UNIT", "VALUE"]), "Quarter", "Local Authority") \
        == {k: v["total"] for k, v in cell.items()}, "NDQ05 and NDQ06 differ"

    # National: seasonally adjusted totals and the connections that are not new homes
    n1 = pivot(table("NDQ01", ["Quarter", "Type of House", "STATISTIC Label", "UNIT", "VALUE"]),
               "Quarter", "Type of House", "STATISTIC Label")
    for q in quarters:
        for t, col in TYPES.items():
            assert n1[q, t, "New Dwelling Completions"] == cell[q, "Ireland"][col], (q, t, "NDQ01 and NDQ06 differ")
    n4 = pivot(table("NDQ04", ["Quarter", "Type of Connection", "UNIT", "VALUE"]), "Quarter", "Type of Connection")
    for q in quarters:
        assert n4[q, "New dwelling completion"] == cell[q, "Ireland"]["total"], q
        # the source's total is one more than its parts in 2024Q1
        assert abs(n4[q, "All connections"] - cell[q, "Ireland"]["total"] - sum(n4[q, k] for k in LINKS)) <= 2, q

    # Populations
    people = {int(r["Year"]): int(Decimal(r["VALUE"]) * 1000)
              for r in table("PEA01", ["Year", "Age Group", "Sex", "UNIT", "VALUE"])
              if r["Age Group"] == "All ages" and r["Sex"] == "Both sexes" and r["UNIT"] == "Thousand"}
    assert set(range(2011, 2027)) <= set(people) and 4_500_000 < people[2011] < people[2026] < 6_000_000
    census = {k[0]: v for k, v in pivot(
        [r for r in table("FY003A", ["CensusYear", "Sex", "Administrative Counties", "UNIT", "VALUE"])
         if r["Sex"] == "Both sexes" and r["CensusYear"] == "2022"], "Administrative Counties").items()}
    assert set(census) == set(names) | {"Ireland"} and sum(census[a] for a in names) == census["Ireland"] == 5149139

    order = sorted(names, key=lambda a: names[a])
    write("new-homes-by-council", [
        {**when(q), "council": names[a], "county": county(names[a]), **cell[q, a]} for q in quarters for a in order])
    write("new-homes-by-quarter", [
        {**when(q), **cell[q, "Ireland"],
         "total_seasonally_adjusted": n1[q, "All house types", "Seasonally Adjusted New Dwelling Completions"],
         **{col: n4[q, k] for k, col in LINKS.items()}} for q in quarters])

    by_year, by_council = [], []
    for y in range(first["year"], last["year"] + 1):
        qs = [q for q in quarters if q.startswith(str(y))]
        full = len(qs) == 4
        add = lambda a: {col: sum(cell[q, a][col] for q in qs) for col in TYPES.values()}
        t = add("Ireland")
        by_year.append({"year": y, "quarters": len(qs), **t, "apartment_share": round(100 * t["apartments"] / t["total"], 1),
                        "population": people.get(y),
                        "homes_per_1000": round(1000 * t["total"] / people[y], 2) if full and y in people else None})
        for a in order:
            t = add(a)
            by_council.append({"year": y, "quarters": len(qs), "council": names[a], "county": county(names[a]), **t,
                               "population_2022": census[a],
                               "homes_per_1000": round(1000 * t["total"] / census[a], 2) if full else None})
    write("new-homes-by-year", by_year)
    write("new-homes-by-council-year", by_council)


if __name__ == "__main__":
    main()
