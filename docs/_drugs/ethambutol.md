---
layout: default
title: Ethambutol
parent: Endast modellprediktion (L5)
nav_order: 176
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
description: "Ethambutol: predikterad ny indikation Epiglottitis (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 1 (giltiga: 1)"
---

# Ethambutol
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

## Ethambutol: Epiglottitis
{: .text-alpha }

---

## Sammanfattning

Etambutol är ett antimykobakteriellt läkemedel som ursprungligen används vid behandling av **lungtuberkulos**. TxGNN-modellen förutsäger att det kan vara effektivt mot **epiglottit** med mycket hög modellpoäng (0,9990), men det finns **inga kliniska prövningar** och endast **en relevant publikation** (en retrospektiv fallserie om struptuberkulos).

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Epiglottitis |
| TxGNN-förutsägelsepoäng | 0.9990 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 1 av 1) |
| Antal godkännanden | 1 (giltiga: 1) |
| Rekommenderat beslut | Avvakta |

---

## Varför är denna förutsägelse rimlig?

Enligt ChEMBL (EMBL-EBI) är den registrerade verkningsmekanismen för Ethambutol (inofficiell översättning): ”Arabinosyltransferas A-hämmare”. Engelsk originaltext: "Arabinosyltransferase A inhibitor" ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; hämtad 2026-12-01). Etambutol är dock allmänt känt som ett läkemedel mot mykobakterier. Det hämmar arabinosyltransferas och stör därmed uppbyggnaden av arabinogalaktan i mykobakteriernas cellvägg.

Sambandet mellan lungtuberkulos och epiglottit är **indirekt**. Den enda relaterade publikationen beskriver struptuberkulos, där epiglottis ibland är angripen som en del av en tuberkulossjukdom som behandlas med en standardkombination som innehåller etambutol. Det är alltså den befintliga tuberkulosindikationen som visar sig i ett annat organ, och inte en ny användning.

Mekanistiskt finns ingen anledning att tro att etambutol fungerar mot de vanliga orsakerna till epiglottit, såsom *Haemophilus influenzae* typ b och streptokocker.

---

## Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Fallserie (retrospektiv) | The European respiratory journal | 41 fall av struptuberkulos 1975–1985. Alla hade aktuell eller tidigare lungtuberkulos. Epiglottis var den näst vanligaste lokalisationen. Patienterna behandlades vanligen med isoniazid, rifampicin och etambutol. |

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 16899 | Rimstar | Filmdragerad tablett | Sandoz A/S | Godkänd |

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

---

## Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumén): njursjukdom, pyouretär, gikt, diabetesretinopati, diabetisk katarakt och synnervsinflammation (optikusneurit).
- **Läkemedelsinteraktioner:** Totalt 112 interaktioner är registrerade. Bland de som klassats som måttliga finns metronidazol, pikosulfat, naltrekson, rosuvastatin, simvastatin, tinidazol och aluminiumhydroxid.

Varnings- och kontraindikationstext från produktresumén saknas. Se produktresumén för fullständig säkerhetsinformation.

---

## Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Det finns inga kliniska prövningar och ingen mekanistisk grund för effekt vid epiglottit, som oftast orsakas av andra bakterier än mykobakterier. Den enda stödjande litteraturen handlar om tuberkulos i struphuvudet, vilket redan omfattas av den befintliga tuberkulosindikationen.

<!-- review:begin se-lic-20261106-ethambutol-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Den enda stödjande litteraturen handlar om tuberkulos i struphuvudet, vilket redan omfattas av den befintliga tuberkulosindikationen. / Läkemedlets enda svenska godkännande är avregistrerat.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-ethambutol-1 -->

**För att gå vidare krävs:**
- Uppgifter om verkningsmekanism och säkerhetsinformation (varningar och kontraindikationer) från produktresumén.
- Experimentella eller kliniska data som visar aktivitet mot de bakterier som vanligen orsakar epiglottit.
- En bedömning av om det finns ett medicinskt behov som inte redan täcks av nuvarande standardbehandling.

**Övriga förutsagda indikationer:** Laryngit, meningokockinfektion, peritonit och infektiös mellanörsinflammation har också undersökts. De saknar kliniska prövningar. Litteraturen för laryngit och peritonit gäller i huvudsak tuberkulos i dessa organ, vilket redan ligger inom den befintliga indikationen. För meningokockinfektion och mellanöronsinflammation finns ingen litteratur alls, och etambutol saknar mekanistisk verkan mot de aktuella bakterierna. De bedöms därför också som **Avvakta**.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning).

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Läkemedlets enda svenska godkännande är avregistrerat” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-12-01 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur databasen ChEMBL | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

