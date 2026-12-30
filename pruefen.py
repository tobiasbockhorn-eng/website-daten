"""Prüft x-posts.json, bevor sie gespeichert wird."""
import json, sys
p = json.load(open("x-posts.json", encoding="utf-8"))
ok = (isinstance(p, list) and len(p) == 3
      and all(set(x) == {"id", "text"} and x["id"].isdigit() and 15 <= len(x["id"]) <= 25
              and x["text"].strip() and len(x["text"]) <= 600 for x in p)
      and [int(x["id"]) for x in p] == sorted({int(x["id"]) for x in p}, reverse=True))
print("ok" if ok else "FEHLER"); sys.exit(not ok)
