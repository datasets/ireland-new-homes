# Provenance

Raw files as downloaded from the Central Statistics Office (CSO), Ireland, on 23 December 2026, through its PxStat API: `https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/<table>/CSV/1.0/en`. No login or key. All are in git.

| File | Table | SHA-256 |
|---|---|---|
| NDQ06.csv | NDQ06, New Dwelling Completions by type of house and local authority, 2011Q1 to 2026Q3 (updated 2026-10-29) | facf426d9d5ea220e76b539a6310f92822943100812aef97c6737c3b75e0a4f0 |
| NDQ05.csv | NDQ05, New Dwelling Completions by local authority (updated 2026-10-29) | 66f3b2b3bf81db84c0f8ffcc8db79972e7930283472c521f18e3d0f5003c043c |
| NDQ01.csv | NDQ01, New Dwelling Completions by type of house, plain and seasonally adjusted (updated 2026-10-29) | c2fcfc2a3dc66b8dd18791ee7f42062896766301bc60ad89ee93178dd2dd4813 |
| NDQ04.csv | NDQ04, ESB Connections by type of connection (updated 2026-10-29) | 0f8cc50961faacb4dd32aeedd247a5f9cd3177ca3408e90739bd81c9c440cc9b |
| PEA01.csv | PEA01, Population Estimates (Persons in April) | 87bdf8128864c00834f11ce56ec1aa41d917c1df8c39a3c6d0a15e379cd6fcc9 |
| FY003A.csv | FY003A, Population by administrative county, Census 2022 (updated 2023-05-30) | 40061f11f50a0fb21e294a1bc508a88360a72ebc551f25352ace8bb48874e1f2 |
| HSQ01.csv | HSQ01, ESB Connections 1970 to 2016 (updated 2021-01-15); the older count, quoted in the README only, not in the data | 99b5d3437ba2d6acdabb1b5fd233c535eadf023a0aa99bfdf5442040cb693245 |
| cso-copyright-policy.html | https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/ | aeed4c749d1236d6d7927e6cf73e6462e1595ae41cc4f3ee72334cd348f3c59d |
| cso-background-notes-q3-2026.html | https://www.cso.ie/en/releasesandpublications/ep/p-ndc/newdwellingcompletionsq32026/backgroundnotes/ | 88cbfe069cc91b31be7967522766a72f36e633cd02773402a10c566eafd47657 |

## Notes

- NDQ05, NDQ06 and NDQ01 agree exactly in every quarter; types add to totals and councils add to Ireland. The build checks this.
- NDQ04's total is one more than its four parts in 2024Q1.
- NDQ01 has no seasonally adjusted figure for 2026Q3.
- The CSO's note on NDQ05 says all quarters use the Cork City and Cork County boundary of May 2019. The tables list the 31 present councils in every quarter, so the 2014 mergers (Limerick, Waterford, Tipperary) are already applied.
- Definitions (single, scheme, apartment, reconnection, unfinished estates, substation-based location, revisions) are from the background notes.
- HSQ01 sums to 93,419 connections in 2006 and 8,301 in 2013. The background notes say the older series "was overestimating the levels of new dwelling construction in Ireland".
- Government target: "deliver at least 300,000 new homes by 2030", Delivering Homes, Building Communities 2025-2030, Mid-Year Progress Report, July 2026: https://assets.gov.ie/static/documents/eb4bd98c/DHBC_Progress_Report_H1_2026_web.pdf . Its Figure 1 gives 36,246 for 2025; the October release gives 36,215.

## Terms

The CSO copyright policy says: "Statistical information on this website is accessible free of charge and licensed under Creative Commons Attribution (CC BY 4.0)."
