In December 2026 the United States pumped 14.2 million barrels of crude oil a day, a record and nearly three times as much as in 2008. This dataset has US oil production, imports, exports, refining and stocks by week, with production back to 1983, from the US Energy Information Administration (EIA).

## What stands out

- **From big buyer to seller.** In 2005 the country bought 12.4 million barrels a day more oil and fuel from abroad than it sold. In 2026 it sold 4.1 million a day more than it bought.
- **The switch is recent.** In this record, which starts in 1991, the first week of net exports was in November 2018. The last week of net imports up to December 2026 was in September 2023.
- **It still imports a lot of crude.** In the week to 18 December 2026 it bought 6.5 million barrels a day of crude and sold 4 million. The net exports are of petroleum products such as propane, diesel and gasoline.
- **Crude exports hit a record in April 2026**, 6.4 million barrels a day in the week to the 24th.
- **Refineries were running flat out.** They used 98.2% of their capacity in the week to 18 December 2026, the most since January 1999.
- **Stocks were the lowest since spring 2003.** All the oil and fuel in store came to 1.49 billion barrels on 18 December 2026, down 12% since 27 March. Most of the drop came out of the [government's emergency reserve](https://datahub.io/core/us-strategic-petroleum-reserve).

## Data

- `data/weekly.csv`: one row per week, ending on a Friday. Flows are in thousand barrels a day, stocks in thousand barrels.

For the government's emergency reserve, see [US Strategic Petroleum Reserve](https://datahub.io/core/us-strategic-petroleum-reserve).

## Caveats

- **Weekly production is an estimate.** The EIA works it out [mostly from a forecasting model](https://www.eia.gov/petroleum/supply/weekly/pdf/appendixb.pdf) and corrects its level when monthly survey figures differ. Small moves from week to week mean little.
- **Single weeks jump about**, imports and exports above all, because a few tankers arriving early or late change the total. The charts of production and trade use four-week averages.
- **Crude oil is not all oil.** Net imports here cover crude and petroleum products, some of which come from gas processing rather than refineries. The other flows are crude only.
- **The count of stocks has changed over the years.** In 2005, for one, the EIA stopped counting crude held on oil leases, so comparisons with earlier years are close, not exact.
- **Not every column goes back to 1983.** Imports and total stocks start in 1990, exports in 1991, stocks at the Cushing oil hub in 2004.
- **Three weeks are missing from 1983**, one in April and two in May.

## Source and licence

US Energy Information Administration, [Weekly Supply Estimates](https://www.eia.gov/dnav/pet/pet_sum_sndw_dcus_nus_w.htm) (December 2026), retrieved 26 December 2026. Works of the US government, [in the public domain](https://www.eia.gov/about/copyrights_reuse.php).

## Upkeep

Updated weekly, on Fridays: a job fetches the EIA's figures and checks them before publishing. The EIA publishes on Wednesday for the week that ended the Friday before. Figures quoted here and in the chart text are as of the week to 18 December 2026.
