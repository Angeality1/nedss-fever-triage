# -*- coding: utf-8 -*-
"""شريط النتيجة الثابت: أعلى اشتباه ومدى استيفائه لتعريف الحالة (كتاب الأدلة 2024).
المقياس المعروض في الشريط هو «استوفى N من M معايير» مع شريط تقدّم، وليس نسبة كبيرة توحي باحتمال تشخيصي (G4).
`pct` يبقى دالة مساعدة قديمة (تعريف مستوفى 70–100 بحسب الأعراض الداعمة، وغير المكتمل 20–60) ولا يُعرض كاحتمال."""
import html, re


def crit(h):
    """(المعايير المتحققة، مجموع المعايير) لاشتباه واحد."""
    total = max(int(h.get("total") or 0), 1)
    nm = int(h.get("nm") if h.get("nm") is not None else len(h.get("why") or []))
    return max(0, min(nm, total)), total


def pct(h):
    nm, total = crit(h)
    r = nm / total
    return round(70 + 30 * r) if h.get("l") == "m" else round(20 + 40 * r)


def short(name):
    return re.sub(r"\s*\(.*?\)", "", str(name or "")).strip() or str(name or "")


def ranked(res):
    tier = lambda h: 2 if h.get("l") == "c" else (1 if h.get("cat") == "resp" else 0)
    return sorted(res.get("hits") or [], key=lambda h: (tier(h), -float(h.get("score") or 0)))


def headline(res):
    v = res["verdict"]; hits = ranked(res)
    imm = [short(h["n"]) for h in hits if h.get("l") == "m" and h.get("imm")]
    if not hits:
        return {"lvl": v["lvl"], "title": v["title"], "name": "", "pct": None, "nm": 0, "total": 0, "state": "", "others": [], "imm": imm}
    keys = (res.get("suspicion") or {}).get("keys") or [hits[0]["k"]]
    main = next((h for h in hits if h["k"] in keys), hits[0])
    nm, total = crit(main)
    others = [(short(h["n"]),) + crit(h) for h in hits if h is not main][:3]
    return {"lvl": v["lvl"], "title": v["title"], "name": short(main["n"]), "pct": pct(main), "nm": nm, "total": total,
            "state": "ينطبق التعريف" if main["l"] == "m" else "تعريف غير مكتمل", "others": others, "imm": imm}


def bar_html(hd):
    """ثلاثة أسطر بارتفاع ثابت: الاسم والحالة، شريط التقدّم، سطر المعايير (يُقتطع بنقاط إن طال)."""
    e = html.escape
    if hd["pct"] is None:
        row = f'<div class="rb-row"><span class="rb-title">{e(hd["title"])}</span></div>'
        meter = '<div class="rb-meter"><i style="width:0"></i></div>'
        line = '<div class="rb-crit">اختر أعراض المريض من الأسفل؛ تتحدّث النتيجة تلقائياً</div>'
    else:
        nm, total = hd["nm"], hd["total"]
        fill = round(100 * nm / total)
        row = (f'<div class="rb-row"><span class="rb-name">{e(hd["name"])}</span>'
               f'<span class="rb-chip">{e(hd["state"])}</span></div>')
        meter = (f'<div class="rb-meter" role="progressbar" aria-valuemin="0" aria-valuemax="{total}" aria-valuenow="{nm}">'
                 f'<i style="width:{fill}%"></i></div>')
        parts = [f'استوفى <b>{nm}</b> من <b>{total}</b> معايير تعريف الحالة']
        if hd["imm"]:
            parts.append('<span class="rb-imm">🚨 إبلاغ فوري: ' + e(" ، ".join(hd["imm"])) + "</span>")
        if hd["others"]:
            parts.append("أو: " + " · ".join(f"{e(n)} {a}/{b}" for n, a, b in hd["others"]))
        line = '<div class="rb-crit">' + " · ".join(parts) + "</div>"
    return f'<div class="rb rb-{hd["lvl"]}">{row}{meter}{line}</div>'
