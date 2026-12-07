---
layout: default
title: Pemetrexed
parent: Endast modellprediktion (L5)
nav_order: 341
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-07
monitor_inn: "pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: predikterad ny indikation Pleural adenomatoid tumor (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 7 (giltiga: 6)"
---

# Pemetrexed
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **3** st
{: .fs-6 .fw-300 }

---

## Innehållsförteckning
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Apotekarens bedömningsrapport

</div>

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

---

### Sammanfattning

Pemetrexed är ett antifolat (cytostatika) som ursprungligen används mot icke-småcellig lungcancer och malignt pleuramesoteliom. TxGNN-modellen förutsäger att det kan vara effektivt mot **malignt peritonealt mesoteliom**, med **7 kliniska prövningar** och **20 publikationer** i den data som sammanställts för denna rapport. Merparten av evidensen består av fas 2-prövningar, retrospektiva serier och översikter, inte av avslutade fas 3-studier för just denna indikation.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Pleural adenomatoid tumor |
| TxGNN-förutsägelsepoäng | 0.9999 |
| Evidensnivå | L5 (inga avslutade fas 3-studier specifikt för peritonealt mesoteliom; randomiserade och avslutade fas 2-studier samt retrospektiva serier finns) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 6 av 7) |
| Antal godkännanden | 7 (giltiga: 6) |
| Rekommenderat beslut | Fortsätt med försiktighet |

---

### Varför är denna förutsägelse rimlig?

Enligt avsnittet ”Mechanism of Action” i den produktinformation som godkänts av amerikanska FDA (Prescribing Information) för Pemetrexed (inofficiell översättning): ”Pemetrexed är en metabolisk hämmare och folatanalog som stör folatberoende metaboliska processer som är nödvändiga för cellreplikation. In vitro-studier visar att pemetrexed hämmar tymidylatsyntas (TS), dihydrofolatreduktas (DHFR) och glycinamidribonukleotidformyltransferas (GARFT), som är folatberoende enzymer involverade i de novo-biosyntesen av tymidin- och purinnukleotider.” Engelsk originaltext: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), version från 2026-06-18; hämtad 2026-11-19). Baserat på känd information är pemetrexed ett multitargeterat antifolat som hämmar tymidylatsyntas, dihydrofolatreduktas (DHFR) och GARFT, enzymer som behövs för att bygga upp DNA och RNA. Genom att blockera dem hindras tumörceller från att dela sig.

Pemetrexed i kombination med cisplatin är etablerad standardbehandling vid malignt pleuramesoteliom. Peritonealt mesoteliom har samma celltyp (histologi) och liknande känslighet för cytostatika, och eftersom sjukdomen är mycket sällsynt har behandlingen i stor utsträckning hämtats från pleurastudier. Detta stöds av en översikt från 2024 som beskriver att rekommendationerna för systembehandling mest bygger på extrapolering från pleuramesoteliom.

Mekanistiskt är därför överföringen rimlig. Sambandet är dock indirekt: det vilar på likheten mellan sjukdomarna, inte på stora studier som är specifika för bukhinnan.

---

### Kliniska prövningar

| Prövningsnummer | Fas | Status | Deltagare | Viktiga fynd |
|---------|------|------|------|---------|
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Fas 2 | Rekryterar | 66 | Randomiserad studie: karboplatin, pemetrexed och bevacizumab med eller utan atezolizumab vid peritonealt mesoteliom. Inga resultat ännu. |
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Fas 2 | Avslutad | 48 | Pemetrexed plus gemcitabin som förstahandsbehandling vid pleurala eller peritoneala mesoteliom. |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Fas 2 | Pausad | 66 | Randomiserad studie (MESOTIP): PIPAC plus systemisk cisplatin/pemetrexed jämfört med enbart systemisk kemoterapi. |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Fas 2 | Rekryterar | 28 | Enarmad studie med sintilimab och bevacizumab plus pemetrexed och cisplatin. Liten studie utan kontrollarm. |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Fas 2 | Rekryterar | 64 | ICARuS II: intraperitoneal eller intravenös kemoterapi efter cytoreduktiv kirurgi och HIPEC. Fokus ligger på administrationsvägen. |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Fas 1 | Avslutad | 19 | Cisplatin, pemetrexed och imatinib vid malignt mesoteliom. Liten studie med fokus på säkerhet. |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Fas 1/2 | Aktiv, rekryterar ej | 30 | TRC102 med cisplatin och pemetrexed vid avancerade solida tumörer inklusive mesoteliom. Blandad population. |

---

### Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Retrospektiv studie | Japanese Journal of Clinical Oncology | Effekt och säkerhet för pemetrexed plus cisplatin som förstahandsbehandling vid avancerat peritonealt mesoteliom. |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospektiv studie | Expert Review of Anticancer Therapy | Förstahandsbehandling med pemetrexed och cisplatin; behandlingsresultaten varierar mer än vid pleuramesoteliom. |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Observationsstudie (en enhet) | Tumori | Pemetrexed-cisplatin hos kemonaiva patienter; pemetrexed har visat effekt vid malignt mesoteliom. |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Retrospektiv jämförelse | Clinical Medicine Insights. Oncology | Jämför pemetrexed-platina med gemcitabin-platina som förstahandsbehandling. |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Multicenterstudie | Annals of Surgical Oncology | Behandlingsstrategier och utfall vid peritonealt mesoteliom. |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Översikt | JNCCN | Systembehandling; rekommendationerna extrapoleras mest från pleuramesoteliom. Alternativen inkluderar nivolumab plus ipilimumab eller pemetrexed-baserad kemoterapi. |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Översikt | Cancers | Diagnos och behandling; 5-årsöverlevnad cirka 20 %, bäst vid cytoreduktiv kirurgi med HIPEC. |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Översikt | Journal of Clinical Medicine | Kirurgisk cytoreduktion och HIPEC är i första hand att föredra för selekterade patienter. |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Översikt | Translational Lung Cancer Research | Sällsynt tumör med dålig prognos. |
| [33257382](https://pubmed.ncbi.nlm.nih.gov/33257382/) | 2020 | Fallrapport | BMJ Case Reports | Nivolumab hos patient med peritonealt mesoteliom efter inledande systemisk kemoterapi. |

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 51905 | Pemetrexed STADA | Koncentrat till infusionsvätska, lösning | STADA Arzneimittel AG | Avregistrerad |
| 60582 | Pemetrexed Zentiva | Infusionsvätska, lösning | Zentiva k.s. | Godkänd |
| 59419 | Pemetrexed Hexal | Koncentrat till infusionsvätska, lösning | Hexal A/S | Godkänd |
| 59696 | Pemetrexed EVER Pharma | Koncentrat till infusionsvätska, lösning | EVER Valinject GmbH | Godkänd |
| EMEA/H/C/000564 | Alimta | – | Eli Lilly Nederland B.V. | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/003895 | Pemetrexed Fresenius Kabi | – | Fresenius Kabi Deutschland GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/003970 | Pemetrexed Pfizer (previously Pemetrexed Hospira) | – | Pfizer Europe MA EEIG | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

### Cytotoxicitet

| Post | Innehåll |
|------|------|
| Cytotoxicitetsklassificering | Konventionell cytotoxisk (antifolat, antimetabolit) |
| Myelosuppressionsrisk | Hög. Kunskapsgrafen kopplar läkemedlet till kontraindikationer som neutropeni, trombocytopeni, agranulocytos och anemi. |
| Emetogenicitetsklassificering | Låg till medel (enbart pemetrexed); högre i kombination med cisplatin |
| Övervakningspunkter | Blodstatus (neutrofiler, trombocyter, hemoglobin), njurfunktion (kreatininclearance) och leverfunktion |
| Hanteringsskydd | Hantering enligt gällande föreskrifter för cytostatika. Se produktresumén för detaljer. |

---

### Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumén): njursjukdom, nedsatt njurfunktion, trombocytopeni, neutropeni, agranulocytos, anemi (inklusive makrocytär anemi) och pyouretär. Njursjukdom är särskilt viktig eftersom pemetrexed utsöndras via njurarna.
- **Läkemedelsinteraktioner**: 367 interaktioner är registrerade. De som listas nedan är alla av måttlig allvarlighetsgrad:
  - Syrareducerande läkemedel: famotidin, ranitidin, cimetidin
  - Metformin
  - Acetylsalicylsyra
  - Mesalazin, balsalazid och olsalazin
  - Nefrotoxiska eller njurpåverkande läkemedel: amfotericin B (flera beredningar), vankomycin, kanamycin, neomycin, polymyxin B
  - Övriga: amoxicillin, levofloxacin, sapropterin

Uppgifter om varningar och kontraindikationer från produktresumén ingår inte i den sammanställda datan. Se produktresumén för fullständig säkerhetsinformation.

---

### Slutsats och nästa steg

**Beslut: Fortsätt med försiktighet**

**Motivering:**
- Pemetrexed har stöd för peritonealt mesoteliom genom avslutade och pågående fas 2-studier samt flera retrospektiva serier, och mekanismen är rimlig utifrån pleuramesoteliom. Evidensen är dock inte specifik nog för en starkare rekommendation: randomiserade studier saknar resultat eller är små, och inga avslutade fas 3-studier finns för peritonealt mesoteliom.

<!-- review:begin se-lic-20261106-pemetrexed-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Evidensen är dock inte specifik nog för en starkare rekommendation: randomiserade studier saknar resultat eller är små, och inga avslutade fas 3-studier finns för peritonealt mesoteliom. / De svenska godkännandena är alla avregistrerade och säkerhetsdata från produktresumén saknas.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-pemetrexed-1 -->

**För att gå vidare krävs:**
- Resultat från pågående randomiserade fas 2-studier (till exempel NCT05001880 och NCT06057935).
- Hämtning och genomgång av produktresumé för varningar och kontraindikationer, särskilt kring njurfunktion och benmärgspåverkan.
- Verkningsmekanismdata (hämtas från DrugBank) för att komplettera analysen.
- Bedömning av patientselektion, där cytoreduktiv kirurgi med HIPEC är förstahandsval för lämpliga patienter och systembehandling används vid avancerad sjukdom.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning).

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”De svenska godkännandena är alla avregistrerade och säkerhetsdata från produktresumén saknas” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-19 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur amerikansk produktinformation | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

