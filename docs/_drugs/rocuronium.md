---
layout: default
title: Rocuronium
parent: Endast modellprediktion (L5)
nav_order: 385
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-08
description: "Rocuronium: predikterad ny indikation Migrän (migraine disorder) (evidensnivå L5). Ursprunglig indikation: Uppgift saknas i licensdata (neuromuskulär blockad vid anestesi är de…"
monitor_inn: "rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **9** st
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

## Rocuronium: Från neuromuskulär blockad vid anestesi till migrän
{: .text-alpha }

---

### Sammanfattning

Rocuronium är ett muskelrelaxerande läkemedel (icke-depolariserande neuromuskulärt blockerande medel). För denna rapport saknas uppgift om godkänd indikation i de sammanställda svenska licensuppgifterna. TxGNN-modellen (deep learning) förutsäger att det kan vara effektivt mot **migrän** med mycket hög modellpoäng, men det finns **1 klinisk prövning** (en allmän farmakokinetikstudie utan koppling till migrän) och **ingen litteratur** som stöder detta för migrän. Poängen kommer från TxGNN-modellen (deep learning) och kan spegla likheter som modellen lärt sig mellan relaterade sjukdomar, inte biologiskt belägg.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Uppgift saknas i licensdata (neuromuskulär blockad vid anestesi är den kända användningen) |
| Förutsagd ny indikation | Migrän (migraine disorder) |
| TxGNN-förutsägelsepoäng | 0,9990 |
| Evidensnivå | L5 (endast modellförutsägelse) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 7 av 7) |
| Antal godkännanden | 7 (giltiga: 7) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i det sammanställda underlaget. Rocuronium är dock allmänt känt som en kompetitiv antagonist vid nikotinerga acetylkolinreceptorer i den neuromuskulära synapsen, vilket ger tillfällig förlamning av skelettmuskulatur under anestesi.

Något rimligt samband mellan denna mekanism och migrän har inte identifierats. Migrän kopplas till CGRP-signalering, aktivering av trigeminovaskulära banor och kortikal spridande depolarisation, inget av vilket påverkas av blockad av neuromuskulär överföring. Den höga poängen kommer från TxGNN-modellen (deep learning) och kan spegla likheter som modellen lärt sig mellan relaterade sjukdomar, inte biologiskt belägg.

Övriga förutsagda indikationer (migrän med hjärnstammsaura, cauda equina-syndrom, genetisk migränbenägenhet, atrophoderma vermiculata, ulerythema ophryogenes, neurogen blåsa, irritabel tarm, ischiasnervskada och huvudvärksstörning) saknar likaså mekanistiskt stöd och bedöms inte heller vara trovärdiga.

---

### Kliniska prövningar

| Prövningsnummer | Fas | Status | Deltagare | Viktiga fynd |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | Ej tillämpligt | Avslutad | 3 520 | Allmän farmakokinetikstudie på barn som får underdokumenterade läkemedel enligt standardvård. Prövar inte rocuronium mot migrän och ger inga effektdata. Relevans: låg (C). |

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 66601 | Rocuronium bromide Noridem | Injektions-/infusionsvätska, lösning | Noridem Enterprises Ltd | Godkänd |
| 25536 | Rocuronium Fresenius Kabi | Injektions-/infusionsvätska, lösning | Fresenius Kabi AB | Godkänd |
| 62215 | Rocuronium Accord | Injektionsvätska, lösning i förfylld spruta | Accord Healthcare B.V. | Godkänd |
| 25535 | Rocuronium hameln | Injektions-/infusionsvätska, lösning | Hameln Pharma gmbh | Godkänd |
| 25537 | Rocuronium B. Braun | Injektions-/infusionsvätska, lösning | B. Braun Melsungen AG | Godkänd |

Tabellen visar 5 av 7 godkännanden i uppgifterna.

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

---

### Säkerhetsaspekter

- **Läkemedelsinteraktioner**: Totalt 73 interaktioner finns registrerade. Bland de som ingår i det sammanställda underlaget finns:
  - **Allvarliga (Major)**: paromomycin, kanamycin, neomycin (aminoglykosider som kan förstärka den neuromuskulära blockaden).
  - **Måttliga (Moderate)**: bland annat magnesiumsulfat, magnesiumklorid, vankomycin, tetracyklin, doxycyklin, minocyklin, amfotericin B, kortikosteroider (hydrokortison, dexametason, betametason, triamcinolon, prednison), mannitol och metoklopramid.
  - **Lindriga (Minor)**: ranitidin.

Se produktresumén för information om varningar och kontraindikationer.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen för migrän bygger enbart på en modellpoäng utan mekanistiskt stöd, utan relevanta kliniska prövningar och utan litteratur. Rocuronium är ett läkemedel för sjukhusbruk som ger förlamning, vilket gör det olämpligt för en kronisk, icke-akut sjukdom som migrän.

<!-- review:begin se-lic-20261201s-rocuronium-1 -->

> **Granskningsrättelse (2026-12-01)**: Ursprungligen stod det: ”Rocuronium är marknadsfört i Sverige med 6 giltiga godkännanden av 6, men är ett läkemedel för sjukhusbruk som ger förlamning, vilket gör det olämpligt för en kronisk, icke-akut sjukdom som migrän.” Fasta antal och statusuppgifter för godkännandena har tagits bort (granskning 2026-12-01) eftersom de ändras med Läkemedelsverkets veckovisa uppgifter; aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261201s-rocuronium-1 -->

**För att gå vidare krävs:**
- Ett trovärdigt biologiskt eller prekliniskt underlag som kopplar neuromuskulär blockad till migrän (för närvarande saknas det).
- Verkningsmekanismdata och uppgifter om godkänd indikation, varningar och kontraindikationer från produktresumén.
- Utvärdering av om en säker administreringsväg och dosering för icke-anestesiologisk användning ens är möjlig.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-12-01 | „premiss om fast status/antal“ → premissen borttagen, övrigt oförändrat | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

