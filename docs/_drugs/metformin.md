---
layout: default
title: Metformin
parent: Endast modellprediktion (L5)
nav_order: 281
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "metformin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
description: "Metformin: predikterad ny indikation Fokalt stelbenssyndrom (focal stiff limb syndrome) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): minst 20"
---

# Metformin
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **5** st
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

## Metformin: Fokalt stelbenssyndrom (focal stiff limb syndrome)
{: .text-alpha }

---

## Sammanfattning

Metformin är ett läkemedel som ursprungligen används för att behandla typ 2-diabetes. TxGNN-modellen förutsäger att det kan vara effektivt mot **fokalt stelbenssyndrom** (focal stiff limb syndrome), med en mycket hög modellpoäng. Det finns dock **inga kliniska prövningar och ingen publicerad litteratur** som stöder denna riktning, så förutsägelsen bygger enbart på en datormodell.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Fokalt stelbenssyndrom (focal stiff limb syndrome) |
| TxGNN-förutsägelsepoäng | 0.9945 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: minst 20) |
| Antal godkännanden | minst 20 |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig. Baserat på känd information är metformin ett blodsockersänkande läkemedel vid typ 2-diabetes. Dess effekt vid den indikationen är väletablerad, och metformin har beskrivits påverka bland annat AMPK-signalering och inflammation. Mekanistiskt är det dock inte visat att detta kan tillämpas på fokalt stelbenssyndrom.

Fokalt stelbenssyndrom hör till spektrumet av stelhetssyndrom (stiff-person-spektrumet). Det anses vara autoimmunt och innebär nedsatt GABA-förmedlad hämning, ofta med antikroppar mot GAD65. Ingen direkt koppling till metforminets verkningssätt finns i underlaget.

Den höga poängen kommer från TxGNN-modellen (deep learning) och kan spegla likheter som modellen har lärt sig mellan relaterade sjukdomar, inte biologisk evidens. Anti-GAD65-autoimmunitet är kopplad till autoimmun diabetes, vilket kan göra att ett diabetesläkemedel hamnar nära sjukdomen i modellens lärda samband. Det är sannolikt en effekt av dessa likheter snarare än ett terapeutiskt resonemang.

Övriga förutsagda indikationer har liknande svaga underlag:

| Förutsagd indikation | Poäng | Kommentar |
|------|------|------|
| Klassiskt stelmanssyndrom (classic stiff person syndrome) | 0,9940 | Autoimmun sjukdom; troligen grafartefakt via GAD65-kopplingen till diabetes |
| Opsismodysplasi | 0,9940 | Sällsynt skelettsjukdom med INPPL1-mutation (insulin-/PI3K-signalering); endast teoretisk koppling |
| Tiaminresponsivt dysfunktionssyndrom | 0,9940 | Metformin åtgärdar inte det underliggande tiaminrelaterade defekten |

---

## Marknadsinformation Sverige

Inga godkännanden har en angiven indikationstext i de sammanställda data. Nedan visas fem av dem.

<!-- review:begin se-lic-20261106-metformin-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Samtliga 20 godkännanden är avregistrerade. Inga godkännanden har en angiven indikationstext i de sammanställda data.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-metformin-1 -->

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 27729 | Metformin Bluefish | Filmdragerad tablett | Bluefish Pharmaceuticals AB | Godkänd |
| 27669 | Metformin Aurobindo | Filmdragerad tablett | Aurobindo Pharma (Malta) Limited | Godkänd |
| 10799 | Glucophage | Filmdragerad tablett | Merck Santé s.a.s. | Godkänd |
| 41978 | Metformin Actavis | Filmdragerad tablett | Actavis Group PTC ehf. | Godkänd |
| 53521 | Metformin Sandoz | Filmdragerad tablett | Sandoz A/S | Godkänd |

Tabellen visar 5 av minst 20 godkännanden; uppgifterna innehåller bara en del av godkännandena, så listan kan vara ofullständig.

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

---

## Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (hämtade från en kunskapsgraf, inte från produktresumén): leversvikt, leversjukdom, njursjukdom, pankreatit, gallblåsesjukdom, kronisk hjärtsvikt, adrenokortikal insufficiens, sjukdom i tymus samt hypofysär insufficiens och besläktade tillstånd (bl.a. hypogonadotrop hypogonadism, tillväxthormonbrist, Kallmanns syndrom och Sheehans syndrom).
- **Läkemedelsinteraktioner**: Totalt 642 interaktioner är registrerade. Bland dem som listats finns två av allvarlig grad (**Major**):
  - **Acetazolamid**
  - **Etanol (alkohol)**

  Flera interaktioner av måttlig grad (Moderate) finns också, bland annat med dolutegravir, abemaciklib, hydroklortiazid, ibuprofen, ketorolak, nifedipin, etinylestradiol, hydrokortison, adrenalin, salbutamol, formoterol, fenylefrin, pseudoefedrin och ranitidin. Interaktioner med acarbos och topikala kortikosteroider bedöms som lindriga (Minor).

Produktresumés varningar och kontraindikationer ingick inte i underlaget. Se produktresumén för fullständig säkerhetsinformation.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen är enbart en modellprognos (evidensnivå L5) utan kliniska prövningar eller litteratur, och ingen mekanistisk koppling är känd. Dessutom saknas produktresuméns säkerhetsdata.

<!-- review:begin se-lic-20261124b-metformin-1 -->

> **Granskningsrättelse (2026-11-24)**: Ursprungligen stod det: ”Förutsägelsen är enbart en modellprognos (evidensnivå L5) utan kliniska prövningar eller litteratur, och ingen mekanistisk koppling är känd. Dessutom saknas giltiga godkännanden i Sverige, och produktresuméns säkerhetsdata saknas.” Borttaget: uppgiften att godkännandena är indragna, avregistrerade eller saknar giltig status stämde inte med Läkemedelsverkets uppgifter, där det finns godkännanden med registreringsstatus Godkänd. Endast den felaktiga uppgiften har ändrats. Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261124b-metformin-1 -->

**För att gå vidare krävs:**
- Hämta och granska produktresumén från Läkemedelsverket (varningar och kontraindikationer).
- Komplettera data om metforminets verkningsmekanism (t.ex. via DrugBank).
- Genomföra en systematisk litteratursökning och en sökning efter kliniska prövningar för fokalt stelbenssyndrom och klassiskt stelmanssyndrom.
- Undersöka om en biologiskt rimlig mekanism finns, till exempel via prekliniska studier, innan fortsatta steg övervägs.
- Klargöra marknadsläget i Sverige.

<!-- review:begin se-lic-20261201s-metformin-1 -->

> **Granskningsrättelse (2026-12-01)**: Ursprungligen stod det: ”Klargöra marknadsläget: läkemedlet är marknadsfört och 20 giltiga godkännanden finns.” Fasta antal och statusuppgifter för godkännandena har tagits bort (granskning 2026-12-01) eftersom de ändras med Läkemedelsverkets veckovisa uppgifter; aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261201s-metformin-1 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Samtliga 20 godkännanden är avregistrerade” | Rättad | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-24 | Rättat: godkännandena är inte indragna/ogiltiga | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |
| 2026-12-01 | „premiss om fast status/antal“ → premissen borttagen, övrigt oförändrat | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

