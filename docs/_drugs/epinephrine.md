---
layout: default
title: Epinephrine
parent: Endast modellprediktion (L5)
nav_order: 168
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-07
monitor_inn: "epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
description: "Epinephrine: predikterad ny indikation Obstructive lung disease (evidensnivå L5). I Sverige, godkännanden (Läkemedelsverket): 9 (giltiga: 9)"
---

# Epinephrine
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

## Epinephrine: Obstructive lung disease
{: .text-alpha }

---

## Sammanfattning

Epinefrin (adrenalin) är ett icke-selektivt adrenergt läkemedel som ursprungligen används vid bland annat öppenvinkelglaukom, bronkit, lågt blodtryck, astma, lungemfysem, anafylaxi och bronkiektasi. TxGNN-modellen förutsäger att det kan vara effektivt mot **obstruktiv lungsjukdom**, med **15 kliniska prövningar** och **20 publikationer** som för närvarande stöder denna riktning. Eftersom detta ligger nära de ursprungliga luftvägsindikationerna är det mer en utvidgning inom samma sjukdomsfamilj än en avlägsen återanvändning.

---

## Snabböversikt

| Post | Innehåll |
|------|------|
| Ursprunglig indikation | Inte angiven i de lokala uppgifterna |
| Förutsagd ny indikation | Obstructive lung disease |
| TxGNN-förutsägelsepoäng | 0.9971 |
| Evidensnivå | L5 (flera avslutade fas 3-prövningar; se anmärkning under Slutsats) |
| Marknadsstatus i Sverige | Marknadsförd (giltiga godkännanden: 9 av 9) |
| Antal godkännanden | 9 (giltiga: 9) |
| Rekommenderat beslut | Fortsätt med försiktighet |

---

## Varför är denna förutsägelse rimlig?

För närvarande finns ingen detaljerad verkningsmekanismdata tillgänglig i de data som sammanställts för denna rapport. Baserat på känd information är epinefrin en icke-selektiv adrenerg agonist. Stimulering av beta-2-receptorer slappnar av den glatta muskulaturen i luftvägarna och ger vidgade luftrör (bronkdilatation). Stimulering av alfa-1-receptorer drar ihop blodkärl och minskar svullnad i slemhinnorna.

Detta stämmer väl med de ursprungliga indikationerna astma, bronkit, lungemfysem och bronkiektasi. Obstruktiv lungsjukdom (inklusive astma, KOL och bronkiolit hos spädbarn) delar samma grundproblem: förträngda luftvägar. Mekanismen är välkänd, och den nya indikationen ligger därför nära den ursprungliga.

Två försiktighetsaspekter bör noteras. Läkemedlets systemiska effekter på hjärta och blodtryck (takykardi, högt blodtryck) kräver övervakning. Dessutom har inhalationsprodukter egen regulatorisk historik, vilket gör att tidigare data för injektionsberedningar inte direkt kan överföras.

---

## Kliniska prövningar

| Prövningsnummer | Fas | Status | Deltagare | Viktiga fynd |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Fas 3 | Avslutad | 373 | 12 veckors effekt och säkerhet för epinefrin-inhalationsaerosol (HFA) mot placebo och Primatene Mist hos ungdomar och vuxna med astma |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Fas 3 | Avslutad | 208 | Tre månaders säkerhetsförlängning av astmastudien för att bedöma sexmånadersprofilen mot placebo |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Fas 3 | Avslutad | 70 | Fyra veckors placebokontrollerad studie av epinefrin-inhalation hos barn 4–11 år med astma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Fas 3 | Avslutad | 28 | Enkeldos, dubbelblind crossover-studie hos barn 4–11 år med astma |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Fas 4 | Avslutad | 49 | Intramuskulärt epinefrin som tillägg till inhalerade bronkdilaterare vid svår astmaexacerbation hos barn |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Fas 4 | Avslutad | 120 | Epinefrin, dexametason och hypertont koksalt vid bronkiolit hos barn; kombinationsbehandling gör det svårt att isolera epinefrins effekt |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Fas 4 | Okänd | 500 | Optimal inhalationsbehandling vid akut bronkiolit hos spädbarn 0–12 månader |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Fas 4 | Avslutad | 28 | Systemisk exponering av Primatene Mist jämfört med intramuskulär epinefrininjektion och ProAir hos friska; farmakokinetik och säkerhet, inte effekt |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | – | Okänd | 600 | Jämförelse av epinefrin och albuterol vid bronkiolit hos spädbarn |
| [NCT00622817](https://clinicaltrials.gov/study/NCT00622817) | – | Avslutad | 65 | Epinefrininhalation jämfört med nässlemhinneavsvällande droppar vid bronkiolit |

Flera ytterligare prövningar är farmakokinetiska studier på friska frivilliga eller bronkiolitstudier där epinefrin enbart är jämförelsearm.

<!-- review:begin se-lic-20261106-epinephrine-1 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Ytterligare ett godkännande (Nepipe, nr 48337) är också avregistrerat.” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-epinephrine-1 -->

---

## Litteraturbevis

| PMID | År | Typ | Tidskrift | Viktiga fynd |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | The Journal of Pediatrics | Pragmatisk studie av kortikosteroider plus inhalerat epinefrin vid bronkiolit på intensivvård; utfall var tid med positivt luftvägstryck |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Systematisk översikt (Cochrane) | Cochrane Database of Systematic Reviews | Epinefrin vid bronkiolit; bronkdilaterare används ofta trots osäker effekt |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Systematisk översikt (Cochrane) | Cochrane Database of Systematic Reviews | Tidigare version; bronkdilaterare ger måttlig kortvarig nytta vid mild till måttlig bronkiolit |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Nätverksmetaanalys | Pediatrics | Jämförande effekt av bronkiolitbehandlingar inom akutvård |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Översikt | Emergency Medicine Clinics of North America | Handläggning av astma- och KOL-exacerbationer på akutmottagning |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Översikt | Expert Review of Respiratory Medicine | Rollen för racemiskt epinefrin, kortikosteroider, hypertont koksalt och högflödessyrgas vid bronkiolit |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Översikt | Current Opinion in Pediatrics | Ingen behandling har visats förändra sjukdomsförloppet vid bronkiolit, men vissa ger måttlig symtomlindring |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Översikt | Duodecim | Bronkiolit hos spädbarn; syrgas är grunden, inhalerat racemiskt epinefrin kan användas vid behov |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Kostnadseffektivitet | Pediatrics | Kostnadseffektivitet för epinefrin och dexametason vid bronkiolit |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | Översikt | Critical Care | Klinisk översikt av svår astma |

---

## Marknadsinformation Sverige

<!-- licenses:begin -->

| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |
|------|------|------|------|------|
| 48336 | Nepipe Junior | Injektionsvätska, lösning i förfylld injektionspenna | Viatris AB | Godkänd |
| 18679 | Anapen Junior | Injektionsvätska, lösning i förfylld spruta | Bioprojet Pharma | Godkänd |
| 18678 | Anapen | Injektionsvätska, lösning i förfylld spruta | Bioprojet Pharma | Godkänd |
| 13022 | EpiPen | Injektionsvätska, lösning i förfylld injektionspenna | Viatris AB | Godkänd |
| 13023 | EpiPen jr | Injektionsvätska, lösning i förfylld injektionspenna | Viatris AB | Godkänd |
| EMEA/H/C/006139 | Eurneffy | – | ALK-Abelló A/S | Godkänd (centralt EU-godkännande, EMA) |

Tabellen visar 6 av 9 godkännanden i uppgifterna.

Källa: Läkemedelsverket (nationella godkännanden: godkännandenummer, läkemedelsnamn, läkemedelsform, innehavare och registreringsstatus) och EMA:s läkemedelsrapport (centrala EU-godkännanden med EMEA/H/C-nummer, som gäller även i Sverige; status enligt EMA).

<!-- licenses:end -->

---

## Säkerhetsaspekter

- **Kontraindikationer enligt kunskapsgrafen** (inte hämtade från produktresumétext): Grafen kopplar epinefrin till bland annat högt blodtryck, hjärt-kärlsjukdom, kranskärlssjukdom, hjärtinfarkt, förmaksflimmer, hjärtledningsrubbning, plötsligt hjärtstopp, trångvinkelglaukom, hypertyreos, diabetes och diabetisk ketoacidos, leversvikt och leversjukdom, njursjukdom, epilepsi, godartad prostataförstoring, kaliumbrist, andningssvikt, myastenia gravis samt butyrylkolinesterasbrist.
- **Läkemedelsinteraktioner**: Totalt 385 interaktioner identifierade. Bland de viktigaste (allvarlig nivå) finns tricykliska antidepressiva som amitriptylin och amoxapin. Måttliga interaktioner omfattar betablockerare (atenolol, acebutolol, betaxolol), andra beta-2-agonister (salbutamol, formoterol, arformoterol), centralstimulerande medel (metylfenidat, amfetamin, atomoxetin), antipsykotika (aripiprazol, asenapin, amisulprid) samt blodsockersänkande läkemedel (akarbos, alogliptin, albiglutid, acetohexamid).

Produktresumé för varningar och kontraindikationer saknas i de sammanställda data. Se produktresumén för fullständig säkerhetsinformation.

---

## Slutsats och nästa steg

**Beslut: Fortsätt med försiktighet**

**Motivering:**
- Evidensen för astma och bronkiolit är relativt stark med flera avslutade fas 3-prövningar och Cochrane-översikter, och mekanismen är väl etablerad. Samtidigt är den obligatoriska säkerhetsgranskningen mot produktresumé inte genomförd, och interaktionsbördan är hög. Observera att "obstruktiv lungsjukdom" är en bred etikett: fas 3-data gäller främst astma med inhalationsberedning, medan bronkiolitdata är blandade.

<!-- review:begin se-lic-20261124b-epinephrine-1 -->

> **Granskningsrättelse (2026-11-24)**: Ursprungligen stod det: ”Samtidigt saknas giltiga godkännanden i Sverige, den obligatoriska säkerhetsgranskningen mot produktresumé är inte genomförd, och interaktionsbördan är hög.” Borttaget: uppgiften att godkännandena är indragna, avregistrerade eller saknar giltig status stämde inte med Läkemedelsverkets uppgifter, där det finns godkännanden med registreringsstatus Godkänd. Endast den felaktiga uppgiften har ändrats. Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv).

<!-- review:end se-lic-20261124b-epinephrine-1 -->

**För att gå vidare krävs:**
- Hämta och granska produktresumé (varningar och kontraindikationer) från Läkemedelsverket
- Hämta data om verkningsmekanism från DrugBank
- Avgöra vilken beredningsform och administreringsväg som avses (inhalation jämfört med injektion), och vilken delindikation (astma, KOL, bronkiolit) som ska prioriteras
- Bedöma den regulatoriska vägen för en inhalationsprodukt, eftersom nuvarande svenska godkännanden är injektionsberedningar
- Närmare utvärdera hjärt-kärlsäkerhet och interaktioner med betablockerare, tricykliska antidepressiva och MAO-hämmare

<!-- review:begin se-lic-20261106-epinephrine-2 -->

> **Granskningsrättelse (2026-11-06)**: Ursprungligen stod det: ”Bedöma den regulatoriska vägen för en inhalationsprodukt, eftersom nuvarande svenska godkännanden är injektionsberedningar och alla är avregistrerade” Borttaget: uppgiften att godkännandena är avregistrerade eller att inget giltigt godkännande finns stämde inte med Läkemedelsverkets data (2026-11-06). Aktuella antal och status för godkännandena finns i snabböversikten och tabellen under Marknadsinformation Sverige. Källa: [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/).

<!-- review:end se-lic-20261106-epinephrine-2 -->

<!-- review:begin log -->

## Granskningslogg

Nedan finns granskningsloggen för den här sidan: uppgifter som kontrollerats mot Läkemedelsverkets data. Rättelser gäller endast grundläggande faktauppgifter; modellens prediktioner, evidensnivåer och slutsatser har inte skrivits om.

| Granskningsdatum | Punkt | Åtgärd | Källa |
|------|------|------|------|
| 2026-11-06 | Borttaget: ”Ytterligare ett godkännande (Nepipe, nr 48337) är också avregistrerat” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-06 | Borttaget: ”och alla är avregistrerade” | Rättad (reviderad 2026-11-24; tidigare version sparad i posten) | [Läkemedelsverket – export av godkända läkemedel](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv); [Läkemedelsverket](https://www.lakemedelsverket.se/) |
| 2026-11-24 | Rättat: godkännandena är inte indragna/ogiltiga | Rättad | [Läkemedelsverket – export av godkända läkemedel (registreringsstatus)](https://www.lakemedelsverket.se/api/lmfrest/exportmedprodcsv) |

<!-- review:end log -->

## Ansvarsfriskrivning

Detta innehåll är endast avsett för forskningsändamål och utgör inte medicinsk rådgivning.
Klinisk validering krävs före klinisk tillämpning.

---

