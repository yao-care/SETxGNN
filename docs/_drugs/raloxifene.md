---
layout: default
title: Raloxifene
parent: Endast modellprediktion (L5)
nav_order: 374
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-07
monitor_inn: "raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
description: "Raloxifene: predikterad ny indikation Duodenal ulcer (disease) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 4 (giltiga: 4)"
---

# Raloxifene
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

## Raloxifene: Duodenal ulcer (disease)
{: .text-alpha }

---

## Sammanfattning

Raloxifen är en selektiv östrogenreceptormodulator (SERM) som ursprungligen användes för behandling av postmenopausal osteoporos. I de data som sammanställts för denna rapport finns dock **inga kliniska prövningar och ingen publicerad litteratur** som stöder förutsägelsen, så den vilar enbart på en modellberäkning.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Duodenal ulcer (disease) |
| TxGNN-förutsägelsepoäng | 0.9972 |
| Evidensnivå | L5 (endast modellförutsägelse) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 4 av 4) |
| Antal godkännanden | 4 (giltiga: 4) |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i de sammanställda data. Raloxifen är allmänt känt som en SERM med östrogenliknande effekt i ben och motverkande effekt i bröst- och livmodervävnad. Det är grunden för effekten vid osteoporos efter klimakteriet.

Något väletablerat samband mellan denna mekanism och duodenalsår har inte kunnat identifieras. Duodenalsår orsakas framför allt av *Helicobacter pylori*-infektion, syrasekretion och nedsatt slemhinneskydd, och inga kända mekanismer kopplar SERM-aktivitet till dessa processer.

Förutsägelsen bör därför ses som en hypotes att granska, inte som ett underlag för behandling.

Bland övriga förutsägelser finns **hypoalfalipoproteinemi** (låg HDL-nivå), där en möjlig men obekräftad koppling via lipidpåverkan finns. Även för denna saknas kliniska data.

<!-- review:begin se-lic-20261106-raloxifene-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Båda godkännandena är för oral användning och avregistrerade, så läkemedlet har för närvarande inget giltigt godkännande i Sverige.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-raloxifene-1 -->

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 44938 | Raloxifen STADA | Filmdragerad tablett | STADA Arzneimittel AG | Godkänd |
| 59656 | Raloxifen Ebb | Filmdragerad tablett | Ebb Medical AB | Godkänd |
| EMEA/H/C/000184 | Evista | – | Substipharm | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/001075 | Raloxifene Teva | – | Teva B.V. | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

## Säkerhetsaspekter

**Kontraindikationer enligt kunskapsgrafen** (härledda från TxGNN-grafen, inte från produktresumétext):

- Hypertoni / högt blodtryck
- Leversjukdom
- Gallblåsesjukdom
- Förmaksflimmer
- Hypertriglyceridemi
- Tromboflebit
- Kranskärlssjukdom
- Stroke, cerebrovaskulära sjukdomar, hjärninfarkt och övergående ischemisk attack (TIA)
- Lungemboli
- Retinal artärocklusion
- Trombofili
- Antifosfolipidsyndrom
- Nedsatt njurfunktion
- Vertebrobasilär insufficiens

Mönstret pekar mot risk för tromboembolism och kardiovaskulära händelser, vilket är relevant eftersom en ny indikation kan gälla patienter med andra bakgrundssjukdomar än osteoporospatienter.

**Läkemedelsinteraktioner:** Totalt har **129 möjliga interaktioner** identifierats, men interaktionsnivån är angiven som "okänd" för de som visats. Exempel på läkemedel med registrerade interaktioner är kalcitriol, pantoprazol, omeprazol, lansoprazol, sukralfat, metformin, glimepirid, simvastatin, doxycyklin och tetracyklin. Observera att flera av dessa (till exempel protonpumpshämmare och sukralfat) ofta används vid just magtarmsjukdomar, vilket är relevant för den förutsagda indikationen. Svårighetsgrad och klinisk betydelse behöver kontrolleras separat.

Se produktresumén för fullständiga varningar och försiktighetsåtgärder.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen för duodenalsår bygger enbart på en modellberäkning (evidensnivå L5), utan kliniska prövningar eller litteratur, och ett rimligt mekanistiskt samband saknas.

<!-- review:begin se-lic-20261106-raloxifene-2 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Förutsägelsen för duodenalsår bygger enbart på en modellberäkning (evidensnivå L5), utan kliniska prövningar eller litteratur, och ett rimligt mekanistiskt samband saknas. Dessutom är samtliga svenska godkännanden avregistrerade och säkerhetsprofilen innehåller betydande tromboembolisk och kardiovaskulär risk.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-raloxifene-2 -->

**För att gå vidare krävs:**
- Hämta verkningsmekanismdata (till exempel från DrugBank) och analysera eventuella mekanistiska kopplingar till duodenalsår.
- Hämta och granska produktresumé från Läkemedelsverket (MPA) för varningar och kontraindikationer, vilket är ett blockerande datagap.
- Göra en systematisk litteratur- och prövningssökning för raloxifen vid duodenalsår och andra magtarmsjukdomar.
- Överväga prekliniska studier om en biologisk hypotes kan formuleras.
- Klargöra regulatorisk väg.
- Bedöma de övriga förutsägelserna (till exempel hypoalfalipoproteinemi) separat, om en lipidrelaterad hypotes ska prioriteras.

<!-- review:begin se-lic-20261106-raloxifene-3 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Klargöra regulatorisk väg, eftersom inget giltigt godkännande finns i Sverige.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-raloxifene-3 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Båda godkännandena är för oral användning och avregistrerade, så läkemedlet har för närvarande inget giltigt godkännande i Sverige” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”Dessutom är samtliga svenska godkännanden avregistrerade och säkerhetsprofilen innehåller betydande tromboembolisk och kardiovaskulär risk” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”eftersom inget giltigt godkännande finns i Sverige” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

