# -*- coding: utf-8 -*-
"""فرز الحمى: دعم قرار الاشتباه في الأمراض المعدية. لا دخول ولا بيانات مريض ولا إرسال."""
import base64, html, json
from pathlib import Path

import streamlit as st

import followups, picker, result_view, rules_bridge

HERE = Path(__file__).resolve().parent
CORE = {"fever": "حمى ≥ 38°م", "f385": "حرارة ≥ 38.5°م", "f39x2": "حرارة > 39°م مرتين يومياً", "sudden": "بداية مفاجئة", "hosp": "محجوز بالمستشفى"}
st.set_page_config(page_title="فرز الحمى — ترصد الأمراض المعدية", page_icon="🌡️", layout="wide", initial_sidebar_state="collapsed")
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');
html, body, .stMarkdown, label, button, input, textarea, [data-baseweb] * { font-family: 'Cairo', 'Segoe UI', Tahoma, sans-serif; }
[data-testid="stMain"], [data-testid="stSidebar"], .main { direction: rtl; text-align: right; }
.stApp { background: linear-gradient(160deg, #eaf4fb 0%, #f8fcff 50%, #ebf7f2 100%); }
.block-container { max-width: 1100px; padding-top: 3.75rem; }
[data-testid="stIconMaterial"] { font-family: 'Material Symbols Rounded' !important; }
.hdr { display: flex; align-items: center; gap: 10px; border-radius: 12px; padding: 6px 12px; margin-bottom: 6px; color: #fff;
       background: linear-gradient(120deg, #0b3c5d, #145a8d 55%, #1b998b); box-shadow: 0 4px 12px rgba(11,60,93,.22); }
.hdr-mid { flex: 1; text-align: center; }
.hdr h1 { color: #fff !important; font-size: 1.25rem; font-weight: 800; margin: 0; padding: 0; text-align: center; line-height: 1.2; }
.hdr p { margin: 0; opacity: .95; font-size: .8rem; line-height: 1.3; }
.hdr p.sub { font-size: .7rem; opacity: .85; }
.hdr-logo { background: #fff; border-radius: 10px; flex: none; width: 54px; height: 44px; padding: 3px 5px; display: flex; align-items: center; justify-content: center; }
.hdr-logo img { max-height: 38px; max-width: 100%; width: auto; height: auto; object-fit: contain; }
.moh-txt { color: #0b3c5d; font-weight: 800; font-size: .6rem; text-align: center; line-height: 1.2; }
.demo { background: #fff4cc; border: 1px solid #e0b400; border-radius: 8px; padding: 4px 12px; margin-bottom: 6px; font-size: .82rem; font-weight: 700; color: #6b5400; }
.stButton > button, .stDownloadButton > button { border-radius: 12px; font-weight: 700; }
.st-key-store_slot { position: absolute; width: 0; height: 0; overflow: hidden; }
[data-testid="stExpander"] { background: rgba(255,255,255,.9); border-radius: 12px; }
.foot { text-align: center; color: #6c8aa1; font-size: .85rem; margin: 18px 0 4px; }
/* شريط النتيجة الثابت (G2): يُلصَق الغلاف الأب لا الحاوية نفسها، لأن غلاف Streamlit بارتفاع الشريط فقط فلا يجد الالتصاق مجالاً */
div:has(> .st-key-resultbar) { position: sticky; top: 3.75rem; z-index: 990; padding: 4px 0 8px; background: #eef6fb; border-radius: 0 0 14px 14px; }
.st-key-resultbar { background: #fff; border: 1px solid #d3e2ec; border-radius: 14px; padding: 6px 8px; box-shadow: 0 4px 14px rgba(11,60,93,.14); }
.st-key-resultbar [data-testid="stHorizontalBlock"], .st-key-stp_age [data-testid="stHorizontalBlock"], .st-key-stp_days [data-testid="stHorizontalBlock"],
[class*="st-key-stp"] [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; align-items: center; gap: .5rem; }
.st-key-resultbar [data-testid="stColumn"], [class*="st-key-stp"] [data-testid="stColumn"] { min-width: 0 !important; }
.st-key-resultbar .stButton > button { min-height: 2.3rem; padding: 0 .5rem; font-size: .9rem; }
.rb { border-right: 6px solid #546e7a; border-radius: 10px; background: #eef3f6; padding: 5px 10px 6px; min-height: 4.1rem;
      display: flex; flex-direction: column; justify-content: center; gap: 3px; overflow: hidden; }
.rb-red { border-color: #c62828; background: #fdeceb; } .rb-amber { border-color: #ef6c00; background: #fff3e2; } .rb-green { border-color: #2e7d32; background: #e8f5ea; }
.rb-row { display: flex; align-items: center; gap: 8px; min-width: 0; }
.rb-name { font-size: 1.2rem; font-weight: 800; color: #0b3c5d; line-height: 1.25; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.rb-red .rb-name { color: #b71c1c; } .rb-amber .rb-name { color: #bf5b00; } .rb-green .rb-name { color: #1b5e20; }
.rb-chip { flex: none; font-size: .72rem; font-weight: 700; color: #37474f; background: rgba(255,255,255,.75); border: 1px solid rgba(0,0,0,.12); border-radius: 999px; padding: 0 8px; }
.rb-title { font-size: 1.05rem; font-weight: 800; color: #37474f; }
.rb-meter { height: 6px; border-radius: 999px; background: rgba(0,0,0,.10); overflow: hidden; }
.rb-meter i { display: block; height: 100%; border-radius: 999px; background: #546e7a; }
.rb-red .rb-meter i { background: #c62828; } .rb-amber .rb-meter i { background: #ef6c00; } .rb-green .rb-meter i { background: #2e7d32; }
.rb-crit { font-size: .82rem; color: #455a64; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.rb-imm { font-weight: 800; color: #b71c1c; }
.sec-h { font-size: 1.05rem; font-weight: 800; color: #0b3c5d; margin: 14px 0 2px; padding-bottom: 3px; border-bottom: 2px solid #cfe0ec; }
.sec-h b { background: #1b998b; color: #fff; border-radius: 999px; padding: 0 9px; font-size: .85rem; margin-right: 6px; }
.stp-lbl { font-weight: 700; color: #37474f; margin-bottom: 2px; }
[class*="st-key-stp"] [data-testid="stNumberInputStepUp"], [class*="st-key-stp"] [data-testid="stNumberInputStepDown"] { display: none !important; }
[class*="st-key-stp"] .stButton > button { min-height: 2.6rem; font-size: 1.2rem; padding: 0; }
[data-testid="stCheckbox"] label p { font-size: .95rem; }
@media (max-width: 640px) {
  .hdr { padding: 4px 8px; gap: 8px; margin-bottom: 4px; border-radius: 10px; } .hdr h1 { font-size: 1rem; } .hdr p { font-size: .66rem; } .hdr p.sub { display: none; }
  .hdr-logo { width: 42px; height: 36px; padding: 2px 4px; border-radius: 8px; } .hdr-logo img { max-height: 30px; } .demo { font-size: .72rem; padding: 3px 8px; }
  .rb-name { font-size: 1.02rem; } .rb-chip { font-size: .66rem; padding: 0 6px; } .rb-crit { font-size: .74rem; } .rb-title { font-size: .95rem; }
  .rb { min-height: 3.7rem; padding: 4px 8px; }
  div:has(> .st-key-resultbar) { top: 3.75rem; padding: 3px 0 6px; } .st-key-resultbar { padding: 4px 6px; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)
EXTRA = """<style>
.block-container{max-width:980px;padding:4rem 1.25rem 2rem}
.hdr{padding:14px 18px;border-radius:16px;margin-bottom:12px}
.hdr h1{font-size:1.8rem}div.hdr div.hdr-mid p,div.hdr div.hdr-mid p *{font-size:17px!important}div.hdr div.hdr-mid p.sub,div.hdr div.hdr-mid p.sub *{font-size:15px!important}.hdr-logo{width:68px;height:58px}.hdr .hdr-logo img{max-height:50px}
.st-key-resultbar{background:transparent;border:0;box-shadow:none;padding:0}
.dx{--c:#546e7a;display:flex;align-items:center;gap:16px;background:#fff;border:1px solid #d3e2ec;border-right:10px solid var(--c);border-radius:16px;padding:12px 18px;box-shadow:0 6px 18px rgba(11,60,93,.16)}
.dx-red{--c:#c62828}.dx-amber{--c:#d35f00}.dx-green{--c:#2e7d32}
.dx-main{flex:1;min-width:0}.dx-name{font-size:1.75rem;font-weight:800;color:var(--c);line-height:1.35}
.dx-state{font-size:1rem;font-weight:700;color:#37474f}.dx-imm{font-size:1rem;font-weight:800;color:#b71c1c}
.dx-other{font-size:.9rem;color:#455a64;margin-top:4px}
.dx-pct{flex:none;text-align:center;color:var(--c);min-width:120px}
.dx-pct b{display:block;font-size:2.9rem;font-weight:800;line-height:1.1}.dx-pct span{font-size:.75rem;font-weight:700;color:#455a64}
.dx-meter{height:10px;border-radius:99px;background:#e3ebf0;margin:6px 0;overflow:hidden}.dx-meter i{display:block;height:100%;background:var(--c)}
[data-testid="stExpander"] summary p{font-size:1.1rem;font-weight:700}
[data-testid="stExpander"] p{line-height:1.9}
@media(max-width:640px){.block-container{padding-left:.6rem;padding-right:.6rem}.hdr{padding:8px 10px}.hdr h1{font-size:1.2rem}.hdr .hdr-mid p{font-size:.75rem!important}.hdr .hdr-mid p.sub{display:none}.hdr-logo{width:44px;height:38px}.hdr .hdr-logo img{max-height:32px}
.dx{gap:8px;padding:8px 10px}.dx-name{font-size:1.2rem}.dx-state,.dx-imm{font-size:.8rem}.dx-other{display:none}
.dx-pct{min-width:84px}.dx-pct b{font-size:2rem}.dx-pct span{font-size:.6rem}}
@media print{@page{size:A4;margin:12mm}[data-testid="stHeader"],.stButton{display:none!important}
.block-container{max-width:100%;padding:0}div:has(> .st-key-resultbar){position:static}}
</style>"""
st.markdown(EXTRA, unsafe_allow_html=True)


def percent(nm, total):
    return round(100 * nm / total)


def dx_html(hd):
    e = html.escape
    if hd["pct"] is None:
        return (f'<div class="dx dx-{hd["lvl"]}"><div class="dx-main"><div class="dx-name">{e(hd["title"])}</div>'
                '<div class="dx-state">اختر أعراض المريض؛ تتحدّث النتيجة تلقائياً</div></div></div>')
    p = percent(hd["nm"], hd["total"])
    imm = '<div class="dx-imm">🚨 إبلاغ فوري: ' + e(" ، ".join(hd["imm"])) + "</div>" if hd["imm"] else ""
    other = " · ".join(f"{e(n)} {percent(a, b)}%" for n, a, b in hd["others"])
    other = f'<div class="dx-other">اشتباهات أخرى: {other}</div>' if other else ""
    return (f'<div class="dx dx-{hd["lvl"]}"><div class="dx-main"><div class="dx-name">{e(hd["name"])}</div>'
            f'<div class="dx-state">{e(hd["state"])} · {hd["nm"]} من {hd["total"]} معايير</div>'
            f'<div class="dx-meter"><i style="width:{p}%"></i></div>{imm}{other}</div>'
            f'<div class="dx-pct"><b>{p}%</b><span>استيفاء معايير التعريف</span></div></div>')


@st.cache_resource(show_spinner=False)
def get_meta():
    return rules_bridge.meta()


@st.cache_data(show_spinner=False)
def run_eval(sj):
    return rules_bridge.evaluate(json.loads(sj))


def logo(name, mime, alt):
    data = base64.b64encode((HERE / "assets" / name).read_bytes()).decode()
    return f'<div class="hdr-logo"><img src="data:{mime};base64,{data}" alt="{alt}"></div>'


st.markdown('<div class="hdr">' + logo("logo_moh.png", "image/png", "وزارة الصحة والسكان")
            + '<div class="hdr-mid"><h1>فرز الحمى</h1><p>دعم قرار الاشتباه في الأمراض المعدية</p>'
            + '<p class="sub">الإدارة الصحية بالمحلة الكبرى ثان · القسم الوقائي · وحدة الوبائيات والترصد</p></div>'
            + logo("logo_epi.jpg", "image/jpeg", "الترصد") + '</div>', unsafe_allow_html=True)

st.session_state.setdefault("case_n", 0)


def new_case():
    st.session_state.case_n += 1


bar = st.container(key="resultbar")
st.button("➕ حالة جديدة", on_click=new_case)

meta = get_meta()
sections, labels = meta["sections"], meta["labels"]
n = st.session_state.case_n
initial = dict(picker.EMPTY, lang=st.session_state.get("lang", "ar"))
pv = picker.symptom_picker(picker.build_spec(sections, CORE), initial, n, f"picker_{n}", lang=initial["lang"]) or picker.EMPTY
st.session_state.lang = pv.get("lang") or "ar"
manual = set(pv.get("sel") or [])
S = {k: True for k in manual | followups.derive(manual, pv.get("fu") or {})}
if pv.get("age") is not None:
    S["age"], S["ageUnit"] = str(int(pv["age"])), ("m" if pv.get("ageu") == "m" else "y")
if pv.get("days") is not None:
    S["days"] = str(int(pv["days"]))
res = run_eval(json.dumps(S, sort_keys=True, ensure_ascii=False))["res"]
bar.markdown(dx_html(result_view.headline(res)), unsafe_allow_html=True)

st.divider()
st.subheader("تفاصيل الاشتباهات")
v = res["verdict"]
{"red": st.error, "amber": st.warning, "green": st.success}.get(v["lvl"], st.info)(f"**{v['title']}**\n\n{v['text']}")
imm = [h for h in res["hits"] if h["l"] == "m" and h.get("imm")]
if imm:
    st.error("🚨 **إبلاغ فوري:** " + " ، ".join(h["n"] for h in imm) + " — أبلغ مسؤول الترصد فوراً.")
for h in res["hits"]:
    tag, lvl = ("ينطبق", "🔴") if h["l"] == "m" else ("محتمل", "🟡")
    rep = h.get("imm") or h.get("rep") or ""
    nm, total = result_view.crit(h)
    with st.expander(f"{lvl} {tag}: {h['n']} — {percent(nm, total)}% ({nm} من {total} معايير)" + (f"  [{rep}]" if rep else "")):
        if h["why"]:
            st.markdown("**الأعراض المطابقة:** " + " ، ".join(h["why"]))
        if h.get("a"):
            st.markdown("**للاستكمال:** " + h["a"])
        if h.get("sub"):
            st.caption(h["sub"])
        if h.get("app"):
            st.caption("⚠️ " + h.get("note", ""))
        if h.get("pg"):
            st.caption(f"المرجع: كتاب الأدلة الوطنية للترصد 2024 — ص {h['pg']}")
st.caption("النسبة المئوية تبيّن مدى مطابقة أعراض المريض لتعريف الحالة في كتاب الأدلة 2024، وليس احتمالاً للإصابة. أداة مساعدة للطبيب والقرار النهائي له.")
