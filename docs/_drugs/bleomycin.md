---
layout: default
title: Bleomycin
parent: Endast modellprediktion (L5)
nav_order: 64
evidence_level: L5
indication_count: 5
monitor_inn: "bleomycin"
predicted_indications: ["cauda equina neoplasm", "adult astrocytic tumour", "primary pulmonary lymphoma", "pulmonary blastoma", "well-differentiated fetal adenocarcinoma of the lung"]
last_modified_at: 2026-11-24
description: "Bleomycin: predikterad ny indikation Caudaequinaneoplasm (cauda equina neoplasm) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 2 (giltiga: 2)"
---

# Bleomycin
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

## Bleomycin: Caudaequinaneoplasm (cauda equina neoplasm)
{: .text-alpha }

## Sammanfattning

Bleomycin är ett cytostatikum som används inom cancerbehandling. TxGNN-modellen förutsäger att det kan vara effektivt mot **caudaequinaneoplasm (cauda equina neoplasm)**. Underlaget består av **0 kliniska prövningar** och **1 publikation** som inte studerar bleomycin eller denna sjukdom direkt, så stödet är i praktiken enbart modellbaserat.

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Caudaequinaneoplasm (cauda equina neoplasm) |
| TxGNN-förutsägelsepoäng | 0.9930 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 2 av 2) |
| Antal godkännanden | 2 (giltiga: 2) |
| Rekommenderat beslut | Avvakta |

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i det data som sammanställts för denna rapport. Det som är allmänt känt är att bleomycin orsakar DNA-strängbrott och därmed är cytotoxiskt. Mekanistiskt skulle det därför kunna vara tillämpbart på vissa tumörer, till exempel groddcellsliknande tumörer.

Den enda publikation som hittats handlar om strålbehandling vid återfall av CNS-germinom efter kemoterapi (där bleomycin ingick i en kombination). Den är inte en bleomycinstudie och säger ingenting om tumörer i cauda equina. Läkemedlets dåliga passage till centrala nervsystemet, och avsaknaden av data för just denna tumörtyp, gör att kopplingen är mycket osäker.

## Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande.

## Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [9440744](https://pubmed.ncbi.nlm.nih.gov/9440744/) | 1998 | Kohortstudie | Journal of Clinical Oncology | Retrospektiv utvärdering av strålbehandling som räddningsbehandling vid CNS-germinom som fått återfall efter primär kemoterapi (karboplatin, etoposid, bleomycin). Studerar inte bleomycin som enskild behandling och inte cauda equina-tumörer. |

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 9165 | Bleomycin Baxter | Pulver till injektions-/infusionsvätska, lösning | Baxter Medical AB | Godkänd |
| 52941 | Bleomycin Accord | Pulver till injektions-/infusionsvätska, lösning | Accord Healthcare B.V. | Godkänd |

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

<!-- review:begin se-lic-20261201s-bleomycin-1 -->

> **Granskningsrättelse (2026-12-01)**: Ursprungligen stod det: ”Båda godkännandena är giltiga.” Fasta antal och statusuppgifter för godkännandena har tagits bort (granskning 2026-12-01) eftersom de ändras med Läkemedelsverkets veckovisa uppgifter; aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261201s-bleomycin-1 -->

## Cytotoxicitet

| Post | Innehåll |
|------|------|
| Cytotoxicitetsklassificering | Konventionell cytotoxisk (DNA-skadande) |
| Myelosuppressionsrisk | Se produktresumén för varningar och försiktighetsåtgärder |
| Emetogenicitetsklassificering | Se produktresumén för varningar och försiktighetsåtgärder |
| Övervakningspunkter | Lungfunktion är särskilt viktig, eftersom lungtoxicitet är välbeskriven i litteraturen. Därutöver blodstatus samt lever- och njurfunktion. Se produktresumén. |
| Hanteringsskydd | Hantering enligt gällande föreskrifter för cytotoxiska läkemedel |

## Säkerhetsaspekter

- **Läkemedelsinteraktioner**: 205 interaktioner finns registrerade. Den enda med angiven allvarlighetsgrad är levofloxacin (mindre). Övriga i urvalet har okänd allvarlighetsgrad, bland annat pantoprazol, palonosetron, aprepitant, morfin, omeprazol, vankomycin, prednison, hydrokortison, klaritromycin och metoklopramid.

Se i övrigt produktresumén för varningar och kontraindikationer.

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen bygger enbart på modellen (poäng 0,9930). Ingen publikation eller prövning studerar bleomycin vid caudaequinaneoplasm, och dålig passage till CNS samt lungtoxicitet gör nytta–riskbalansen osäker.

**För att gå vidare krävs:**
- Prekliniska eller kliniska data som direkt studerar bleomycin vid tumörer i cauda equina eller närliggande ryggmärgstumörer
- Mekanistisk analys av läkemedlets verkningsmekanism och möjlighet att nå tumörvävnad i CNS
- Genomgång av säkerhetsinformationen i produktresumén, särskilt lungtoxicitet

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-12-01 | „fast status/antal“ → borttaget (tabellen står direkt ovanför) | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

