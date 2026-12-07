---
layout: default
title: Plerixafor
parent: Endast modellprediktion (L5)
nav_order: 355
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-08
monitor_inn: "PLERIXAFOR"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "bronchitis", "vulvar melanoma (disease)", "myeloid leukemia"]
description: "Plerixafor: predikterad ny indikation CMM7 (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 7 (giltiga: 6)"
---

# Plerixafor
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **6** st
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

## Plerixafor: CMM7
{: .text-alpha }

---

## Sammanfattning

Plerixafor används som stamcellsmobiliserande läkemedel hos patienter med plasmacellsmyelom (multipelt myelom) och non-Hodgkin-lymfom som ska genomgå autolog stamcellstransplantation. TxGNN-modellen förutsäger att det kan vara effektivt mot **indolent plasmacellsmyelom**, med en mycket hög förutsägelsepoäng. Det finns dock **inga kliniska prövningar och ingen publicerad litteratur** för just denna förutsägelse, så evidensen består enbart av modellens beräkning.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | CMM7 |
| TxGNN-förutsägelsepoäng | 0.9934 |
| Evidensnivå | L5 (endast modellförutsägelse) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 6 av 7) |
| Antal godkännanden | 7 (giltiga: 6) |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i den sammanställda datan. Läkemedlets målproteiner är dock kända: plerixafor binder till kemokinreceptorn **CXCR4** och även till **ACKR3**. Som CXCR4-antagonist stör plerixafor kopplingen mellan CXCR4 och signalmolekylen CXCL12. Denna koppling får normalt blodstamceller och myelomceller att hålla sig fast i benmärgens skyddande nischer.

Det finns därför en biologisk logik. Plerixafor används redan vid plasmacellsmyelom, men då för att frigöra friska stamceller till blodet inför transplantation, inte för att behandla sjukdomen. Om samma mekanism kan lossa myelomceller från benmärgen skulle det i teorin kunna göra dem mer sårbara, eller bromsa sjukdomen i ett tidigt skede.

Detta är i nuläget en hypotes. Den bygger enbart på modellens förutsägelse. Det saknas studier som visar att plerixafor har någon sjukdomsmodifierande effekt vid indolent myelom.

---

## Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande.

---

## Litteraturbevis

Ingen relaterad litteratur tillgänglig för närvarande.

<!-- review:begin se-lic-20261106-plerixafor-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Samtliga fyra godkännanden är indragna, och ingen av dem har någon registrerad indikationstext.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-plerixafor-1 -->

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 62455 | Plerixafor Teva | Injektionsvätska, lösning | TEVA GmbH | Godkänd |
| 63928 | Plerixafor Viatris | Injektionsvätska, lösning | Viatris Limited | Avregistrerad |
| 62428 | Plerixafor Vivanta | Injektionsvätska, lösning | Vivanta Generics s.r.o. | Godkänd |
| 62431 | Plerixafor Seacross | Injektionsvätska, lösning | Seacross Pharma (Europe) Limited | Godkänd |
| EMEA/H/C/001030 | Mozobil | – | Sanofi B.V. | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/005943 | Plerixafor Accord | – | Accord Healthcare S.L.U. | Godkänd (centralt EU-godkännande, EMA) |

Tabellen visar 6 av 7 godkännanden i uppgifterna.

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

## Säkerhetsaspekter

- **Möjliga kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumén): trombocytopeni, nedsatt njurfunktion och leukemi.
- **Läkemedelsinteraktioner:** Inga läkemedelsinteraktioner med andra substanser finns registrerade. Datan visar endast plerixafors farmakologiska målproteiner, CXCR4 och ACKR3.

Produktresumén med fullständiga varningar och kontraindikationer ingår inte i den sammanställda datan. Se produktresumén för säkerhetsinformation.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen för indolent plasmacellsmyelom har hög modellpoäng men saknar helt stöd i kliniska prövningar och litteratur (L5).

<!-- review:begin se-lic-20261106-plerixafor-2 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Förutsägelsen för indolent plasmacellsmyelom har hög modellpoäng men saknar helt stöd i kliniska prövningar och litteratur (L5). Dessutom är alla svenska godkännanden indragna.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-plerixafor-2 -->

**För att gå vidare krävs:**
- Prekliniska data och sedan kliniska studier som visar att plerixafor påverkar sjukdomsförloppet vid indolent myelom, och inte bara stamcellsmobilisering.
- Produktresumé med varningar och kontraindikationer samt uppgifter om verkningsmekanismen, för en fullständig säkerhetsbedömning.
- Klarhet om läkemedlets tillgänglighet i Sverige.
- Överväg att i första hand utvärdera den lägre rankade förutsägelsen **myeloisk leukemi**. Där finns i den sammanställda datan 27 kliniska prövningar (främst fas 1–2) och 20 publikationer som testar plerixafor som kemosensibiliserande behandling. Evidensen graderas där som L2, men inga fas 3-studier finns och flera prövningar avslutades i förtid.

<!-- review:begin se-lic-20261106-plerixafor-3 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Klarhet om läkemedlets tillgänglighet i Sverige, eftersom alla godkännanden är indragna.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-plerixafor-3 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Samtliga fyra godkännanden är indragna, och ingen av dem har någon registrerad indikationstext” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”Dessutom är alla svenska godkännanden indragna” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”eftersom alla godkännanden är indragna” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

