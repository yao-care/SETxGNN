---
layout: default
title: Memantine
parent: Endast modellprediktion (L5)
nav_order: 277
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-07
monitor_inn: "memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
description: "Memantine: predikterad ny indikation Pulmonary hypertension (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 18 (giltiga: 18)"
---

# Memantine
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **4** st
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

## Memantine: Pulmonary hypertension
{: .text-alpha }

---

### Sammanfattning

Memantin är en NMDA-receptorantagonist med flera godkännanden i Sverige. Den ursprungliga indikationstexten finns inte i de data som sammanställts för rapporten. Underlaget består av **1 avslutad fas 3-prövning** och **20 publikationer**, bland dem en metaanalys av randomiserade studier och flera systematiska översikter.

<!-- review:begin se-lic-20261106-memantine-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Samtliga är numera avregistrerade, och den ursprungliga indikationstexten finns inte i de data som sammanställts för rapporten.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-memantine-1 -->

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Pulmonary hypertension |
| TxGNN-förutsägelsepoäng | 0.9954 |
| Evidensnivå | L5 (formellt, med reservationer, se nedan) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 18 av 18) |
| Antal godkännanden | 18 (giltiga: 18) |
| Rekommenderat beslut | Fortsätt med försiktighet |

**Om valet av indikation:** Den högst rankade förutsägelsen är pulmonell hypertension (99,5 %), men den saknar stödjande klinisk evidens (L5). Rapporten fokuserar därför på migrän, som har tydligt mer underlag. Även migrän med hjärnstamsaura (L3) och kyfoskoliotisk hjärtsjukdom (L5, inget underlag) förutsades.

**Om evidensnivån:** L1 förutsätter formellt minst två avslutade fas 3-RCT. Här finns bara en liten fas 3-prövning (33 deltagare) utan tillgängliga resultat, så L1 bör tolkas försiktigt. Underlaget stärks av en metaanalys av RCT-studier och en placebokontrollerad RCT vid migrän utan aura, men sammantaget bedöms evidensen som begränsad.

---

### Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i de sammanställda uppgifterna. Memantin är dock känt som en NMDA-receptorantagonist, det vill säga att det blockerar receptorer för signalsubstansen glutamat.

Glutamatsignalering har kopplats till migrän: glutamatnivåerna är högre i hjärnan hos migränpatienter, särskilt under attacker, och gener som styr glutamatsignalering har kopplats till sjukdomen. Glutamat och NMDA-receptorer tros också bidra till "cortical spreading depression", den vågaktivitet i hjärnbarken som ligger bakom migränaura. Översikterna av Podkowa m.fl. (2023) och Hoffmann & Charles (2018) beskriver NMDA-blockad som en rimlig strategi för att förebygga attacker.

Evidensen är dock fortfarande begränsad. En kommentar i *Headache* har titeln "Memantine for migraine – Big promise but little evidence".

---

### Kliniska prövningar

| Prövningsnummer | Fas | Status | Deltagare | Viktiga fynd |
|---------|------|------|------|---------|
| [NCT04698525](https://clinicaltrials.gov/study/NCT04698525) | Fas 3 | Avslutad | 33 | Jämför memantin med natriumvalproat som förebyggande behandling vid episodisk migrän. Liten studie med aktiv jämförelse (inte placebo). Resultat saknas i tillgängliga data. |

---

### Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [33961371](https://pubmed.ncbi.nlm.nih.gov/33961371/) | 2021 | Metaanalys av RCT | Clinical Neuropharmacology | Jämför memantin med placebo vid migrän; effekten beskrivs som omdiskuterad. |
| [34352118](https://pubmed.ncbi.nlm.nih.gov/34352118/) | 2021 | Systematisk översikt | Headache | Utvärderar effekt och säkerhet för memantin som förebyggande behandling vid episodisk migrän. |
| [26638119](https://pubmed.ncbi.nlm.nih.gov/26638119/) | 2016 | RCT (migrän utan aura, indirekt) | Headache | Randomiserad, dubbelblind, placebokontrollerad studie av memantin som profylax. |
| [40978493](https://pubmed.ncbi.nlm.nih.gov/40978493/) | 2025 | Nätverksmetaanalys | Frontiers in Pharmacology | Jämför orala förebyggande läkemedel vid migrän hos vuxna. |
| [39467289](https://pubmed.ncbi.nlm.nih.gov/39467289/) | 2024 | Klinisk riktlinje | Annals of Internal Medicine | Riktlinje från VA/DoD 2023 om behandling och prevention av migrän och spänningshuvudvärk. |
| [36869904](https://pubmed.ncbi.nlm.nih.gov/36869904/) | 2023 | Översikt | Naunyn-Schmiedeberg's Archives of Pharmacology | Presenterar memantin och ketamin som möjliga läkemedel mot migrän. |
| [25159002](https://pubmed.ncbi.nlm.nih.gov/25159002/) | 2014 | Översikt | Annals of Pharmacotherapy | Beskriver data om effekt och säkerhet för memantin som förebyggande vid primär huvudvärk. |
| [17901918](https://pubmed.ncbi.nlm.nih.gov/17901918/) | 2007 | Retrospektiv studie (60 fall) | Journal of Headache and Pain | Retrospektiv genomgång av memantin som förebyggande behandling hos patienter med frekvent migrän. |
| [29508147](https://pubmed.ncbi.nlm.nih.gov/29508147/) | 2018 | Översikt | Neurotherapeutics | Glutamat och dess receptorer som behandlingsmål vid migrän. |
| [34510445](https://pubmed.ncbi.nlm.nih.gov/34510445/) | 2021 | Kommentar | Headache | Konstaterar stora förhoppningar men lite evidens för memantin vid migrän. |

---

### Marknadsinformation Sverige

Ingen godkänd indikationstext finns i tillgängliga data.

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 48106 | Mentixa | Filmdragerad tablett | Krka d.d., Novo mesto | Godkänd |
| 65712 | Alsemora | Filmdragerad tablett | AS GRINDEKS | Godkänd |
| 48110 | Memantine Sandoz | Filmdragerad tablett | Sandoz A/S | Godkänd |
| 65713 | Alsemora | Filmdragerad tablett | AS GRINDEKS | Godkänd |
| 64806 | Memantin Medartuum | Oral lösning | Medartuum AB | Godkänd |
| EMEA/H/C/000378 | Axura | – | Merz Pharmaceuticals GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000463 | Ebixa | – | H. Lundbeck A/S | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002658 | Marixino (previously Maruxa) | – | KRKA tovarna zdravil d.d. Novo mesto | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002660 | Memantine Mylan | – | Mylan Pharmaceuticals Limited | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002671 | Memantine ratiopharm | – | Ratiopharm GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002680 | Nemdatine | – | Actavis Group PTC ehf | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002711 | Memantine Merz | – | Merz Pharmaceuticals GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002766 | Memantine Accord | – | Accord Healthcare S.L.U. | Godkänd (centralt EU-godkännande, EMA) |

Tabellen visar 13 av 18 godkännanden i uppgifterna.

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

### Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgraf (ej produktresumé):** leversjukdom, gallblåsesjukdom och nedsatt njurfunktion. Dessa kommer från TxGNN:s kunskapsgraf och inte från produkttexten, så de bör verifieras mot produktresumén.
- **Läkemedelsinteraktioner:** 100 interaktioner identifierades. De som visas nedan är ett urval.
  - **Måttlig:** antikolinerga läkemedel, bland annat hyoscyamin, atropin, glykopyrronium, klidinium, dicyklomin, metskopolamin, propantelin, skopolamin, trospium och mepenzolat.
  - **Lindrig:** ranitidin, metformin, cimetidin och kaliumcitrat.
  - **Okänd nivå:** glimepirid, doxycyklin, lansoprazol, loperamid, famotidin och acetylsalicylsyra.

Varnings- och kontraindikationstext från produktresumén saknas i de sammanställda uppgifterna. Se produktresumén för fullständig säkerhetsinformation.

---

### Slutsats och nästa steg

**Beslut: Fortsätt med försiktighet**

**Motivering:**
- Biologiskt resonemang och flera översikter stöder memantin vid migränprofylax, men den enda fas 3-prövningen är liten, saknar tillgängliga resultat och jämför mot en aktiv behandling.

**För att gå vidare krävs:**
- Resultat från NCT04698525 samt granskning av metaanalysen (PMID 33961371) och den systematiska översikten (PMID 34352118).
- Större placebokontrollerade fas 3-studier vid migrän, gärna fler än en.
- Hämta varningar och kontraindikationer från produktresumén hos Läkemedelsverket (MPA), samt verkningsmekanism från DrugBank.
- Klargöra regulatorisk väg.
- Utreda separat om pulmonell hypertension (högst TxGNN-poäng) alls har stöd: det nuvarande underlaget gäller ett annat ämne (MN-08, ett nitratderivat av memantin) och prekliniska data.

<!-- review:begin se-lic-20261106-memantine-2 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Klargöra regulatorisk väg, eftersom inga produkter för närvarande är godkända i Sverige.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-memantine-2 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Samtliga är numera avregistrerade, och d” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”eftersom inga produkter för närvarande är godkända i Sverige” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

