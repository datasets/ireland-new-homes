Ireland finished 36,000 new homes in 2025, the most in any year since this count began in 2011. In 2013, the lowest year, it finished 4,600. This dataset counts them by council area, type and quarter.

## What stands out

- **2026 is running ahead of 2025.** The first nine months brought 26,800 new homes, 11% more than the same months a year earlier. The government's housing plan aims for [at least 300,000 new homes by 2030](https://assets.gov.ie/static/documents/eb4bd98c/DHBC_Progress_Report_H1_2026_web.pdf) (progress report, July 2026), which needs a faster pace than 2025's.
- **Apartments went from one new home in ten in 2013 to one in three in 2025.** Four out of five of 2025's apartments were in Dublin. In the Dublin City council area, 96% of new homes were apartments.
- **One-off houses fell from 69% of new homes in 2011 to 16% in 2025.** Their number still rose, from 4,800 to 5,900.
- **The east builds the most for its size.** South Dublin, Louth and Fingal each finished about 11 or 12 in 2025 for every 1,000 people counted in 2022. Longford finished 2, and Ireland 7.
- **The population grew by 950,000 between April 2011 and April 2026, while 267,000 new homes were finished.** Another 47,000 homes were brought back into use.

## Data

- `new-homes-by-year.csv`: national totals by type, apartment share, population and homes per 1,000 people.
- `new-homes-by-council-year.csv`: the same by council area, with 2022 census population.
- `new-homes-by-council.csv`: each council area by quarter and type.
- `new-homes-by-quarter.csv`: national quarters, with seasonally adjusted totals and homes brought back into use.

The `quarters` column shows how much of a year is in. 2026 has three quarters so far.

## Caveats

- **A home counts as finished when its electricity is switched on.** Homes reconnected after two years without power, and those already complete in 2011 in unfinished estates, are left out and have their own columns.
- **Don't join this to figures from before 2011.** The [older count of electricity connections](https://data.cso.ie/table/HSQ01) was too high: it shows 8,300 for 2013, against 4,600 here. It reached 93,000 in 2006.
- **Council rates use the 2022 census population for every year**, so recent rates are a little high almost everywhere (Ireland's population grew 6% from 2022 to 2025), most of all in fast-growing places, and early rates are a little low. The national file uses each year's April estimate, which gives 6.6 for 2025.
- **Council areas are today's.** Cork City and County use the 2019 boundary throughout. Homes are placed by their electricity substation, so some near a border may be in the wrong area.
- **Past quarters are revised.** The 2025 total was 36,246 in the government's July 2026 report and is 36,215 now.

## Source and licence

Central Statistics Office (CSO), Ireland: tables [NDQ06](https://data.cso.ie/table/NDQ06), [NDQ05](https://data.cso.ie/table/NDQ05), [NDQ01](https://data.cso.ie/table/NDQ01), [NDQ04](https://data.cso.ie/table/NDQ04), [PEA01](https://data.cso.ie/table/PEA01) and [FY003A](https://data.cso.ie/table/FY003A), under [Creative Commons Attribution 4.0](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/). DataHub calculated the yearly totals, shares and rates.

See also [Irish house prices](https://datahub.io/core/house-prices-ireland) and [Ireland's population by county](https://datahub.io/core/ireland-population).

## Upkeep

Updated quarterly. The last quarter of 2026 is due in January 2027. A job checks twice a month and publishes if the data check passes. Figures above are from the October 2026 release.
