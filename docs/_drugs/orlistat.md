---
layout: default
title: Orlistat
parent: Endast modellprediktion (L5)
nav_order: 328
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-07
monitor_inn: "ORLISTAT"
predicted_indications: ["hypervitaminosis"]
description: "Orlistat: predikterad ny indikation Hypervitaminosis (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 6 (giltiga: 6)"
---

# Orlistat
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

## Orlistat: Hypervitaminosis
{: .text-alpha }

---

### Sammanfattning

Orlistat är en lipashämmare som ursprungligen användes för behandling av fetma (obesitas), inklusive monogen fetma. TxGNN-modellen förutsäger att läkemedlet kan vara effektivt mot **hypervitaminos**, men det finns **inga kliniska prövningar** och **ingen publicerad litteratur** som stöder denna riktning. Förutsägelsen bygger därför enbart på modellens beräkning och på ett teoretiskt mekanismresonemang.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Hypervitaminosis |
| TxGNN-förutsägelsepoäng | 0.9942 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 6 av 6) |
| Antal godkännanden | 6 (giltiga: 6) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i det underlag som sammanställts för rapporten. Utifrån allmän farmakologisk kunskap hämmar orlistat magens och bukspottkörtelns lipaser och minskar därmed upptaget av fett från kosten med ungefär 30 %.

Fettlösliga vitaminer (A, D, E och K) tas upp tillsammans med fett från kosten. Ett minskat fettupptag sänker därför också upptaget av dessa vitaminer. Vid fetma är detta en känd biverkning som man behöver hantera. Vid överskott av fettlösliga vitaminer, till exempel hypervitaminos A eller D, skulle samma effekt i teorin kunna vara önskvärd.

Resonemanget är dock helt teoretiskt. Hypervitaminos som beror på oralt intag hanteras vanligtvis genom att man slutar med tillskottet, så behovet av ett läkemedel är lågt. Mekanismen skulle dessutom inte påverka överskott av vattenlösliga vitaminer.

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 42940 | Orlistat STADA | Kapsel, hård | STADA Arzneimittel AG | Godkänd |
| 46145 | Beacita | Kapsel, hård | Teva B.V. | Godkänd |
| 63343 | Orlistat Accord | Kapsel, hård | Accord Healthcare B.V. | Godkänd |
| 46144 | Beacita | Kapsel, hård | Teva B.V. | Godkänd |
| EMEA/H/C/000154 | Xenical | – | CHEPLAPHARM Arzneimittel GmbH | Godkänd (centralt EU-godkännande, EMA) |
| EMEA/H/C/000854 | Alli (previously Orlistat GSK) | – | Haleon Ireland Dungarvan Limited | Godkänd (centralt EU-godkännande, EMA) |

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

### Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumé): leversvikt, primär hyperoxaluri, anorexia nervosa, bulimia nervosa, vitaminbristsjukdom, kolestas, benign recidiverande intrahepatisk kolestas, familjär intrahepatisk kolestas samt läkemedelsorsakad leverskada.
- **Läkemedelsinteraktioner**: Totalt 100 interaktioner har identifierats. De flesta av de som visas är av måttlig grad, bland annat med:
  - hiv-läkemedel: abakavir, lamivudin, atazanavir, emtricitabin
  - diabetesläkemedel: akarbos, albiglutid, alogliptin, metformin, kanagliflozin, klorpropamid
  - amiodaron
  - asparaginas (båda former), brentuximab vedotin, kalaspargas pegol, klofarabin
  - cannabidiol
- Interaktioner av lindrig grad rapporteras med kolekalciferol, kalcifediol och kalcitriol. De är särskilt relevanta här, eftersom D-vitamin är en av de vitaminer som orlistat kan minska upptaget av.

Se produktresumén för fullständig säkerhetsinformation, eftersom uppgifter om varningar och kontraindikationer från produktresumén saknas i underlaget.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen har hög modellpoäng men saknar helt stöd i kliniska prövningar och litteratur (evidensnivå L5). Det kliniska behovet av ett läkemedel är dessutom lågt, eftersom hypervitaminos oftast löses genom att man avbryter tillskottet.
- Den teoretiska effekten är samma som orlistats kända biverkning, och läkemedlet har dessutom flera leverrelaterade kontraindikationer enligt kunskapsgrafen.

**För att gå vidare krävs:**
- Säkerhetsuppgifter (varningar och kontraindikationer) från produktresumén, som saknas och blockerar säkerhetsbedömningen.
- Uppgifter om verkningsmekanism från DrugBank.
- Prekliniska data eller en litteraturgenomgång som testar om orlistat kan sänka nivåerna av fettlösliga vitaminer vid hypervitaminos.
- En bedömning av det kliniska behovet, till exempel vid svår eller långvarig hypervitaminos A eller D.
## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

