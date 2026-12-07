---
layout: default
title: Abacavir
parent: Endast modellprediktion (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
monitor_inn: "abacavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-07
description: "Abacavir: predikterad ny indikation Simian immunbristvirusinfektion (simian immunodeficiency virus infection) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 8 (giltiga: 7)"
---

# Abacavir
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **3** st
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

## Abakavir: Nukleosidanalog, omvänt transkriptashämmare → Simian immunbristvirusinfektion (simian immunodeficiency virus infection)
{: .text-alpha }

---

### Sammanfattning

Abakavir är en nukleosidanalog som hämmar omvänt transkriptas och används mot hiv-infektion. TxGNN-modellen förutsäger att läkemedlet kan vara effektivt mot **simian immunbristvirusinfektion (simian immunodeficiency virus infection)**. Underlaget består av **0 kliniska prövningar** och **1 publikation**, en in vitro-studie av känslighet hos virus, vilket ger endast indirekt stöd.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Simian immunbristvirusinfektion (simian immunodeficiency virus infection) |
| TxGNN-förutsägelsepoäng | 0,9979 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 7 av 8) |
| Antal godkännanden | 8 (giltiga: 7) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

Abakavir är en karbocyklisk guanosinanalog som hämmar omvänt transkriptas (NRTI). Enligt ChEMBL (EMBL-EBI) är den registrerade verkningsmekanismen för Abacavir (inofficiell översättning): ”Hämmare av omvänt transkriptas hos humant immunbristvirus typ 1”. Engelsk originaltext: "Human immunodeficiency virus type 1 reverse transcriptase inhibitor" ([ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288), CC BY-SA 3.0; hämtad 2026-12-01).

Simian immunbristvirus (SIV) är ett lentivirus nära besläktat med hiv och har ett homologt omvänt transkriptas. Den mekanistiska rimligheten är därför hög, vilket stämmer med den höga förutsägelsepoängen.

Samtidigt är detta i praktiken samma antivirala mekanism som vid den ursprungliga användningen, tillämpad på ett virus hos icke-mänskliga primater. Det är inte en ny behandling för människor. Den enda tillgängliga studien undersöker känslighet i laboratoriemiljö och ger bara indirekt evidens.

---

### Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande.

---

### Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro-känslighetsstudie / översikt | Antiviral therapy | Studien jämförde aktiviteten hos 16 godkända läkemedel och ett experimentellt läkemedel mot HIV-2, SIV och SHIV. Den ger vägledning för behandling och profylax efter exponering, men är indirekt evidens. |

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 64835 | Abacavir 2care4 | Filmdragerad tablett | 2care4 ApS | Avregistrerad |
| EMEA/H/C/000252 | Ziagen | – | ViiV Healthcare B.V. | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000581 | Kivexa | – | ViiV Healthcare BV | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/002754 | Triumeq | – | ViiV Healthcare B.V. | Godkänd (centralt EU-godkännande, EMA) |

Tabellen visar 4 av 8 godkännanden i uppgifterna.

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

Övriga godkännanden i de lokala uppgifterna gäller kombinationsprodukter och beskrivs inte här.

---

### Cytotoxicitet

Abakavir är ett antiviralt läkemedel och inte ett antineoplastiskt läkemedel, så denna sektion är inte tillämplig.

---

### Säkerhetsaspekter

- **Läkemedelsinteraktioner**: 93 interaktioner är registrerade. Måttliga interaktioner finns med naltrexon och orlistat. Interaktioner med okänd allvarlighetsgrad är bland annat registrerade med metformin, omeprazol, pantoprazol, lansoprazol, morfin, prednison, vankomycin och amfotericin B.

Se produktresumén för övrig säkerhetsinformation, eftersom varningar och kontraindikationer inte finns i de sammanställda uppgifterna.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Det finns inga kliniska prövningar och endast en indirekt in vitro-studie som inte direkt visar behandlingseffekt. Förutsägelsen är i praktiken en veterinär- eller modellmässig utvidgning av den befintliga antivirala verkan, inte en ny human indikation.

**För att gå vidare krävs:**
- Studier som direkt undersöker abakavirs effekt mot SIV, med resultat som kan särskiljas från kombinationsbehandling
- Tydlig definition av ett relevant användningsområde för människor, eller bedömning av om förutsägelsen enbart är relevant för djurmodeller
- Komplettering av verkningsmekanism samt varningar och kontraindikationer från produktresumén

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för denna sida. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning); modellens förutsägelser, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-12-01 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur databasen ChEMBL | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa (reviderad 2026-12-01; tidigare version sparad i posten) | [ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

