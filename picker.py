# -*- coding: utf-8 -*-
"""غلاف مكوّن اختيار الأعراض (HTML/JS في components/symptom_picker): العمر ومدة الحمى والأعراض وأسئلة المتابعة في مكوّن واحد
يستجيب فورياً في المتصفح ولا يُعيد تشغيل الصفحة إلا بعد توقف المستخدم لحظة (350 مللي ثانية)."""
from pathlib import Path

import streamlit.components.v1 as components

import followups
import symptom_meta

_DIR = Path(__file__).resolve().parent / "components" / "symptom_picker"
_comp = components.declare_component("symptom_picker", path=str(_DIR))
CORE_TITLE = "الأعراض الأساسية"


def build_spec(sections, core):
    """sections: SECTIONS من rules.js ([{t, i:[[key, label], …]}])؛ core: {key: label}. يُرجع بنية المكوّن (مرتبة بالشيوع)."""
    groups = [(CORE_TITLE, list(core.items()))] + [(s["t"], [(k, label) for k, label in s["i"]]) for s in sections]
    out = []
    for title, items in groups:
        out.append({"ar": title, "en": symptom_meta.SEC_EN.get(title, title),
                    "items": [{"k": k, "ar": label, "en": symptom_meta.EN.get(k, label)} for k, label in symptom_meta.ordered(title, items)]})
    return {"sections": out, "fu": followups.export()}


EMPTY = {"sel": [], "age": None, "ageu": "y", "days": None, "fu": {}, "lang": "ar"}


def symptom_picker(spec, initial, sig, key, lang="ar"):
    """يرجع {sel, age, ageu, days, fu, lang}. القيمة الابتدائية تُستعمل حتى يتفاعل المستخدم."""
    return _comp(spec=spec, initial=initial, sig=sig, lang=lang, key=key, default=initial)
