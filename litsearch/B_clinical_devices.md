# Literature search B: clinical / commercial head implants and rechargeable implants (thermal data)

Date: 2026-10-11. Target to benchmark: skull-embedded unit, 23 mm diameter, 8 mm thick, 25 to 100 mW steady dissipation.
Target geometry for flux comparison: total surface about 14.1 cm2 (2 faces 8.3 cm2 + rim 5.8 cm2), so 25 to 100 mW means about 1.8 to 7.1 mW/cm2 averaged over the whole surface (3 to 12 mW/cm2 if only one face is counted).

Rules followed: numbers below were read from abstracts, open full texts (Europe PMC fullTextXML) or the FDA SSED text; nothing is filled from memory. Every DOI was resolved on api.crossref.org (all OK, list at the end). Two items with no DOI (Seese 1998, Okazaki 1997) are cited by PMID only.

## 1. Query log

PubMed E-utilities (esearch, db=pubmed), hit counts on 2026-10-11:

| # | Query | Hits |
|---|---|---|
| P1 | (responsive neurostimulation OR NeuroPace) AND (temperature OR thermal OR heating) | 91 (screened titles: all clinical/LITT/MRI, no device thermal data) |
| P2 | cochlear implant AND (temperature rise OR heating) AND (inductive OR receiver OR stimulator) | 13 (all MRI heating or unrelated) |
| P3 | auditory brainstem implant AND (temperature OR heating) | 13 (none relevant) |
| P4 | Neuralink AND (temperature OR thermal) | 0 |
| P5 | Stentrode AND (temperature OR thermal) | 0 |
| P6 | WIMAGINE AND (temperature OR thermal OR heating) | 1 (false hit, titanium mechanics) |
| P7 | (implantable pulse generator OR IPG) AND recharg* AND (temperature OR heating) | 4 (none relevant) |
| P8 | (spinal cord stimulator OR deep brain stimulation) AND rechargeable AND (temperature OR heat*) | 2 (none relevant) |
| P9 | transcutaneous energy transfer AND (temperature OR thermal) AND (in vivo OR animal OR sheep OR calf) | 15 |
| P10 | (retinal prosthesis OR retinal implant) AND (temperature OR heating) AND (measured OR in vivo) | 55 |
| P11 | implant AND skull AND (temperature rise) AND (power dissipation OR mW) | 1 (Mojarradi 2003) |
| P12 | ISO 14708 AND temperature | 4 |
| P13 | implant heating AND (2 degrees OR 2 °C) AND brain AND (in vivo) AND (mW) | 2 (none relevant) |
| P14 | BrainGate AND wireless AND (temperature OR thermal) | 0 |
| P15 | Precision Neuroscience OR Paradromics OR Blackrock wireless AND (temperature) | 385 (query too broad, OR precedence; titles screened, no device thermal paper) |
| P16 | Kim S[au] AND Normann RA[au] AND thermal | 2 |
| P17 | Davies CR[au] AND heat AND (tissue OR implant) | 6 |
| P18 | Piyathaisere[au] | 6 |
| P19 | Opie NL[au] AND heating | 4 |
| P20 | Mestais C[au] | 13 (no thermal paper besides TNSRE 2015) |
| P21 | Simeral JD[au] AND wireless | 3 |
| P22 | Borton DA[au] AND wireless AND (primate OR implantable) | 16 |
| P23 | W-HERBS OR (Matsushita K[au] AND wireless ECoG) | 5 |
| P24 | Wolf PD[au] AND thermal | 2 |
| P25 | (rechargeable OR recharging) AND (neurostimulator OR "spinal cord stimulator" OR "pulse generator") AND (burn OR skin temperature OR heat) | 4 (3 relevant: Chen 2013, Abraham 2016, Plourde 2017) |
| P26 | thermal AND (neural implant OR brain implant) AND (in vivo) AND (temperature rise) AND (sheep OR pig OR rat OR monkey OR primate) | 4 (none relevant) |
| P27 | transcutaneous energy transmission AND (goat OR sheep OR calf) AND temperature | 4 |
| P28 | implanted heater AND brain AND temperature AND in vivo | 0 |
| P29 | cochlear implant AND (thermal OR temperature) AND (receiver-stimulator OR electronics OR coil) AND safety | 6 (McIntosh 2008, simulation) |
| P30 | Nenadic Z[au] AND (thermal OR skull OR temperature) | 3 |
| P31 | skull implant AND thermal AND (brain-computer interface OR BCI) | 3 |
| P32 | Synchron[ad] OR (Oxley TJ[au] AND (implantable telemetry OR thermal)) | 28 (no thermal data) |
| P33 | Paradromics OR (Sahasrabuddhe K[au]) | 75 (no thermal data) |
| P34 | (fully implantable) AND (brain-computer interface OR neural recording) AND (temperature) AND (sheep OR swine OR pig OR primate) AND (thermal) | 4 |
| P35 | (retinal implant OR epiretinal OR subretinal) AND (temperature) AND (in vivo) AND (power) AND (rabbit OR dog OR cat OR pig) | 1 (Opie 2012) |
| P36 | Argus II AND (temperature OR thermal) | 10 (thermal cameras, MRI; none relevant) |
| P37 | (deep brain stimulation) AND (rechargeable) AND (temperature OR heating OR warm) | 0 |
| P38 | Abraham JP[au] AND (recharge OR neurostimulat*) | 2 |
| P39 | Charvet G[au] AND (thermal OR temperature OR heating) | 0 |

Europe PMC REST (search, TITLE_ABS fields):

| # | Query | Hits |
|---|---|---|
| E1 | "cochlear implant" AND ("temperature" OR "heating") AND ("inductive" OR "coil" OR "transcutaneous link" OR "receiver") | 7 (MRI + patents) |
| E2 | recharg* AND (temperature OR heating) AND (neurostimulator OR pulse generator OR spinal cord stimulat* OR deep brain stimulat*) | 0 |
| E3 | ("transcutaneous energy transfer" OR "TETS") AND (temperature OR thermal) AND (in vivo OR sheep OR calf OR animal) | 12 |
| E4 | retinal AND (heating OR temperature increase/rise) AND (implant OR prosthesis) AND (measured OR in vivo OR experimental) | 5 |
| E5 | (brain/neural/cortical/intracranial implant) AND (temperature rise/increase OR heating) AND (in vivo OR measured) | 2 (none relevant) |
| E6 | (WIMAGINE OR epidural wireless OR ECoG implant) AND (temperature OR thermal OR heating) | 1 (false hit) |
| E7 | ("Neuralink" OR "N1 implant") | 32 (ethics, news; no thermal data) |
| E8 | ("Stentrode" OR "endovascular brain-computer interface") | 32 (no thermal data) |
| E9 | (wireless AND intracortical) AND (temperature OR thermal) | 3 (none relevant) |
| E10 | ("responsive neurostimulation" OR "RNS System") AND (temperature OR thermal OR heating) | 40 (LITT with RNS in place; no device heating) |
| E11 | ("ISO 14708" OR "14708-3" OR "14708-1") | 11 (Whalen 2023 only thermal) |
| E12 | implant AND "power dissipation" AND temperature AND (brain/head/skull/cortex) AND (in vivo/measured/phantom) | 1 (Silay 2008, numerical) |
| E13 | implantable AND (wireless/inductive power, inductive link) AND "temperature rise" AND "in vivo" | 1 (FREE-D LVAD) |
| E14 | cochlear implant AND (thermal imaging OR thermography OR infrared) AND (skin OR temperature) | 753 (full-text match, top 15 screened) |
| E15 | TITLE:"thermal characteristics" AND TITLE:"cochlear implants" | 1 (Yigit 2022) |
| E16 | (headstage OR head-mounted) AND (temperature OR thermal) AND (skull/scalp/brain) AND wireless | 0 |
| E17 | (wirelessly powered OR wireless power) AND (brain/cortex/neural) AND (temperature increase/rise OR heating) AND (in vivo/rat/mice/monkey) | 1 (Montgomery 2015, mouse optogenetics) |

Full-text greps (Europe PMC fullTextXML, regex temperatur|thermal|heat|°C): PMC6712079 (Sauter-Starace 2019), PMC6090147 (Matsushita 2018), PMC8218873 (Simeral 2021), PMC9611940 (Karim 2022), PMC9404315 (Yigit 2022), PMC6914248 (Musk 2019), PMC9857731 (Mitchell 2023; no text served). Borton 2013 and Yin 2013 not served by Europe PMC.

Web search (4 queries): RNS SSED thermal; Neuralink N1 thermal; cochlear receiver self-heating; Paradromics / Precision Neuroscience thermal. Result: no published measured thermal data for Neuralink, Paradromics, Precision Neuroscience, Synchron, Blackrock wireless. Paradromics only has a company blog on design intent (not a publication).

FDA: SSED P100026 (NeuroPace RNS), accessdata.fda.gov/cdrh_docs/pdf10/P100026b.pdf, text extracted and grepped. Cochlear PMA and Medtronic recharge SSEDs not checked (time box; see Gaps).

Not accessible: Mestais 2015 full text (IEEE returned HTTP 418), Kim 2007 full text (closed). Only abstracts were used for those.

## 2. Candidate table

Rel. = relevance to the target (0 to 3). Quant. = usable as a quantitative experimental reference for the steady ΔT of the target.

| Item (Crossref-verified) | Setup | Device / size | Power | Measured ΔT (as read) | Sensor, in tissue? | Rel. | Quant.? Why |
|---|---|---|---|---|---|---|---|
| Kim, Tathireddy, Normann, Solzbacher 2007, IEEE TNSRE 15(4):493-501, doi:10.1109/TNSRE.2007.908429 | FEA + in vitro + in vivo, brain (abstract only) | Utah electrode array with IC (size not in abstract) | levels expected for the IC | Validated model slope 0.029 °C/mW (abstract); measured values not in abstract | in vivo brain, sensor type not read | 3 | Partly. Only head-located device with in vivo validated ΔT/P in this angle; but intracortical mm-scale chip, slope is model-derived. Needs full text for measured points. |
| Kim, Normann, Harrison, Solzbacher 2006, IEEE EMBS, doi:10.1109/IEMBS.2006.260307 | FEM + simple in vitro | UEA | n.r. | none in abstract | in vitro | 1 | No |
| Davies et al. 1994, ASAIO J 40(3):M514-517, doi:10.1097/00002480-199407000-00053 | Chronic heated disks in 11 calves, 7 weeks | heated disk (size n.r. in abstract) | 0.04, 0.06, 0.08 W/cm2 constant flux | Muscle heater surface, initial: 1.8 ± 0.5, 4.5 ± 0.2, 6.4 ± 0.6 °C; 7 weeks: 0.8, 2.8 ± 0.1, 3.7 ± 1.2 °C | sensors in heater assembly, in vivo muscle | 2 | Yes, as a flux to ΔT anchor in perfused soft tissue (lowest flux 40 mW/cm2 is about 6 to 20x the target flux). Not head, not bone. |
| Saidel, Davies, Liu, Harasaki 2001, Med Biol Eng Comput 39(1):126-133, doi:10.1007/BF02345276 | Same calf model, thermistor needles at several distances | heated disc | 0.04, 0.06, 0.08 W/cm2 | ΔT profiles vs distance (numbers not in abstract); perfusion fitted | thermistors, in vivo muscle and lung | 2 | Partly. Gives spatial decay + perfusion fit; numbers need full text. |
| Seese, Harasaki, Saidel, Davies 1998, Lab Invest 78(12):1553-62, PMID 9881955 (no DOI) | Calf muscle, 0.08 W/cm2, 2/4/7 weeks | heated disc | 0.08 W/cm2 | Initial interface 40 to 46 °C; necrosis above 45.3 ± 2.2 °C; capsule 41.8 ± 0.5 °C at 7 weeks | in vivo | 1 | No for ΔT (flux far above target); useful for damage threshold context. |
| Okazaki et al. 1997, ASAIO J 43(5):M585-8, PMID 9360112 (no DOI) | Calf, perfusion arrest tests | heated disks | 0.08 W/cm2 | qualitative (perfusion dominant) | in vivo | 1 | No |
| Piyathaisere et al. 2003, Ophthalmic Surg Lasers Imaging 34(2):114-120, doi:10.3928/1542-8877-20030301-07 | Dog eye in vivo, heater held in vitreous 2 h | heater probe 1.4 x 1.4 x 1.0 mm | 500 mW (protocol 2); 10 to 100 mW for 1 s contact (protocol 1) | +5 °C vitreous, +2 °C near retina (500 mW, 2 h) | in vivo | 2 | Partly. Head organ, real measured ΔT at known power, but convective vitreous, tiny source; not skull. |
| Opie, Burkitt, Meffin, Grayden 2012, IEEE TBME 59(2):339-345, doi:10.1109/TBME.2011.2171961 | Cat eye, cadaver + in vivo, multiple retinal thermocouple sites + FE model | 5 mm x 5 mm suprachoroidal heater | sweep; limit 135 mW (5.4 mW/mm2) for ΔT ≤ 2 °C | ΔT ≤ 2 °C at 135 mW (model validated on cadaver/in vivo) | in vivo + cadaver | 2 | Partly. Measured+validated ΔT(P) in the head, 25 mm2 source; ocular geometry, not skull. |
| Opie et al. 2010, IEEE EMBS, doi:10.1109/IEMBS.2010.5626670 | in vitro rig, feline eye model | n.r. | n.r. | none in abstract | in vitro | 1 | No |
| Mestais et al. 2015, IEEE TNSRE 23(1):10-21, doi:10.1109/TNSRE.2014.2333541 | WIMAGINE design paper (abstract only read) | skull-embedded ECoG implant | inductive 13.56 MHz, up to 100 mW | none in abstract (full text not accessible here) | n.r. | 2 | Unknown from this search; caller already holds the water-tank data. |
| Sauter-Starace et al. 2019, Front Neurosci 13:847, doi:10.3389/fnins.2019.00847 | WIMAGINE in 2 sheep, 10 months | WIMAGINE | n.r. | no device temperature data (full text grep: only room and rectal temperature) | in vivo | 1 | No |
| Benabid et al. 2019, Lancet Neurol 18(12):1112-1122, doi:10.1016/S1474-4422(19)30321-7 | WIMAGINE clinical | WIMAGINE | n.r. | not checked for thermal (not OA) | human | 1 | Not established |
| Matsushita et al. 2018, Front Neurosci 12:511, doi:10.3389/fnins.2018.00511 (W-HERBS) | Thermography of abdominal unit in still air (FLIR i7) | head units 5 mW AFE each; abdominal unit 55 mm dia x 22 mm | 400 mW during wireless charging | surface ≤ 38 °C (absolute, in air) | IR camera, NOT in tissue | 1 | No (air, abdominal unit). |
| Simeral et al. 2021, IEEE TBME 68(7):2313-2325, doi:10.1109/TBME.2021.3069119 | BrainGate wireless (external head-mounted transmitters) | external | n.r. | no thermal data (full text grep) | n/a | 0 | No |
| Borton et al. 2013, J Neural Eng 10(2):026010, doi:10.1088/1741-2560/10/2/026010 | Subcutaneous Ti-enclosed wireless implant, swine + NHP | Ti enclosure (size n.r. in abstract); Li-ion, inductive recharge 2 MHz | n.r. | "safe for over one year"; no ΔT in abstract | in vivo | 1 | No (no number read; full text not served). |
| Yin et al. 2013, IEEE TBCAS 7(2):115-128, doi:10.1109/TBCAS.2013.2255874 | Same Brown device, bench + swine/monkey | Ti + sapphire, 200 mAh, inductive 150 kHz | n.r. | no ΔT in abstract | n.r. | 1 | No |
| Musk & Neuralink 2019, JMIR 21(10):e16194, doi:10.2196/16194 | Neuralink platform paper | N1 precursor | n.r. | none (only mentions on-board temperature sensors) | n/a | 0 | No. No published N1 thermal data found. |
| Mitchell et al. 2023, JAMA Neurol 80(3):270, doi:10.1001/jamaneurol.2022.4847 (Stentrode) | Safety, 4 patients | Stentrode + chest telemetry unit | n.r. | none in abstract | n/a | 0 | No |
| Serrano-Amenos et al. 2020, IEEE EMBC 3066-3069, doi:10.1109/EMBC44109.2020.9175483 | FEM only, Ti skull unit on exterior skull | skull unit | budget 75 mW for ΔT 1 °C | simulated only | none | 2 | No (simulation), but the closest geometric analogue; good comparator for our model. |
| Serrano-Amenos et al. 2023, IEEE TNSRE 31:4029-4039, doi:10.1109/TNSRE.2023.3323916 | FEM + sensitivity | skull unit | 70 mW nominal (47 to 81 mW) for ΔT 1 °C | simulated only | none | 2 | No (simulation); comparator. |
| Serrano-Amenos et al. 2024, Ann Biomed Eng 52(8):2269-2281, doi:10.1007/s10439-024-03528-7 | FEM, chest wall unit | Ti CWU | 378 to 538 mW for ΔT 2 °C | simulated only | none | 1 | No |
| Mojarradi et al. 2003, IEEE TNSRE 11(1):38-42, doi:10.1109/TNSRE.2003.810431 | Design target | 100-electrode MEMS + CMOS | n.r. | design goal < 1 °C | none | 0 | No |
| Chen et al. 2013, Neuromodulation 16(5):436-442, doi:10.1111/ner.12044 | Rechargeable implant in 3 swine, 13 charging tests | custom rechargeable neurostimulator (size n.r.) | n.r. in abstract | implant-to-skin equilibrium temperature differences all < 2 °C (difference, not rise above baseline) | in vivo, implant + skin | 2 | Partly. Real in vivo recharge measurement, but abstract gives no power and no rise vs baseline. |
| Abraham & Plourde 2016, Neuromodulation 19(2):161-170, doi:10.1111/ner.12331 | Sheep, Medtronic Restore Ultra recharge, depths 0.6 and 2.1 cm | Restore Ultra IPG | n.r. in abstract | numbers not in abstract | implant surface + skin, in vivo | 2 | Partly, needs full text. |
| Plourde, Vallez, Nelson-Cheeseman, Abraham 2017, Neuromodulation 20(6):613-621, doi:10.1111/ner.12627 | Sheep, recharge, depths 0.7 to 2.15 cm; bench-measured component dissipation as model input | neuromodulation implant (Restore Ultra lineage; size n.r. in abstract) | bench-measured (values n.r. in abstract) | Max 41.8, 43.2, 41.8 °C = +3.1, +4.5, +3.1 °C above core (shallow/medium/deep); sims +3.2, +4.6, +2.5 °C | in vivo near implant | 3 | Yes, best recharge reference: in vivo ΔT with matched Pennes simulation; but trunk subcutis, recharge power (to read in full text) likely above 100 mW, not bone. |
| Lovik, Abraham, Sparrow 2011, Neuromodulation 14(6):501-511, doi:10.1111/j.1525-1403.2011.00396.x | Bench heat-transfer rates as inputs to bioheat model | Restore Ultra, Precision Plus, Eon Mini | measured heat rates (n.r.) | misalignment adds 0.5 to 5.3 °C (simulated) | surrogate, not tissue | 1 | No (temperatures are computed). |
| Smith et al. 2010, Int J Heat Mass Transfer 53(15-16):3292-3299, doi:10.1016/j.ijheatmasstransfer.2010.02.049; Lovik et al. 2009, IJHMT 52(15-16):3518-3524, doi:10.1016/j.ijheatmasstransfer.2009.03.010; Abraham et al. 2009, IEEE EMBC 7216-7219, doi:10.1109/iembs.2009.5335268 | Same bench + model approach | commercial IPGs | n.r. | abstracts not read (Elsevier abstracts not in Crossref) | surrogate | 1 | No |
| Dissanayake et al. 2010, Artif Organs 34(5):E160-7, doi:10.1111/j.1525-1594.2009.00992.x | TET secondary coil subcutaneous, 6 sheep, 4 weeks | coil 50 mm dia x 5 mm | 15 W to load (coil loss n.r.) | coil surface +3.4 ± 0.4 °C (SEM); +0.8 ± 0.1 °C at 20 mm | in vivo | 2 | Partly. Steady in vivo ΔT of a disc implant of similar aspect ratio; dissipated power unknown and trunk tissue. |
| Au, McCormick, Lever, Budgett 2020, Artif Organs 44(9):955-967, doi:10.1111/aor.13679 | Hermetic TET, sheep, continuous 10 W | receiving coil (size n.r. in abstract) | 10 W delivered | stable after 70 min; max implant surface 38.31 °C, skin 37.73 °C (absolute; baseline not in abstract) | sensors on coil surfaces, in vivo | 2 | Partly; needs baseline and loss power from full text. |
| Karim et al. 2022, Sensors 22(20):7775, doi:10.3390/s22207775 | Implanted resistive heater 6 to 8 mm under skin, live pig vs cadaver | coil-shaped heater | 55 to 700 W ON-pulse (pulsed) | live cooler than cadaver (no number in sentences read) | in vivo + cadaver | 1 | No (pulsed, very high power). Useful only to show perfusion effect. |
| Karim et al. 2025, Sensors 25(5):1311, doi:10.3390/s25051311 | TETS charging Li-ion, bench + 4 pigs | elliptical flexible coils | up to 2200 J/h in vivo | average ΔT 3 °C | in vivo | 1 | No (power dissipated not given, trunk). |
| Yigit et al. 2022, J Int Adv Otol 18(4):278-284, doi:10.5152/iao.2022.21620 | IR camera (Fluke TiS60), 39 children | Med-El Synchrony, Nucleus, HiRes 90K | n.r. | external processor top: off-mode medians 31.75 / 31.30 / 30.20 °C; skin below/around < 36 °C | IR on skin and external processor, not implant | 1 | No: measures the external processor, not the implanted receiver-stimulator. |
| Mens & van der Zwart 2003, Cochlear Implants Int 4(S1):57-58, doi:10.1179/cim.2003.4.supplement-1.57 | Skin flap heating in CI users (2-page abstract) | CI | n.r. | not read (no abstract online) | n.r. | 1 | Unknown; worth requesting. |
| McIntosh et al. 2008, Bioelectromagnetics 29(1):71-80, doi:10.1002/bem.20364 | Numerical, phone near CI | CI | external RF | 0.33 °C max (simulated) | none | 0 | No |
| Whalen & Fried 2023, J Neural Eng 20(4):046017, doi:10.1088/1741-2552/ace79a | Water bath, thermocouples, micro-coils | micro-coil | stimulation parameters | < 1 to 8.4 °C | water, not tissue | 0 | No (different object), only cites ISO 14708-1 2 °C limit. |
| FDA SSED P100026, NeuroPace RNS (approval 14 Nov 2013) | Bench verification table | RNS neurostimulator (skull ferrule) | single fault | "Temperature rise is less than or equal to 2°C limit during single fault conditions per EN 45502-1: 1997 17.1" | bench, no numbers | 2 | No: pass/fail only, no measured value, no power. |

n.r. = not reported in the part read.

## 3. Conclusion

No published source found in this angle gives a measured steady temperature rise, in tissue, for a skull-embedded, cm-scale electronic unit at a known dissipation of 25 to 100 mW. The commercial head devices (NeuroPace RNS, cochlear and auditory brainstem implants, WIMAGINE beyond the TNSRE water tank, Neuralink, Synchron, Paradromics, Precision, Blackrock/BrainGate wireless) publish either nothing thermal or only pass/fail statements. The RNS SSED reports a single-fault temperature rise ≤ 2 °C per EN 45502-1 17.1, with no number. The cochlear thermography study (Yigit 2022) images the external processor and skin, not the implant. The closest geometric analogue, the UC Irvine skull unit (Serrano-Amenos 2020, 2023: 70 to 75 mW for 1 °C), is simulation only, so it is a model-to-model comparator, not a reference.

Measured in vivo data that can serve as indirect, quantitative anchors:
1. Kim 2007 (brain, validated 0.029 °C/mW, mm-scale chip);
2. the Cleveland Clinic calf heater series (Davies 1994: ΔT 1.8 °C at 40 mW/cm2 initially, falling to 0.8 °C after 7 weeks through perfusion adaptation);
3. Opie 2012 and Piyathaisere 2003 for ocular head implants;
4. the St. Thomas sheep recharge studies (Plourde 2017: +3.1 to +4.5 °C during IPG recharge, matched by a Pennes model within 0.1 to 0.6 °C);
5. the sheep TET coils (Dissanayake 2010: +3.4 °C on a 50 x 5 mm coil).

None is in bone. Each would need full-text extraction of power and geometry before use. They are best used as validation of the bioheat model methodology (Pennes in perfused tissue reproducing in vivo ΔT), not as a direct benchmark of the target unit. The flux check matters too: at about 2 to 7 mW/cm2, the target flux is 6 to 20 times below the lowest calf heater flux. A linear reading of Davies 1994 then suggests a sub-degree rise, but that is an extrapolation, not a measurement.

Gaps to close (not done here):
- Full texts of Kim 2007, Plourde 2017, Abraham 2016, Chen 2013, Au 2020 and Mestais 2015 (power values, geometry, baseline).
- The SSEDs of the cochlear PMAs (for example P840024 Nucleus, P000025 HiRes 90K) and of Medtronic rechargeable IPGs.
- The Mens 2003 cochlear skin-flap abstract.

## 4. Crossref verification (api.crossref.org/works/<DOI>, all resolved OK on 2026-10-11)

10.1109/TNSRE.2007.908429; 10.1109/IEMBS.2006.260307; 10.1097/00002480-199407000-00053; 10.1007/BF02345276; 10.3928/1542-8877-20030301-07; 10.1109/TBME.2011.2171961; 10.1109/IEMBS.2010.5626670; 10.1109/TNSRE.2014.2333541; 10.3389/fnins.2019.00847; 10.1016/S1474-4422(19)30321-7; 10.1109/TBME.2021.3069119; 10.1088/1741-2560/10/2/026010; 10.1109/TBCAS.2013.2255874; 10.3389/fnins.2018.00511; 10.2196/16194; 10.1001/jamaneurol.2022.4847; 10.1109/EMBC44109.2020.9175483; 10.1109/TNSRE.2023.3323916; 10.1007/s10439-024-03528-7; 10.1109/TNSRE.2003.810431; 10.1111/ner.12044; 10.1111/ner.12331; 10.1111/ner.12627; 10.1111/j.1525-1403.2011.00396.x; 10.1016/j.ijheatmasstransfer.2010.02.049; 10.1016/j.ijheatmasstransfer.2009.03.010; 10.1109/iembs.2009.5335268; 10.1111/j.1525-1594.2009.00992.x; 10.1111/aor.13679; 10.3390/s22207775; 10.3390/s25051311; 10.5152/iao.2022.21620; 10.1179/cim.2003.4.supplement-1.57; 10.1002/bem.20364; 10.1088/1741-2552/ace79a.
No DOI (PubMed metadata): Seese 1998 PMID 9881955; Okazaki 1997 PMID 9360112.
