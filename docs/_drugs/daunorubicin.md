---
layout: default
title: Daunorubicin
parent: Endast modellprediktion (L5)
nav_order: 127
evidence_level: L5
indication_count: 10
monitor_inn: "daunorubicin"
predicted_indications: ["Hodgkins lymphoma", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "neuroblastoma", "ALK-positive large B-cell lymphoma", "adenosarcoma", "retroperitoneal neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "pulmonary blastoma"]
last_modified_at: 2026-12-07
description: "Daunorubicin: predikterad ny indikation Hodgkins lymfom (Hodgkins lymphoma) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 4 (giltiga: 4)"
---

# Daunorubicin
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **10** st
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

## Daunorubicin: antracyklin (topoisomeras II-hämmare) → Hodgkins lymfom (Hodgkins lymphoma)
{: .text-alpha }

---

### Sammanfattning

Daunorubicin är ett antracyklinbaserat cytostatikum som i Sverige har funnits som flera registrerade produkter. TxGNN-modellen förutsäger att det kan vara effektivt mot **Hodgkins lymfom (Hodgkins lymphoma)**. Underlaget består av **2 kliniska fas 2-prövningar** och **20 publikationer**, men ingen av dem studerar daunorubicin vid just Hodgkins lymfom.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Hodgkins lymfom (Hodgkins lymphoma) |
| TxGNN-förutsägelsepoäng | 0,9981 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 4 av 4) |
| Antal godkännanden | 4 (giltiga: 4) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

Enligt avsnittet ”Mechanism of Action” i den produktinformation som godkänts av amerikanska FDA (Prescribing Information) för Daunorubicin (inofficiell översättning): ”Daunorubicin har antimitotisk och cytotoxisk aktivitet genom ett antal föreslagna verkningsmekanismer. Daunorubicin bildar komplex med DNA genom interkalering mellan baspar. Det hämmar topoisomeras II-aktiviteten genom att stabilisera DNA-topoisomeras II-komplexet, vilket förhindrar religeringsdelen av den ligerings-religeringsreaktion som topoisomeras II katalyserar.” Engelsk originaltext: "Daunorubicin has antimitotic and cytotoxic activity through a number of proposed mechanisms of action. Daunorubicin forms complexes with DNA by intercalation between base pairs. It inhibits topoisomerase II activity by stabilizing the DNA-topoisomerase II complex, preventing the religation portion of the ligation-religation reaction that topoisomerase II catalyzes." ([DailyMed: daunorubicin hydrochloride prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff6b9bd4-8a9f-400f-a0b9-70e25fa8a28f), version från 2025-05-21; hämtad 2026-11-19). Daunorubicin tillhör dock antracyklinerna, som binder till DNA (interkalering) och hämmar topoisomeras II. Detta leder till DNA-skador och celldöd i snabbt delande tumörceller.

Samma mekanism delas med doxorubicin, som är en hörnsten i standardbehandlingen av Hodgkins lymfom (till exempel ABVD-regimen). Den biologiska rimligheten är därför hög.

Det finns dock en viktig begränsning: doxorubicin är den etablerade antracyklinen vid Hodgkins lymfom, och de tillgängliga studierna isolerar inte någon daunorubicinspecifik effekt vid denna sjukdom.

---

### Kliniska prövningar

| Prövningsnummer | Fas | Status | Deltagare | Viktiga fynd |
|---------|------|------|------|---------|
| [NCT00002471](https://clinicaltrials.gov/study/NCT00002471) | Fas 2 | Avslutad | Ej angivet | Intensiv kombinationskemoterapi vid icke-Hodgkin-lymfom och akut B-lymfoblastisk leukemi. Daunorubicins egen bidrag kan inte urskiljas. |
| [NCT00002691](https://clinicaltrials.gov/study/NCT00002691) | Fas 2 | Avslutad | Ej angivet | LSA5-protokoll vid avancerat icke-Hodgkin-lymfom hos barn och ungdomar. Annan sjukdom, endast indirekt evidens. |

---

### Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [30231396](https://pubmed.ncbi.nlm.nih.gov/30231396/) | 2018 | Översikt | ASCO Educational Book | Antracykliner (inklusive daunorubicin) utgör grunden i behandlingen av bland annat Hodgkins lymfom hos barn; hjärtgiftighet är den begränsande faktorn. |
| [17610809](https://pubmed.ncbi.nlm.nih.gov/17610809/) | 2007 | Systematisk översikt | Health Technology Assessment | Skydd mot antracyklininducerad hjärttoxicitet hos barn med cancer. |
| [14584273](https://pubmed.ncbi.nlm.nih.gov/14584273/) | 2003 | Översikt | Gan to Kagaku Ryoho | Förstahandsbehandling vid avancerat Hodgkins lymfom är ABVD; daunorubicin nämns i samband med akut myeloisk leukemi. |
| [10410671](https://pubmed.ncbi.nlm.nih.gov/10410671/) | 1999 | Översikt | Gan to Kagaku Ryoho | Översikt över hematologiska tumörer och standardregimer. |
| [11699226](https://pubmed.ncbi.nlm.nih.gov/11699226/) | 2001 | Klinisk studie | Leukemia & Lymphoma | Liposomalt daunorubicin i COP-X vid icke-Hodgkin-lymfom: 81 % svarade (26 av 32 utvärderbara). |
| [9387047](https://pubmed.ncbi.nlm.nih.gov/9387047/) | 1997 | Klinisk studie | Investigational New Drugs | Liposomalt daunorubicin vid recidiverande/refraktärt lymfom (19 patienter); begränsad respons, måttlig toxicitet. |
| [11398876](https://pubmed.ncbi.nlm.nih.gov/11398876/) | 2001 | Klinisk studie | Annals of Oncology | Liposomalt daunorubicin vid recidiverande/refraktärt icke-Hodgkin-lymfom. |
| [12688316](https://pubmed.ncbi.nlm.nih.gov/12688316/) | 2003 | Klinisk studie | Leukemia & Lymphoma | Liposomalt daunorubicin i PVABEC-regim hos äldre med aggressivt icke-Hodgkin-lymfom (35 patienter). |

Samtliga studier rör antingen andra lymfomtyper (icke-Hodgkin) eller allmän antracyklinanvändning och toxicitet, inte daunorubicin vid Hodgkins lymfom.

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 9244 | Cerubidin | Pulver till infusionsvätska, lösning | Sanofi AB | Godkänd |
| 64289 | Daunorubicin Hikma | Infusionsvätska, lösning | Hikma Farmacêutica (Portugal) S.A. | Godkänd |
| 51240 | Cerubidine | Pulver till infusionsvätska, lösning | Orifarm AB | Godkänd |
| EMEA/H/C/004282 | Vyxeos liposomal (previously Vyxeos) | – | Jazz Pharmaceuticals Ireland Limited | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

### Cytotoxicitet

| Post | Innehåll |
|------|------|
| Cytotoxicitetsklassificering | Konventionell cytotoxisk (antracyklin) |
| Myelosuppressionsrisk | Hög (förväntad för antracykliner; se produktresumén) |
| Emetogenicitetsklassificering | Medel |
| Övervakningspunkter | Blodstatus, lever- och njurfunktion, hjärtfunktion (hjärttoxicitet är dosbegränsande) |
| Hanteringsskydd | Ja, hantering enligt föreskrifter för cytostatika |

---

### Säkerhetsaspekter

- **Läkemedelsinteraktioner**: 387 interaktioner registrerade. Bland de allvarligaste (Major) finns cisaprid, dolasetron, papaverin, deferipron och macimorelin. Måttliga interaktioner omfattar bland annat klaritromycin, levofloxacin, ondansetron, granisetron, palonosetron, famotidin och loperamid.

Se i övrigt produktresumén för varningar och kontraindikationer.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen är mekanistiskt rimlig, men ingen studie undersöker daunorubicin direkt vid Hodgkins lymfom, och doxorubicin är redan etablerat standardval. Evidensnivån bedöms därför som L5.

**För att gå vidare krävs:**
- Studier eller jämförande data som direkt undersöker daunorubicin vid Hodgkins lymfom
- Belägg för fördel jämfört med doxorubicin i ABVD-liknande regimer
- Bedömning av hjärtsäkerhet och kumulativ antracyklindos
- Komplettering av varningar och kontraindikationer från produktresumén

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för denna sida. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning); modellens förutsägelser, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-19 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur amerikansk produktinformation | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa | [DailyMed: daunorubicin hydrochloride prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff6b9bd4-8a9f-400f-a0b9-70e25fa8a28f) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

