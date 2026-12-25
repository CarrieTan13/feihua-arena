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
assert sorted(g["id"] for g in games) == list(range(817,1089))
schedule = Counter()
for game in games:
    a,b = game["players"]
    key = game["seed"]
    assert a != b and game["style"] in ("strict","free")
    k=min((a-b)%17,(b-a)%17)-1
    assert key=="春雪风梦秋雨夜舟"[k]
    assert game["style"]==("strict","free")[k%2]
    reverse=games[(game["id"]-817)^1]
    assert reverse["players"]==[b,a] and reverse["style"]==game["style"] and reverse["seed"]==key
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
assert len(schedule)==272 and set(schedule.values())=={1}
rows=list(csv.DictReader(open("standings.csv")))
assert len(rows)==51
for row in rows:
    i = models.index(row["model"])
    outcomes=[]
    for g in games:
        if i not in g["players"] or row["rule"] not in ["all",g["style"]]:
            continue
        w = g["winner"]
        outcomes.append(.5 if w is None else float(w==i))
    assert len(outcomes)==int(row["games"])
    assert [outcomes.count(k) for k in (1,.5,0)] == [int(row[k]) for k in ("wins","draws","losses")]
    assert round(100*sum(outcomes)/len(outcomes),4) == float(row["score"])
assert len(set(data['labs']))==17
poem=json.load(open('relay.json'))
assert sorted(x['id'] for x in poem)==list(range(17))
for j,row in enumerate(poem):
    i=row['id']
    assert row['lab']==data['labs'][i] and row['player']==models[i] and row['name']==data['names'][i]
    assert len(row['line'])==7 and row['line'][0]==poem[j-1]['line'][-1] and row['name'][0] in row['line'][1:6]
print('Verified 272 games, 51 standings rows and 17 linked signatures.')
