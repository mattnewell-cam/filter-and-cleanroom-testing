# US housing stock inputs for the furnace/air-handler pressure model

28 Dec 2026. Numbers are in `stock.csv` (1,610 rows). Labels: **measured** (instrument or nameplate on site), **survey** (occupant or contractor answers), **modelled** (DOE projection or our calculation), **inferred** (our step from a source). 1 in w.c. = 249 Pa.

## 1. Blower motor types

No source gives a national installed-stock split into PSC, constant-torque ECM and constant-airflow ECM. What exists:

| Evidence | ECM share | Type |
|---|---|---|
| [New York on-site inspections, 2018](https://data.ny.gov/d/3drn-bhzv), ducted furnaces, field "Electronically Commutated Motor Present", our tabulation by year made | up to 1998: 0/36; 1999-2003: 2/24; 2004-08: 4/24; 2009-13: 9/22; 2014-18: 33/80; all 49/189 = 26% (22% case-weighted) | measured |
| [Minnesota distributor sales](https://www.mncee.org/sites/default/files/2021-06/Appendix-M_Minnesota-HVAC-Sales-Data_2019-03-27_FINAL.pdf), p.7 | 37% in 2013, 48% in 2016 | sales, 15-20% of the market |
| [Oregon furnace market study](https://www.energytrust.org/?p=6104), p.i, Exhibit 5.1.4 | Oregon 43% (2004), Wisconsin 20% (2003), British Columbia 24% (2003); all had incentives | sales |
| [DOE preliminary TSD ch. 8](https://www1.eere.energy.gov/buildings/appliance_standards/pdfs/ff_prelim_ch_08_lcc_2012_06_21.pdf), p.8-28 | 10% to 30% "within the last five years" (document dated 2012) | Rheem's statement |
| [DOE preliminary TSD ch. 3](https://www1.eere.energy.gov/buildings/appliance_standards/pdfs/ff_prelim_ch_03_mta_2012_06_21.pdf), p.3-33, Fig. 3.2.11 | PSC 56%, constant-torque 10%, constant-airflow 34% | count of models, not sales |
| [DOE final rule 2014](https://www.govinfo.gov/content/pkg/FR-2014-07-03/pdf/2014-15387.pdf), 79 FR 38167 | 2019 without a standard: PSC 65%, constant-torque 13%, constant-airflow 22% | modelled |

- **The same rule contradicts itself on constant-airflow motors:** 79 FR 38154 says they were 30% of the market in past years and only 10-15% at the time; 38167 projects 22% for 2019. The split between the two ECM types is therefore weak.
- **The July 2019 standard** covers gas, oil and electric furnaces and modular blowers. DOE projected 100% ECM from 2019 (79 FR 38169). It does **not** cover split AC or heat-pump air handlers, with or without electric heat (79 FR 38146-47). Oil and mobile-home gas furnaces need only an improved PSC ([88 FR 69838](https://www.govinfo.gov/content/pkg/FR-2023-10-06/pdf/2023-22149.pdf)); by model count 54% of oil and 89% of mobile-home non-condensing furnaces have an ECM anyway (88 FR 69856-57).
- DOE has no shipments data by efficiency after 2019 (88 FR 69856). No data were found on motor type in heat-pump air handlers beyond New York's 17 units.

**Modelled stock split** (ours; central values, ECM low-high in brackets):

| Blower age | 2020: PSC / const-torque / const-airflow | End 2026: PSC / const-torque / const-airflow |
|---|---|---|
| <2 yr | 34 / 40 / 25 (56-76) | 14 / 64 / 22 (73-98) |
| 2-4 yr | 54 / 17 / 29 (40-55) | 13 / 65 / 22 (74-98) |
| 5-9 yr | 59 / 12 / 29 (34-51) | 38 / 36 / 26 (54-72) |
| 10-14 yr | 75 / 3 / 22 (17-37) | 57 / 14 / 29 (36-52) |
| 15-19 yr | 88 / 0 / 12 (5-24) | 70 / 5 / 24 (21-41) |
| 20+ yr | 97 / 0 / 3 (0-11) | 93 / 0 / 7 (3-17) |
| **All** | **68 / 11 / 21** (25-42) | **49 / 29 / 22** (43-62) |

Inputs, ECM share by year installed, low/central/high: up to 1998 0/2/10%; 1999-2003 3/8/20%; 2004-08 8/17/30%; 2009-13 30/38/48%; 2014-19 40/46/55%; from 2020, covered furnaces 90/97/100%, mobile-home gas 80/89/95%, oil 40/54/70%, heat-pump and AC-only air handlers 40/65/95% (**a guess, no data**). Type split of the ECMs: all constant-airflow before 2009 (assumed), 34:10 for 2009-13 (DOE model counts), 22:13 for 2014-19 (DOE projection), then constant-airflow capped at 22% of units. The 2026 column keeps the 2020 age distribution. The change is applied from 2020 to allow half a year of old stock. Weighted by RECS homes: 69.3M covered furnaces, 2.0M mobile-home gas, 3.1M oil, 26.6M heat-pump or AC-only air handlers.

## 2. Homes, equipment age and joint distribution (survey)

- **Source:** [RECS 2020 microdata v7](https://www.eia.gov/consumption/residential/data/2020/index.php?view=microdata), 18,496 homes. [RECS 2024 microdata v1](https://www.eia.gov/consumption/residential/data/2024/index.php?view=microdata) came out in May 2026 but holds no heating, cooling, thermostat or equipment-age variables, and its heating and AC tables (HC6, HC7) are greyed out; the full release is due spring 2027.
- **2020:** 123.5M homes. Ducted central system 101.1M (SE 0.4): central AC 82.7M; ducted heating only 18.4M. Neither 22.5M. Central AC with non-ducted or no heating is 10.5M of the 82.7M.
- **2024:** 132.5M homes; at the 2020 share, 108M ducted (inferred).
- "Ducted" means main AC is central, or main heat is a central furnace or central heat pump. RECS 2020 has no duct question.
- **Blower age** is EQUIPAGE where main heat is a furnace or heat pump, otherwise ACEQUIPAGE: <2 yr 11.7%, 2-4 15.0%, 5-9 24.2%, 10-14 19.9%, 15-19 13.0%, 20+ 16.3%.
- **AC age and heating age fall in the same band in 73%** of homes with both.
- House type: detached 68.1M, 5+ unit apartments 15.1M, attached 6.3M, 2-4 units 5.9M, mobile 5.6M. In 7.2M of the apartments the heating equipment serves several units, so those homes may not control a blower.
- Storeys are asked only of single-family homes: detached 39.5M one storey, 25.1M two, 1.4M three, 2.0M split-level.
- **Joint distribution** (`joint distribution of ducted homes`, 1,050 rows, sums to 101.06M): house type x year built (9 bands) x blower age (6) x floor area (7, TOTSQFT_EN, which includes basements). Median cell has 7 sampled homes, so aggregate before reading single cells.

## 3. Cooling capacity by house size

RECS has no capacity variable, and no national measured distribution was found.

| Floor area, ft2 | New York 2018, median (quartiles) tons, n | Florida 1995 regression, tons |
|---|---|---|
| 1,000-1,499 | 2.0 (2.0-2.5), 28 | 2.5 |
| 1,500-1,999 | 2.5 (2.2-3.0), 57 | 3.1 |
| 2,000-2,499 | 3.0 (2.4-3.5), 39 | 3.7 |
| 2,500-2,999 | 3.5 (2.5-4.3), 43 | 4.2 |
| 3,000-3,999 | 3.0 (2.6-4.0), 38 | 5.0 |
| 4,000+ | 5.0 (3.0-6.0), 19 | - |

- New York: **measured** nameplates, our tabulation, unweighted, summed over systems; new homes are over-sampled (95 of 456). Median 750 ft2/ton, 10th-90th percentile 499-1,288. Fit: tons = 1.42 + 0.00073 x ft2, residual SD 1.2 tons.
- Florida: **survey** of contractors' last new-home job, tons = 1.12 + ft2/887, R2 0.61, homes up to 3,500 ft2 ([FSEC-PF-289](https://publications.energyresearch.ucf.edu/wp-content/uploads/2018/06/FSEC-PF-289-95.pdf), pdf p.6). Evaluated at the middle of each band.
- National shipments 2010: 2 ton 37%, 3 ton 35%, 4 ton 17%, 5 ton 11% (DOE ch. 3, p.3-30).
- Airflow as found: mean 322 cfm/ton in 79 California systems, not 400 ([ECO report](https://mail.proctoreng.com/dnld/ECO_Report_CEC.pdf), p.28, Table 14; measured).

## 4. Field static pressure (measured)

Pa, at the airflow the system actually ran at:

| | n | Median | 10th-90th | Mean, SD |
|---|---|---|---|---|
| **Return ducts + filter + coil, pooled** | 101 | **162** | **113-222** | 167, 43 |
| California 2-yr-old homes (ECO report p.32, Fig. 11) | 53 | 167 | 119-234 | 172, 42 |
| Iowa existing homes ([HVAC SAVE](https://www.osti.gov/servlets/purl/1220241), p.8, Fig. 5) | 48 | 156 | 104-217 | 160, 44 |
| Coil only, pooled | 101 | 54 | 20-92 | |
| Supply ducts only, pooled | 101 | 32 | 12-60 | |
| Total external, California | 53 | 215 | 170-264 | 217, 38 |
| Total external, Iowa | 48 | 188 | 136-249 | 187, 45 |

- Values were read off the bar charts by pixel; the California means match the report's own Figure 10 (0.47 return, 0.225 coil, 0.18 supply). Pooling gives each system equal weight (inferred).
- Return + filter + coil is 79% (California) and 86% (Iowa) of total external pressure. In Iowa the means are filter 68 Pa, coil 53, return ducts 39, supply 26.
- **To move to another airflow**, scale by about flow squared; California's 322 cfm/ton to 400 is x1.54 (inferred). Airflow per ton was not reported for Iowa.
- **Does not reconcile:** ECO Table 16 gives a mean return-side drop of 0.53 in (54 systems) against 0.47 in Figure 11 (53 systems). The Iowa text gives component shares (coil 40%, filter 20-30%) that do not match its own Figure 5 (coil 29%, filter 37%).
- **DOE**, over 1,300 field measurements: total external 182 Pa (SD 30) with a separate coil, 129 Pa (SD 30) without ([ch. 7](https://www1.eere.energy.gov/buildings/appliance_standards/pdfs/ff_prelim_ch_07_energyuse_2012_07_05.pdf), p.7-5). Mobile homes 92 and 42 Pa; their printed SD of 0.6 in is probably a misprint for 0.06. The final rule uses 162 Pa single-family and 75 Pa mobile home (79 FR 38162).
- Others: Florida existing homes 134 Pa before fan to after coil ([FSEC-PF-321](https://publications.energyresearch.ucf.edu/wp-content/uploads/2018/06/FSEC-PF-321-97.pdf), pdf p.7); Wisconsin 125 Pa in cooling, 110 Pa at high fire across furnace and coil ([Pigg 2003](https://mail.proctoreng.com/dnld/WIDOE2013.pdf), p.48); 102-137 Pa for ducts, registers and filter without the coil in five AC studies ([Proctor & Parker 2000](https://www.aceee.org/files/proceedings/2000/data/papers/SS00_Panel1_Paper19.pdf), Table 1).

## 5. Multiple systems, zoning, fan-only

- **2+ central systems:** 9% of ducted homes in New York (28 of 308; 11% weighted), rising from 0% under 1,500 ft2 to 23% at 3,000-3,999 and 37% at 4,000+ (measured). No national count was found.
- **2+ heating thermostats:** 13.3% of US furnace and heat-pump homes in [RECS 2009](https://www.eia.gov/consumption/residential/data/2009/index.php?view=microdata) (survey); 47% at 4,000+ ft2. This counts zones and separate systems together, so it is an upper-bound proxy for either. RECS 2015 and 2020 dropped the question.
- **Fan-only capability: no data found.** RECS does not ask. Thermostats in ducted homes, 2020: programmable 48.6M, manual 36.2M, smart 12.2M, none 4.0M. In a Wisconsin and Minnesota survey 32% of 101 households used continuous fan at least sometimes (DOE ch. 7, p.7-29), which shows use, not capability.

## Could not open

- DOE's 2014 final-rule TSD (EERE-2010-BT-STD-0011-0111) and the 2022 preliminary TSD: regulations.gov blocks the PDFs. Used the Federal Register notices and the 2012 preliminary TSD chapters instead. Appendix 7-B, which lists the 1,300 static pressure measurements by study, was not found.
- NYSERDA's written reports, Vermont and New Hampshire baseline studies, Connecticut new-construction baseline: refused. New York's raw data came from data.ny.gov.
- Pennsylvania's 2023 residential baseline: site timed out. The 2014 one has no motor data, nor does NEEA's RBSA II single-family report.
