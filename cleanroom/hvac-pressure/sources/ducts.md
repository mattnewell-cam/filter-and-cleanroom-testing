# Residential duct leakage, supply side (US)

Compiled 28 Dec 2026. Every figure was read in the document itself unless marked otherwise. Numbers with page references are in `duct_leakage.csv`.
**M** = measured by the source. **I** = inferred or converted by me. CFM25 = cfm at 25 Pa. "Total" = leaks to inside and outside; "to outside" excludes leaks into the house.

For the one-open-register model use **supply, total** CFM25: air leaving a duct is lost to the open register wherever it goes. The CFM25 test (registers sealed, uniform duct pressure) is the same geometry as the model.

## 1. Total leakage in existing homes

- **Puget Sound, 48 site-built homes (M, best source).** Supply total CFM25 p10/25/50/75/90 = 125/185/228/286/370, mean 242; to outside median 180. Median floor 1,668 ft². [Francisco 2003](https://www.osti.gov/servlets/purl/822900), Table 8-5a, p.8-11. Not screened on leakage, but almost all crawl-space ducts.
- **Connecticut, 73 homes (M).** To outside, supply + return: median 15.3, mean 18.3 CFM25/100 ft²; about 3 at p10 and 35 at p90 (I, from the histogram). [R5 report](https://web.archive.org/web/2023/https://energizect.com/sites/default/files/R5-Connecticut%20Weatherization%20Baseline%20Assessment-FINAL%2006-04-14.pdf), Table 7-6 p.100, Fig A-7.
- **California before retrofit (M, leans leaky).** Total per 100 ft²: median 27 (128 programme homes), 22 (209 low-income), 29 (48 manufactured). [LBNL-6378E](https://eta-publications.lbl.gov/sites/default/files/lbnl-6378.pdf), Fig 3, p.9.
- **LBNL ResDB (M, unrepresentative mix of old and new).** Mean total 119 CFM25 in 13,567 homes; 243 in 928 low-income homes; 339 in 474 homes about to be sealed. [Archived site](https://web.archive.org/web/2023/https://resdb.lbl.gov/index.html).
- **Low-income homes, five states (M, leans very leaky).** Mean total 613 CFM25, average age 60 years; about 65% at or below 600. [ORNL/CON-480](https://info.ornl.gov/sites/publications/Files/Pub57695.pdf), Table 5.1 p.21, Fig 5.3 p.24.
- **Pacific Northwest, 195 homes (M).** To outside, mean 377 cfm at **50 Pa**, about 249 at 25 Pa (I). [NEEA RBSA I](https://web.archive.org/web/2025/https://neea.org/wp-content/uploads/2025/03/residential-building-stock-assessment-single-family-characteristics-and-energy-use.pdf), Table 69 p.64. RBSA II (2016-17) and NYSERDA 2019 have no duct test results.

## 2. Supply against return

| Source | Supply share of supply + return leakage |
|---|---|
| Puget Sound, 48 homes | 0.64 from medians, 0.49 from means (M) |
| North Louisiana | 0.74 (return 26% of total), [La. Tech](https://web.archive.org/web/2016/http://dnr.louisiana.gov/assets/docs/energy/programs/residential/La._Tech_DNR_Final_Report_2008-06-09.pdf) p.iii (M) |
| NY and WI basements, 17 homes | 0.44 by area, [Strunk 1996](https://www.aceee.org/files/proceedings/1996/data/papers/SS96_Panel1_Paper23.pdf) Table 3 (M) |
| Sacramento, 24 homes | 0.51 at operating flow, [Jump 1996](https://www.aceee.org/files/proceedings/1996/data/papers/SS96_Panel1_Paper15.pdf) Table 2 (M) |
| New CA/TX houses 1998, 6 sites | 0.31 to 0.84, median 0.75, [LBNL-42691](https://www.osti.gov/servlets/purl/8681) Table A4 (I, my sums, cabinet left out) |
| New CA 2007, 56 systems | median 0.17 away from an even split, direction not given, [Proctor](https://mail.proctoreng.com/dnld/ECO_Report_CEC.pdf) Fig 23 p.50 (M) |

I use **0.6**. Other supply-only medians: N Louisiana 187 to outside (8 homes, Table 6-3 p.72, M); NY/WI about 425 (I, converted from leakage area).

## 3. Flow exponent

- **0.62, SD 0.09**, from 57 residential duct tests at 25 and 50 Pa (M): [LBNL-42691](https://www.osti.gov/servlets/purl/8681) p.11. LBNL recommends 0.6 for normal leaks and 0.5 for a disconnected duct or large hole: [Walker 2002](https://www.aceee.org/files/proceedings/2002/data/papers/SS02_Panel1_Paper26.pdf).
- 0.62 from the means of 123 manufactured homes, 135 cfm at 25 Pa and 207 at 50 Pa (I): RBSA manufactured, Tables 47 and 49, p.50.
- **Above 50 Pa the evidence is thin.** I found no residential duct leak test at 100-300 Pa. Nearest:
  - Closed registers in the LBNL rig fit 0.59 from 90 to 229 Pa (I, section 5).
  - Commercial duct sections tested up to 137 Pa average 0.62, and 0.59 with the highest pressures removed; the authors think ceiling grilles lifted (M): [Modera 2014](https://wcec.ucdavis.edu/wp-content/uploads/2014-Post-VAV-Duct-Leakage-HVACR.pdf), Table 4. One system measured from 12 to 137 Pa kept 0.61.
- Use 0.6. Going from 25 to 200 Pa, 0.5 gives 2.8 times the flow, 0.6 gives 3.5 and 0.65 gives 3.9.

## 4. Age, duct location, manufactured homes

**Age (M).** Connecticut found no consistent trend: median to outside 21.7 (before 1940, n=6), 14.4 (1940-59), 14.5 (1960-79), 23.4 (1980-89, n=9), 15.0 (1990-99), 14.8 (2000 on); Table 7-7 p.101. The drop comes with codes that require a duct test:

| New homes, total CFM25/100 ft² | n | median | p10-p90 | code limit |
|---|---|---|---|---|
| CT, 2006 code (to outside) | 61 | 15.9 | not given | none |
| RI 2017 | 37 | 17.5 | not given | 8 |
| PA | 70 | 18 | 4-46 | 12 |
| GA | 70 | 11 | 4-20 | 12 |
| KY | 64 | 10 | 7-24 | 12 |
| AR | 63 | 10 | 5-18 | 12 |
| NC | 67 | 5.4 | 3-9 | 6 |
| MD | 79 | 4.2 | 3-8 | 4 |
| The six DOE states pooled | 413 | 7.8 | 3.4-22 | |

DOE state percentiles are my digitisation of the histograms (I); digitised means match the reported means within 5%. A later round averaged 3.7 (TX) to 17.8 (KY): [combined report](https://www.energycodes.gov/sites/default/files/2022-09/Combined_Residential_Energy_Code_Field_Study_Report.pdf), Fig 4.5 p.4.32.

**Location (M).** New homes with all ducts indoors were leakier in 12-limit states (22.4 against 13.1) and slightly tighter in 4-limit states (4.5 against 5.8): combined report, Table 4.12 p.4.51. I found no measured split by attic, crawl or basement, or by duct type, that is usable for a distribution.

**Manufactured (M).** Supply to outside averages 135 CFM25 in 123 Pacific Northwest homes, SD about 108 (I, from the error bound): [RBSA manufactured](https://web.archive.org/web/2025/https://neea.org/wp-content/uploads/2025/03/residential-building-stock-assessment-manufactured-homes-characteristics-and-energy-use.pdf), Table 47 p.50. Nearly all have no return duct, so all duct leakage is supply. In nine near-new homes, total was 2.2 times the leakage to outside ([Davis 1996](https://www.aceee.org/files/proceedings/1996/data/papers/SS96_Panel1_Paper07.pdf), Table 3).

### Recommended supply CFM25, total (all I)

| Group | median | p10-p90 | How derived |
|---|---|---|---|
| Existing stock | 225 | 110-450 | Puget Sound median, checked against CA (27/100 ft² × 1,500 ft² × 0.6 = 243). Spread widened to match the CA boxplot (log SD 0.55) |
| Before 1980 | 240 | 110-550 | CT medians (15.4 to outside) × 1.36 total/outside × 1,600 ft² × 0.6 = 200; raised for the NY/WI (425) and ORNL homes |
| 1980-2005 | 200 | 90-430 | Same method gives 287 at 2,000 ft²; new 1998 houses measured 113; N Louisiana 187 |
| 2006-2015 | 130 | 50-350 | Pooled DOE states × 2,500 ft² × 0.6 = 117 (51-335), raised slightly for CT and RI |
| After 2015 | 90 | 35-270 | Later DOE round, mean of state means 9.1, median taken as 0.7 of the mean, × 2,500 ft² × 0.6 |
| Manufactured | 200 | 80-500 | Lognormal median 105 to outside × about 1.8 for leaks to inside |

Floor areas are my assumptions, except that DOE homes averaged 2,401-3,232 ft² (combined report, Table D.1). Median and spread fit a lognormal with log SD 0.55 (stock) to 0.8 (after 2015). The two oldest bands overlap so much that the difference between them is not established.

For comparison, NREL's ResStock model gives every age band the same distribution: 10% leakage to outside in 26% of homes with ducts in unconditioned space, 20% in 47%, 30% in 27% ([file](https://raw.githubusercontent.com/NREL/resstock/develop/project_national/housing_characteristics/Duct%20Leakage%20and%20Insulation.tsv)). It is an assumption, not a measurement.

## 5. Register boots and closed registers

- **Boots are a large share in new houses (M).** Supply boots 33-107 CFM25 total, median 70, in five houses; ducts without boots 21-52. LBNL-42691, Table A4 pp.40-41.
- **Taping the grille face does not seal the boot (M).** In a pilot house with 21 registers, leakage was 284 CFM25 with the registers covered and 71 with the boots blocked inside, so about 10 CFM25 a register escaped between boot and drywall. Tape has to cover the grille edge and seal to the wall or ceiling. LBNL-42691, Fig 1 and Table 1, p.9.
- **A closed but untaped register passes about 15 cfm at 25 Pa, 35 at 100 Pa and 53 at 200 Pa (I).** Q = 2.3 × P^0.59 cfm each. From [LBNL-54005](https://eta-publications.lbl.gov/sites/default/files/54005.pdf), all 10 registers closed: air handler flow (Figs D7, D8) minus added leaks (D19, D20, D23, D24), against average boot pressure (D1, D2), eight cases from 89 to 229 Pa, read off the graphs. 25 and 50 Pa are extrapolated. It includes the rig's own small duct leakage (about 5 cfm at 25 Pa or less, Table A1).
- So ten closed registers leak about 150 CFM25, two thirds of the median supply duct leakage. Taping matters.
- University of Virginia, 1,200-1,400 ft² house: total register airflow fell from about 775 cfm (one closed) to 445 (ten closed); no pressures or register type given (M, handheld anemometer). [Sookoor 2012](https://web.archive.org/web/2016/http://www.cs.virginia.edu/~whitehouse/research/buildingEnergy/sookoor12feasibility.pdf), Fig 6.

## 6. Measured pressures with registers or zones shut, blower running

1. **LBNL-54005 lab rig (M).** Ten registers closed, not taped, no added leaks: average boot pressure about 218-229 Pa at 560-586 cfm (1,130 cfm with all open). With 5% boot leaks 123-127 Pa; with plenum and boot leaks 89-90 Pa. Figs D1, D2, D7, D8, read off the graphs. Plenum pressures are in D3 and D4; not taken here.
2. **California zoned house, 1992 (M).** Four dampered zones, 3,014 ft², fan on low speed. [LBL-34675](https://www.aivc.org/sites/default/files/airbase_7471.pdf), Tables 4 and 5, p.14:

   | Mode | supply plenum | open-zone ducts | return plenum | fan flow |
   |---|---|---|---|---|
   | All 4 zones open | 40 Pa | 21-25 | -68 | 1,969 cfm |
   | 2 zones shut, bypass shut | **136 Pa** | 81-91 | -64 | 1,632 |
   | 3 zones shut, bypass open | 69-75 Pa | 47-50 | -31 to -55 | 1,933-2,080 |

   Supply leakage area 245 cm² at 25 Pa, 186 cm² at 4 Pa (Table 3 p.12). This is the best field check of the model.
3. **FSEC lab house, 1,536 ft² (M).** Supply registers mostly blocked by hand, plus a tighter return filter: total external static 1.00 in. w.c. (249 Pa) at second stage (1,200 cfm nominal), 148 Pa daily average, mostly first stage (820 cfm nominal). Variable-speed (ECM) blower, ducts under 38 CFM25 to outside. This is supply plus return; the split is not given. Undisturbed: 109 and 52 Pa. [Withers & Martin 2022](https://publications.energyresearch.ucf.edu/wp-content/uploads/2022/06/FSEC-PF-1274-23.pdf), Table 2.
4. **NAHB/Carrier research house, 1993-94 (M).** Zoned 3-ton system with a barometric bypass: static across the fan 0.6-0.8 in. w.c. (149-199 Pa) throughout. [CEC docket 62721](https://efiling.energy.ca.gov/GetDocument.aspx?tn=62721), PDF p.75 (scan).
5. **LBNL-53549, same rig as item 1 (M).** Supply plenum 17-83 Pa over 71 set-ups, three speeds, some registers closed. [Report](https://www.osti.gov/servlets/purl/825324).
6. **Proctor, 56 new California systems.** The Half Nelson test blocks every register and return and runs the blower. The report publishes only the supply/return imbalance, not the pressures (p.48-50). The raw data would be the best check available; Rick Chitwood collected it.

Normal operation, for reference (M): supply plenum median 38 Pa, p10-p90 19-83 (Francisco, Table 8-3a p.8-9).

I found no published test with every register but one taped, and no NCI, Energy Vanguard or HVAC School measurement with registers closed, only advice and typical readings.

## Not opened

- ResDB leakage histograms **by year built** (before 1981 to 2009-11) and for manufactured homes. These would replace my age bands. The server timed out in curl, the built-in browser and Chrome on 28 Dec 2026 and the images are not archived. Example: `https://resdb.lbl.gov/images/year/inf1980.png`.
- eScholarship PDFs (blocked); read from OSTI, LBNL or AIVC copies where one existed.
- OSTI 87399 (Swim & Griggs, joint leakage around 250 Pa) and Aydin & Ozerdem: neither download was a PDF. Either could settle the exponent at 100-300 Pa.
- LBNL-41118 and Siegel 2002, cited by LBNL for the 0.6 exponent; Modera 1991 and 1993; Davis & Roberson 1993. Not obtained.
- Alabama and Texas state reports: page errors, so their figures come from the combined report.
- FSEC-CR-397-91 (Florida, 160 homes) gives leakage as house ACH50, and FSEC-CR-1934-12 (Florida 1984 and 2009 homes) as pressure-pan readings, so neither gives CFM25. In the second, supply readings averaged 1.36 Pa in old homes and 0.47 in new (Table 7-23, p.88).
- ORNL/TM-2014/338 and TM-2014/308 were only keyword-searched; no CFM25 distribution turned up.
