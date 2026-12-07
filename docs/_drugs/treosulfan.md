---
layout: default
title: Treosulfan
parent: Endast modellprediktion (L5)
nav_order: 436
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-07
monitor_inn: "TREOSULFAN"
predicted_indications: ["diabetic cataract"]
description: "Treosulfan: predikterad ny indikation Diabetic cataract (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 2 (giltiga: 2)"
---

# Treosulfan
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **1** st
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

## Treosulfan: Diabetic cataract
{: .text-alpha }

---

## Sammanfattning

Treosulfan är ett alkylerande cytostatikum som används i konditioneringsbehandling inför blodstamcellstransplantation. Den ursprungliga indikationen finns inte angiven i den svenska licensen. Förutsägelsen bygger enbart på modellen.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Diabetic cataract |
| TxGNN-förutsägelsepoäng | 0.9901 |
| Evidensnivå | L5 (endast modellförutsägelse) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 2 av 2) |
| Antal godkännanden | 2 (giltiga: 2) |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i de data som sammanställts för rapporten. Treosulfan är känt som ett bifunktionellt alkylerande ämne. Det är ett prodrug som omvandlas till epoxidmellanprodukter som korsbinder DNA, och det används före blodstamcellstransplantation.

Något trovärdigt mekanistiskt samband med diabetisk katarakt kan inte påvisas. Diabetisk katarakt orsakas framför allt av aktivering av polyolvägen, osmotisk och oxidativ stress i linsepitelet, aldosreduktasaktivitet och proteinglykering. Ett cytotoxiskt, DNA-skadande läkemedel är biologiskt osannolikt att ge nytta vid ett degenerativt linstillstånd. Alkylerande ämnen och konditioneringsbehandlingar är dessutom förknippade med ögonrisker, bland annat kataraktutveckling efter transplantation.

Den höga poängen är därför sannolikt en artefakt av grafmodellen och inte en meningsfull signal.

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 58317 | Treosulfan Tillomed | Pulver till infusionsvätska, lösning | Tillomed Pharma GmbH | Godkänd |
| EMEA/H/C/004751 | Trecondi | – | medac Gesellschaft für klinische Spezialpräparate mbH | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

## Cytotoxicitet

| Post | Innehåll |
|------|------|
| Cytotoxicitetsklassificering | Konventionell cytotoxisk (alkylerande ämne) |
| Myelosuppressionsrisk | Hög. Myelosuppression är en förväntad effekt vid konditioneringsbehandling. |
| Emetogenicitetsklassificering | Se produktresumén för varningar och försiktighetsåtgärder |
| Övervakningspunkter | Blodstatus, lever- och njurfunktion samt neurologiska symtom (kramper) |
| Hanteringsskydd | Hantering enligt gällande föreskrifter för cytotoxiska läkemedel |

Anmärkning: Klassificeringen av myelosuppression och övervakningspunkterna baseras på läkemedlets kända toxicitetsprofil (myelosuppression, kramper, sekundär malignitet). Detaljerade varningar från produktresumén ingår inte i de data som sammanställts.

---

## Säkerhetsaspekter

Se produktresumén för säkerhetsinformation. Inga varningar, kontraindikationer eller läkemedelsinteraktioner finns i de data som sammanställts. Läkemedlets kända toxicitet (myelosuppression, kramper, sekundär malignitet) gör att risk–nyttabalansen är ogynnsam vid en icke livshotande ögonsjukdom.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen stöds endast av modellpoängen (evidensnivå L5), utan kliniska prövningar, litteratur eller trovärdig mekanism.

<!-- review:begin se-lic-20261106-treosulfan-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Förutsägelsen stöds endast av modellpoängen (evidensnivå L5), utan kliniska prövningar, litteratur eller trovärdig mekanism. Läkemedlet är dessutom starkt toxiskt och har bara avregistrerade godkännanden i Sverige.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-treosulfan-1 -->

**För att gå vidare krävs:**
- Hämta produktresumén från Läkemedelsverket för att komplettera varningar och kontraindikationer.
- Komplettera verkningsmekanismdata från DrugBank.
- Genomföra prekliniska studier som visar ett mekanistiskt samband mellan treosulfan och mekanismerna bakom diabetisk katarakt (till exempel polyolvägen och oxidativ stress).
- Bedöma administreringsvägens kompatibilitet. Treosulfan finns endast som infusionsvätska, och en ögonindikation skulle sannolikt kräva en annan beredningsform.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Läkemedlet är dessutom starkt toxiskt och har bara avregistrerade godkännanden i Sverige” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

