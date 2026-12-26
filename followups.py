# -*- coding: utf-8 -*-
"""أسئلة المتابعة للتشخيص التفريقي: تظهر تحت العرض المختار في الواجهة. مصدرها: (1) تلميحات القواعد في rules.js (وهي مأخوذة من كتاب الأدلة الوطنية للترصد 2024)،
(2) بنود استمارات التقصي في disease_forms*.py (من الكتاب أيضاً). بعض الإجابات تُعلّم أعراضاً تدعم التعريف تلقائياً (sets)؛ والباقي تفاصيل تُطبع في الاستمارة.
المغطّى حالياً أهم الأعراض التفريقية ومعظم أسئلة التعرض؛ ما لم يرد هنا لا تظهر له أسئلة. تُراجَع الصياغة إكلينيكياً مع الدكتور ويُعدَّل هنا."""

YN_OPTS = [("y", "نعم", "Yes"), ("n", "لا", "No"), ("u", "لا أعرف", "Don't know")]


def yn(qid, ar, en, sets=()):
    return {"id": qid, "t": "yn", "ar": ar, "en": en, "sets": list(sets)}


def ch(qid, ar, en, *opts):
    return {"id": qid, "t": "ch", "ar": ar, "en": en, "o": [{"ar": o[0], "en": o[1], "sets": list(o[2]) if len(o) > 2 else []} for o in opts]}


def tx(qid, ar, en):
    return {"id": qid, "t": "tx", "ar": ar, "en": en}


_SINCE = [("أقل من 7 أيام", "Less than 7 days"), ("8 – 14 يوماً", "8 – 14 days"), ("15 – 21 يوماً", "15 – 21 days"), ("أكثر من 21 يوماً", "More than 21 days")]
_AMOUNT = [("قطرات / قليل", "Drops / small"), ("متوسط", "Moderate"), ("غزير أو لا يتوقف", "Heavy or not stopping")]
_VAX = [("جرعتان أو أكثر", "Two or more doses"), ("جرعة واحدة", "One dose"), ("لم يتلقَّ", "Not vaccinated"), ("لا أعرف", "Don't know")]

SPEC = {
    # ---------- التعرض والسفر (أسئلة الاستمارة الوبائية) ----------
    "contactConf": [tx("dz", "المرض الذي أُصيبت به الحالة المؤكدة", "Disease of the confirmed case"),
                    ch("rel", "صلة المريض بالحالة المؤكدة", "Relationship to the confirmed case", ("سكن مشترك / أسرة", "Same household / family"),
                       ("زميل عمل أو دراسة", "Work or school colleague"), ("جار", "Neighbour"), ("مخالطة أثناء الرعاية الصحية", "Healthcare exposure"), ("أخرى", "Other")),
                    ch("last", "آخر مخالطة قبل بدء الأعراض بـ", "Last contact before symptom onset", *_SINCE[:3], ("أكثر من 14 يوماً", "More than 14 days"))],
    "deathResp": [yn("recent", "هل كانت الوفاة خلال آخر 14 يوماً؟", "Did the death occur within the last 14 days?"),
                  ch("rel", "صلة المريض بالمتوفى", "Relationship to the deceased", ("أسرة", "Family"), ("جار / زميل", "Neighbour / colleague"), ("رعاية صحية", "Healthcare"), ("أخرى", "Other"))],
    "cluster": [ch("n", "عدد الحالات الأخرى بنفس الأعراض", "Other cases with the same symptoms", ("حالة واحدة", "One"), ("حالتان", "Two"), ("ثلاث حالات أو أكثر", "Three or more")),
                ch("where", "مكان التجمع", "Place of clustering", ("البيت", "Home"), ("مدرسة / حضانة", "School / nursery"), ("مكان عمل", "Workplace"),
                   ("وجبة مشتركة", "Shared meal"), ("نفس القرية / الحي", "Same village / area"), ("أخرى", "Other"))],
    "abroad": [tx("where", "الدولة أو المنطقة", "Country or area"), ch("since", "مدة العودة", "Time since return", *_SINCE)],
    "travelMal": [tx("where", "المنطقة", "Area"), ch("since", "مدة العودة", "Time since return", *_SINCE)],
    "insects": [ch("kind", "نوع التعرض", "Type of exposure", ("لدغ بعوض", "Mosquito bites"), ("قراد", "Ticks", ["ticks"]), ("ذبابة الرمل", "Sandfly", ["sandfly"]), ("حشرات أخرى", "Other insects"))],
    "ticks": [yn("bite", "هل وُجدت لدغة قراد أو بثرة موضعها؟", "Is there a tick bite or a lesion at the site?")],
    "birds": [ch("kind", "نوع الطيور", "Type of birds", ("دواجن بالمنزل", "Backyard poultry"), ("مزرعة / سوق دواجن", "Poultry farm / market"), ("طيور برية", "Wild birds"), ("طيور نافقة", "Dead birds")),
              yn("sick", "هل ظهرت أعراض أو نفوق بين الطيور؟", "Illness or deaths among the birds?")],
    "livestock": [ch("job", "نوع المخالطة", "Type of contact", ("طبيب بيطري", "Veterinarian"), ("مجزر / جزار", "Slaughterhouse / butcher"), ("مربٍّ", "Breeder"), ("أخرى", "Other")),
                  yn("sick", "هل ظهرت أعراض على الماشية؟", "Illness among the animals?")],
    "rawmilk": [ch("kind", "نوع المنتج", "Product", ("لبن خام", "Raw milk"), ("جبن / زبادي بلدي", "Home-made cheese / yoghurt"), ("لا أعرف المصدر", "Unknown source"))],
    "canned": [ch("kind", "نوع الطعام", "Type of food", ("فسيخ / رنجة / أسماك مملحة", "Feseekh / salted fish"), ("معلبات", "Canned food"), ("أخرى", "Other")),
               yn("others", "هل ظهرت أعراض على آخرين تناولوه معه؟", "Symptoms in others who ate it?", ["cluster"])],
    "sharedmeal": [tx("meal", "الوجبة أو المكان المشترك", "The meal or shared place"),
                   yn("others", "هل ظهرت أعراض على آخرين تناولوا معه؟", "Symptoms in others who shared it?", ["cluster"])],
    "bite": [ch("animal", "الحيوان", "Animal", ("كلب", "Dog"), ("قط", "Cat"), ("ثعلب / ذئب / خفاش", "Fox / wolf / bat"), ("حيوان مزرعة", "Farm animal"), ("أخرى", "Other")),
             ch("status", "حالة الحيوان", "Status of the animal", ("معروف ومُحصَّن", "Known and vaccinated"), ("معروف وغير محصَّن", "Known, not vaccinated"), ("مجهول أو هرب", "Unknown or escaped")),
             ch("since", "منذ متى؟", "How long ago?", ("أقل من أسبوع", "Less than a week"), ("أسبوع – شهر", "1 week – 1 month"), ("أكثر من شهر", "More than a month"))],
    "hcw": [ch("where", "مكان العمل", "Workplace", ("عزل / حميات", "Isolation / fever unit"), ("رعاية مركزة", "ICU"), ("طوارئ", "Emergency"), ("معمل", "Laboratory"), ("أخرى", "Other")),
            yn("resp", "هل تعامل مع مريض بأعراض تنفسية حادة؟", "Cared for a patient with acute respiratory illness?", ["contactConf"])],
    "camel": [ch("kind", "نوع المخالطة", "Type of contact", ("رعاية الجمال", "Camel care"), ("ألبان أو لحوم الإبل", "Camel milk / meat"), ("سوق أو زيارة", "Market / visit"))],
    "bloodAnimal": [ch("kind", "نوع التعرض", "Type of exposure", ("ذبح", "Slaughter"), ("ولادة / إجهاض حيوان", "Animal birth / abortion"), ("رعاية مريض مصاب", "Caring for an infected patient"), ("أخرى", "Other"))],
    "endemicB": [tx("where", "القرية / المنطقة", "Village / area"), ch("dur", "مدة الإقامة", "Duration of residence", ("أقل من سنة", "< 1 year"), ("1 – 5 سنوات", "1 – 5 years"), ("أكثر من 5 سنوات", "> 5 years"))],
    "endemicFil": [tx("where", "القرية / المنطقة", "Village / area"), ch("dur", "مدة الإقامة", "Duration of residence", ("أقل من سنة", "< 1 year"), ("1 – 5 سنوات", "1 – 5 years"), ("أكثر من 5 سنوات", "> 5 years"))],
    "sandfly": [tx("where", "المنطقة", "Area"), ch("since", "مدة العودة", "Time since return", *_SINCE)],
    # ---------- تنفسية ----------
    "cough": [ch("kind", "نوع السعال", "Type of cough", ("جاف", "Dry"), ("ببلغم", "Productive"), ("نوبات متتالية", "Paroxysmal")),
              yn("2w", "هل استمر أسبوعين أو أكثر؟", "Lasting two weeks or more?", ["cough2w"]), yn("birds", "مخالطة طيور خلال أسبوعين؟", "Contact with birds in the last 2 weeks?", ["birds"])],
    "cough2w": [yn("whoop", "نوبات بشهقة عالية النبرة؟", "Paroxysms with an inspiratory whoop?", ["whoop"]), yn("blood", "بصاق مدمم؟", "Blood-stained sputum?", ["hemoptysis"]),
                yn("tb", "مخالطة مريض درن؟", "Contact with a TB patient?"), ch("w", "مدة السعال", "Duration", ("2 – 3 أسابيع", "2 – 3 weeks"), ("4 – 8 أسابيع", "4 – 8 weeks"), ("أكثر من 8 أسابيع", "> 8 weeks"))],
    "whoop": [ch("vax", "تطعيم الخماسي / السعال الديكي", "Pertussis (pentavalent) vaccine", *_VAX)],
    "sorethroat": [yn("membrane", "غشاء رمادي ملتصق على اللوزتين أو الحلق؟", "Adherent grey membrane on tonsils / throat?", ["membrane"])],
    "membrane": [ch("vax", "تطعيم الدفتيريا (الخماسي)", "Diphtheria (pentavalent) vaccine", *_VAX)],
    "dyspnea": [yn("cyan", "زرقة بالشفتين؟", "Blue lips?", ["cyanosis"]), yn("chest", "ألم بالصدر؟", "Chest pain?", ["chestpain"])],
    "pneumo": [yn("vent", "تدهور سريع حتى جهاز التنفس الصناعي؟", "Rapid deterioration to mechanical ventilation?", ["ventilated"]),
               yn("ct", "أشعة صدر بخصائص عدوى الكورونا؟", "Chest imaging typical of COVID-19?", ["ctChest"])],
    "anosmia": [yn("c", "مخالطة حالة محتملة أو مؤكدة؟", "Contact with a probable / confirmed case?", ["contactConf"]),
                yn("cl", "تجمع حالات حوله؟", "Cluster of cases around the patient?", ["cluster"]), yn("h", "يعمل بمنشأة صحية؟", "Works in a health facility?", ["hcw"])],
    # ---------- عصبية ----------
    "headache": [ch("kind", "موضع الصداع", "Location of headache", ("أمامي", "Frontal"), ("خلفي", "Occipital"), ("شامل", "Generalized")),
                 yn("neck", "هل يصاحبه تصلب بالرقبة؟", "With neck stiffness?", ["neck"]), yn("vomit", "هل يصاحبه قيء؟", "With vomiting?", ["vomit"])],
    "sheadache": [yn("retro", "ألم خلف العين؟", "Pain behind the eyes?", ["retro"]), yn("joint", "آلام مفاصل أو عضلات؟", "Joint or muscle pain?")],
    "neck": [yn("sudden", "هل ارتفعت الحرارة فجأة؟", "Was the onset of fever sudden?", ["sudden"]), yn("rash", "طفح نزفي أو فرفري؟", "Haemorrhagic / purpuric rash?", ["purpura"])],
    "kernig": [yn("sudden", "هل ارتفعت الحرارة فجأة؟", "Was the onset of fever sudden?", ["sudden"])],
    "conscious": [yn("sudden", "هل بدأ التغير فجأة؟", "Sudden onset?", ["sudden"]), ch("dur", "مدة تغير الوعي", "Duration", ("ساعات", "Hours"), ("1 – 3 أيام", "1 – 3 days"), ("أكثر من 3 أيام", "> 3 days"))],
    "convulsions": [ch("n", "عدد النوبات", "Number of seizures", ("نوبة واحدة", "One"), ("2 – 3 نوبات", "2 – 3"), ("أكثر من 3", "More than 3")),
                    ch("dur", "مدة النوبة", "Seizure duration", ("أقل من 5 دقائق", "< 5 min"), ("أكثر من 5 دقائق", "> 5 min")), yn("first", "هل هي أول مرة؟", "Is it the first seizure?")],
    "paralysis": [ch("limb", "الأطراف المصابة", "Limbs involved", ("طرف سفلي واحد", "One leg"), ("الطرفان السفليان", "Both legs"), ("الأطراف الأربعة", "All four limbs"), ("الوجه / البلع", "Face / swallowing")),
                  yn("fast", "تطور الشلل خلال أقل من أسبوع؟", "Developed in less than a week?"), ch("opv", "جرعات تطعيم شلل الأطفال", "Polio vaccine doses", ("3 جرعات أو أكثر", "3 or more"), ("1 – 2 جرعة", "1 – 2"), ("لم يتلقَّ", "None"), ("لا أعرف", "Don't know"))],
    "vision": [yn("dry", "جفاف بالحلق؟", "Dry throat?", ["drythroat"]), yn("dys", "صعوبة في البلع أو الكلام؟", "Difficulty swallowing or speaking?", ["dysph"]), yn("wk", "ضعف عضلي؟", "Muscle weakness?", ["weakness"])],
    "hydro": [yn("bite", "عقر أو خدش من حيوان؟", "Animal bite or scratch?", ["bite"])],
    # ---------- جلد وغدد ومفاصل ----------
    "rashMac": [ch("start", "بدأ الطفح من", "Rash started on", ("الوجه", "Face"), ("الجسم", "Trunk"), ("الأطراف", "Limbs")), tx("day", "اليوم من بدء الحمى", "Day of fever when rash appeared"),
                ch("vax", "تطعيم الحصبة / الثلاثي", "Measles / MMR vaccine", *_VAX)],
    "rashVes": [ch("where", "توزيع الطفح", "Distribution", ("الجسم", "Trunk"), ("الأطراف", "Limbs"), ("أماكن محدودة", "Localized")), yn("crops", "ظهر على دفعات متتالية؟", "Appeared in successive crops?"),
                yn("contact", "مخالطة مريض جديري أو هربس؟", "Contact with chickenpox / zoster?")],
    "purpura": [yn("abroad", "سفر لمنطقة موبوءة خلال 21 يوماً؟", "Travel to an affected area in the last 21 days?", ["abroad"]), yn("cons", "تغير في الوعي؟", "Altered consciousness?", ["conscious"])],
    "lnodes": [ch("where", "موضع الغدد", "Site of the nodes", ("الرقبة", "Neck"), ("الإبط", "Axilla"), ("الأربية", "Groin"), ("أكثر من موضع", "Several sites"))],
    "bubo": [ch("where", "موضع الدمل", "Site of the bubo", ("الأربية", "Groin"), ("الإبط", "Axilla"), ("الرقبة", "Neck")), yn("rodent", "تعرض لقوارض أو براغيث؟", "Exposure to rodents or fleas?")],
    "parotid": [ch("side", "الجانب", "Side", ("جانب واحد", "One side"), ("الجانبان", "Both sides")), ch("vax", "تطعيم النكاف (الثلاثي)", "Mumps (MMR) vaccine", *_VAX)],
    "eschar": [yn("animal", "مخالطة ماشية أو صوف أو جلود؟", "Contact with livestock, wool or hides?", ["livestock"])],
    "joint": [yn("two", "التهاب مفصلين أو أكثر؟", "Two or more joints involved?"), yn("abroad", "سفر خلال 15 يوماً؟", "Travel in the last 15 days?", ["abroad"])],
    "retro": [yn("fh", "صداع أمامي شديد؟", "Severe frontal headache?", ["sheadache"]), yn("jm", "آلام مفاصل وعضلات؟", "Joint and muscle pain?", ["joint", "myalgia"])],
    "conj": [yn("rash", "طفح جلدي؟", "Skin rash?", ["rashMac"])],
    # ---------- هضمي / كبد ----------
    "watery": [ch("n", "عدد النوبات في 24 ساعة", "Stools in 24 h", ("3 – 5", "3 – 5"), ("6 – 10", "6 – 10"), ("أكثر من 10", "More than 10")), yn("dehyd", "جفاف شديد؟", "Severe dehydration?", ["dehyd"]),
               yn("water", "شرب ماء أو أكل من مصدر مشترك؟", "Shared water / food source?", ["sharedmeal"]), yn("death", "وفاة بإسهال حاد في الأسرة أو الجوار؟", "A death from acute diarrhoea in the family / area?")],
    "diarrAny": [ch("dur", "مدة الإسهال", "Duration", ("أقل من 3 أيام", "< 3 days"), ("3 – 14 يوماً", "3 – 14 days"), ("أكثر من 14 يوماً", "> 14 days")),
                 yn("rice", "إسهال مائي كماء الأرز؟", "Rice-water diarrhoea?", ["watery"]), yn("blood", "دم في البراز؟", "Blood in stool?", ["bloodstool"])],
    "bloodstool": [ch("kind", "طبيعة الدم", "Nature of the blood", ("مختلط بالبراز", "Mixed with stool"), ("خطوط أو قطرات", "Streaks / drops"), ("أسود قطراني", "Black tarry"))],
    "vomit": [yn("blood", "قيء دموي؟", "Blood in vomit?", ["hematemesis"]), ch("n", "عدد المرات", "Number of times", ("1 – 2", "1 – 2"), ("3 – 5", "3 – 5"), ("أكثر من 5", "More than 5"))],
    "abd": [ch("where", "موضع الألم", "Site of pain", ("الربع الأيمن العلوي", "Right upper quadrant", ["ruq"]), ("حول السرة", "Periumbilical"), ("أسفل البطن", "Lower abdomen"), ("شامل", "Generalized"))],
    "jaundice": [yn("dark", "بول داكن؟", "Dark urine?", ["dark"]), yn("an", "فقدان شهية؟", "Loss of appetite?", ["anorexia"]), ch("d", "مدة اليرقان", "Duration", ("أقل من أسبوع", "< 1 week"), ("1 – 3 أسابيع", "1 – 3 weeks"), ("أكثر من 3 أسابيع", "> 3 weeks"))],
    "paresth": [yn("food", "تناول فسيخ أو أسماكاً مملحة أو معلبات؟", "Ate feseekh, salted fish or canned food?", ["canned"]), yn("dip", "ازدواج بالرؤية؟", "Double vision?", ["vision"])],
    "fatigue": [yn("ruq", "ألم الربع الأيمن العلوي؟", "Right upper quadrant pain?", ["ruq"]), yn("dark", "بول داكن؟", "Dark urine?", ["dark"])],
    # ---------- نزيف وعامة ----------
    "epistaxis": [ch("amt", "كمية النزيف", "Amount", *_AMOUNT), ch("rep", "التكرار", "Frequency", ("مرة واحدة", "Once"), ("متكرر", "Recurrent"), ("مستمر أكثر من 10 دقائق", "Continuous > 10 min")),
                  yn("abroad", "سفر لمنطقة موبوءة؟", "Travel to an affected area?", ["abroad"])],
    "hemoptysis": [ch("amt", "الكمية", "Amount", *_AMOUNT), yn("tb", "مخالطة مريض درن؟", "Contact with a TB patient?"), yn("w", "فقدان وزن أو عرق ليلي؟", "Weight loss or night sweats?", ["wtloss", "nightsweat"])],
    "hematemesis": [ch("amt", "الكمية", "Amount", *_AMOUNT), yn("abroad", "سفر لمنطقة موبوءة؟", "Travel to an affected area?", ["abroad"])],
    "bleedother": [ch("site", "موضع النزيف", "Site", ("اللثة", "Gums"), ("البول", "Urine"), ("العين", "Eye")), yn("abroad", "سفر أو تعرض لحيوان / حشرات؟", "Travel or animal / insect exposure?", ["abroad"])],
    "chills": [yn("ns", "عرق ليلي غزير؟", "Heavy night sweats?", ["nightsweat"]), yn("mal", "سفر أو إقامة بمنطقة ملاريا؟", "Travel / residence in a malaria area?", ["travelMal"]),
               yn("cyc", "تتكرر الحمى كل يومين أو ثلاثة؟", "Fever recurring every 2 – 3 days?")],
    "nightsweat": [yn("c2", "سعال أسبوعين أو أكثر؟", "Cough for 2 weeks or more?", ["cough2w"]), yn("wl", "فقدان وزن؟", "Weight loss?", ["wtloss"]), yn("tb", "مخالطة مريض درن؟", "Contact with a TB patient?")],
    "wtloss": [ch("amt", "مقدار الفقد", "Amount lost", ("أقل من 5 كجم", "< 5 kg"), ("5 – 10 كجم", "5 – 10 kg"), ("أكثر من 10 كجم", "> 10 kg")), ch("t", "خلال", "Over", ("شهر", "1 month"), ("3 أشهر", "3 months"), ("أكثر", "Longer"))],
    # ---------- أخرى ----------
    "eyeitch4w": [yn("fb", "إحساس بجسم غريب بالعين؟", "Foreign-body sensation?", ["fbsens"]), yn("td", "نشاط بالقناة الدمعية؟", "Lacrimal duct activity?", ["tearduct"])],
    "skinpatch": [yn("nb", "نقص أو فقد إحساس بالبقعة أو اليدين / القدمين؟", "Reduced sensation in the patch or hands / feet?", ["numb"]), yn("nv", "ألم أو تضخم بعصب طرفي؟", "Painful / enlarged peripheral nerve?", ["nerve"])],
    "numb": [yn("nv", "ألم أو تضخم بعصب طرفي؟", "Painful / enlarged peripheral nerve?", ["nerve"]), yn("sp", "بقعة جلدية؟", "Skin patch?", ["skinpatch"])],
    "neonate": [yn("nr", "امتنع عن الرضاعة؟", "Stopped suckling?", ["norefeed"]), yn("js", "تقلصات بالفك أو الرقبة؟", "Jaw or neck spasms?", ["jawspasm"]),
                ch("birth", "مكان الولادة", "Place of birth", ("مستشفى / وحدة", "Hospital / unit"), ("المنزل", "Home")), yn("cord", "قُطع الحبل السري بأداة غير معقمة؟", "Cord cut with a non-sterile tool?")],
    "norefeed": [yn("js", "تقلصات بالفك أو الرقبة؟", "Jaw or neck spasms?", ["jawspasm"]), ch("birth", "مكان الولادة", "Place of birth", ("مستشفى / وحدة", "Hospital / unit"), ("المنزل", "Home"))],
    "jawspasm": [ch("birth", "مكان الولادة", "Place of birth", ("مستشفى / وحدة", "Hospital / unit"), ("المنزل", "Home")), yn("cord", "قُطع الحبل السري بأداة غير معقمة؟", "Cord cut with a non-sterile tool?")],
}


def export():
    """البنية التي تُرسَل للمكوّن (JSON)."""
    return SPEC


def _qmap(sym):
    return {q["id"]: q for q in SPEC.get(sym, [])}


def derive(sel, fu):
    """الأعراض التي تُعلَّم تلقائياً من إجابات أسئلة المتابعة (للأعراض المختارة يدوياً فقط)."""
    auto = set()
    for sym in sel:
        qs = _qmap(sym)
        for qid, ans in ((fu or {}).get(sym) or {}).items():
            q = qs.get(qid)
            if not q or ans in (None, ""):
                continue
            if q["t"] == "yn" and ans == "y":
                auto |= set(q.get("sets") or [])
            elif q["t"] == "ch":
                try:
                    auto |= set(q["o"][int(ans)].get("sets") or [])
                except (ValueError, IndexError, TypeError):
                    pass
    return auto - set(sel)


_YN_AR = {"y": "نعم", "n": "لا", "u": "لا أعرف"}


def summarize(sel, fu, label_of):
    """{عنوان الصف في الاستمارة: «سؤال: جواب ؛ …»} لكل عرض مختار أُجيبت أسئلته."""
    out = {}
    for sym in sel:
        qs, parts = _qmap(sym), []
        for q in SPEC.get(sym, []):
            ans = ((fu or {}).get(sym) or {}).get(q["id"])
            if ans in (None, ""):
                continue
            if q["t"] == "yn":
                text = _YN_AR.get(ans)
            elif q["t"] == "ch":
                try:
                    text = q["o"][int(ans)]["ar"]
                except (ValueError, IndexError, TypeError):
                    text = None
            else:
                text = str(ans).strip()[:80]
            if text:
                parts.append(f"{q['ar']}: {text}")
        if parts:
            out[f"أسئلة المتابعة — {label_of(sym)}"] = " ؛ ".join(parts)
    return out
