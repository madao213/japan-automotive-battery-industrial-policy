# Sources and data notes

The CSV files contain selected published figures and transcriptions from the December 2026 version of the research project. They do not contain the full original datasets. Percentages are recorded on a 0–100 scale; monetary figures use nominal billions of yen. Blank entries mean unavailable or not applicable, not zero.

| File | Source and locator |
|---|---|
| `sne_market_inputs.csv` | SNE Research (2024), *Opportunities and Challenges in Global Battery and EV Industry*, slides 24–25. Top-ten totals and combined shares are transcribed as printed, along with Panasonic and CATL volumes. |
| `sne_japanese_regional_shares.csv` | SNE Research (2024), slide 23; the study's Table 2. China values are estimated residuals within the three-nationality classification. |
| `equipment_utilization.csv` | Iwamoto (2014), Table 1, p. 94; the study's Table 3. Two battery and four vehicle projects without utilization data are excluded. Battery projects include non-automotive applications. |
| `selected_public_funding.csv` | METI Administrative Program Review databases (2014–2023) and NEDO (2021), pp. 248–249; the study's Table 4. RISING and CEV are recorded expenditure; applied battery R&D is initial budget. |
| `battery_supply_chain_budgets.csv` | METI (2022b) and Agency for Natural Resources and Energy (2025); the study's Table 8. Separate budget allocations, not actual payments or cumulative balances. |
| `meti_global_production_2025_series.csv` | METI (2025), slide 3, based on Fuji Keizai; the study's Table 1. Shares refer to reported major suppliers. |
| `meti_ownership_2022_series.csv` | METI (2022a), p. 5; the study's Table 7. The 2015 Japan share differs from the 2025 METI series, so the two are kept separate. |
| `iea_consistency_inputs.csv` | IEA Global EV Data Explorer (2025b) and IEA supplier-share chart (2025c); the study's Appendix A, Table A1. Bounds allow shares to vary by ±0.5 percentage points at fixed demand. |
| `iea_passenger_car_demand_selected.csv` | IEA Global EV Outlook 2026 data; selected published results from Section 5.3. Plug-in passenger cars include BEVs and PHEVs, not conventional hybrids. |

## Original sources

- [SNE Research, InterBattery Europe 2024 presentation](https://styoungwon.co.kr/wp-content/uploads/2024/09/2.-SNE-Research_Opportunities-and-Challenges-in-Global-Battery-and-EV-Industry.pdf), slides 23–25.
- [Iwamoto (2014), evaluation of the low-carbon and job opportunity-creating industries subsidy](https://doi.org/10.4157/ejgeo.9.89), Table 1, p. 94.
- [Administrative Program Review databases](https://www.gyoukaku.go.jp/review/database/index.html). See `funding_locators.csv` for review editions, project numbers, sheets and cells. Recorded expenditure (執行額) is converted from millions to billions of yen. The CEV objective discussed in Section 5.3 is in cell N3222 of database2014.xlsx, sheet データベース, project 363.
- [NEDO, 40-year history (2021)](https://www.nedo.go.jp/library/ZZKH_100063.html), pp. 248–249. Li-EAD (FY2011), project P07001; applied lithium-ion R&D (FY2012–2016), P12003.
- [METI, interim battery industry strategy (2022)](https://www.meti.go.jp/policy/mono_info_service/joho/conference/battery_strategy/battery_chukan_torimatome.pdf), p. 5.
- [METI, clean energy strategy interim report (2022)](https://www.enecho.meti.go.jp/committee/council/basic_policy_subcommittee/carbon_neutral/report_20220519_01.pdf).
- [METI, 2025 battery supply-chain support review](https://www.meti.go.jp/information_2/publicoffer/review2025/kokai/0602_1gaiyo.pdf), slide 3.
- [Energy White Paper 2025, Part II, Chapter 2, Section 1](https://www.enecho.meti.go.jp/about/whitepaper/2025/html/2-2-1.html).
- [IEA Global EV Data Explorer](https://www.iea.org/data-and-statistics/data-tools/global-ev-data-explorer), 2025 and 2026 editions.
- [IEA supplier shares by manufacturer headquarters, 2022–2024](https://www.iea.org/data-and-statistics/charts/share-of-electric-car-battery-sales-by-battery-manufacturers-headquarters-2022-2024).
- [MOF, FY2024 corporate tax reform](https://www.mof.go.jp/tax_policy/publication/brochure/zeisei2024/03.html).
- [House of Councillors, 22 March 2024](https://kokkai.ndl.go.jp/simple/detail?minId=121314370X00520240322) and [House of Representatives, 26 April 2024](https://kokkai.ndl.go.jp/simple/detail?minId=121304080X01320240426).
- [Nissan, completion of battery business sale (2019)](https://global.nissannews.com/en/releases/190329-01-e).

## Calculation notes

SNE total market volume is estimated by dividing the reported top-ten volume by the reported combined share. China is the residual of global minus non-China volume. The same subtraction is used for Panasonic's installations. Section 3.4 uses endpoint-average weights and shares to decompose the change between 2021 and 2023. These are descriptive components, measured in percentage points. Source rounding affects reconstructed figures.

The IEA check uses the numbers in Appendix A, Table A1. The lowest implied US volume exceeds the highest implied global volume even after allowing for share rounding. This is why the exploratory national decomposition is not included in the main analysis. The full 2022–2024 exploratory inputs are not bundled here.
