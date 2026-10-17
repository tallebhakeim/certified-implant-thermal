# Angle D : chaînage de citations (forward + backward, 1 niveau)

Date d'exécution : 11/10/2026. Sources : OpenAlex API, Semantic Scholar Graph API, Europe PMC REST (citations). Métadonnées de chaque référence retenue vérifiées sur Crossref (Europe PMC pour Seese 1998, sans DOI). Aucun fichier téléchargé ni exécuté ; seulement des requêtes JSON. Les valeurs ΔT ci-dessous sont celles lues dans les résumés ; rien n'est complété de mémoire. Quand le résumé ne donne pas de chiffre, la case l'indique.

## 1. Graines (résolues dans OpenAlex, vérifiées Crossref)

| # | Référence (Crossref) | OpenAlex | cited_by OA | refs OA |
|---|---|---|---|---|
| S1 | Kim S, Tathireddy P, Normann RA, Solzbacher F, "Thermal impact of an active 3-D microelectrode array implanted in the brain", IEEE TNSRE 15(4):493-501, 2007, 10.1109/TNSRE.2007.908429 | W2096424603 | 213 | 45 |
| S2 | Wolf P, "Thermal considerations for the design of an implanted cortical brain-machine interface (BMI)", in *Indwelling Neural Implants* (CRC, Frontiers in Neuroengineering), 2007/2008, 10.1201/9781420009309.ch3 | W4247445392 (DOI .ch3) **et** W110250108 (DOI 9781420009309-11, doublon) | 20 + 55 | 0 + 49 |
| S3 | Serrano-Amenos C, Heydari P, Liu CY, Do AH et al., "Power budget of a skull unit in a fully-implantable BCI: bio-heat model", IEEE TNSRE 31:4029-4039, 2023, 10.1109/TNSRE.2023.3323916 | W4387790272 | 15 | 77 |
| S4 | Silay KM, Dehollain C, Declercq M, "Numerical analysis of temperature elevation in the head due to power dissipation in a cortical implant", EMBC 2008, pp. 951-956, 10.1109/IEMBS.2008.4649312 | W2098583654 | 30 | 16 |
| S5 | Mestais CS, Charvet G, Sauter-Starace F, Foerster M et al., "WIMAGINE: wireless 64-channel ECoG recording implant…", IEEE TNSRE 23(1):10-21, 2015, 10.1109/TNSRE.2014.2333541 | W1977083402 | 202 | 41 |

Remarque S2 : le chapitre Wolf existe en double dans OpenAlex (deux DOI Crossref, pages 63-86 et 81-104). Le doublon W110250108 porte 55 citants et 49 références ; il a été découvert pendant le chaînage arrière (cité par S3) et ajouté. Crossref ne dépose aucune référence pour le DOI .ch3.

## 2. Comptages

### 2.1 Forward (papiers citant les graines)

| Graine | OpenAlex | Semantic Scholar | Europe PMC | Union dédoublonnée |
|---|---|---|---|---|
| S1 Kim 2007 | 213 | 219 | 94 | 249 |
| S2 Wolf 2008 | 20 (+55 doublon) | 103 (*) | 0 (non indexé) | 110 (+3 nouveaux via doublon) |
| S3 Serrano-Amenos 2023 | 15 | 14 | 7 | 16 |
| S4 Silay 2008 | 30 | 32 | 3 | 36 |
| S5 Mestais 2015 | 202 | 185 | 101 | 227 |

(*) Semantic Scholar rattache probablement au chapitre les citations du livre entier : surestimation, d'où beaucoup de faux positifs (compression de spikes, ASIC, etc.).

- Union toutes graines, dédoublonnée par DOI puis titre normalisé : **597** notices ; **593** dans la fenêtre 2007-2026.
- Tri automatique titre + résumé :
  - mots « thermique » (temperat|thermal|heat) ET « mesure » (measur|in vivo|ex vivo|thermocoupl|infrared|thermistor|phantom|experiment|thermograph|fiber optic|temperature sensor) : **46** (+1 via doublon Wolf, ISSCC 2024, sans mesure) ;
  - « thermique » seul : **54** ;
  - sans résumé dans les 3 bases : **114**, triés sur le titre ; 6 titres suspects vérifiés à part (WIMAGINE mouton 2019, BISC 2024/2025, système bidirectionnel souris 2021, BMI modulaire 2025, etc.).
- Lecture manuelle des résumés des 46 + 10 « thermique seul » plausibles + 6 sans résumé : **25 papiers retenus** (pertinence ≥ 1, mesure présente ou probable) ; **7** donnent un ΔT mesuré chiffré dans le résumé.

### 2.2 Backward (références des graines, 1 niveau)

- Références OpenAlex : S1 45, S3 77, S4 16, S5 41 (union 153) ; S2 49 (via doublon W110250108). Total environ 190 notices uniques.
- Filtre « thermique / SAR » : environ 80 ; la plupart sont des propriétés de tissus, de la physiologie thermique, ou de la simulation (Lazzi, Gosalia, Ibrahim, Elwassif 2006, Silay 2011, Serrano-Amenos 2020).
- Retenues avec mesure d'un échauffement par une source implantée : **6** (dont 3 déjà trouvées en forward : Kim CNE 2007, Elwassif 2012, Wang 2019).

## 3. Candidats retenus

Pertinence : 3 = ΔT mesuré, implant cérébral/tête alimenté, puissance connue ; 2 = ΔT mesuré, implant-like ou hors cerveau, ou chiffres partiels ; 1 = mesure mentionnée sans ΔT chiffré, ou contexte éloigné ; 0 = écarté.
Reproductible : « oui » si le résumé fournit puissance (ou densité de flux) + géométrie/milieu + ΔT, de quoi monter un cas de comparaison simulation/mesure ; « partiel » si un des trois manque ; « non » sinon.

### 3.1 Forward

| # | Référence (vérifiée Crossref) | Graine(s) citée(s) | Montage | Dispositif / puissance | ΔT mesuré (lu dans le résumé) | Pert. | Repro. |
|---|---|---|---|---|---|---|---|
| F1 | Kim S, Tathireddy P, Normann RA, Solzbacher F, "In vitro and in vivo study of temperature increases in the brain due to a neural implant", IEEE NER 2007, pp. 163-166, 10.1109/CNE.2007.369637 | S1 (même équipe, même campagne) | in vitro + in vivo | UEA intégrée (Utah array + IC) | 0,067 °C/mW in vitro ; 0,050 °C/mW in vivo | 3 | oui |
| F2 | Opie NL, Burkitt AN, Meffin H, Grayden DB, "Heating of the eye by a retinal prosthesis: modeling, cadaver and in vivo study", IEEE TBME 59(2):339-345, 2012, 10.1109/TBME.2011.2171961 | S1 | cadavre + in vivo (chat), thermométrie multi-points sur la rétine, FEM validé | élément chauffant 5 × 5 mm suprachoroïdien | seuil déduit : ≤ 135 mW (5,4 mW/mm²) pour ΔT ≤ 2 °C | 2 (œil, pas cerveau) | oui |
| F3 | Schwerdt HN, Xu W, Shekhar S, Miranda FA et al., "Preliminary thermal characterization of a fully-passive wireless backscattering neuro-recording microsystem", Transducers 2011, pp. 1228-1231, 10.1109/TRANSDUCERS.2011.5969400 | S1 | banc, diode discrète comme capteur | microsystème passif rétrodiffusion | max 0,15 ± 0,1 °C | 2 | partiel (puissance absente du résumé) |
| F4 | Schwerdt HN, Miranda FA, Chae J, "Analysis of electromagnetic fields induced in operation of a wireless fully passive backscattering neurorecording microsystem in emulated human head tissue", IEEE TMTT 61(5):2170-2176, 2013, 10.1109/TMTT.2013.2252916 | S1 | fantôme tête | idem F3 | pas de ΔT ; SAR 1 g mesuré < 0,45 ± 0,11 W/kg | 1 | partiel |
| F5 | Elwassif MM, Datta A, Rahman A, Bikson M, "Temperature control at DBS electrodes using a heat sink: experimentally validated FEM model of DBS lead architecture", J Neural Eng 9(4):046009, 2012, 10.1088/1741-2560/9/4/046009 | S1 | bain salin, micro-thermocouple | sonde DBS Medtronic 3389 en stimulation | non chiffré dans le résumé | 2 | partiel |
| F6 | Wang J, Xie H, Chung T, Chan LLH et al., "Neural probes with integrated temperature sensors for monitoring retina and brain implantation and stimulation", IEEE TNSRE 25(9):1663-1673, 2017, 10.1109/TNSRE.2016.2634584 | S1 | in vivo rat (rétine, cerveau profond), RTD Au sur la sonde | stimulation électrique, électrodes 200 et 400 µm | max 1,2 °C rétine, 1 °C cerveau profond (courant fort) ; 0 à faible courant | 2 | partiel (courant, pas puissance) |
| F7 | Dehkhoda F, Soltan A, Ponon N, Jackson A et al., "Self-sensing of temperature rises on light emitting diode based optrodes", J Neural Eng 15(2):026012, 2018, 10.1088/1741-2552/aaa56d | S1 | air, salin, cerveau | optrode µLED (LED auto-capteur) | non chiffré dans le résumé | 1 | non |
| F8 | Dong N, Berlinguer-Palmini R, Soltan A, Ponon N et al., "Opto-electro-thermal optimization of photonic probes for optogenetic neural stimulation", J Biophotonics 11(10), 2018, 10.1002/jbio.201700358 | S1 | modèle vérifié expérimentalement | sondes µLED | non chiffré | 1 | non |
| F9 | Khan W, Setien M, Purcell E, Li W, "Micro-reflector integrated multichannel µLED optogenetic neurostimulator with enhanced intensity", Front Mech Eng 4, 2018, 10.3389/fmech.2018.00017 | S2 | non précisé dans le résumé | µLED + micro-réflecteur | < 1 °C en fonctionnement | 1 | non |
| F10 | Whalen AJ, Fried SI, "Thermal safety considerations for implantable micro-coil design", J Neural Eng 20(4):046017, 2023, 10.1088/1741-2552/ace79a | S1 | bain d'eau, thermocouples fil fin + COMSOL | micro-bobines en fil plié (stimulation magnétique) | de < 1 °C à 8,4 °C selon paramètres et matériau | 2 | partiel |
| F11 | Wu M, Zhang K, Fok PJ, Zhang H et al., "Analysis and management of thermal loads generated in vivo by miniaturized optoelectronic implantable devices", Device 3(11):100898, 2025, 10.1016/j.device.2025.100898 | S2 | in vitro + in vivo (souris), Green + FEM | sonde optogénétique filamentaire | non chiffré dans le résumé | 2 | partiel (à lire en texte intégral) |
| F12 | Karim ML, Grimes R, Larkin H, Bosnjak AM et al., "Reduced heating wireless energy transmission system for powering implanted circulatory assist devices: benchtop and in-vivo studies", Sensors 25(5):1311, 2025, 10.3390/s25051311 | S2 | banc + in vivo porc (4) | TETS sous-cutané | ΔT moyen 3 °C (banc, jusqu'à 2900 J/h) ; ΔT moyen 3 °C in vivo (2200 J/h) | 1 (hors tête) | partiel |
| F13 | Famille Chai/Ermis/Zhang : Chai & Zhang IEEE Sens J 19(3):1176-1185, 2019 (10.1109/JSEN.2018.2879427) ; Chai et al. BioCAS 2018 (10.1109/BIOCAS.2018.8584818) ; Ermis et al. Allerton 2019 (10.1109/ALLERTON.2019.8919656) ; Ermis et al. CCTA 2020 (10.1109/CCTA41146.2020.9206293) ; Ermis et al. IEEE Sens J 21(2):2013-2023, 2021 (10.1109/JSEN.2020.3020753) ; Chai & Zhang IEEE Sens J 21(3):2443-2453, 2021 (10.1109/JSEN.2020.3025874) ; Ermis et al. IEEE TCST 34(2):671-681, 2026 (10.1109/TCST.2025.3635695) | S1 (+S3) | banc in vitro émulant un IMD, capteurs répartis | source chauffante + capteurs | pas de ΔT ; erreurs de prédiction 0,131 / 0,024 °C (BioCAS 2018) | 1 | non |
| F14 | Dugan EA, Bennett C, Tamames I, Dietrich WD et al., "Therapeutic hypothermia reduces cortical inflammation associated with Utah array implants", J Neural Eng 17(2):026035, 2020, 10.1088/1741-2552/ab85d2 | S1 | in vivo, mesures de température corticale + FEM | refroidissement local (signe inverse) | non chiffré | 1 | non |
| F15 | Lu J, Zia M, Baig DA, Lee YJ et al., "Opto-Myomatrix…", IEEE TBME 2026, 10.1109/TBME.2026.3699346 (préprint bioRxiv 10.1101/2024.07.01.601601) | S1 | dans l'air sur plateau PDMS + FEM | µLED (muscle) | « dans les limites », non chiffré | 0-1 | non |
| F16 | Shi C, Nuttin L, Gao Z, He Y et al., "An event based body coupled transdural telemetry for intracortical BCI", Commun Eng 5(1), 2026, 10.1038/s44172-026-00735-z | S2 | fantôme + tête cadavérique (transmission) | lien BCC transdural | pas de ΔT (charge thermique réduite par compression) | 0-1 | non |
| F17 | Jung T, Zeng N, Fabbri JD, Eichler G et al., "A wireless subdural-contained BCI with 65,536 electrodes and 1,024 channels", Nature Electronics 8(12):1272-1288, 2025, 10.1038/s41928-025-01509-9 (préprint bioRxiv 2024 cite S1 et S5) | S1, S5 | in vivo porc, PNH | puce CMOS 50 µm sous-durale, télé-alimentée | rien sur la thermique dans le résumé ; **à vérifier en texte intégral** | 1 (?) | inconnu |
| F18 | Wang PT, Camacho E, Wang M, Li Y et al., "A benchtop system to assess the feasibility of a fully independent and implantable BMI", J Neural Eng 16(6):066043, 2019, 10.1088/1741-2552/ab4b0c | S5 (cité aussi par S3) | banc + patient ECoG | prototype ~150 mW | « dissipation acceptable », pas de ΔT dans le résumé | 1 | partiel |

Écartés après lecture (exemples) : Fekete et al. JNE 2017 (10.1088/1741-2552/aa60b1, mesure de la température cérébrale mais variation imposée par le corps, pas par la sonde) ; Sauter-Starace et al. Front Neurosci 2019 (WIMAGINE mouton, pas de thermique dans le résumé) ; thermocoagulation PLoS One 2018 (lésion à 200-400 °C, hors sujet) ; propriétés thermiques cœur/poumon porcin 2023 ; Neuropixels DAQ ; tous les papiers de simulation (Silay 2011, Kim 2013 PLoS One SAR, Serrano-Amenos 2020/2024, bobines planaires TBME 2015, NIRS 2016…).

### 3.2 Backward (références des graines contenant des mesures)

| # | Référence (vérifiée) | Citée par | Montage | Dispositif / puissance | ΔT mesuré (lu dans le résumé) | Pert. | Repro. |
|---|---|---|---|---|---|---|---|
| B1 | Davies CR, Fukumura F, Fukamachi K, Muramoto K et al., "Adaptation of tissue to a chronic heat load", ASAIO J 40(3):M514-M517, 1994, 10.1097/00002480-199407000-00053 | S2, S3 | in vivo veau (11), 7 semaines, capteurs en surface du chauffeur | disques chauffants 0,04 / 0,06 / 0,08 W/cm² contre muscle et poumon | muscle, initial : 1,8 ± 0,5 / 4,5 ± 0,2 / 6,4 ± 0,6 °C ; à 7 sem. : 0,8 / 2,8 / 3,7 ± 1,2 °C | 2 (hors cerveau, mais flux + ΔT) | oui (géométrie du disque à lire en texte intégral) |
| B2 | Okazaki Y, Davies CR, Matsuyoshi T, Fukamachi K et al., "Heat from an implanted power source is mainly dissipated by blood perfusion", ASAIO J 43(5):M588, 1997, 10.1097/00002480-199709000-00050 | S2 | in vivo veau, arrêt de perfusion | disques 0,08 W/cm², 2 à 7 semaines | qualitatif dans le résumé (hausse de T à l'arrêt de la perfusion) | 2 | partiel |
| B3 | Seese TM, Harasaki H, Saidel GM, Davies CR, "Characterization of tissue morphology, angiogenesis, and temperature in the adaptive response of muscle tissue to chronic heating", Lab Invest 78(12):1553-1562, 1998, PMID 9881955 (pas de DOI ; vérifié Europe PMC) | S1, S2, S5 | in vivo, chauffage chronique 0,08 W/cm² | source chauffante implantée | interface initiale 40-46 °C ; nécrose au-delà de 45,3 ± 2,2 °C ; capsule à 41,8 ± 0,5 °C à 7 sem. ; fronts capillaires 41,7 ± 0,9 °C | 2 | partiel |
| B4 | Ruggera PS, Witters DM, von Maltzahn G, Bassen HI, "In vitro assessment of tissue heating near metallic medical implants by exposure to pulsed radio frequency diathermy", Phys Med Biol 48(17):2919-2928, 2003, 10.1088/0031-9155/48/17/312 | S1 | in vitro, fibre optique | électrodes SCS, stimulateur cardiaque, prothèses osseuses sous diathermie | dT/dt 2,54 et 4,88 °C/s (SCS, PM) ; 0,04 à 0,69 °C/s autres | 1 (chauffage externe RF, pas dissipation propre) | partiel |
| B5 | = F1 (Kim CNE 2007) | S3, S4 (OpenAlex) | | | | 3 | oui |
| B6 | = F5 (Elwassif 2012), cité par S3 | | | | | 2 | partiel |

Simulation seule, écartées du backward : Ibrahim et al. ABME 2007 (10.1007/s10439-007-9264-3), Gosalia/Lazzi TBME 2004, Lazzi EMB Mag 2005 (revue), Elwassif 2006, Silay 2011, Serrano-Amenos EMBC 2020. La graine S1 elle-même contient la mesure (in vitro + in vivo) et reste la référence principale.

## 4. Conclusion

1. Le chaînage de 5 graines (≈ 600 citants uniques, ≈ 190 références) ne fait remonter qu'**une poignée de mesures de ΔT dues à un implant cérébral alimenté**. Le seul jeu de données utilisable tel quel pour un cas cerveau est la campagne Kim/Solzbacher (graine S1 + F1, 0,067 °C/mW in vitro et 0,050 °C/mW in vivo).
2. Les autres mesures chiffrées concernent des cas voisins : œil (Opie 2012, seuil 135 mW pour 5 × 5 mm), stimulation électrique en profondeur chez le rat (Wang 2017, ≤ 1,2 °C), microsystème passif (Schwerdt 2011, 0,15 °C), micro-bobines en bain (Whalen 2023, jusqu'à 8,4 °C), µLED (< 1 °C, chiffres surtout dans les textes intégraux).
3. En backward, la série Davies/Okazaki/Seese (ASAIO 1994, 1997 ; Lab Invest 1998), avec des disques chauffants implantés chez le veau à flux connu (0,04-0,08 W/cm²) et des ΔT mesurés, est le meilleur jeu « flux imposé → ΔT » pour valider un solveur bio-thermique, mais dans le muscle et le poumon, pas le cerveau.
4. Les graines S3, S4 et S5 n'ont aucun descendant direct avec mesure thermique in vivo chiffrée dans le résumé. WIMAGINE (S5) est cité surtout pour l'électronique et l'ECoG.
5. Il reste deux textes intégraux à vérifier avant de citer quoi que ce soit : Jung et al. Nature Electronics 2025 (BISC, possible caractérisation thermique) et Wu et al. Device 2025 (validation in vivo des charges thermiques). Ni chiffre ni montage ne sont repris d'eux ici.
6. Pour l'article 9, il paraît prudent de citer S1 + F1 comme référence cerveau, Opie 2012 et Davies 1994 comme validations « flux connu → ΔT » hors cerveau, et de noter qu'au-delà de 2007 la littérature citante est presque entièrement numérique.

## 5. Limites

- Le tri automatique dépend des résumés ; 114 citants n'en ont pas (chapitres, thèses) et ont été triés sur le titre seulement. Un papier qui mesure un ΔT sans le dire dans son résumé (fréquent dans les papiers d'ASIC ou de système BCI) peut avoir été manqué.
- Semantic Scholar gonfle les citants de S2 (citations du livre entier) ; Europe PMC n'indexe pas S2.
- Les liens de citation OpenAlex contiennent des erreurs (par ex. S1 « citée » par S4, alors que S4 est postérieure de quelques mois) ; aucun comptage n'a été corrigé à la main.
- Fichiers de travail (JSON brut, scripts) : scratchpad de session, non conservés dans ce dossier.
