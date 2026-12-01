---
layout: default
title: Cefazolin
parent: Endast modellprediktion (L5)
nav_order: 86
evidence_level: L5
indication_count: 8
monitor_inn: "cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-11-24
description: "Cefazolin: predikterad ny indikation Infektiös mellanöreinflammation (infectious otitis media) (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 3 (giltiga: 3)"
---

# Cefazolin
{: .fs-9 }

Evidensnivå: **L5** | Förutsagda indikationer: **8** st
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

## Cefazolin: betalaktamantibiotikum (cefalosporin av första generationen) → Infektiös mellanöreinflammation (infectious otitis media)
{: .text-alpha }

---

### Sammanfattning

Cefazolin är en cefalosporin av första generationen som hämmar bakteriers cellväggssyntes. TxGNN-modellen förutsäger att den kan vara effektiv mot **infektiös mellanöreinflammation (infectious otitis media)**. Det finns **inga registrerade kliniska prövningar** och **2 publikationer** i de sammanställda data, men ingen av dem studerar sjukdomen direkt med cefazolin som enskild behandling.

---

### Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Infektiös mellanöreinflammation (infectious otitis media) |
| TxGNN-förutsägelsepoäng | 0,9944 |
| Evidensnivå | L5 |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 3 av 3) |
| Antal godkännanden | 3 (giltiga: 3) |
| Rekommenderat beslut | Avvakta |

---

### Varför är denna förutsägelse rimlig?

Cefazolin binder penicillinbindande proteiner och hämmar därmed bakteriernas cellväggssyntes. Enligt avsnitten ”Mechanism of Action” och ”Microbiology” i den produktinformation som godkänts av amerikanska FDA (Prescribing Information) för Cefazolin (inofficiell översättning): ”Cefazolin är ett antibakteriellt läkemedel. […] Cefazolin är ett baktericidt medel som verkar genom hämning av syntesen av bakteriens cellvägg.” Engelsk originaltext: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), version från 2026-08-31; hämtad 2026-11-19). Cefazolin är aktivt mot grampositiva kocker som streptokocker och meticillinkänslig *Staphylococcus aureus*.

Dessa bakterier kan bidra till mellanöreinflammation, vilket ger en rimlig mekanistisk koppling. Täckningen av *Haemophilus influenzae* och *Moraxella catarrhalis*, de andra viktiga orsakerna, är dock svag. Cefazolin ges dessutom enbart parenteralt, vilket begränsar rutinmässig användning vid denna sjukdom.

---

### Kliniska prövningar

Inga relaterade kliniska prövningar registrerade för närvarande.

---

### Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Fallrapport | The Annals of Otology, Rhinology, and Laryngology | Empirisk behandling av Gradenigos syndrom hos barn (komplikation till akut mellanöreinflammation) med ceftazidim i kombination med cefazolin. Cefazolins enskilda bidrag kan inte särskiljas. |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Översikt | Clinical Pharmacy | Beskriver Stevens-Johnsons syndrom hos ett barn som behandlats för bland annat mellanöreinflammation. Berör inte cefazolin som behandling av mellanöreinflammation. |

---

### Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 47208 | Cefazolin MIP | Pulver till injektions-/infusionsvätska, lösning | MIP Pharma GmbH | Godkänd |
| 67733 | Cefazolin Noridem | Pulver till injektions-/infusionsvätska, lösning | Noridem Enterprises Ltd | Godkänd |
| 67734 | Cefazolin Noridem | Pulver till injektions-/infusionsvätska, lösning | Noridem Enterprises Ltd | Godkänd |

Källa: Läkemedelsverket (godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus enligt Läkemedelsverkets uppgifter).

<!-- licenses:end -->

---

### Säkerhetsaspekter

- **Läkemedelsinteraktioner**: Totalt 112 interaktioner är registrerade. Måttlig nivå gäller för aminoglykosiderna kanamycin, neomycin och streptomycin samt för pikosulfat. Flera andra, bland annat amfotericin B, acetylsalicylsyra, amoxicillin, metformin och omeprazol, har okänd allvarlighetsgrad.

Se i övrigt produktresumén för varningar och kontraindikationer.

---

### Slutsats och nästa steg

**Beslut: Avvakta**

**Motivering:**
- Förutsägelsen bygger i praktiken enbart på modellen. Ingen studie undersöker direkt cefazolin vid infektiös mellanöreinflammation, och spektrumluckor samt enbart parenteral administrering begränsar den praktiska nyttan.

**För att gå vidare krävs:**
- Kontrollerade kliniska data som isolerar cefazolins effekt vid mellanöreinflammation.
- Genomgång av produktresumén för varningar och kontraindikationer.
- Bedömning av förekomst av orsaksbakterier och deras känslighet för cefazolin.
- Utvärdering av om en enbart parenteral beredningsform är kliniskt motiverad för denna sjukdom.

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för denna sida. Meningen om att data om verkningsmekanismen inte var tillgängliga har ersatts med ett utdrag ur den angivna officiella produktinformationen eller databasen (med inofficiell översättning); modellens förutsägelser, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-19 | Meningen ”data om verkningsmekanismen saknas” ersatt med utdrag ur amerikansk produktinformation | Mening om att data om verkningsmekanismen saknades ersatt med ett utdrag med källa | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

