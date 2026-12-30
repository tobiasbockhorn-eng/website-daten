"""Prüft x-posts.json, bevor sie gespeichert wird: 1 bis 3 Posts, keine Finanzthemen."""
import json, re, sys
SPERRE = re.compile(r"trad(e|er|es|ing|ed)\b|bitcoin|\bbtc\b|krypto|crypto|ethereum|aktie|börse|boerse|\bstocks?\b|spacex|\$[a-z]{2,5}\b|\bgold(preis)?\b|invest|rendite|anleger|depot|forex|\bchart|broker|dividende|portfolio-?wert|campus|\bfinanz|\betf", re.I)
p = json.load(open("x-posts.json", encoding="utf-8"))
ok = (isinstance(p, list) and 1 <= len(p) <= 3
      and all(set(x) == {"id", "text"} and x["id"].isdigit() and 15 <= len(x["id"]) <= 25
              and x["text"].strip() and len(x["text"]) <= 600 for x in p)
      and [int(x["id"]) for x in p] == sorted({int(x["id"]) for x in p}, reverse=True))
treffer = [x["id"] for x in p if SPERRE.search(x["text"])] if ok else []
print("ok" if ok and not treffer else f"FEHLER {treffer}"); sys.exit(not ok or bool(treffer))
