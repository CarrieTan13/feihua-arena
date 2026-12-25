"""Run in the same directory as matches.json, standings.csv and judge.js."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

data = json.loads(Path("matches.json").read_text())
models = data["models"]
games = data["games"]
aliases = dict(re.findall(r"'([^']+)':\['([^']+)'", Path("judge.js").read_text()))
assert len(aliases) == 15 and len(set(models)) == 17
assert sorted(g["id"] for g in games) == list(range(1,545))
schedule = Counter()
for game in games:
    a,b = game["players"]
    key = game["seed"]
    assert a != b and game["style"] in ("strict","free")
    assert key == "花月声衣影暖玉歌"[min((a-b)%17,(b-a)%17)-1]
    schedule[a,b,game["style"]] += 1
    seen = set()
    for i,turn in enumerate(game["lines"]):
        text = turn["line"]
        assert len(text) in (5,7) and turn["seat"] == i%2
        assert key in text and turn["reason"] == "valid"
        if game["style"] == "strict":
            assert text[i%7] == key
        canonical = aliases.get(text,text)
        assert canonical not in seen
        seen.add(canonical)
        assert turn["source"]["title"] and turn["source"]["index"] >= 0
    assert len(seen) <= 50
    if len(seen)==50:
        assert game["done"]=="draw" and game["winner"] is None
    else:
        assert game["miss"]["reason"] == game["done"]
        assert game["miss"]["seat"] == len(seen)%2
        assert game["winner"] == game["players"][1-len(seen)%2]
assert len(schedule)==544
rows=list(csv.DictReader(open("standings.csv")))
assert len(rows)==102
for row in rows:
    i = models.index(row["model"])
    outcomes=[]
    for g in games:
        if i not in g["players"] or row["rule"] not in ["all",g["style"]]:
            continue
        w = g["winner"]
        if row["edition"]=="frozen" and "review" in g:
            w=g["review"]["winnerBefore"]
        outcomes.append(.5 if w is None else float(w==i))
    assert [outcomes.count(k) for k in (1,.5,0)] == [int(row[k]) for k in ("wins","draws","losses")]
    assert round(100*sum(outcomes)/len(outcomes),4) == float(row["score"])
print("544 fixtures and 102 standings rows verified.")
