# SETxGNN 維護說明

各站共通的維護流程見母 repo（yao-care/txgnn）的 CLAUDE.md；本檔只記本站自己的機制。

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節）；
UsTxGNN 是第一個試做站（做法見 UsTxGNN/CLAUDE.md 同名一節）。本站的規則與程式都在本 repo，頁面文字用瑞典文，依據是Läkemedelsverket 的許可資料。
本站的在地字樣、頁首規則細節、歷史刪改的提交清單集中在 `src/setxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁在免責聲明前的查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/setxgnn/regulatory/page_format.py` | 頁首＝快速總覽「Evidensnivå」格的**第一個**等級（主預測）。2026-11-12 實測 442 頁有總覽等級，頁首全部符合（0 頁例外），所以照實寫成程式、不改現有等級；Tw 是整格取最高，本站不同。頁首已是 N/A 的頁（已知用途／沒有保留預測）不依總覽格重算 |
| 撤回預測 | `src/setxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `scripts/sync_license_tables.py`（程式表前後有 `<!-- licenses:begin/end -->`，2026-11-24 起）、`snapshots/se_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/setxgnn/regulatory/licenses.py` | 快照存本藥許可證號、事實層、程式表列；gate 依快照驗程式區塊、市場段落表格的許可證號屬於本藥、狀態列與張數列＝事實層寫法、表格列狀態不跟事實相反 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本（或改寫前後目錄）把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證與待重審項目；證據包沒有許可證適應症文字時照實回報可比對 0 頁 |
| gate | `scripts/check_seo_docs.py` 最後 4 項 | 紀錄都已套用、許可證＝快照、頁首＝快速總覽等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（每週排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依新事實直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 466 筆紀錄（261 頁）。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁後會重套紀錄，notes 裡的舊錯句會被紀錄再更正一次。

2026-11-12 表格列狀態對事實層（母目錄 `check_drug_page.py --row-status`）：99 頁 272 列以 `se-row-20261112-*`（每頁一筆）更正——271 列 Läkemedelsverket 註冊狀態 Godkänd 的許可在表格寫成 indraget／indragen／avregistrerad／återkallat（其中 73 列是核准但目前未販售，仍不是撤回），febuxostat 56645 反向（Avregistrerad 寫成 godkänd）。
事實層先抽 35 列對照證據包原始狀態與 lmv_registreringsstatus.json（2026-11-02），全部一致。只改狀態字：Status 欄改「Godkänd」、適應症欄去掉狀態註記（整格只有狀態字的改「Ej angiven」）。`scripts/apply_drug_reviews.py` 的 display 改成多列表格原句逐列顯示。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 68 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Någon detaljerad verkningsmekanismdata finns för närvarande inte tillgänglig.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `se-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（svenska）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：57 頁寫入紀錄（美國仿單 53、ChEMBL 4），8 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；ChEMBL 譯文（詞組清單）後補句號 4 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 2 筆紀錄；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）2 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 8 項 → 0；找到來源 0 頁（0 筆：美國仿單 0、ChEMBL 0），仍查不到的 7 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 1 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，4 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Ursprunglig indikation: Inte angiven i de lokala uppgifterna」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：Läkemedelsverket 許可。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：abacavir「Ursprunglig indikation: Inte angiven i de lokala uppgifterna」→「I Sverige, godkännanden (Läkemedelsverket): 5 (giltiga: 4)」；2026-11-19 改了 384 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site SETxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 許可證表與正文張數由程式維護（2026-11-24）

用戶 2026-11-24 決定（各站同日；本站做 A＋B）：每週許可證排程只改得到概覽表狀態列／張數列，AI 寫在「Marknadsinformation Sverige」的自由格式許可證表
（號碼格「(indraget)」、indikation 欄全是「Ingen indikationstext registrerad」；11-12 以 99 筆 `se-row-20261112-*` 人工更正 272 列）與正文張數句會跟著 Läkemedelsverket 資料過期、讓 checker 擋整頁；改成程式產生、每週自動同步。
- A. 程式許可證表：`scripts/sync_license_tables.py` 依證據包 tfda.records（＋`config/license_own_extra.json` 的人工補收號碼，febuxostat 的 Feburo 55201／55202；該檔另記 form、registreringsstatus、holder）產生
  「| Godkännandenummer | Produktnamn | Beredningsform | Innehavare | Status |」，欄位照 Läkemedelsverket 原文（Status＝Registreringsstatus 原文：Godkänd、Registrerad、Avregistrerad、Tillfälligt återkallad；核准但未販售仍是 Godkänd）。
  選列照換表當時報告原表依序列出的號碼與列數（`config/license_table_pins.json`，447 頁；正文常寫「De fem första」「Tillverkare: …」「Båda godkännandena …」，換成別的列會對不上；febuxostat 的 n 改 3 列出 Feburo），
  其餘依程式排序（有效在前、單方在前、號碼）；原本沒有表的頁 min(5, 總數) 列。總數多於列數時表下「Tabellen visar N av M godkännanden i uppgifterna.」（partial 頁「… av minst M …; listan kan vara ofullständig.」），再一行來源句；沒有紀錄時一句 NONE_LINE。
  持有人名稱照 Läkemedelsverket 原文（第一輪曾把公司型態「KG」寫成「Kommanditgesellschaft」，第二輪母目錄 checker P5 加公司名 KG 豁免（295dd578）後改回原文，10 頁）。
  快照另存 rows／total／partial_rows；gate 第 18 項（licenses.py → sync_license_tables.block_problems）整塊比對、擋市場段落裡程式區塊以外的表。`config/license_own_extra.json` 的號碼也算進快照 own。
  接上：`scripts/license_adapter.py` 的 `sync_tables`（每週排程，--bundles 全站比對、只寫有變的）與 `PAGE_NOTE`、`apply_drug_reviews.py`（非 --check）結尾、`build_license_snapshot.py` 結尾（不給 --ws 時沿用現有快照的 facts）、`sync_notes_to_docs.py`（carry_block）。
- B. 正文張數改寫：`scripts/rewrite_license_counts.py`＋`src/setxgnn/regulatory/count_prose.py`（移植 Kr／My／DE，瑞典文句型：「N giltiga godkännanden (av M)」「N av M godkännanden är giltiga」「Av M … är N giltiga och C avregistrerade」
  「Totalt finns N godkännanden, varav V är giltiga」「alla N godkännanden」、två～tolv）；有保留、相對數（ytterligare／övriga／fler／till）、劑型或單方／複方子集、廠商、點名許可證號、講表上筆數的句子、partial 頁不動；
  0／1、båda、en／ett 的改動（單複數與形容詞變化）、「alla／samtliga … giltiga」而事實不符、同句有試驗／交互作用等字樣而數字不符的不改、列待查。不寫查核框；gate 第 22 項擋「再跑一次會變」。
- 2026-11-24 套用（資料 data-20261123-163507）：程式表 454 頁（447 頁 AI 表換掉、7 頁補在標題下；公開頁有市場段落的全部有程式表，5 個公開頁與 26 個 noindex 頁沒有市場段落、不加）；緊接舊表只講表上筆數的說明句拿掉 12 句（由程式說明句取代）。
  錨在舊表列上的 99 筆 `se-row-20261112-*` 標 superseded。正文張數程式改寫 0 句（現行正文張數都跟事實層一致）。
  正文單方說法依證據包成分欄不成立的 8 句以 `se-lic-20261124-*` 更正（articaine、imipenem 全部是複方；bendroflumethiazide、bupivacaine、cyanocobalamin、dexamethasone、dipyridamole、thiamine 有複方），更正文字不寫張數。
  紀錄說明句裡寫死的「Antal godkännanden enligt uppgifterna: N, varav giltiga: V」（site.FIGURES，365 筆，其中 5 筆已跟現行事實不符）改成指向概覽表與程式表，同 id 重發、前版存 history；site.FIGURES 也改成不寫數字。
  另寫的寬偵測（同句有許可字樣與數字或全稱／否定狀態字樣、跟事實層不符）全量掃 110 句→57 句，剩下多是「en／ett」冠詞誤中與講表上 5 筆（仍＝程式表列數）；真正跟事實相反的 12 句（famciclovir、gemcitabine、hydroxyzine 的待辦或決策條目寫「全部撤回／沒有有效許可」、sulbactam、partial 頁 8 句）列進待查清單，沒改。
  checker 全量前後都是 0；gate exit 0；改到的 458 頁 last_modified_at 改 2026-11-24。
- 母目錄 `.claude/license_labels/SETxGNN.json` 目前只有 valid 寫法，程式表會寫的 Avregistrerad、Tillfälligt återkallad（cancelled）、Registrerad（valid）還沒有（要在母目錄加）。

## 許可證狀態錯句逐句更正（2026-11-24 第二輪）

用戶 2026-11-24 第二輪決定：第一輪列進待查的舊錯句逐句寫查核紀錄、劑型說法全站掃。
- 待查清單 12 句（famciclovir、gemcitabine、hydroxyzine、sulbactam、tacrolimus、xylometazoline 寫許可已撤回或沒有有效許可；glycine、sertraline、budesonide、ebastine、ethanol×2 是 partial 頁寫死「20 張有效」而收到的紀錄有 Avregistrerad）逐句對照證據包後全部更正，待查項目標 resolved（附 record_ids）。
- 照「找到一個錯就查同類」另寫寬偵測（indragen／indragna／dragits in／återkallad／upphävd／saknas giltig／inga aktiva／inte längre giltig／tidigare godkända…，跟事實層有效張數比）全量掃公開頁，第一輪的寬偵測漏了大量「Dessutom saknas giltiga godkännanden i Sverige」「Klargöra varför godkännandena dragits in」寫法（11 月 AI 重產時照證據包錯誤狀態寫的）：
  合計 78 句以 `se-lic-20261124b-*` 更正（69 頁：決策理由裡的錯誤子句刪掉、待辦條目只拿掉錯的前提、整條建立在錯誤前提上的 4 條（3 條待辦、1 條決策理由）刪除、把現行許可寫成「tidigare」的 9 句拿掉時間詞），更正文字不寫張數；
  更正文字本身錯的 2 筆同 id 重發（`se-lic-20261106-pioglitazone-1`「目前沒有有效上市產品」、`se-lic-20261106-prilocaine-3`「bland de tidigare godkännandena」，前版存 history）。
  複掃剩下的都成立（全部有效的「alla N giltiga」、有實際 Avregistrerad 的句子、別國撤市、試驗撤回）；partial 頁收到的 20 張全部有效、正文寫「20 giltiga」的 9 句跟概覽表「minst 20」一致，不改。
- 劑型說法（「Beredningsformen är …」「Samtliga produkter är …」「endast oral tablett」等 58 句）逐句對照證據包全部品項的劑型（partial 頁另對 data/raw 的 Läkemedelsverket 全量清單）：只有 isoleucine「alla … infusionsvätskor」漏了證據包裡的腹膜透析液，併在上面的紀錄更正；其餘成立、不改。
- 紀錄說明的張數樣板（site.FIGURES）第一輪已改成不寫數字，確認現行紀錄沒有寫死張數的說明。
- checker 全量前後都是 0；gate exit 0。
- 同日母 repo checker 把上面這些 sv 否定／撤回前提句型加進 M3（`sv_neg_x`，另成一組）：用 ebdef401 前的頁面反向驗證，78 句裡抓到 71 句（漏的 7 句是 partial 頁寫死「20 giltiga」等張數句，不屬否定句型；同 id 重發的 prilocaine 也抓得到），另抓到第二輪寬偵測漏掉的 2 句「Dessutom saknas aktiva godkännanden i Sverige」（propofol、ramipril），以 `se-lic-20261124c-*` 更正；改後 checker 全量 0、gate exit 0。

## 缺市場段落的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有市場段落、證據包卻有許可證紀錄的，
`scripts/sync_license_tables.py` 的 `add_section` 在安全性段之前（沒有就結論、查核紀錄、免責聲明段之前）補「## Marknadsinformation Sverige」與程式表；noindex 頁、證據包沒有紀錄的頁不補。
gate（licenses.py 的 page_problems 第 5 項）擋「公開頁快照有程式表列卻沒有市場段落」；PAGE_NOTE 放行新標題行。
2026-11-24 全量量測 5 頁（alteplase、ambrisentan、cabergoline、isotretinoin、naphazoline；查核紀錄段標題在 review log 區塊裡時，段落放在區塊之前），補上；正文沒有跟新表矛盾的句子，沒有新查核紀錄。checker 前後都是 0、gate exit 0。

## adapter 存成分、量測新許可漏收（2026-11-25 第五輪）

用戶 2026-11-25 決定（第五輪第 3 條）：每週排程的 adapter 只存 MT 號與狀態，第四輪跨站量測因此判斷不了漏收（現行清單比 Release 的 2026-03 清單多 805 個 MT 號、沒有成分）。
- `scripts/license_adapter.py` 的 fetch() 另存品名、規格、劑型、ATC、Verksamt ämne（成分原文）、Verksamt ämne (förenklat)、持有人、H/V、核准日、平行輸入（Läkemedelsverket exportmedprodcsv 原文，RAW_FILE 每筆多這些欄）；
  狀態對應、validate 不變。2026-11-25 從雲端下載成功（14 個 ATC 群組、30,432 筆，全是 HUM；Godkänd 11,398、Avregistrerad 18,988、Registrerad 35、Tillfälligt återkallad 11），
  這份已以 data-overlay 換進 Release 的 data/raw/lmv_registreringsstatus.json；之後每週排程照同樣格式覆寫（排程只在有狀態變動時發 Release）。
- 量測（原收集規則：collectors/sefda.py＝藥名→drug_mapping.csv 的 DrugBank ID→該 ID 的 MT 號，撤銷狀態不收；2026-03 之後的新 MT 號不在 drug_mapping，
  照同一份對照把成分逐段（「; 」分隔、大寫）對 normalized_ingredient，只用對到唯一 DrugBank ID 的成分）：現行清單有、非撤銷、對到證據包 drugbank_ids、證據包沒有的新 MT 號 444 筆、111 個證據包（公開頁 95 個；
  完整收錄 65 個、部分收錄 46 個），例 selexipag 32（Selexipag Teva 等 2026-08 起的學名藥）、rivaroxaban 23、metformin 21（含 vildagliptin＋metformin 複方）、ambrisentan＋tadalafil 複方 Attang 15、dapagliflozin 14。
  超過 50 個證據包，照第五輪說明先停下回報，還沒接補收程式、頁面沒改。另：完整收錄的 7 個證據包（ciprofloxacin 33、bosutinib 10、midazolam 8 等）有 2026-03 清單就有、drug_mapping 也對到本藥 ID 卻沒收的號，
  是 drug_mapping 2026-10-12 rescue 之後證據包沒重收的既有差異，不是新許可。量測程式與結果在 scratchpad（se5/tools/measure.py、se5/measure.json），沒進 repo。

## 新 MT 號依原收集規則補收（2026-11-25 第六輪）

用戶 2026-11-25 第六輪決定（第 1 條「新許可補收：全部照原規則補」）：第五輪量測到 Läkemedelsverket 現行清單有、證據包沒收的新 MT 號（111 包／444 筆），照原收集規則補收並接進每週排程。
- 原收集規則（collectors/sefda.py）：證據包 tfda.drugbank_ids → data/processed/drug_mapping.csv 同一 ID 的 MT 號 → data/raw/se_fda_drugs.json（2026-03 清單）那一列，撤銷狀態（fields.yaml withdrawn_statuses：Indragen、Avregistrerad、Tillfälligt indragen，子字串）不收，最多存 20 筆（單方在前），total_matches＝全部筆數。
  drug_mapping 有兩版：2026-10-12 rescue_mapping 之前（drug_mapping.csv.bak_20261012）與之後（現行）。對 2026-03 清單重跑 run_kg_prediction.py 的 map_fda_drugs_to_drugbank 跟 bak 逐列相同、再跑 rescue_ingredient 跟現行逐列相同（2026-11-25 驗證），所以新品項照這兩步對照就是原 pipeline。
- `scripts/add_current_licences.py [--download] [--dry-run] [--report]`：第一次跑時每個證據包照兩份對照重算原收集器，張數等於 total_matches、現有紀錄都在裡面的那份記成 tfda.collection_rule（515 包全部重算得出：現行 362、bak 11、兩份都對 142 用現行；停損 0 包），當時算進總數、因 20 筆上限沒存的號回填 tfda.records_not_stored（100 包）。
  候選＝現行清單（data/raw/lmv_registreringsstatus.json，adapter 第五輪起存成分）裡不在 drug_mapping、不是撤銷狀態、有成分的品項（792 筆；其中 3 筆是 2026-03 清單有但當時成分欄空白、沒進 drug_mapping 的號），bak 規則用 map_fda_drugs_to_drugbank、現行規則另對失敗成分跑 rescue_ingredient（站上複本 `scripts/rescue_mapping_20261012.py`＝母目錄 .claude/rescue_mapping.py 原樣，排程用）。
  對到證據包 drugbank_ids、證據包沒有的（records、records_not_stored、config/license_own_extra.json）補一筆（欄位照 sefda._format，加 source＝清單與下載日、規則，added）；records 未滿 20 存進、滿了只記號碼在 records_not_stored，都算進 total_matches。只加不刪、可重複執行。
  `.github/workflows/license-refresh.yml` 在 license_refresh 前以 `--download` 跑（continue-on-error，下載失敗不擋排程）。
- 2026-11-25 套用（清單 2026-11-25，30,432 筆、全部 HUM）：117 個證據包補 455 筆（存進 records 171、只算張數 284），全部 Godkänd；公開頁 100 頁、noindex 13 頁、沒有頁 4 包；第二次跑 0 筆。逐包看過補收品項的成分，都是本藥（含本藥的複方，例 ambrisentan＋tadalafil Attang、dapagliflozin／empagliflozin＋metformin、amlodipin＋ramipril＋rosuvastatin），沒有獸用、別的藥或非藥品類別要排除。
  例：selexipag 32、rivaroxaban 23、metformin 21、tacrolimus 16、tadalafil 15、ambrisentan 15、melatonin 14、dapagliflozin 14。補收後超過 20 筆、原本完整的 5 頁（ambrisentan、dapagliflozin、deferasirox、pirfenidone、rivastigmine）改寫「minst 20」（同 ES 第五輪）。
  證據包 local_regulatory 重算 64 個；概覽狀態列／張數列 16 頁、程式表 57 頁、正文張數 B 改寫 6 頁、description 51 頁由程式同步；llms-full.txt 列表頁說明照 front matter 同步。正文有變的 65 頁 last_modified_at 改 2026-11-25。
- 正文跟新事實矛盾、B 管不到的 7 句（文字數詞、全稱、劑型、持有人）以 `se-lic-20261125-*` 更正（更正文字不寫張數）：alfacalcidol「Alla sju」、anastrozol「Alla 8 … de 5 första av de 8」、ciprofloxacin「Samtliga sex … fem av dem visas ovan」、clonidine「Alla registrerade produkter är injektionsvätska」（另有 Vempadix、Clopressan 錠劑）、lenvatinib「Totalt finns 10」、olopatadine「Samtliga sju … två till utöver de fem」、temozolomide「Alla fem … från STADA」（另有 PGF Pharma）。
  另寫的寬偵測（改到的 117 頁正文：數字或文字數詞＋godkännande／produkt、enda／endast／samtliga／alla／båda＋劑型或許可字樣）95 句逐句讀過，其餘成立（例 amantadine 全為硬膠囊、articaine 全為 adrenalin 複方注射液、enzalutamide 全為膜衣錠、fexofenadine 只有口服錠），或是 partial 頁「minst 20」保留語、藥理句。
- 沒補（不是新許可）：bak 規則的 11 個證據包用現行對照才會多對到的 2026-03 舊號（rescue 之後沒重收的既有差異）：ciprofloxacin 34、valsartan 21、aripiprazol 12、bosutinib 10、midazolam 8、dasatinib 5、cefadroxil 4、omeprazol 4、tobramycin 4、gadobutrol 2、naproxen 2（第五輪說的「完整收錄 7 包」是其中的完整收錄者）；要補是收集規則換版，待用戶決定。
- 驗證：checker 全量前後都是 0、row-status 0；gate exit 0；apply --check、rewrite_license_counts --check、sync_license_tables --check 都 0；add_current_licences 第二次跑（含 --download）0 筆。證據包經 data-overlay 推進 Release。

## rescue 規則改讀 tools/txgnn（2026-11-25 第七輪）

用戶 2026-11-25 決定（第七輪第 4 條）：第六輪 `scripts/add_current_licences.py` 現行對照用的 2026-10-12 rescue_ingredient 原本讀站上手抄複本 `scripts/rescue_mapping_20261012.py`；母 repo 把 `.claude/rescue_mapping.py` 納入 sync_site_tools.py 同步清單後，改讀 `tools/txgnn/.claude/rescue_mapping.py`（import 前設 `RESCUE_MAPPING_VOCAB` 指向本站 data/external/drugbank_vocab.csv，載完還原 sys.path），站上複本刪掉；規則要改只改母 repo 再同步。
驗證（Release data-20261125-015947）：`--dry-run` 改前改後都是 0 個證據包 0 筆、報告逐位元組相同；drug_mapping.csv 與 .bak_20261012 的 2,754 個成分字串逐一比 rescue_ingredient 結果，新舊版 0 個不同（1,448 個補救得到）。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `se-lic-20261201s-*` 62 筆、既有紀錄同 id 重發約 7 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。
- 部分收錄頁（證據包只存部分許可證、checker 不檢查的頁）：沒有保留語的全稱或寫死張數的狀態句一律改寫（用戶 2026-12-01 決定），新紀錄 `se-lic-20261201p-*` 12 筆；「至少 N」這類保留句不動。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：459 個藥中 459 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 8 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 1 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：4 頁、新紀錄 4 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 3 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 sv、在地詞放在 keywords.json 的「sv」鍵、Google News hl=sv&gl=SE&ceid=SE:sv、同義詞語言「Swedish」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Swedish」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：799 個預測病名全部處理，收 388 個病名、630 個詞，不收 94 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- 本站原本沒有新聞總覽頁，新增 docs/news.md（標題＝新聞頁的母頁，本站語言）。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 23 則、對到 12 則；新聞頁 藥物 24、適應症 3；關鍵字 801 個（有預測藥物 800、有原適應症藥物 2；太寬的詞 12 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## EU 集中許可藥品不在本站許可證資料（2026-12-06）

本站許可證來源 Läkemedelsverket exportmedprodcsv（`scripts/license_adapter.py`）與 2026-03 的 se_fda_drugs.json 只收國家程序（MT 號）：2026-03 那份 29,633 筆裡集中程序（Central）只有 1 筆，現行狀態檔也沒有 EU/1/… 號，所以 EMA 集中許可的藥品（在瑞典同樣有效）整站都不在證據包與程式許可證表裡。
- 2026-12-06 量測（EuTxGNN data/raw/ema_medicines.json，人用 Authorised，依 monitor_inn 整字比對成分）：公開頁 459 頁中 168 頁有 EMA 集中許可產品，其中 167 頁另有有效的國家許可，狀態列「Marknadsförd」成立，只是張數沒算到集中許可；只有 pioglitazone 國家許可全部 Avregistrerad、狀態列寫 Inte marknadsförd，而 Actos、Pioglitazone Accord／Actavis、Competact、Tandemact、Incresync 是 EMA Authorised。
- pioglitazone 以 `se-lic-20261106-pioglitazone-1` 同 id 重發（前版存 history；說明原寫三張 Holsten 為 Godkänd，11-30 排程起已 Avregistrerad）：程式表下一句寫明另有集中許可藥品、不在 Läkemedelsverket 國家資料。狀態列與張數列照舊由程式依國家資料維護。SETxGNN #176 結案。
- 2026-12-07 用戶決定「收進證據包」：`scripts/add_ema_central_products.py [--download|--xlsx 檔] [--dry-run] [--report]`（比照 FI／NO 的 add_current_ema_products.py，全程不用 AI）：EMA medicines report 人用（EMEA/H/）、Medicine status＝Authorised、有 Active substance 的產品，用原收集器同一支 map_fda_drugs_to_drugbank 以成分對 DrugBank ID，跟證據包 drugbank_ids 有交集、號碼不在證據包的補一筆（license_id＝EMA product number、procedure＝central、status＝EMA 原文、source、added；records 最多 20 筆，超過記 records_not_stored 並算進 total_matches）；只加不刪、可重複執行。每週排程在 license_refresh 前以 --download 跑。
  - `scripts/license_adapter.py`：fetch_ema() 另下載 EMA 清單，EMA product number → Medicine status 存 data/raw/ema_medicine_status.json（RAW_FILE 仍只放 Läkemedelsverket 的列）；status_index 合併兩份，集中許可的狀態每週照 EMA 更新；EMA 下載失敗沿用上次的檔，兩份都沒有就 validate 擋下。
  - `scripts/sync_license_tables.py`：集中許可列的狀態欄寫「Godkänd／Återkallad／Upphört… (centralt EU-godkännande, EMA)」（EMA 原文換成瑞典文），劑型欄「–」（EMA 清單沒有劑型）；集中許可一律列在表上（接在原本的列後面、最多 20 列，釘選原表列數的頁也看得到）；表上有集中許可時來源句改 SOURCE_EMA。
  - 2026-12-07 套用（EMA 清單 2026-12-07，2,767 筆）：179 個證據包補 515 筆（抽查 7 筆名稱不同的都是拼法：colecalciferol、ciclosporin、Ethinyl estradiol）；第二次跑 0 筆。本機排程：公開頁 121 頁概覽列與程式表改變（例 pioglitazone 3 張全註銷 → 9 張、6 張有效；atazanavir 2→5），正文張數程式改寫 194 行，checker 0、gate 通過。
  - 正文跟新事實矛盾的句子（121 頁寬掃）：atazanavir「Båda … STADA」、zonisamide「ett godkännande」以 `se-lic-20261207-*` 更正；imipenem（`se-lic-20261124-imipenem-1`，Recarbrio 另含 relebaktam）、ivabradine（`se-lic-20261124b-ivabradine-1`，「totalt sex」）、pioglitazone（`se-lic-20261106-pioglitazone-1`，不再寫「不在 Läkemedelsverket 資料裡」）同 id 重發，前版存 history。

