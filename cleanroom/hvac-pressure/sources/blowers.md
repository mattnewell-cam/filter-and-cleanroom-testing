# Residential HVAC blowers: pressure at low flow and at shut-off

Collected 28 Dec 2026. Data: `blower_curves.csv` (3,258 points, 96 units/configurations). 1 in. w.c. = 249 Pa.

Labels: **measured** = lab test; **published** = manufacturer table; **inferred** = my calculation or extrapolation, method given.
PSC = induction motor with speed taps. CT-ECM = constant-torque ECM (X13 type). CA-ECM = constant-airflow ECM (ECM 2.3/3.0, Infinity, Vortica).
Page numbers are PDF pages unless "printed" is stated.

"External static" is supply plenum minus return, across the whole furnace or air handler. Pressure at a vent is lower: the return side, filter, coil and ducts take a share.

## 1. Shut-off (zero-flow) pressure

| Case | Shut-off | Basis |
|---|---|---|
| PSC, high tap | 350 Pa (3.5 ton); about 300-310 Pa (2.5-3 ton); about 275-290 Pa (2 ton) | 3.5 ton **measured** at 0 cfm. Others **inferred**: straight line through the last two points (last measured 364 cfm; last published 195-280 cfm) |
| PSC, low tap | 340 Pa (3.5 ton); about 290 Pa (2.5-3 ton); about 220-290 Pa (1.5-2.5 ton air handlers) | 3.5 ton **measured** at 0 cfm. Others **inferred** the same way |
| CT-ECM, cooling tap | about 350-500 Pa | **Inferred**: straight line from published points gives 360-490 Pa for eight of nine units up to 3.5 ton (600 Pa for the other); larger units extrapolate higher, so the top is capped by motor speed (section 5) |
| CT-ECM, fan-only tap | Trane S8X1: about 75-120 Pa. Goodman GM9S: about 220-410 Pa. Carrier 59SC5A: about 290 Pa (2 ton), up to the 500 Pa cap (larger) | **Inferred** from published points. No measured shut-off for a production CT-ECM was found. A prototype CT-ECM on its lowest torque **measured** 312 Pa at 0 cfm |
| CA-ECM, cooling airflow | about 460-560 Pa | **Inferred**. **Measured** 461 Pa while still moving 509 cfm, so shut-off is at least that |
| CA-ECM, fan-only airflow | about 350-500 Pa | **Inferred**. **Measured** 298 Pa at 384 cfm and 351 Pa at 413 cfm, so shut-off is above 350 Pa on that unit |

Straight-line extrapolation runs slightly low where it can be checked: 1.32 against 1.37 in measured (PSC, low tap), 1.16 against 1.25 in measured (prototype CT-ECM).

### Pressure at the flows of interest (Pa across the unit)

| Unit | 500 cfm | 300 cfm | 0 cfm | Basis |
|---|---|---|---|---|
| PSC 3.5 ton, high (LBNL furnace #2) | 271 | about 300 | 349 | measured, interpolated |
| PSC 2.5-3 ton, high (furnace #1) | 258 | about 278 | about 309 | measured to 364 cfm, then inferred |
| PSC 2.5-3 ton, low (furnace #1) | 199 | about 240 | about 288 | measured to 339 cfm, then inferred |
| CT-ECM fan-only, Trane S8X1 tap 1 (five models) | 31-46 | 50-74 | 78-119 | published linear fit; 0 cfm inferred |
| CT-ECM fan-only, Goodman GM9S80 and GM9S96 F01 (nine models) | 95-193 | 179-280 | 220-411 | published; part of the 300 cfm range and all 0 cfm inferred |
| CT-ECM fan-only, Carrier 59SC5A 026-08 Blue | 100 | 178 | about 293 | published; 0 cfm inferred |
| CA-ECM, lowest setting, about 590 cfm (furnace #3) | 157 | over 300 | 350-500 | measured to 384 cfm, then inferred |
| CA-ECM, medium setting, about 900 cfm (furnace #3) | 383 | over 390 | about 450 | measured to 438 cfm, then inferred |

## 2. Lab measurements that reach low flow

- **PSC to 0 cfm.** Furnace #2 (88 kBtu/h, 3.5 ton, 10x8 forward-curved blower, 1/3 hp) reached 0 cfm at 1.40, 1.39, 1.39 and 1.37 in. w.c. on high, med-high, medium and low: 349, 347, 345 and 340 Pa. Measured. [LBNL-58742, Fig. 31, p42](https://www.aivc.org/sites/default/files/lbnl-58742.pdf#page=42). Digitised from the vector figure; the 0 cfm points are plotted but not discussed in the text.
- **All PSC speeds converge at low flow.** Same figure. So fan-only on a low PSC tap reaches almost the same shut-off as cooling on high.
- **PSC wheel alone.** Carrier 58CTA090-14 blower, 10.75 in wheel, out of the furnace: 1.616 in (403 Pa) at 145 cfm and 1,170 rpm on high; 1.576 in at 102 cfm on medium; 1.307 in at 307 cfm on low. Measured. [LBNL-53947, Tables A11, 14, A17, p39-43](https://www.osti.gov/servlets/purl/826106#page=39).
- **ECM 2.3 furnace** (Carrier 58CVA090-16): the low setting held 1,088 to 1,025 cfm from 0.49 to 1.27 in, then fell to 886 cfm at 1.38 in (343 Pa). Measured. [LBNL-53947, Table A26, p49](https://www.osti.gov/servlets/purl/826106#page=49).
- **CA-ECM furnace #3**, highest setting: 1,212 cfm at 307 Pa, 808 cfm at 400 Pa, 509 cfm at 461 Pa. Measured. [LBNL-58742, Fig. 17, p24](https://www.aivc.org/sites/default/files/lbnl-58742.pdf#page=24).
- **CA-ECM furnace #3**, lowest setting: airflow is not held constant. It fell from 512 to 320 cfm between 23 and 233 Pa. Measured. Same figure.
- **LBNL's own summary**: PSC has "a distinct pressure performance limit of about 300 Pa". That is the pressure at 300-400 cfm on their duct rig, not at zero flow. [LBNL-58742, p21](https://www.aivc.org/sites/default/files/lbnl-58742.pdf#page=21).

### Closest test to taping the registers shut

LBNL closed the supply registers one at a time on a sealed 10-register duct system. The dampers leaked. Measured, [LBNL-54760, Figs 4-6, p9-10](https://www.osti.gov/servlets/purl/828559#page=9):

| Blower | All registers open | All 10 closed |
|---|---|---|
| Prototype CT-ECM, lowest torque | 24 Pa, 435 cfm | 50 Pa, 337 cfm |
| Prototype CT-ECM, torque 3 | 59 Pa, 738 cfm | 167 Pa, 508 cfm |
| Prototype CT-ECM, highest torque | 114 Pa, 1,067 cfm | 349 Pa, 744 cfm |
| Standard PSC | 105 Pa, 1,128 cfm | 235 Pa, 564 cfm (highest point plotted) |

The prototype had a backward-inclined wheel; production furnaces use forward-curved wheels.
At the lowest torque, closing every register raised the pressure only to 50 Pa, because 337 cfm still leaked through the dampers. The same prototype on its lowest torque reached 312 Pa at true zero flow on the utility rig (LBNL-58742 Fig. 31). Torque numbering differs between the two reports, so the settings may not be identical.

### DOE fitted curves

DOE fitted published PSC tables to 1.0 in as CFM = m0 + m1 P + m2 P². Setting CFM to 0 gives 1.50 in (3 ton heating), 1.58 in (3 ton cooling) and 1.23 in (2 ton low fire): 373, 394 and 306 Pa. Inferred, outside the fitted range. [DOE furnace fan preliminary TSD, App. 7-C, Tables 7-C.3.1 and 7-C.5.1, p5 and p15](https://www1.eere.energy.gov/buildings/appliance_standards/pdfs/ff_prelim_app_07_c_furnacefanconsumption_2012_06_22.pdf#page=5).

## 3. What each motor type does as static rises

**PSC.** Speed rises towards 1,200 rpm synchronous and airflow collapses. Measured: 926 to 1,120 rpm and 784 to 524 W from 0.10 to 0.99 in, high tap ([LBNL-53947, Table A3, p34](https://www.osti.gov/servlets/purl/826106#page=34)).

**CT-ECM.**
- Speed rises and airflow falls. Published: Rheem RH1T speed 4, 596 to 791 rpm and 902 to 679 cfm from 0.1 to 0.5 in ([p9](https://s3-us-west-1.amazonaws.com/demo.pacesupply.com/DAMRoot/Original/154/Rheem_RH1T2417STANJA_Specification_Sheet.pdf#page=9)).
- Above rated static the motor stops holding torque. GE/Regal on the X13: "torque will not be maintained" ([ECM Textbook, printed p13](https://cdn.hackaday.io/files/1668027136456768/ecm_textbook.pdf#page=15)). It also lists "speed limiting" at "extremely high static" (printed p19). No pressure is given.
- Regal's replacement CT motors are rated 600-1,200 rpm ([Evergreen CM, p5](https://www.hvacdepot.ca/media/industrialstores/product/attachments/Genteq-Evergreen-CM-Indoor-Blower-Motor-Installation-Instructions.pdf#page=5)) and 600-1,400 rpm ([Evergreen EM, p9](https://s3.amazonaws.com/s3.supplyhouse.com/product_files/Genteq%20Motors-6203X-Install-Instructions.pdf#page=9)).

**CA-ECM.**
- Speed and power rise to hold airflow, until a limit. ECM 2.3 measured, high setting: 1,020 to 1,324 rpm from 0.49 to 1.40 in. Power peaked at 609 W at 1.20 in and was 556 W at 1.40 in. All three settings end at 1,312-1,324 rpm ([LBNL-53947, Tables A21, A24, A27, p46-50](https://www.osti.gov/servlets/purl/826106#page=46)). Inferred: a speed or power limit starts at about 1.2-1.3 in (300-325 Pa).
- GE/Regal: above the maker's maximum static "airflow may not be maintained" ([ECM Textbook, printed p4](https://cdn.hackaday.io/files/1668027136456768/ecm_textbook.pdf#page=6)), with "speed limiting" at very high static (printed p11).
- **Lennox documents a cutback.** Code E312, "restricted air flow in cooling or continuous fan mode", means the blower is in "Cutback Mode": preset "speed and torque limiters" act outside 0 to 0.8 in. w.c. total external static (200 Pa). [EL297DFVK, p18](https://www.lennox.com/dA/add83dcd50/100171.pdf#page=18); same text in [EL296UHV, p37](https://www.lennox.com/dA/ff3b953800/1125.pdf#page=37) and [SL280DFVK, p16](https://www.lennox.com/dA/b6164d59bd/100174.pdf#page=16). How far it cuts back is not stated.
- A Carrier patent application describes the usual limiter: allowed torque "is reduced as the blower motor speed increases", which caps power ([US20160216718](https://patents.google.com/patent/US20160216718A1/en)). It does not say which products use it.
- Carrier FK4B holds airflow "up to about 0.7 in." ([F-6SM, p2](https://www.shareddocs.com/hvac/docs/1009/Public/08/F-6SM.pdf#page=2)). FE4A maximum static is 1.00 in at 525-875 cfm but 0.60 in at 1,200 cfm on the smallest size ([p8](https://www.shareddocs.com/hvac/docs/1009/Public/06/FE4A-4PD.pdf#page=8)).
- **Trane TAM7 and 5TAM variable-speed air handlers have a torque mode for cooling**, which "will reduce airflow when static is above approximately 0.3" water column" (2 ton; 0.35-0.4 in for larger). At the 1.5 ton x 380 setting: 679 cfm at 0.1 in, 167 at 0.7 in, "NA" at 0.9 in. The dip switch position for torque mode is OFF, and all dip switches ship OFF, so it appears to be the default, although the text calls it optional. Heating always uses constant airflow. Fan-only runs at 50%; which mode it uses is not stated. [TAM7, p4, p8-10](https://hvacrschool.com/wp-content/uploads/2018/05/TAM7.pdf#page=9).

**No lab test found shows motor speed falling as static rises.** Speed rose in every measured PSC and ECM 2.3 run above. A real slow-down points to a limiter such as Lennox's cutback. On a PSC, power falls while speed rises, which may sound like slowing down. One published table does list a drop: Rheem RHPN-HM4824, 1,120 rpm at 0.9 in and 1,006 rpm at 1.0 in, but its power still rises, so it may be a misprint ([p6](https://surpluscityliquidators.com/cdn/shop/files/RHPN-HM4824JC_-_SPEC_SHEET.pdf#page=6)).

## 4. Factory default taps

| Unit | Fan-only | Heating | Cooling | Fan-only airflow (published) |
|---|---|---|---|---|
| Trane S8X1 (CT-ECM) | Tap 1, "cannot be adjusted" | Tap 5 | Tap 7 | 526-707 cfm at 0.1 in, 34-297 or blank at 0.3 in, none listed from 0.5 in |
| Goodman GM9S92/96 (CT-ECM) | F01 | not recorded | marked per model | 705-1,019 cfm at 0.1 in, 279-485 at 0.8 in |
| Goodman GM9S80 (CT-ECM) | F01 likely (default confirmed only for GM9S92/96) | not recorded | F04 low stage, F05 high stage | 658-764 cfm at 0.1 in, 151-313 (or N/A) at 0.8 in |
| Carrier 59SC5A (CT-ECM) | Blue, same as heating | Blue | Black | 675-1,045 cfm at 0.1 in (sizes 026-08 to 080-16) |
| Carrier 59TN6C (CA-ECM) | Setting 1 | Comfort 2 | Setting 18 or 12 (high) | 320, 400 or 650 cfm by size, listed constant to 1.0 in |
| Lennox EL296UHV (CA-ECM) | 28% or 38% of cooling, minimum 250 cfm | DIP default | DIP default | - |
| Goodman GMS8 (PSC) | not recorded | Medium | High | - |

Sources: Trane [18-CE16D1, p52](https://elibrary.tranetechnologies.com/public/residential-hvac/Literature/Installation/18-CE16D1-1C-EN_05052021.pdf#page=52) and [22-1644, p11-12](https://elibrary.tranetechnologies.com/public/trane-history-b/Literature/Product%20Data/22-1644-1B-EN_05082020); Goodman [RS6612022R1, p8](https://mobile.goodmanmfg.com/mobileapp/stellent/pdf/infoPdf/Lit/RS6612022R1.pdf#page=8), [GM9S80, p7-11](https://gotductless.com/cdn/shop/files/GM9S80_GC9S80_specs.pdf#page=11), [GM9S96, p8](https://cdn.shopify.com/s/files/1/0794/3104/1346/files/GM9S96_GC9S96_Spec_Sheet.pdf#page=8), [GMS8, p8](https://www.rsandrews.com/documents/brands/SS-DGMS8.pdf#page=8); Carrier [59SC5A, p6](https://www.shareddocs.com/hvac/docs/1009/Public/04/59SC5A-14PD.pdf#page=6), [59TN6C, p52-53](https://www.shareddocs.com/hvac/docs/1009/Public/05/59TN6C-02SI.pdf#page=52); Lennox [EL296UHV, p5](https://www.lennox.com/dA/ff3b953800/1125.pdf#page=5).

The Trane installer's guide covers the PSC-suffix models; the 2020 airflow table covers the older PSAB suffix. The 2024 submittal for S8X1B040M2PSC agrees in form: tap 1 is 526 cfm at 0.1 in with nothing listed at 0.3 in or above.

## 5. How the inferred numbers were made

- **Straight-line extrapolation**: last two points of each curve, extended to 0 cfm. Used where the last point is under about 700 cfm, and loosely up to 1,000 cfm for the CT cooling taps. Above that the result is meaningless.
- **Trane tables are straight lines already** (equal steps between columns on most taps), so their low-flow values are the maker's fit, not test points. A real forward-curved blower probably reaches a somewhat higher pressure at zero flow than 75-120 Pa. This is the weakest number in the table.
- **Speed cap for ECMs**: the 10.75 in wheel measured 1.616 in at 1,170 rpm near zero flow. Pressure scales with speed squared, so 1,200 rpm gives 1.70 in (423 Pa), 1,320 rpm gives 2.06 in (512 Pa) and 1,400 rpm gives 2.31 in (576 Pa). The CT-ECM cooling-tap cap of about 500 Pa assumes a limit near 1,320 rpm, which was measured on an ECM 2.3, not on an X13.
- **CA-ECM cooling**: lower bound is the measured 461 Pa at 509 cfm; upper bound is the straight line through that curve's last two points (565 Pa).
- **CA-ECM fan-only**: lower bound is the measured 351 Pa at 413 cfm; upper bound is the speed cap.

## 6. Against the 200-300 Pa (PSC) and 400-500 Pa (ECM) estimate

- PSC: right at 300-600 cfm, low at shut-off for 2.5-3.5 ton units (300-350 Pa measured or inferred).
- ECM: holds only for constant-airflow motors and for constant-torque motors on a cooling tap. It is wrong for most constant-torque fan-only taps at 300-500 cfm: 30-75 Pa on Trane S8X1, 95-280 Pa on Goodman GM9S, 100-180 Pa on the smallest Carrier 59SC5A.
- About 40 Pa (0.16 in) with cooling beating fan-only fits a constant-torque motor on its fan-only tap with a few hundred cfm still flowing. Trane tap 1 gives 40 Pa at 400-560 cfm (published, interpolated). The fit to the test house is inferred; its model is not known.
- It does not fit a PSC at low flow: measured furnace taps gave about 200 Pa or more at 500 cfm, and the smallest published air-handler low tap about 125 Pa.
- Every curve here is far from shut-off at 40 Pa. Either several hundred cfm was escaping through leaks or gaps, or most of the blower's pressure was lost before the vent (return, filter, coil, ducts).

## 7. Not opened or not found

- **No measured curve for a production CT-ECM (X13 type) near shut-off.** This is the main gap.
- Lau, Revcor and Morrison wheel catalogues: not found. The Delhi catalogue did not download. The only fixed-rpm catalogue read (a generic [D Series sheet](https://cdn.shopify.com/s/files/1/0972/5538/files/D_Series_lit.pdf)) stops well above zero flow, so it was not used.
- LBNL-62344: LBNL link dead, eScholarship blocked the download. LBNL-61467 was read; it repeats the LBNL-58742 data.
- LBNL-54005 (register closing): eScholarship blocked the download.
- PG&E's own test report: not found; its results are Figs 31-34 of LBNL-58742. No SCE or Proctor blower curves found.
- CCHT/NRCan ECM report (Gusdorf 2003) and the CMHC summary: the links returned web pages, not PDFs.
- NREL 60146 and 60760: did not download. The Building America retrofit report was opened; it has field static pressures but no blower curves.
- Trane S9V2, S9X1 and TAM9 product data: the server returned an error page. The S9X1 numbers come from a submittal sheet.
- Goodman IOG-2030 (GM9S80 installation manual): did not download. GMVC tables were not collected; the AVPTC sheet lists target airflow only, with no static columns.
- Regal Endura Pro and Nidec limits: the Endura sheet did not download, and the Nidec SelecTech training deck gives no speed or pressure limit.
- DOE final-rule TSD chapters 3 and 5: not opened. Only preliminary Chapter 7 and Appendix 7-C were.
