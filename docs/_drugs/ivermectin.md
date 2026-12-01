---
layout: default
title: Ivermectin
parent: Endast modellprediktion (L5)
nav_order: 242
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "neonatal candidiasis", "candida glabrata", "congenital candidiasis", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
description: "Ivermectin: predikterad ny indikation Vulvovaginal candidiasis (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 13 (giltiga: 13)"
---

# Ivermectin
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

## Ivermectin: Vulvovaginal candidiasis
{: .text-alpha }

---

### Sammanfattning

Ivermektin används ursprungligen mot parasitinfektioner, främst strongyloidiasis (stronglyoidesorm) och onkocerkos (flodblindhet). TxGNN-modellen förutsäger att läkemedlet kan vara effektivt mot **vulvovaginal candidiasis**, men det är en ren modellförutsägelse: **0 kliniska prövningar** och **0 publikationer** stöder den. Evidensen är därmed mycket svag, och förutsägelsen bör tolkas med stor försiktighet.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Vulvovaginal candidiasis |
| TxGNN-förutsägelsepoäng | 0.9995 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 13 av 13) |
| Antal godkännanden | 13 (giltiga: 13) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i det underlag som sammanställts för rapporten. Det som är allmänt känt är att ivermektin är ett antiparasitärt läkemedel som verkar på glutamatstyrda kloridkanaler hos ryggradslösa djur. Dessa kanaler är inte ett etablerat mål för svampmedel hos Candida.

Sambandet mellan den ursprungliga indikationen (parasitinfektioner) och den nya (svampinfektion i slidan) är svagt. Poängen kommer från TxGNN-modellen (djupinlärning) och kan spegla likheter som modellen har lärt sig mellan relaterade sjukdomar, till exempel att ivermektinkräm används mot hudsjukdomar, och inte en påvisad farmakologisk grund. Modellens höga poäng (0,9995) bör därför inte tolkas som tecken på verklig effekt.

Andra förutsagda indikationer, som esofageal candidiasis, anogenital HPV-infektion och vulvovaginit, saknar likaså stöd i data.

---

### Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande.

---

### Marknadsinformation Sverige

Ingen indikationstext finns tillgänglig. Fem av dem:

<!-- review:begin se-lic-20261106-ivermectin-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Samtliga 13 godkännanden är avregistrerade. Ingen indikationstext finns tillgänglig.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-ivermectin-1 -->

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 64703 | Efrinter | Kräm | Adalvo Limited | Godkänd |
| 59264 | Scatol | Tablett | 2care4 Generics ApS | Godkänd |
| 61934 | Ivermectin Medical Valley | Tablett | Medical Valley Invest AB | Godkänd |
| 66940 | Ivermectin Aristo | Kräm | Aristo Pharma GmbH | Godkänd |
| 51097 | Soolantra | Kräm | Galderma Nordic AB | Godkänd |

Tabellen visar 5 av 13 godkännanden i uppgifterna.

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

Beredningsformerna är kräm och tablett (oral).

---

### Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumétext): loiasis och filariasis.
- **Läkemedelsinteraktioner**: totalt 101 interaktioner identifierade. Exempel på måttliga interaktioner:
  - Warfarin och dikumarol (påverkan på blödningsrisk)
  - Klaritromycin, aprepitant och kobicistat
  - Etanol
  - Deferasirox och fostamatinib
  - Jod-123 och jod-131
  - Abametapir (topikal)
- Flera ytterligare interaktioner (t.ex. omeprazol, prednison, dexametason, heparin) har okänd allvarlighetsgrad.
- Vid neonatal candidiasis är säkerheten särskilt oroande, eftersom ivermektin generellt inte rekommenderas till mycket små eller lätta barn.

Se produktresumén för fullständiga varningar och kontraindikationer.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen bygger enbart på TxGNN-modellen (djupinlärning). Inga studier, ingen litteratur och ingen känd antifungal mekanism stöder den.
- De enstaka publikationer som hittats för andra förutsagda indikationer (PMID 35835488 om strongyloidiasis och PMID 10098288 om skabb) handlar om andra sjukdomar och utgör inte evidens för candidiasis.

<!-- review:begin se-lic-20261201s-ivermectin-1 -->

> **Granskningsrättelse (2026-12-01)**: Ursprungligen stod det: ”Läkemedlet är marknadsfört i Sverige, och 13 av 13 godkännanden är giltiga.” Fasta antal och statusuppgifter för godkännandena har tagits bort (granskning 2026-12-01) eftersom de ändras med Läkemedelsverkets veckovisa uppgifter; aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261201s-ivermectin-1 -->

**För att gå vidare krävs:**
- In vitro-data som visar antifungal aktivitet av ivermektin mot Candida.
- Enligt avsnittet ”Clinical Pharmacology” i den produktinformation som godkänts av amerikanska FDA (Prescribing Information) för Ivermectin (inofficiell översättning): ”In vitro-studier med humana levermikrosomer och rekombinanta CYP450-enzymer har visat att ivermektin huvudsakligen metaboliseras av CYP3A4.” Engelsk originaltext: "In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4." ([DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd), version från 2024-09-20; hämtad 2026-11-19).
- Produktresumédata om varningar och kontraindikationer från Läkemedelsverket (saknas).
- Prekliniska djurstudier, därefter kontrollerade kliniska prövningar i den aktuella populationen.
- Bedömning av beredningsform och administrationsväg för den nya indikationen.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning).

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Samtliga 13 godkännanden är avregistrerade” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-19 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur amerikansk produktinformation | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-12-01 | „premiss om fast status/antal“ → premissen borttagen, övrigt oförändrat | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

