# Denver Dining Index

Live page: https://lab.dataphil.com/denver-dining-index/

A free benchmark for Denver restaurant operators built only from public data.

## Data (also downloadable from the page)

- `docs/denver-dining-index/data/denver_annual.csv`: Denver County annual table (CDOR sales, BLS CPI, BLS QCEW).
- `cdor_sales_by_county.csv`: Colorado Department of Revenue retail sales by county and industry, NAICS 721/722, monthly since 2016.
- `bls_series.csv`: BLS CPI food away from home, JOLTS turnover and related series.
- `ppi_food.csv`: BLS producer price indexes for food categories.
- `liquor_licenses_nov2026.csv`: counts from the Colorado Liquor Enforcement Division's November 2026 lists.

## Scripts

`scripts/` holds the parsers used to build the tables: `extract.py` (CDOR spreadsheets), `bls_ts.py`
(BLS time-series pages), `build_annual.py` (Denver annual table), `liq.py` (liquor license lists) and
`add_peer.py` (13-metro comparison). Paths inside point at the working folder used when they ran.

Every figure on the page was re-checked by an independent pass before publishing (December 17, 2026).

## Denver-specific update (December 17, 2026)

- City sales: Colorado Department of Revenue "Retail Sales in Major Cities by Industry" (NAICS 722, 13 cities). Denver is a consolidated city and county, so its city and county figures match.
- Denver turnover, hires and pay: U.S. Census Bureau Quarterly Workforce Indicators, bulk file `lehd.ces.census.gov/data/qwi/latest_release/co/qwi_co_rh_f_gc_n3_op_u.csv.gz`, NAICS 722, all races and ethnicities. The 2019 turnover figure uses January to September, because the fourth-quarter value counts March 2020 separations. 2025 also covers January to September.
- Scripts: `scripts/add_local.py` (new sections) and `scripts/audit2.py` (fixes from the second independent check).
