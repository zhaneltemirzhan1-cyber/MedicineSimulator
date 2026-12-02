#!/usr/bin/env python3
"""Замер качества классификации жалобы в раздел медицины (ЛЗ 12).
  python3 docs/lz12/eval.py baseline                      # правила по ключевым словам (без ИИ)
  python3 docs/lz12/eval.py ollama --model qwen2.5:7b     # локальная модель через Ollama (http://localhost:11434)
Результат печатается и сохраняется в docs/lz12/results_<режим>.json."""
import json, sys, urllib.request, argparse, collections
LABELS = ["surgery","dermatology","pediatrics","traumatology","cardiology","neurology","ophthalmology","ent","pulmonology","gastroenterology"]
KW = {"surgery":["живот","паху","грыж"],"dermatology":["сыпь","кож","зуд","пятно"],"pediatrics":["ребен","малыш","годовал"],
"traumatology":["упал","подвернул","падени","перелом","отек"],"cardiology":["сердц","давлен","грудин"],"neurology":["слабост","головн","онемен"],
"ophthalmology":["глаз","зрен","вижу"],"ent":["ухе","нос","горл","миндал"],"pulmonology":["кашел","удуш","дыхани"],"gastroenterology":["изжог","стул","желтуш"]}
def baseline(t):
    t=t.lower(); sc={l:sum(k in t for k in ks) for l,ks in KW.items()}
    return max(sc,key=sc.get) if max(sc.values())>0 else "surgery"
def ollama(t,model):
    p=("Определи раздел медицины для жалобы пациента. Ответь ОДНИМ словом из списка: "+", ".join(LABELS)+f".\nЖалоба: {t}\nОтвет:")
    r=urllib.request.Request("http://localhost:11434/api/generate",json.dumps({"model":model,"prompt":p,"stream":False,"options":{"temperature":0}}).encode(),{"Content-Type":"application/json"})
    out=json.load(urllib.request.urlopen(r,timeout=120))["response"].strip().lower()
    return next((l for l in LABELS if l in out),"unknown")
ap=argparse.ArgumentParser(); ap.add_argument("mode",choices=["baseline","ollama"]); ap.add_argument("--model",default="qwen2.5:7b"); a=ap.parse_args()
data=[json.loads(l) for l in open("docs/lz12/eval_set.jsonl",encoding="utf-8")]
pred=[(d,(baseline(d["text"]) if a.mode=="baseline" else ollama(d["text"],a.model))) for d in data]
ok=sum(d["label"]==p for d,p in pred); print(f"{a.mode}: accuracy {ok}/{len(data)} = {100*ok/len(data):.1f} %")
for d,p in pred:
    if d["label"]!=p: print(f"  ошибка #{d['id']}: ожидалось {d['label']}, получено {p}")
json.dump({"mode":a.mode,"model":a.model if a.mode=="ollama" else None,"accuracy":ok/len(data),"errors":[{"id":d["id"],"expected":d["label"],"got":p} for d,p in pred if d["label"]!=p]},open(f"docs/lz12/results_{a.mode}.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
