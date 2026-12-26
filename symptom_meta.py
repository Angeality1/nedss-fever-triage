# -*- coding: utf-8 -*-
"""بيانات عرض الأعراض في الواجهة (لا تدخل في قواعد التشخيص):
EN: الاسم الإنجليزي لكل عرض (للأطباء الذين درسوا بالإنجليزية)، SEC_EN: عناوين المجموعات،
ORDER: ترتيب الأعراض داخل كل مجموعة من الأشيع إلى الأقل شيوعاً.
ترتيب الشيوع تقدير إكلينيكي لتكرار العرض عند من يراجعون الوحدة بحمّى، وليس إحصاءً من كتاب الأدلة (الكتاب لا يرتّب الأعراض بالشيوع)؛ يراجعه الدكتور ويعدّله هنا."""

EN = {
    # الأساسية
    "fever": "Fever ≥ 38 °C", "f385": "Temperature ≥ 38.5 °C", "f39x2": "Temperature > 39 °C twice daily", "sudden": "Sudden onset", "hosp": "Hospitalized",
    # تنفسية
    "cough": "Cough", "coryza": "Runny nose (coryza)", "sorethroat": "Sore throat", "dyspnea": "Shortness of breath (dyspnea)", "chestpain": "Chest pain",
    "cyanosis": "Cyanosis", "pneumo": "Pneumonia (clinical or radiological)", "cough2w": "Cough for 2 weeks or more",
    "whoop": "Paroxysmal cough with inspiratory whoop", "membrane": "Adherent grey membrane on tonsils / pharynx / nose / larynx",
    "anosmia": "Sudden loss of smell and taste", "ctChest": "Chest imaging (CT or X-ray) with features diagnostic of COVID-19",
    "ventilated": "Pneumonia of unknown cause with rapid deterioration to mechanical ventilation",
    # عصبية
    "headache": "Headache", "sheadache": "Severe headache", "neck": "Neck stiffness", "kernig": "Other meningeal signs (Kernig / Brudzinski)",
    "conscious": "Altered consciousness or mental status", "fontanelle": "Bulging fontanelle (under 1 year)",
    "convulsions": "Convulsions (after excluding simple febrile seizure)", "weakness": "Generalized muscle weakness", "paralysis": "Acute flaccid paralysis",
    "hydro": "Hydrophobia / hyperactivity", "vision": "Double or blurred vision", "drythroat": "Dry throat", "dysph": "Difficulty speaking or swallowing",
    # جلد وغدد ومفاصل
    "rashMac": "Maculopapular (non-vesicular) rash", "rashVes": "Vesicular rash", "purpura": "Hemorrhagic / purpuric rash / bleeding under the skin",
    "conj": "Conjunctivitis", "lnodes": "Lymphadenopathy (enlarged lymph nodes)", "bubo": "Painful inflamed lymph nodes (bubo)",
    "parotid": "Swelling and pain of the parotid or another salivary gland", "eschar": "Painless black eschar", "ulcer": "Painless purulent skin ulcer",
    "joint": "Joint pain / arthritis", "backpain": "Low back pain", "myalgia": "Muscle pain (myalgia)", "retro": "Retro-orbital pain (behind the eyes)",
    # هضمي وكبد وبول
    "watery": "Rice-water watery diarrhea (3 or more times in 24 h)", "dehyd": "Severe dehydration", "loose3": "3 or more loose stools per day",
    "diarrAny": "Diarrhea (any number of stools)", "bloodstool": "Blood in stool", "vomit": "Vomiting", "nausea": "Nausea",
    "sharedmeal": "Shared meal or drink before symptoms (within 72 h)", "paresth": "Tingling of lips, tongue or limbs after eating",
    "abd": "Abdominal pain / colic", "constip": "Constipation", "anorexia": "Loss of appetite", "brady": "Relative bradycardia",
    "tongue": "White coating on the tongue", "rose": "Rose spots on abdomen or chest", "dull": "Mental dullness (apathy)",
    "jaundice": "Jaundice (yellow eyes or skin)", "dark": "Dark urine", "ruq": "Right upper quadrant pain", "fatigue": "Fatigue / weakness / malaise",
    "organo": "Hepatomegaly or splenomegaly", "hematuria": "Burning urination with blood in urine",
    # نزيف وعامة
    "epistaxis": "Nosebleed (epistaxis)", "hemoptysis": "Blood-stained sputum (hemoptysis)", "hematemesis": "Vomiting blood (hematemesis)",
    "bleedother": "Bleeding from gums, urine or eyes", "chills": "Chills / rigors", "nightsweat": "Heavy night sweats", "wtloss": "Weight loss",
    "eyered": "Red eyes with impaired vision",
    # تعرض وسفر
    "travelMal": "Travel to / residence in a malaria area or area with vector mosquitoes", "insects": "Exposure to insects / mosquitoes",
    "ticks": "Tick exposure within 14 days", "contactConf": "Contact with a confirmed case",
    "deathResp": "Contact with a fatal case who had acute respiratory symptoms before death", "birds": "Contact with birds (live or dead) within 2 weeks",
    "livestock": "Contact with livestock (veterinarian / slaughterhouse / breeder)", "rawmilk": "Unsafe milk or dairy products",
    "canned": "Canned food or salted fish (feseekh)", "bite": "Animal bite or scratch", "abroad": "Recent travel from an epidemic or endemic country / area",
    "hcw": "Works in healthcare", "cluster": "Two or more cases at the same place or meal with symptoms",
    "bloodAnimal": "Exposure to blood / secretions of an infected animal or human", "sandfly": "Travel to / residence in a sandfly area",
    "endemicB": "Residence in a schistosomiasis / fascioliasis endemic area", "endemicFil": "Residence in a filariasis endemic area",
    "camel": "Contact with dromedary camels within 14 days",
    # أمراض ترصد أخرى
    "neonate": "Infant aged 3 – 28 days", "norefeed": "Stopped suckling after previously feeding normally", "jawspasm": "Spasm of jaw and neck muscles",
    "eyeitch4w": "Eye itching and redness for more than 4 weeks", "fbsens": "Foreign-body sensation in the eye", "tearduct": "Lacrimal (tear) duct activity",
    "skinpatch": "One or more skin patches (especially with reduced sensation)", "numb": "Weakness or loss of sensation in hands or feet",
    "nerve": "Pain or marked enlargement of a peripheral nerve", "nodule": "Skin nodules", "atrophy": "Wasting of hand or foot muscles",
    "plulcer": "Painless ulcers on hands or feet", "eptbsign": "Signs suggesting extrapulmonary TB (physician's judgment)",
    "hivclin": "Clinical features of immunodeficiency (WHO stage 3 or 4)", "hivrisk": "High-risk behavior (needle sharing / unsafe sex)",
    "hivmother": "Child under 18 months of an HIV-positive mother",
}

SEC_EN = {
    "الأعراض الأساسية": "Core symptoms",
    "الأعراض التنفسية": "Respiratory symptoms",
    "أعراض عصبية": "Neurological symptoms",
    "الجلد والغدد والمفاصل": "Skin, glands and joints",
    "الجهاز الهضمي والكبد والبول": "Gastrointestinal, liver and urinary",
    "نزيف وأعراض عامة": "Bleeding and general symptoms",
    "التعرّض والسفر": "Exposure and travel",
    "أمراض ترصد أخرى (غير حموية غالباً)": "Other surveillance diseases (mostly non-febrile)",
}

# من الأشيع إلى الأقل شيوعاً داخل كل مجموعة (ما لم يُذكر هنا يُضاف في آخر مجموعته بترتيبه الأصلي)
ORDER = {
    "الأعراض الأساسية": ["fever", "sudden", "f385", "f39x2", "hosp"],
    "الأعراض التنفسية": ["cough", "coryza", "sorethroat", "dyspnea", "chestpain", "pneumo", "cough2w", "cyanosis", "whoop", "anosmia", "membrane", "ctChest", "ventilated"],
    "أعراض عصبية": ["headache", "weakness", "sheadache", "convulsions", "neck", "conscious", "vision", "kernig", "dysph", "paralysis", "drythroat", "fontanelle", "hydro"],
    "الجلد والغدد والمفاصل": ["myalgia", "joint", "rashMac", "backpain", "lnodes", "conj", "rashVes", "retro", "parotid", "purpura", "bubo", "ulcer", "eschar"],
    "الجهاز الهضمي والكبد والبول": ["fatigue", "abd", "nausea", "vomit", "diarrAny", "anorexia", "loose3", "watery", "constip", "dehyd", "bloodstool", "sharedmeal",
                                    "jaundice", "dark", "tongue", "ruq", "organo", "brady", "dull", "paresth", "rose", "hematuria"],
    "نزيف وأعراض عامة": ["chills", "epistaxis", "nightsweat", "wtloss", "bleedother", "hemoptysis", "hematemesis", "eyered"],
    "التعرّض والسفر": ["insects", "contactConf", "abroad", "birds", "livestock", "bite", "rawmilk", "canned", "cluster", "hcw", "ticks", "travelMal",
                       "bloodAnimal", "camel", "sandfly", "endemicB", "endemicFil", "deathResp"],
    "أمراض ترصد أخرى (غير حموية غالباً)": ["skinpatch", "eyeitch4w", "numb", "nodule", "fbsens", "nerve", "plulcer", "atrophy", "tearduct", "eptbsign", "hivrisk",
                                          "hivclin", "hivmother", "neonate", "norefeed", "jawspasm"],
}


def ordered(title, items):
    """items: [(key, label_ar)] بترتيبها الأصلي ← نفس العناصر مرتبة بالشيوع."""
    rank = {k: i for i, k in enumerate(ORDER.get(title, []))}
    return sorted(items, key=lambda kv: rank.get(kv[0], len(rank)))   # الفرز مستقر: غير المذكور يبقى بترتيبه الأصلي في الآخر
