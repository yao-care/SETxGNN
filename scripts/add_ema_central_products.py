"""補收 EMA 集中許可（EU 中央程序）進證據包（2026-12-07 用戶決定；全程不用 AI）。

問題：本站許可證來源 Läkemedelsverket exportmedprodcsv 只收國家程序（MT 號）；2026-03 的 se_fda_drugs.json 29,633 筆裡集中程序只有 1 筆
（ABASAGLAR，MT 號空白），EMA 集中許可的藥品（在瑞典同樣有效）整站都不在證據包與程式許可證表裡（2026-12-06 量測：公開頁 168 頁有）。

做法（比照 FITxGNN／NOTxGNN 的 scripts/add_current_ema_products.py，比對規則跟原收集器相同，不放寬）：
- 讀 EMA medicines report（--download 下載現行版存到 data/raw/ema_medicines_report_current.xlsx，讓 Release 帶著；或 --xlsx 給檔案）。
- 候選＝人用（EMEA/H/）、Medicine status＝Authorised（現行集中許可；之後的狀態變化由每週排程 license_adapter 照 EMA 清單更新）、有 Active substance。
- 候選用本站同一支 map_fda_drugs_to_drugbank（同一份 drugbank_vocab）以 Active substance 對 DrugBank ID；跟證據包 tfda.drugbank_ids 有交集、
  號碼不在證據包（records、excluded_records、records_not_stored）的補一筆：license_id＝EMA product number（EMEA/H/C/xxxxxx）、
  品名＝Name of medicine、成分＝Active substance、持有人＝MAH、status＝Medicine status 原文、procedure＝central、source、added。
- records 照原收集器最多存 20 筆；超過的只記在 records_not_stored 並算進 total_matches。只加不刪、可重複執行。
- 證據包讀不到就停；清單少於 1,500 筆或找不到表頭就停。

用法（repo 根目錄）：python3 scripts/add_ema_central_products.py [--download | --xlsx 檔] [--dry-run] [--report out.tsv]
每週排程（.github/workflows/license-refresh.yml）在 license_refresh 前以 --download 跑。
"""
import datetime
import io
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
URL = "https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx"
SAVE = ROOT / "data" / "raw" / "ema_medicines_report_current.xlsx"
BUNDLES = ROOT / "data" / "bundles"
CAP = 20
MIN_ROWS = 1500
LID, NAME, ING, MAH, DATE, ST = ("EMA product number", "Name of medicine", "Active substance",
                                 "Marketing authorisation developer / applicant / holder", "Marketing authorisation date", "Medicine status")


def download():
    import requests
    for attempt in range(4):
        try:
            r = requests.get(URL, timeout=180, headers={"User-Agent": "Mozilla/5.0 (compatible; TxGNN/1.0; research)"})
            r.raise_for_status()
            SAVE.parent.mkdir(parents=True, exist_ok=True)
            SAVE.write_bytes(r.content)
            return SAVE
        except Exception:
            if attempt == 3:
                raise
            time.sleep(15 * (attempt + 1))


def read_report(path):
    import openpyxl
    ws = openpyxl.load_workbook(io.BytesIO(Path(path).read_bytes()), read_only=True).active
    head, out = None, []
    for row in ws.iter_rows(values_only=True):
        if head is None:
            if row and LID in row and ST in row:
                head = [str(h or "").strip() for h in row]
            continue
        rec = {h: ("" if v is None else str(v).strip()) for h, v in zip(head, row) if h}
        if rec.get(LID):
            out.append(rec)
    if head is None:
        raise SystemExit(f"找不到表頭（{LID}／{ST}），疑似格式改變，不補收")
    if len(out) < MIN_ROWS:
        raise SystemExit(f"清單只有 {len(out)} 筆，疑似格式改變，不補收")
    return out


def main(argv):
    import pandas as pd
    from setxgnn.mapping import drugbank_mapper as mapper
    dry = "--dry-run" in argv
    rep = argv[argv.index("--report") + 1] if "--report" in argv else None
    if "--download" in argv:
        path = download()
    elif "--xlsx" in argv:
        path = Path(argv[argv.index("--xlsx") + 1])
    else:
        raise SystemExit("要給 --download 或 --xlsx <檔>")
    today = datetime.date.today().isoformat()
    xdate = datetime.date.fromtimestamp(Path(path).stat().st_mtime).isoformat()
    rows = read_report(path)
    cand = [r for r in rows if r[LID].startswith("EMEA/H/") and r.get(ST) == "Authorised" and r.get(ING)]
    by_lic = {r[LID]: r for r in cand}
    mres = mapper.map_fda_drugs_to_drugbank(pd.DataFrame(cand), field_mapping={"license_id": LID, "brand_name": NAME, "ingredients": ING})
    db_to_new = {}
    for _, m in mres.iterrows():
        if m.get("mapping_success") and m.get("drugbank_id"):
            db_to_new.setdefault(str(m["drugbank_id"]).upper(), set()).add(str(m["license_id"]))
    src = f"EMA medicines report ({xdate}; central EU authorisation, matched to DrugBank with the same rule as the original collector)"
    out, nb, nrec = [], 0, 0
    for f in sorted(BUNDLES.glob("*/drug_bundle.json")):
        try:
            b = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            raise SystemExit(f"讀不到證據包 {f}：{e}")
        tf = b.get("tfda")
        if not isinstance(tf, dict):
            continue
        ids = {str(x).upper() for x in (tf.get("drugbank_ids") or [])}
        new = sorted({l for db in ids for l in db_to_new.get(db, ())})
        if not new:
            continue
        have = {str(r.get("license_id") or "") for k in ("records", "excluded_records") for r in (tf.get(k) or [])}
        have |= {str(x) for x in tf.get("records_not_stored") or []}
        recs, not_stored = list(tf.get("records") or []), list(tf.get("records_not_stored") or [])
        total = tf.get("total_matches") if isinstance(tf.get("total_matches"), int) else len(recs)
        added = []
        for l in new:
            if l in have:
                continue
            r = by_lic[l]
            rec = {"license_id": l, "brand_name_zh": r.get(NAME, ""), "brand_name_en": r.get(ING, ""), "ingredients": r.get(ING, ""),
                   "indication": "", "dosage_form": "", "manufacturer": r.get(MAH, ""), "license_holder": r.get(MAH, ""),
                   "approval_date": r.get(DATE, ""), "expiry_date": "", "status": r.get(ST, ""), "procedure": "central",
                   "source": src, "added": today}
            total += 1
            if len(recs) < CAP:
                recs.append(rec)
                where = "records"
            else:
                not_stored.append(l)
                where = "not_stored"
            have.add(l)
            added.append(l)
            out.append(f"{f.parent.name}\t{l}\t{rec['brand_name_zh']}\t{where}\t{rec['status']}\t{rec['ingredients']}")
        if not added:
            continue
        nb += 1
        nrec += len(added)
        tf.update(records=recs, total_matches=total, found=bool(recs) or bool(tf.get("found")))
        if not_stored:
            tf["records_not_stored"] = not_stored
        if not dry:
            f.write_text(json.dumps(b, ensure_ascii=False, indent=2), encoding="utf-8")
    if rep:
        Path(rep).write_text("bundle\tlicense_id\tproduct\twhere\tstatus\tingredients\n" + "\n".join(out) + "\n", encoding="utf-8")
    print(f"清單 {len(rows)} 筆，人用現行集中許可候選 {len(cand)} 筆、對到 DrugBank {sum(len(v) for v in db_to_new.values())} 筆")
    print(f"{'（試跑）' if dry else ''}補收：{nb} 個證據包、{nrec} 筆")


if __name__ == "__main__":
    main(sys.argv[1:])
