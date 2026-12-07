---
layout: default
title: Filgrastim
parent: Endast modellprediktion (L5)
nav_order: 196
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-07
monitor_inn: "FILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
description: "Filgrastim: predikterad ny indikation Primary release disorder of platelets (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 8 (giltiga: 8)"
---

# Filgrastim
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

## Filgrastim: Primary release disorder of platelets
{: .text-alpha }

---

## Sammanfattning

Filgrastim är en tillväxtfaktor för vita blodkroppar (G-CSF) som ursprungligen används vid kronisk och medfödd neutropeni, bland annat svår medfödd neutropeni och cyklisk hematopoes. TxGNN-modellen förutsäger att läkemedlet kan vara effektivt mot **primär frisättningsstörning av trombocyter**, men förutsägelsen saknar helt stöd i form av **kliniska prövningar** och **publikationer** för just denna sjukdom. Evidensen består enbart av en modellpoäng, och ett biologiskt samband är inte känt.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Primary release disorder of platelets |
| TxGNN-förutsägelsepoäng | 1.0000 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 8 av 8) |
| Antal godkännanden | 8 (giltiga: 8) |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig. Baserat på känd information är filgrastim en G-CSF som verkar på stamceller i den neutrofila cellinjen. Dess effekt vid neutropeni är väl känd, men det finns inget etablerat samband med trombocytfunktion eller trombocyternas frisättningsmekanismer.

Neutropeni och trombocytfrisättningsstörningar är båda ärftliga hematologiska tillstånd, men deras orsaker skiljer sig åt: filgrastim påverkar neutrofilernas bildning, medan trombocytstörningen gäller trombocyternas funktion.

Förutsägelsen bör därför ses som en hypotes av låg trovärdighet utan mekanistiskt stöd.

---

## Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande för den förutsagda indikationen *primär frisättningsstörning av trombocyter*.

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 11325 | Neupogen | Injektionsvätska, lösning | Amgen Europe B.V. | Godkänd |
| EMEA/H/C/000825 | Ratiograstim | – | Ratiopharm GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000827 | Tevagrastim | – | Teva GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000917 | Zarzio | – | Sandoz GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000918 | Filgrastim Hexal | – | Hexal AG | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/001142 | Nivestim | – | Pfizer Europe MA EEIG | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/003956 | Accofil | – | Accord Healthcare S.L.U. | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/006400 | Zefylti | – | CuraTeQ Biologics (Malta) Limited | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

## Säkerhetsaspekter

**Läkemedelsinteraktioner** (databasen visar totalt 100 interaktioner; samtliga i det redovisade urvalet är av måttlig allvarlighetsgrad):

- Radioaktiva läkemedel och diagnostika: jobenguan (I-131), fludeoxiglukos (18F), ibritumomab tiuxetan, tositumomab (med och utan I-131)
- Cytostatika och immunmodulerande läkemedel: paklitaxel, merkaptopurin, trimetrexat, azacitidin, bendamustin, altretamin, arsenik­trioxid, asparaginas
- Målriktade läkemedel och antikroppar: abemaciklib, acalabrutinib, avapritinib, alemtuzumab, belantamab mafodotin
- Övriga: levamisol, aldesleukin

Se produktresumén för säkerhetsinformation i övrigt, inklusive varningar och kontraindikationer.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Det enda som stöder förutsägelsen är en modellpoäng. Det finns inga prövningar eller publikationer, och ingen känd mekanism kopplar G-CSF till trombocytfrisättning.

**För att gå vidare krävs:**
- Hämta verkningsmekanismen från DrugBank för att kunna bedöma ett eventuellt mekanistiskt samband.
- Hämta varningar och kontraindikationer från produktresumén i det svenska godkännandet, vilket krävs för säkerhetsgranskning.
- Göra en systematisk litteratursökning efter filgrastim vid trombocytfunktionsstörningar.
- Ta fram prekliniska data som visar en biologisk koppling, innan kliniska studier övervägs.

<!-- review:begin se-lic-20261106-filgrastim-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Ta fram prekliniska data som visar en biologisk koppling, innan kliniska studier övervägs. / Notera att det enda svenska godkännandet är indraget, vilket påverkar tillgängligheten.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-filgrastim-1 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Notera att det enda svenska godkännandet är indraget, vilket påverkar tillgängligheten” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-12 | Tabell: 1 godkännande (11325) är godkänd, inte indragna | Ersatt av den programgenererade licenstabellen (tidigare: Rättad) | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

