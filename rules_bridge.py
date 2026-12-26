# -*- coding: utf-8 -*-
"""جسر إلى rules.js: القواعد تبقى في JavaScript كما هي (52 قاعدة من كتاب الأدلة 2024) ويستدعيها البرنامج عبر Node."""
import json, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = str(HERE / "run_rules.js")
NODE = shutil.which("node") or "node"


def _run(args, payload=None):
    r = subprocess.run([NODE, RUNNER, *args], input=(json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None),
                       capture_output=True, timeout=20, cwd=str(HERE))
    if r.returncode != 0:
        raise RuntimeError("rules.js: " + r.stderr.decode("utf-8", "replace")[:400])
    return json.loads(r.stdout.decode("utf-8"))


def meta():
    """{'sections': [{t, i:[[key,label],...]}], 'labels': {key: label}}"""
    return _run(["meta"])


def evaluate(S):
    """S = {fever: True, rashMac: True, ..., age: '5', ageUnit: 'y'|'m', days: '3'} -> {'res': {...}, 'text': '...'}"""
    return _run(["eval"], S)


def to_rec(S, out):
    """يحوّل نتيجة الفرز إلى السجل الذي تفهمه fever_form/fever_pdf (نفس شكل حزمة البوت)."""
    res = out["res"]
    hits = [f'{h["k"]}:{h["l"]}' for h in res["hits"]]
    keys = [k for k, v in S.items() if v is True]
    return {"level": res["verdict"]["lvl"], "age": str(S.get("age") or ""), "unit": S.get("ageUnit") or "y", "days": str(S.get("days") or ""),
            "symptoms": len(keys), "keys": keys, "hits": hits, "summary": out["text"]}
