# Literature search A: peer-reviewed in vivo / ex vivo measurements of temperature rise caused by cranial or brain implants with electronics

Search date: 11/10/2026. Scope: published, peer-reviewed MEASURED temperature rise in tissue (or on the device surface in tissue) caused by a cranial / head-mounted / skull-embedded / subdural or epidural / intracortical implant carrying electronics, in particular during wireless or inductive powering or charging; plus any brain implant with on-board electronics for which temperature vs dissipated power was measured in vivo (any species, including human intraoperative).

Baseline already known before this search: Kim et al. 2007 (Utah array + heater, agarose and cat cortex, IR camera) and Mestais et al. 2015 (WIMAGINE, water tank only).

## 1. Method

* PubMed E-utilities `esearch` (retmax 200) then `esummary` (titles) and `efetch` (abstracts) for every hit that passed title screening.
* Europe PMC REST `search` (pageSize 60 to 100), which also matches the full text of open-access papers; full text of retained papers read through Europe PMC `fullTextXML` (OA) or NCBI `efetch db=pmc` (NIH author manuscripts). Numbers below are only those read in these texts; figure values were not digitised.
* Every retained reference checked against `api.crossref.org/works/<DOI>` on 11/10/2026 (raw output in `A_crossref_check.txt`, 37/37 DOIs resolved, metadata in the table taken from Crossref).
* Nothing downloaded or executed apart from API calls.

Screening volume: about 240 unique PubMed records (title screen), about 200 Europe PMC records (title screen; conference abstract books, reviews and MRI-RF-heating-of-leads papers excluded), 60 abstracts read, 22 full texts searched for temperature statements.

Notes on hit counts. PubMed hit counts are small because all terms were restricted to [tiab]; the bulk of the 169 records of P1 to P19 are off-topic (hypothermia physiology, MRI lead heating, body-temperature telemetry). Exact-title queries P33, P35 to P39 returned 0 because PubMed phrase search breaks on commas or long phrases; those papers were then found by Europe PMC TITLE: search (not logged as separate rows, all are listed in the candidate table).

## 2. Query log

| # | Database | Exact query | Date | Hits |
|---|---|---|---|---|
| P1 | PubMed | `(brain[tiab] OR cortical[tiab] OR cortex[tiab]) AND (implant*[tiab]) AND ("temperature rise"[tiab] OR "temperature increase"[tiab]) AND (in vivo[tiab])` | 2026-10-11 | 19 |
| P2 | PubMed | `("brain-computer interface"[tiab] OR "brain-machine interface"[tiab] OR "neural interface"[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heating[tiab]) AND (wireless[tiab] OR inductive[tiab])` | 2026-10-11 | 15 |
| P3 | PubMed | `("neural implant"[tiab] OR "neural implants"[tiab] OR "brain implant"[tiab]) AND ("temperature rise"[tiab] OR heating[tiab] OR thermal[tiab]) AND (measured[tiab] OR measurement*[tiab] OR in vivo[tiab])` | 2026-10-11 | 8 |
| P4 | PubMed | `(intracortical[tiab] OR "Utah array"[tiab] OR "microelectrode array"[tiab]) AND (heating[tiab] OR "temperature rise"[tiab] OR thermal[tiab]) AND (power[tiab]) AND (in vivo[tiab] OR cat[tiab] OR rat[tiab] OR primate[tiab])` | 2026-10-11 | 2 |
| P5 | PubMed | `(ECoG[tiab] OR electrocorticograph*[tiab] OR epidural[tiab] OR subdural[tiab]) AND (implant*[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heating[tiab]) AND (wireless[tiab] OR "power transfer"[tiab] OR telemetry[tiab] OR inductive[tiab])` | 2026-10-11 | 4 |
| P6 | PubMed | `(skull[tiab] OR cranial[tiab] OR craniotomy[tiab] OR craniectomy[tiab] OR head-mounted[tiab]) AND (implant*[tiab] OR device[tiab]) AND ("temperature rise"[tiab] OR "temperature increase"[tiab] OR heating[tiab]) AND (wireless[tiab] OR inductive[tiab] OR charging[tiab])` | 2026-10-11 | 2 |
| P7 | PubMed | `(brain[tiab] OR cortex[tiab] OR neural[tiab]) AND (implant*[tiab]) AND (thermography[tiab] OR "infrared camera"[tiab] OR thermocouple*[tiab] OR thermistor*[tiab]) AND (in vivo[tiab] OR animal[tiab])` | 2026-10-11 | 24 |
| P8 | PubMed | `(wireless[tiab] OR inductive[tiab] OR "power transfer"[tiab]) AND (neural[tiab] OR brain[tiab] OR cortical[tiab]) AND (implant*[tiab]) AND (temperature[tiab]) AND (sheep[tiab] OR pig[tiab] OR swine[tiab] OR porcine[tiab] OR ovine[tiab] OR primate*[tiab] OR monkey*[tiab] OR macaque*[tiab])` | 2026-10-11 | 2 |
| P9 | PubMed | `(wireless[tiab] OR inductive[tiab] OR "power transfer"[tiab]) AND (neural[tiab] OR brain[tiab] OR cortical[tiab]) AND (implant*[tiab]) AND (temperature[tiab] OR heating[tiab]) AND (rat[tiab] OR rats[tiab] OR mouse[tiab] OR mice[tiab] OR rodent*[tiab])` | 2026-10-11 | 14 |
| P10 | PubMed | `("tissue heating"[tiab] OR "temperature rise"[tiab] OR "thermal safety"[tiab]) AND (implant*[tiab]) AND (brain[tiab] OR cortex[tiab] OR neural[tiab]) AND ("mW"[tiab] OR power[tiab])` | 2026-10-11 | 19 |
| P11 | PubMed | `(brain[tiab] OR cortical[tiab] OR neural[tiab]) AND (implant*[tiab]) AND ("wireless power"[tiab] OR "wireless charging"[tiab] OR "inductive charging"[tiab] OR "inductive powering"[tiab] OR "inductive link"[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heat*[tiab])` | 2026-10-11 | 19 |
| P12 | PubMed | `(cortex[tiab] OR brain[tiab]) AND (heater[tiab] OR "heat source"[tiab] OR "power dissipation"[tiab]) AND (implant*[tiab] OR array[tiab] OR chip[tiab]) AND (temperature[tiab])` | 2026-10-11 | 8 |
| P13 | PubMed | `("deep brain stimulation"[tiab] OR "responsive neurostimulation"[tiab] OR "cranial neurostimulator"[tiab]) AND (temperature[tiab] OR heating[tiab]) AND (recharg*[tiab] OR charging[tiab] OR inductive[tiab])` | 2026-10-11 | 1 |
| P14 | PubMed | `(neural[tiab] OR brain[tiab]) AND ("implantable"[tiab]) AND ("temperature"[tiab]) AND ("in vivo"[tiab]) AND ("wireless"[tiab]) AND ("measured"[tiab] OR "measurement"[tiab])` | 2026-10-11 | 2 |
| P15 | PubMed | `(optogenetic*[tiab]) AND (wireless[tiab]) AND (implant*[tiab]) AND ("temperature"[tiab]) AND (in vivo[tiab]) AND (brain[tiab])` | 2026-10-11 | 0 |
| P16 | PubMed | `(ultrasound[tiab] OR ultrasonic[tiab] OR magnetoelectric[tiab]) AND (neural[tiab] OR brain[tiab]) AND (implant*[tiab]) AND (wireless[tiab]) AND (temperature[tiab] OR heating[tiab]) AND (in vivo[tiab])` | 2026-10-11 | 0 |
| P17 | PubMed | `(brain[tiab] OR cortex[tiab] OR cortical[tiab] OR intracortical[tiab]) AND (implant*[tiab]) AND (temperature[tiab] OR heating[tiab]) AND (wireless[tiab] OR inductive[tiab] OR telemetry[tiab])` | 2026-10-11 | 66 |
| P18 | PubMed | `("neural recording"[tiab] OR "neural stimulation"[tiab] OR neurostimulat*[tiab]) AND (implant*[tiab]) AND ("temperature rise"[tiab] OR "temperature increase"[tiab] OR "tissue heating"[tiab])` | 2026-10-11 | 18 |
| P19 | PubMed | `(brain[tiab] OR cortex[tiab]) AND (chip[tiab] OR "integrated circuit"[tiab] OR electronics[tiab] OR ASIC[tiab]) AND (implant*[tiab]) AND ("temperature"[tiab]) AND ("in vivo"[tiab] OR rat[tiab] OR sheep[tiab] OR primate[tiab] OR pig[tiab])` | 2026-10-11 | 9 |
| P20 | PubMed | `(W-HERBS[tiab] OR "fully implantable wireless ECoG"[tiab] OR "implantable wireless ECoG"[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heat*[tiab])` | 2026-10-11 | 0 |
| P21 | PubMed | `("wireless neurosensor"[ti] OR "wireless neural recording"[tiab]) AND (primate*[tiab] OR monkey*[tiab] OR swine[tiab] OR pig*[tiab]) AND (temperature[tiab] OR heat*[tiab] OR thermal[tiab])` | 2026-10-11 | 0 |
| P22 | PubMed | `(battery-free[tiab] OR "fully implantable"[tiab]) AND (optogenetic*[tiab] OR optoelectronic*[tiab] OR photometry[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heating[tiab]) AND (brain[tiab] OR mice[tiab] OR mouse[tiab])` | 2026-10-11 | 4 |
| P23 | PubMed | `("infrared camera"[tiab] OR "thermal camera"[tiab] OR "thermal imaging"[tiab] OR thermography[tiab]) AND (implant*[tiab]) AND (wireless[tiab] OR inductive[tiab]) AND (head[tiab] OR brain[tiab] OR skull[tiab] OR mice[tiab] OR rat[tiab])` | 2026-10-11 | 1 |
| P24 | PubMed | `(cortex[tiab] OR brain[tiab] OR cortical[tiab]) AND ("temperature"[tiab]) AND ("per mW"[tiab] OR "°C/mW"[tiab] OR "C/mW"[tiab] OR "K/mW"[tiab])` | 2026-10-11 | 4 |
| P25 | PubMed | `(implant*[tiab]) AND ("temperature rise"[tiab] OR "temperature increase"[tiab] OR "temperature elevation"[tiab]) AND (dura[tiab] OR "cortical surface"[tiab] OR epidural[tiab] OR subdural[tiab] OR craniotomy[tiab] OR craniectomy[tiab])` | 2026-10-11 | 6 |
| P26 | PubMed | `("brain-computer interface"[tiab] OR "brain-machine interface"[tiab]) AND (sheep[tiab] OR ovine[tiab] OR swine[tiab] OR pig[tiab] OR porcine[tiab] OR macaque*[tiab] OR "non-human primate"[tiab]) AND (wireless[tiab]) AND (implant*[tiab])` | 2026-10-11 | 11 |
| P27 | PubMed | `(ultrasonic[tiab] OR ultrasound[tiab] OR magnetoelectric[tiab]) AND ("neural dust"[tiab] OR mote*[tiab] OR "millimeter-sized"[tiab] OR "mm-sized"[tiab] OR miniature[tiab]) AND (implant*[tiab]) AND (temperature[tiab] OR heating[tiab] OR thermal[tiab])` | 2026-10-11 | 10 |
| P28 | PubMed | `(Seese TM[au] OR Wolf PD[au]) AND (heat*[tiab] OR thermal[tiab] OR temperature[tiab])` | 2026-10-11 | 10 |
| P29 | PubMed | `(Kim S[au] AND Normann RA[au]) AND (thermal[tiab] OR temperature[tiab] OR heat*[tiab])` | 2026-10-11 | 2 |
| P30 | PubMed | `("deep brain stimulation"[tiab] OR "neurostimulator"[tiab] OR "pulse generator"[tiab]) AND ("cranial"[tiab] OR "skull"[tiab]) AND (temperature[tiab] OR heating[tiab])` | 2026-10-11 | 16 |
| P31 | PubMed | `(cochlear implant*[tiab]) AND (temperature[tiab] OR heating[tiab] OR thermal[tiab]) AND (receiver[tiab] OR stimulator[tiab] OR "power dissipation"[tiab] OR inductive[tiab]) AND (measured[tiab] OR in vivo[tiab] OR cadaver*[tiab])` | 2026-10-11 | 3 |
| P32 | PubMed | `(retinal prosthes*[tiab] OR "retinal implant"[tiab] OR "visual prosthes*"[tiab]) AND (heating[tiab] OR "temperature rise"[tiab] OR "temperature increase"[tiab]) AND (in vivo[tiab] OR dog[tiab] OR cat[tiab] OR rabbit[tiab])` | 2026-10-11 | 4 |
| P33 | PubMed | `"Wireless neurosensor for full-spectrum electrophysiology recordings during free behavior"[ti]` | 2026-10-11 | 0 |
| P34 | PubMed | `Matsushita K[au] AND (wireless[tiab] OR implantable[tiab]) AND (ECoG[tiab] OR electrocorticogra*[tiab])` | 2026-10-11 | 6 |
| P35 | PubMed | `"Flexible near-field wireless optoelectronics as subdermal implants for broad applications in optogenetics"[ti]` | 2026-10-11 | 0 |
| P36 | PubMed | `"Fully implantable optoelectronic systems for battery-free, multimodal operation in neuroscience research"[ti]` | 2026-10-11 | 0 |
| P37 | PubMed | `"Wireless, battery-free subdermally implantable photometry systems for chronic recording of neural dynamics"[ti]` | 2026-10-11 | 0 |
| P38 | PubMed | `"minimally invasive 64-channel wireless"[tiab]` | 2026-10-11 | 0 |
| P39 | PubMed | `"Wireless multichannel neural recording with a 128-Mbps UWB transmitter"[ti]` | 2026-10-11 | 0 |
| P40 | PubMed | `(neurograin*[tiab] OR "wireless microscale neural sensors"[tiab])` | 2026-10-11 | 2 |
| P41 | PubMed | `("thermal and optical characterization of micro-LED probes"[ti]) OR (McAlinden N[au] AND temperature[tiab])` | 2026-10-11 | 3 |
| P42 | PubMed | `(head-mounted[tiab] OR headstage[tiab] OR "head stage"[tiab]) AND (temperature[tiab] OR heating[tiab] OR thermal[tiab]) AND (wireless[tiab]) AND (rat[tiab] OR mice[tiab] OR mouse[tiab] OR monkey[tiab]) AND (measured[tiab] OR camera[tiab] OR thermocouple[tiab])` | 2026-10-11 | 0 |
| P43 | PubMed | `("electrocorticography"[tiab] OR ECoG[tiab]) AND (implant*[tiab]) AND (temperature[tiab]) AND (inductive[tiab] OR "wireless power"[tiab] OR charging[tiab] OR recharg*[tiab])` | 2026-10-11 | 0 |
| P44 | PubMed | `("cortical implant"[tiab] OR "cortical implants"[tiab] OR "brain implant"[tiab] OR "brain implants"[tiab]) AND (temperature[tiab] OR thermal[tiab] OR heat*[tiab]) AND (pig[tiab] OR swine[tiab] OR sheep[tiab] OR macaque[tiab] OR monkey[tiab] OR cat[tiab] OR dog[tiab] OR human[tiab] OR patient*[tiab]) AND (measured[tiab] OR measurement*[tiab])` | 2026-10-11 | 1 |
| E45 | Europe PMC | `"skull unit" AND "temperature" AND "in vivo"` | 2026-10-11 | 3 |
| E46 | Europe PMC | `"brain-computer interface" AND "wireless charging" AND "temperature rise"` | 2026-10-11 | 1 |
| E47 | Europe PMC | `"fully implantable" AND ("brain-computer interface" OR "brain-machine interface") AND "temperature rise" AND "in vivo" AND "mW"` | 2026-10-11 | 7 |
| E48 | Europe PMC | `("ECoG" OR "electrocorticography") AND "fully implanted" AND "temperature" AND ("sheep" OR "pig" OR "swine" OR "monkey" OR "macaque") AND "wireless"` | 2026-10-11 | 14 |
| E49 | Europe PMC | `"inductive charging" AND ("brain" OR "cortical" OR "cranial") AND "implant" AND "temperature rise"` | 2026-10-11 | 6 |
| E50 | Europe PMC | `"thermocouple" AND ("subdural" OR "epidural") AND "implant" AND "wireless" AND "temperature rise"` | 2026-10-11 | 4 |
| E51 | Europe PMC | `"infrared camera" AND "neural implant" AND "in vivo" AND "temperature"` | 2026-10-11 | 1 |
| E52 | Europe PMC | `"craniectomy" AND "implant" AND "wireless" AND "temperature rise"` | 2026-10-11 | 2 |
| E53 | Europe PMC | `("cranial implant" OR "skull-mounted" OR "skull mounted") AND "wireless" AND "temperature rise" AND "in vivo"` | 2026-10-11 | 2 |
| E54 | Europe PMC | `"brain implant" AND "temperature increase" AND "power dissipation" AND "in vivo"` | 2026-10-11 | 1 |
| E55 | Europe PMC | `("Utah array" OR "intracortical") AND "wireless" AND "temperature" AND "mW" AND ("monkey" OR "macaque" OR "swine" OR "pig")` | 2026-10-11 | 55 |
| E56 | Europe PMC | `"neural interface" AND "wireless power" AND "thermal camera" AND ("rat" OR "mouse" OR "mice")` | 2026-10-11 | 5 |
| E57 | Europe PMC | `"brain temperature" AND "implant" AND ("inductive" OR "wireless power") AND ("rat" OR "mice" OR "sheep" OR "pig" OR "monkey") AND "temperature rise"` | 2026-10-11 | 5 |
| E58 | Europe PMC | `"thermocouple" AND ("dura" OR "cortical surface") AND "implant" AND ("wireless" OR "inductive") AND "°C"` | 2026-10-11 | 32 |
| E59 | Europe PMC | `("intraoperative" OR "patient") AND "temperature" AND ("brain-computer interface" OR "neural implant") AND "wireless" AND "temperature rise" AND "measured"` | 2026-10-11 | 10 |
| E60 | Europe PMC | `"wireless charging" AND "implant" AND ("skull" OR "head") AND ("rat" OR "mice" OR "mouse") AND "temperature" AND "infrared"` | 2026-10-11 | 16 |
| E61 | Europe PMC | `("cortical implant" OR "brain implant" OR "neural implant") AND "power dissipation" AND "in vivo" AND ("thermistor" OR "thermocouple" OR "fiber optic" OR "infrared")` | 2026-10-11 | 5 |
Additional Europe PMC title lookups (TITLE:"...") were run on 11/10/2026 for: Yin 2014 Neuron, Shin 2017 Neuron, Burton 2020 PNAS, Freeman 2017, Singer 2020, Kim 2013 Science, Park 2015 NBT, CorTec Brain Interchange, and `TITLE:"thermal" AND TITLE:"implant" AND (TITLE:"brain" OR ...)` (1 hit: Serrano-Amenos 2020 EMBC, simulation).

## 3. Screened candidates

Relevance scale: 3 = cranial/brain implant with electronics, measured ΔT in or on tissue in vivo with known power (directly usable as validation); 2 = measured in vivo or ex vivo on head/brain but power, geometry or numbers incomplete, or heat source is not an electronics package; 1 = measured only in air / water / phantom, or not on the head; 0 = simulation only or no thermal data. "Reproducible" = enough geometry + power + ΔT + sensor position in the text read to rebuild a Pennes model.

### 3a. Cranial / brain implants with electronics (core question)

| Reference (Crossref-verified) | DOI | What was measured, setup, species, sensor | Numbers actually read | Rel. | Reproducible |
|---|---|---|---|---|---|
| Kim S. et al., IEEE TNSRE 15:493-501, 2007 | 10.1109/TNSRE.2007.908429 | Utah array with heater, FEA + in vitro + in vivo (cat cortex) | abstract: validated model slope 0.029 °C/mW over expected power levels (the 0.067/0.050 K/mW figures are from the full text, not re-read here) | 3 | yes |
| Borton D.A. et al., J Neural Eng 10:026010, 2013 | 10.1088/1741-2560/10/2/026010 | 100-ch Utah array + Ti/sapphire skull-embedded unit (swine: between cancellous bone and outer table; macaque: on outer table, partly in PMMA), 2 MHz inductive charging | 1 W into charger, 780 mW absorbed by Ti case; in AIR thermocouple on case ΔT ≈ 35 °C; tissue ΔT ≈ 7 °C is COMSOL only; in vivo "we observed an increase in skin temperature above the device", "skin temperature may only increase by 2 °C" (no measured value, no sensor, no time course); charging done with active cooling (wet gauze, chilled water) | 2 | no |
| Yin M. et al., IEEE TBioCAS 7:115-128, 2013 | 10.1109/TBCAS.2013.2255874 | same Brown device family; charging heat discussed | 2 MHz carrier caused eddy heating of Ti; at about 150 kHz "only a few degree C in room air"; no in vivo value | 1 | no |
| Yin M. et al., Neuron 84:1170-1182, 2014 | 10.1016/j.neuron.2014.11.010 | head-mounted wireless neurosensor, NHP | abstract has no thermal data (full text not accessible) | 0 | no |
| Rizk M. et al., J Neural Eng 6:026002, 2009 | 10.1088/1741-2560/6/2/026002 | fully implantable 96-ch system (headstage on skull + ICCM) | power densities estimated (32 mW/cm² headstage); 6-ch thermistor system "designed" for future studies; no measured ΔT | 0 | no |
| Mojarradi M. et al., IEEE TNSRE 11:38-42, 2003 | 10.1109/TNSRE.2003.810431 | design target only | "< 1 °C" design constraint, no measurement | 0 | no |
| Mestais C.S. et al., IEEE TNSRE 23:10-21, 2015 | 10.1109/TNSRE.2014.2333541 | WIMAGINE, water tank (from prior survey) | prior survey: 350 mW, ≈1 °C (Ti), 0.3 °C (array) | 1 | partly |
| Sauter-Starace F. et al., Front Neurosci 13:847, 2019 | 10.3389/fnins.2019.00847 | WIMAGINE in sheep, long term | no thermal data (prior survey) | 0 | no |
| Matsushita K. et al., Front Neurosci 12:511, 2018 | 10.3389/fnins.2018.00511 | W-HERBS (ECoG; head unit + abdominal unit) | thermography of the abdominal unit in still air only: surface < 38 °C | 1 | no |
| Jung T. et al., Nat Electron 8:1272-1288, 2025 (BISC) | 10.1038/s41928-025-01509-9 | subdural thin-film BCI | < 64 mW total, compared with 0.5 mW/mm² guideline; no ΔT measurement found in author manuscript | 0 | no |
| Zaer H. et al., Front Hum Neurosci 15:618626, 2021 | 10.3389/fnhum.2021.618626 | Göttingen minipig, intracortical 64-ch probe; battery capsule with wireless charging in SUBCUTANEOUS NECK pocket (not cranial); internal sensor telemetry | gelatin phantom: core max 44 °C; in vivo 3 months post-implant, full operation: core 48 °C, shell "estimated" ≈38 °C (shell 8 ± 2 to 10 °C below core from bench IR, not measured in vivo) | 2 | no (no tissue ΔT, no power) |
| Su Y. et al., Sensors 16:1582, 2016 | 10.3390/s16101582 | 32-ch bidirectional BMI | "+1.4 °C" is quoted from another study (ultrasonic WPT across 10 mm pig skin, 250 mW), not measured here | 0 | no |
| Wang C.-W. et al. (as listed by Crossref), IEEE TNSRE 25:1663-1673, 2017 | 10.1109/TNSRE.2016.2634584 | polyimide probe with Au RTD, rat retina and deep brain, in vivo, during electrical stimulation | max ΔT 1.2 °C (retina), 1 °C (deep brain) at the higher stimulation current | 2 | partly |
| Chen J. et al., IEEE TBME 44:770-774, 1997 | 10.1109/10.605437 | Si probe with integrated polysilicon micro-heater, guinea pig cortex, in vivo | 4.4 °C/mW in still water, 2.2 °C/mW in cortex; 6 mW for 2 min gives 50 °C (lesion) | 2 | partly (30 μm point source) |
| Kim C.Y. et al., Nat Commun 12:535, 2021 | 10.1038/s41467-020-20803-y | soft rechargeable optogenetic implant mounted on rat skull, wireless charging helmet; thermal test on EXPLANTED rat brain slice on 36.5 °C hot plate, IR camera | max ΔT ≈ 1.1 °C (μ-ILED 40 Hz, 10 ms); phantom brain during charging < 0.1 °C; device IR during charging measured in air | 2 | no |
| Yoo et al., Microsyst Nanoeng 12:332, 2026 | 10.1038/s41378-026-01439-2 | head-mounted battery-free RF (2.45 GHz, 4 W transmitter) neurostimulator, freely behaving mice (n = 4), IR scalp thermography | mean scalp ΔT ≈ 0.03 °C over 10 min | 2 | no (far-field RF, no dissipated power) |
| Kwon K.Y. et al., Front Syst Neurosci 9:69, 2015 | 10.3389/fnsys.2015.00069 | wirelessly powered Utah-type optrode array, rat V1, thermocouple at cortex near implant, in vivo | ΔT ≈ 0.1 to 0.4 °C ("preliminary"), 3.2 V, 100 ms, 2 Hz; in air > 10 °C | 2 | no |
| Wu et al., Nat Neurosci 29:234-245, 2025 (Crossref year; PubMed 2026) | 10.1038/s41593-025-02127-6 | skull-mounted μ-ILED array (transcranial optogenetics, mice); thin-film thermistors glued on μ-ILED, skull and brain; in vivo vs ex vivo not stated in the sentences read | simulated max ΔT 0.24 °C skull, 0.04 °C brain surface; thermistor data "consistent" | 2 | partly |
| Greer et al., Nat Commun 17:878, 2026 | 10.1038/s41467-025-68191-5 | cortical-surface μLED array, mice; IR of device + model; brain ΔT model only | 3x3 at 3 mA: ≈2 °C brain surface (MODEL) | 1 | no |
| Montgomery K.L. et al., Nat Methods 12:969-974, 2015 | 10.1038/nmeth.3536 | wireless (resonant cavity) μLED, mouse deep brain, fibre-optic probe in vivo | < 1 °C at 20 mW/mm²; whole mouse ≈0.5 °C from RF (IR camera) | 2 | no (mm-scale LED) |
| Shin G. et al., Neuron 93:509-521, 2017 | 10.1016/j.neuron.2016.12.031 | NFC subdermal head implant, mice; IR in AIR + hydrogel Pt sensor | ≈0.1 °C (hydrogel, 10 mW/mm², 20 % duty); device body no measurable change in air | 1 | no |
| Kim T.-I. et al., Science 340:211-216, 2013 | 10.1126/science.1232437 | injectable μ-ILED with Pt sensor; explanted brain IR + in vivo sensor | explanted brain: 37.17 to 37.46 °C time-averaged (3 to 20 Hz, 17.7 mW/mm²) | 1 | no |
| Park S.I. et al., Nat Biotechnol 33:1280-1286, 2015 | 10.1038/nbt.3415 | stretchable implant (spinal/peripheral), IR on anaesthetised mouse | "no detectable temperature changes" at 10 mW/mm² | 1 | no |
| Scharf R. et al., Sci Rep 6:28381, 2016 | 10.1038/srep28381 | Si μLED probe; IR in AIR + COMSOL for brain | ≈0.5 °C average (model) | 0 | no |
| Khan W. et al., Microsyst Nanoeng 5:23, 2019 | 10.1038/s41378-019-0061-6 | inductively powered mm-scale μLED stimulator, rat V1 | abstract: "< 1 °C" operational rise (setup not read) | 1 | no |
| Pedigoni Bulisani et al., Sensors 26:954, 2026 | 10.3390/s26030954 | battery-free RFID neural sensor/stimulator, rats | "maximum operating temperature of 28 °C" (abstract; context not read) | 1 | no |
| Greene et al., Plast Reconstr Surg 153:568e, 2023 | 10.1097/PRS.0000000000010676 | wirelessly recharged implant, rat, nerve stimulation (not cranial) | "no harmful heat" by external thermography + internal sensor; no number in abstract | 1 | no |
| Vöröslakos M. et al., Bioelectromagnetics 45:139-155, 2023 | 10.1002/bem.22489 | PASSIVE metal implants in rodent brain under 950 MHz RF, optical thermometry | "greater than tenfold increase in brain temperature in the vicinity of the implant" (abstract wording) | 1 (passive conductor, not electronics) | no |
| Rouse A.G. et al., J Neural Eng 8:036018, 2011; Zippo A.G. et al., Front Syst Neurosci 9:73, 2015; Su 2016; Rajangam 2016 (10.1371/journal.pone.0165773, not Crossref-checked: no thermal data) | see left | wireless BMI in sheep / rat / NHP | no thermal data in abstracts | 0 | no |
| Serrano-Amenos C. et al., IEEE TNSRE 31:4029-4039, 2023 and EMBC 2020 | 10.1109/TNSRE.2023.3323916 ; 10.1109/EMBC44109.2020.9175483 | skull unit, FEM only | 70 mW nominal budget (47 to 81 mW) for 1 °C | 0 | n/a |
| Ibrahim T.S. et al., Ann Biomed Eng 35:825-834, 2007 | 10.1007/s10439-007-9264-3 | head model, FDTD + bioheat | 3.34 °C (1 chip) / 7.72 °C (8 chips) for 10 mW per chip (simulation) | 0 | n/a |

### 3b. Close analogues outside the head (kept for context)

| Reference | DOI | Measurement | Numbers read | Rel. |
|---|---|---|---|---|
| Opie N.L. et al., IEEE TBME 59:339-345, 2012 | 10.1109/TBME.2011.2171961 | 5 x 5 mm suprachoroidal heater, cat eye, cadaver + in vivo, multiple retinal sites | ≤ 135 mW (5.4 mW/mm²) keeps retina < 2 °C | 2 (eye) |
| Podgorski K. & Ranganathan G., J Neurophysiol 116:1012-1023, 2016 | 10.1152/jn.00275.2016 | mouse cortex under cranial window, laser heating, thermocouple | (prior survey) | 2 (optical source) |
| Burton A. et al., PNAS 117:2835-2845, 2020; Singer A. et al., Neuron 107:631-643, 2020 | 10.1073/pnas.1920073117 ; 10.1016/j.neuron.2020.05.019 | Burton: full text not retrievable; Singer: ME film temperature "no increase" after 5 min (preliminary) | none usable | 1 |

## 4. Conclusion

What exists. Across 61 logged queries (44 PubMed, 17 Europe PMC full text) and about 440 screened records, Kim et al. 2007 is still the only peer-reviewed study that measured, in vivo in brain, a temperature rise as a function of the power dissipated by a brain-implanted electronics-sized source with a stated geometry. It is the only result that can be used directly as validation (relevance 3). The other in vivo brain measurements found are either (i) point or mm-scale sources: the Chen et al. 1997 micro-heater in guinea pig cortex (2.2 °C/mW), μLED optogenetic probes (Montgomery 2015, Kwon 2015, Wu 2025), the RTD probe of Wang et al. 2017 (≤ 1 °C deep brain); or (ii) scalp or ex vivo checks of head-mounted wireless devices that report one small number without the dissipated power (Yoo 2026: 0.03 °C scalp, mice; Kim 2021: ≈1.1 °C on an explanted rat brain slice). The only in vivo report for a skull-embedded, inductively CHARGED neural implant is Borton et al. 2013 (swine and macaque). It gives one qualitative statement ("skin temperature may only increase by 2 °C"), with no sensor, no time course and no tissue measurement. Charging was done under active cooling, and the only measured ΔT (≈35 °C) is in air. Zaer et al. 2021 telemetered a core temperature of 48 °C in vivo during charging of a wireless BCI capsule in the minipig. That capsule sits in a neck subcutaneous pocket, not in the head, and no tissue ΔT or power is given.

What does not exist (within these databases on 11/10/2026). No peer-reviewed paper reports a measured tissue or device-surface temperature rise, together with the dissipated or absorbed power, for a craniectomy or skull-embedded unit, a subdural or epidural electronics package, or a fully implanted cranial BCI during wireless or inductive charging. This holds in vivo (any species) and in human intraoperative settings. WIMAGINE (Mestais 2015: water tank only; Sauter-Starace 2019: sheep, no thermal data), W-HERBS (in air, abdominal unit), BISC (power budget argument only) and the Serrano-Amenos skull-unit work (FEM only) all stop short of an in-tissue measurement. The thermal safety of cranial units with tens to hundreds of mW is therefore established in the literature only by simulation, by bench tests in air or water, or by the single-point 2007 cat-cortex data. A certified (guaranteed-bound) thermal model is thus not competing with any published in vivo cranial-charging dataset. It can be validated only against Kim 2007 (in vivo, small source) and against tank or phantom data (Mestais 2015, Kim 2021). The absence of in vivo cranial charging data should be stated explicitly in the manuscript as a gap.

Limits of this search. Only PubMed and Europe PMC were searched; IEEE Xplore-only conference papers (EMBC, BioCAS, ISSCC) and full texts behind paywalls were not searched. Burton 2020, Yin 2014, Shin 2017 Supplementary and Wu 2025 Extended Data were not read in full. A complementary IEEE Xplore / Google Scholar pass (angle B) is needed before claiming absolute absence.
