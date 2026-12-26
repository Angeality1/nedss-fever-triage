"use strict";
/* قواعد تطبيق فرز الحمى — مبنية على «كتاب الأدلة الإرشادية الوطنية لترصد الأمراض المعدية واجبة الإبلاغ 2024» (المرجع الرئيسي، 414 صفحة).
   كل قاعدة تحمل رقم صفحة الكتاب (pg). أداة مساعدة للطبيب وليست تشخيصاً. لا شبكة ولا تخزين.
   القاعدة التي تحمل app:true فيها تفسير/إضافة من التطبيق وليست نص الكتاب حرفياً (يوضحها note). */

const SECTIONS = [
  { t: "الأعراض التنفسية", i: [
    ["cough", "سعال / كحة"], ["coryza", "رشح / سيلان أنف"], ["sorethroat", "التهاب حلق"],
    ["dyspnea", "ضيق في التنفس"], ["chestpain", "ألم بالصدر"], ["cyanosis", "زرقة"],
    ["pneumo", "التهاب رئوي (بالفحص أو الأشعة)"], ["cough2w", "سعال أسبوعين أو أكثر"],
    ["whoop", "نوبات سعال بشهيق عالٍ النبرة"], ["membrane", "غشاء رمادي ملتصق على اللوزتين/الحلق/الأنف/الحنجرة"],
    ["anosmia", "فقدان مفاجئ لحاستي الشم والتذوق"],
    ["ctChest", "أشعة صدر (مقطعية أو عادية) بخصائص تشخيصية لعدوى الكورونا"],
    ["ventilated", "التهاب رئوي مجهول السبب مع تدهور سريع حتى جهاز التنفس الصناعي"] ] },
  { t: "أعراض عصبية", i: [
    ["headache", "صداع"], ["sheadache", "صداع شديد"], ["neck", "تصلب الرقبة"],
    ["kernig", "علامات تهيج سحائي أخرى (كيرنج / برودزنسكي)"],
    ["conscious", "تغيّر الوعي أو الحالة الذهنية"], ["fontanelle", "بروز اليافوخ (أقل من سنة)"],
    ["convulsions", "تشنجات (بعد استبعاد التشنج الحراري البسيط)"], ["weakness", "ضعف عضلي عام"],
    ["paralysis", "شلل رخو حاد"], ["hydro", "خوف من الماء / نشاط مفرط"],
    ["vision", "ازدواج أو زغللة في الرؤية"], ["drythroat", "جفاف بالحلق"], ["dysph", "صعوبة في الكلام أو البلع"] ] },
  { t: "الجلد والغدد والمفاصل", i: [
    ["rashMac", "طفح جلدي بقعي حطاطي غير حويصلي (Maculopapular)"], ["rashVes", "طفح جلدي حويصلي"],
    ["purpura", "طفح نزفي / فرفري / نزيف تحت الجلد"],
    ["conj", "التهاب ملتحمة العين"], ["lnodes", "تضخم غدد ليمفاوية"],
    ["bubo", "التهاب وألم بالعقد الليمفاوية (دمل)"], ["parotid", "تورم وألم الغدة النكفية أو أي غدة لعابية"],
    ["eschar", "بثرة سوداء غير مؤلمة (الجمرة)"], ["ulcer", "قرحة جلدية صديدية غير مؤلمة"],
    ["joint", "آلام / التهاب مفاصل"], ["backpain", "آلام أسفل الظهر"], ["myalgia", "آلام عضلات"],
    ["retro", "ألم خلف العين / بمحجر العين"] ] },
  { t: "الجهاز الهضمي والكبد والبول", i: [
    ["watery", "إسهال مائي كماء الأرز (3 مرات أو أكثر خلال 24 ساعة)"], ["dehyd", "جفاف شديد"],
    ["loose3", "3 نوبات إسهال أو أكثر في اليوم"], ["diarrAny", "إسهال (أي عدد من النوبات)"],
    ["bloodstool", "دم في البراز"], ["vomit", "قيء"], ["nausea", "غثيان"], ["sharedmeal", "وجبة أو شراب مشترك قبل الأعراض (خلال 72 ساعة)"], ["paresth", "تنميل بالشفتين أو اللسان أو الأطراف بعد الأكل"], ["abd", "ألم / مغص بالبطن"], ["constip", "إمساك"],
    ["anorexia", "فقدان شهية"], ["brady", "بطء نسبي في النبض"], ["tongue", "طبقة بيضاء على اللسان"], ["rose", "بقع وردية بالبطن أو الصدر (Rose spots)"], ["dull", "خمول ذهني"], ["jaundice", "يرقان (اصفرار العين أو الجلد)"],
    ["dark", "بول داكن / معتم"], ["ruq", "ألم الربع الأيمن العلوي"], ["fatigue", "إعياء / وهن / توعك"],
    ["organo", "تضخم كبد أو طحال"], ["hematuria", "حرقان بول مع دم"] ] },
  { t: "نزيف وأعراض عامة", i: [
    ["epistaxis", "نزيف من الأنف"], ["hemoptysis", "بصاق مدمم"], ["hematemesis", "قيء دموي"],
    ["bleedother", "نزيف باللثة أو بالبول أو بالعين"],
    ["chills", "رعشة / قشعريرة"], ["nightsweat", "عرق ليلي غزير"], ["wtloss", "فقدان وزن"],
    ["eyered", "احتقان العينين مع ضعف الرؤية"] ] },
  { t: "التعرّض والسفر", i: [
    ["travelMal", "سفر/إقامة بمنطقة ملاريا أو بها البعوض الناقل"], ["insects", "تعرض لحشرات/بعوض"],
    ["ticks", "تعرض لحشرة القراد خلال 14 يوماً"],
    ["contactConf", "مخالطة حالة مؤكدة"], ["deathResp", "مخالطة حالة وفاة كانت تعاني أعراضاً تنفسية حادة قبل الوفاة"], ["birds", "مخالطة طيور (حية/نافقة) خلال أسبوعين"],
    ["livestock", "مخالطة ماشية (بيطري / مجازر / مربٍّ)"], ["rawmilk", "ألبان أو منتجات ألبان غير آمنة"],
    ["canned", "طعام معلب أو أسماك مملحة (فسيخ)"], ["bite", "عقر أو خدش حيوان"],
    ["abroad", "قادم من دولة/منطقة موبوءة أو متوطن بها المرض (سفر حديث)"],
    ["hcw", "يعمل في الرعاية الصحية"], ["cluster", "حالتان أو أكثر بنفس المكان أو الوجبة والأعراض"],
    ["bloodAnimal", "تعرض لدم/إفرازات حيوان أو إنسان مصاب"], ["sandfly", "سفر/إقامة بمنطقة ذبابة الرمل"],
    ["endemicB", "إقامة بمنطقة توطن البلهارسيا/الفاشيولا"], ["endemicFil", "إقامة بمنطقة توطن الفيلاريا"],
    ["camel", "مخالطة الجمال العربية خلال 14 يوماً"] ] },
  { t: "أمراض ترصد أخرى (غير حموية غالباً)", i: [
    ["neonate", "رضيع عمره 3 - 28 يوماً"], ["norefeed", "امتنع عن الرضاعة بعد أن كان طبيعياً"], ["jawspasm", "تقلصات بعضلات الفك والرقبة"],
    ["eyeitch4w", "حكة واحمرار بالعين أكثر من 4 أسابيع"], ["fbsens", "إحساس بجسم غريب بالعين"], ["tearduct", "نشاط بالقناة الدمعية"],
    ["skinpatch", "بقعة جلدية أو أكثر (خاصة مع نقص الإحساس)"], ["numb", "ضعف أو فقد الإحساس باليدين أو القدمين"], ["nerve", "ألم أو تضخم واضح بعصب طرفي"],
    ["nodule", "عقد بالجلد"], ["atrophy", "ضمور بعضلات اليدين أو القدمين"], ["plulcer", "قروح غير مؤلمة باليدين أو القدمين"],
    ["eptbsign", "علامات تدل على درن خارج الرئة (تقدير الطبيب)"],
    ["hivclin", "أعراض إكلينيكية لنقص المناعة (المرحلة 3 أو 4)"], ["hivrisk", "سلوك عالي الخطورة (مشاركة حقن / ممارسات جنسية خطرة)"], ["hivmother", "طفل أقل من 18 شهراً لأم مصابة بـ HIV"] ] }
];

const LABELS = { fever: "حمى ≥ 38°م", f385: "حرارة ≥ 38.5°م", f39x2: "حرارة > 39°م مرتين يومياً", sudden: "بداية مفاجئة", hosp: "محجوز بالمستشفى" };
SECTIONS.forEach(s => s.i.forEach(([k, l]) => { LABELS[k] = l; }));

const HEM = ["epistaxis", "hemoptysis", "hematemesis", "bloodstool", "purpura", "bleedother"];
const APP = "إضافة/تفسير من التطبيق: ";

const RULES = [
  // ---------- أمراض غير تنفسية ----------
  { k: "afp", pg: 49, n: "الشلل الرخو الحاد (شلل الأطفال)", cat: "non", imm: "فوري", ev: ({ t, hasAge, ageY, M, C }) => {
    if (!t("paralysis")) return null;
    if (!hasAge) return C("أدخل العمر: التعريف لمن هم أقل من 15 سنة (أو أي عمر إن اعتقد الطبيب أنها شلل أطفال)", "paralysis");
    return ageY < 15 ? M("paralysis") : C("فوق 15 سنة: تُعتبر مشتبهة فقط إن اعتقد الطبيب أنها شلل أطفال", "paralysis"); } },
  { k: "measles", pg: 56, n: "الحصبة (حمى وطفح جلدي بقعي)", cat: "non", imm: "فوري", ev: ({ f, t, M }) =>
    f && t("rashMac") ? M("fever", "rashMac", "cough", "conj", "coryza") : null },
  { k: "rubella", pg: 61, n: "الحصبة الألماني (حمى وطفح جلدي بقعي)", cat: "non", imm: "فوري (حمى مع طفح)", ev: ({ f, t, M }) =>
    f && t("rashMac") ? M("fever", "rashMac", "lnodes", "joint", "conj") : null },
  { k: "varicella", pg: 78, n: "الجديري المائي", cat: "non", rep: "خلال 24 ساعة", ev: ({ f, t, M, C }) => {
    if (!(f && t("rashVes"))) return null;
    return t("f385") ? M("f385", "rashVes") : C("الحرارة في التعريف أكثر من 38.5°م: تحقق منها", "fever", "rashVes"); } },
  { k: "mpox", pg: 155, n: "جدري القردة", cat: "non", rep: "خلال 24 ساعة", app: true,
    note: APP + "التعريف: طفح حويصلي غير معروف السبب (يُستبعد الجديري المائي والهربس…) مع حمى ≥38.5 أو تضخم غدد أو صداع أو آلام جسم/ظهر أو ضعف. ربط الترجيح بالسفر/المخالطة/تضخم الغدد لتقليل الخلط مع الجديري.",
    ev: ({ t, any, M, C }) => {
      if (!(t("rashVes") && any("f385", "lnodes", "headache", "myalgia", "backpain", "fatigue").length)) return null;
      return any("abroad", "contactConf", "lnodes").length ? M("rashVes", "f385", "lnodes", "headache", "myalgia", "backpain", "fatigue", "abroad", "contactConf")
        : C("استبعد الجديري المائي؛ اسأل عن السفر لدولة موبوءة والمخالطة وتضخم الغدد", "rashVes", "f385", "headache", "myalgia", "backpain", "fatigue"); } },
  { k: "mumps", pg: 65, n: "النكاف (التهاب الغدة النكفية)", cat: "non", imm: "فوري", ev: ({ t, M }) => t("parotid") ? M("parotid") : null },
  { k: "bactmen", sub: "تشمل بقائمة الترصد: الهيموفيلس إنفلونزا، الدرني، المننجوكوكي، النيموكوكي، السودوموناس، العنقودي. تحديد النوع معملياً.", pg: 110, n: "التهاب السحايا البكتيري", cat: "non", imm: "فوري", ev: ({ f, any, t, M, C }) => {
    if (!(f && any("neck", "kernig", "conscious", "purpura", "fontanelle").length)) return null;
    return t("sudden") ? M("fever", "sudden", "neck", "kernig", "conscious", "purpura", "fontanelle")
      : C("تحقق من الارتفاع المفاجئ في الحرارة (قد يغيب في نقص المناعة وأقل من سنتين وفوق 65)", "fever", "neck", "kernig", "conscious", "purpura", "fontanelle"); } },
  { k: "enceph", pg: 107, n: "التهاب المخ الفيروسي", cat: "non", imm: "فوري", ev: ({ f, any, M }) =>
    f && any("conscious", "convulsions").length ? M("fever", "conscious", "convulsions") : null },
  { k: "wnile", pg: 183, n: "حمى غرب النيل", cat: "non", imm: "فوري", app: true,
    note: APP + "التعريف في الكتاب واسع (حمى مع عرض أو أكثر مثل صداع/تيبس عنق/آلام عضلات/طفح/مفاصل/قيء/شلل جزئي أو علامات عصبية). التطبيق يُظهر «ينطبق» عند الحمى مع علامة عصبية وتعرض للبعوض، و«محتمل» عند علامة عصبية بلا تعرض أو أعراض عامة مع تعرض للبعوض.",
    ev: ({ f, any, t, M, C }) => {
      if (!f) return null;
      const neuro = any("neck", "conscious", "paralysis").length > 0, other = any("headache", "myalgia", "rashMac", "joint", "vomit").length > 0;
      if (neuro && t("insects")) return M("fever", "neck", "conscious", "paralysis", "headache", "myalgia", "rashMac", "joint", "vomit", "insects");
      if (neuro) return C("اسأل عن التعرض للبعوض (غرب النيل: حمى مع علامات عصبية بلا تفسير إكلينيكي)", "fever", "neck", "conscious", "paralysis");
      return t("insects") && other ? C("ابحث عن علامات عصبية (التهاب سحايا/مخ، شلل رخو)", "fever", "insects", "headache", "myalgia", "rashMac", "joint", "vomit") : null; } },
  { k: "cholera", pg: 243, n: "الكوليرا", cat: "non", imm: "فوري", ev: ({ t, M, C }) => {
    if (!t("watery")) return null;
    return t("dehyd") ? M("watery", "dehyd", "vomit") : C("اسأل عن الجفاف الشديد (أو حالة وفاة بإسهال مائي حاد)", "watery", "vomit"); } },
  { k: "dysentery", pg: 231, n: "الإسهال المدمم (الدوسنتاريا)", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, M }) => t("loose3") && t("bloodstool") ? M("loose3", "bloodstool") : null },
  { k: "foodpois", pg: 251, n: "التسمم الغذائي الحاد", cat: "non", imm: "فوري", app: true,
    note: "الكتاب (ص251): بداية مفاجئة لأي من (مغص، غثيان، قيء، إسهال، إعياء) مع أو بدون حمى لفردين أو أكثر بينهم ارتباط زماني أو مكاني؛ الحالة الفردية نزلة معوية (إلا البوتيوليزم والتسمم الكيميائي). اشترط التطبيق وجود عرض هضمي لانطباق التعريف، والإعياء مع تجمع ينطبق فقط إذا كانت البداية مفاجئة وبعد وجبة مشتركة، وإلا يُعرض «محتمل» فقط (ولا يُعرض إن وُجدت أعراض تنفسية) لتجنب إنذار فوري كاذب في تجمعات الأنفلونزا.",
    ev: ({ any, t, M, C }) => {
      const GI = ["abd", "vomit", "nausea", "loose3", "diarrAny"], gi = any(...GI).length > 0, resp = any("cough", "coryza", "sorethroat", "dyspnea").length > 0;
      const W = [...GI, "fatigue", "fever", "sudden", "cluster", "sharedmeal", "paresth"];
      // اشتباه تسمم كيماوي/سموم: عرض عصبي مع وجبة مشتبهة وعرض هضمي (حالة واحدة تكفي في الكيماوي والبوتيوليزم)
      if (t("paresth") && t("sharedmeal")) return gi ? M(...W) : C("اشتبه في تسمم كيماوي أو سموم: حوّل فوراً وابحث عن أعراض هضمية أو عصبية (ازدواج رؤية، ضعف عضلي)", ...W);
      if (t("cluster")) {
        if (gi) return M(...W);
        if (t("fatigue") && t("sudden") && t("sharedmeal")) return M(...W);
        return t("fatigue") && !resp ? C("اسأل عن غثيان أو قيء أو مغص أو إسهال بين المصابين، وعن وجبة أو مكان مشترك (الإعياء وحده لا يكفي لانطباق التعريف بالتطبيق)", "fatigue", "fever", "sudden", "cluster") : null;
      }
      return gi ? C("اسأل عن وجود فردين أو أكثر بنفس الأعراض والوجبة/المكان (حالة فردية = نزلة معوية)", ...W) : null; } },
  { k: "typhoid", pg: 237, n: "الحمى التيفودية / نظيرة التيفودية", cat: "non", rep: "خلال 24 ساعة",
    sub: "الإمساك أكثر حدوثاً من الإسهال لدى البالغين. التأكيد بمزرعة دم (الأسبوع الأول) أو براز (الأسبوع الثاني والثالث)؛ فيدال لا يُعتمد في تأكيد الحالات (ص238).",
    ev: ({ f, days, t, cnt, M, C }) => {
      if (!(f && days >= 3 && (t("abd") || t("loose3") || t("diarrAny") || t("constip")))) return null;
      const SUP = ["tongue", "rose", "dull", "lnodes", "fatigue"];   // سمات مميزة داعمة من ص237: تُعرض وتزيد وزن الاشتباه ولا تدخل في التعريف
      return cnt("cough", "brady", "anorexia", "sheadache") >= 2
        ? M("fever", "abd", "loose3", "diarrAny", "constip", "cough", "brady", "anorexia", "sheadache", ...SUP)
        : C("ابحث عن اثنين من: سعال جاف / بطء نسبي بالنبض / فقدان شهية / صداع شديد. ومن السمات الداعمة بالكتاب: طبقة بيضاء على اللسان، بقع وردية، خمول ذهني، تضخم غدد ليمفاوية", "fever", "abd", "loose3", "diarrAny", "constip", ...SUP); } },
  { k: "botulism", pg: 258, n: "التسمم الممبار (البوتيوليزم)", cat: "non", imm: "فوري", ev: ({ t, any, M, C }) => {
    if (!(t("canned") && any("vision", "drythroat", "paralysis", "dysph", "weakness", "headache").length)) return null;
    return any("vision", "drythroat", "paralysis", "dysph").length ? M("canned", "vision", "drythroat", "paralysis", "dysph", "headache", "weakness")
      : C("اسأل عن ازدواج الرؤية وجفاف الحلق وصعوبة البلع وشلل هابط متماثل", "canned", "weakness", "headache"); } },
  { k: "hepatitis", sub: "تشمل بقائمة الترصد: كبدي حاد A، B، C، وغير المصنف. تحديد النوع معملياً.", pg: 262, n: "الالتهاب الكبدي الفيروسي الحاد", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, any, M, C }) => {
    if (!t("jaundice")) return null;
    return any("dark", "fatigue", "anorexia", "ruq").length ? M("jaundice", "dark", "fatigue", "anorexia", "ruq", "fever")
      : C("اسأل عن البول المعتم وفقدان الشهية والإجهاد وألم الربع الأيمن العلوي", "jaundice"); } },
  { k: "brucella", pg: 126, n: "البروسيلا (الحمى المالطية)", cat: "non", rep: "خلال 24 ساعة", app: true,
    note: APP + "الكتاب (ص126-127) يكتفي بحمى (تدريجية أو حادة أو تاريخ حمى 14 يوماً فأكثر) مع عرضين أو أكثر دون اشتراط تعرض. التطبيق يجعل «ينطبق» يتطلب أيضاً مخالطة ماشية أو ألباناً غير آمنة لتقليل الخلط مع الأمراض التنفسية، ويعرض «محتمل» عند عرضين بلا تعرض.",
    ev: ({ f, any, cnt, M, C }) => {
    if (!f) return null;
    const sym = ["headache", "nightsweat", "joint", "backpain", "anorexia", "fatigue", "organo", "myalgia"];
    const n = cnt(...sym), risk = any("rawmilk", "livestock").length;
    if (n >= 2 && risk) return M("fever", ...sym, "rawmilk", "livestock");
    if (n >= 2) return C("اسأل عن مخالطة حيوانات مصابة/لحومها أو ألبان غير آمنة أو عمل بمزارع البروسيلا", "fever", ...sym);
    return n === 1 && risk ? C("ابحث عن عرض ثانٍ (عرق ليلي/مفاصل/ظهر/فقدان شهية/إعياء/آلام عضلات/صداع)", "fever", ...sym, "rawmilk", "livestock") : null; } },
  { k: "rvf", pg: 131, n: "حمى الوادي المتصدع", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!(f && t("myalgia") && t("headache"))) return null;
    if (t("sudden") && any("conscious", "jaundice", "hematemesis", "bloodstool", "purpura", "eyered").length)
      return M("fever", "sudden", "myalgia", "headache", "conscious", "jaundice", "hematemesis", "bloodstool", "purpura", "eyered");
    return t("livestock") ? C("ابحث عن أعراض التهاب مخ / يرقان ثم نزف / احتقان عين مع ضعف رؤية", "fever", "myalgia", "headache", "livestock") : null; } },
  { k: "rabies", pg: 143, n: "السعار (داء الكلب)", cat: "non", imm: "فوري", ev: ({ t, any, M, C }) => {
    if (t("bite") && any("hydro", "conscious", "paralysis", "convulsions").length) return M("bite", "hydro", "conscious", "paralysis", "convulsions");
    return t("hydro") ? C("اسأل عن العقر أو الخدش من حيوان يُشتبه في إصابته", "hydro") : null; } },
  { k: "bite", pg: 134, n: "عقر / خدش حيوان", cat: "non", ev: ({ t, M }) => t("bite") ? M("bite") : null },
  { k: "anthraxc", pg: 147, n: "الجمرة الخبيثة الجلدية", cat: "non", imm: "فوري", ev: ({ t, M }) => t("eschar") ? M("eschar", "fever", "lnodes") : null },
  { k: "plague", pg: 151, n: "الطاعون", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    const bub = t("bubo"), pne = t("cough") && t("chestpain") && t("dyspnea");
    if (!(f && (bub || pne))) return null;
    return t("sudden") && any("headache", "fatigue", "chills").length ? M("fever", "sudden", "bubo", "cough", "chestpain", "dyspnea", "headache", "fatigue", "chills")
      : C("تحقق من البداية المفاجئة مع رعشة وصداع وإرهاق شديد", "fever", "bubo", "cough", "chestpain", "dyspnea"); } },
  { k: "vhf", pg: 165, n: "الحمى النزفية الفيروسية", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!f) return null;
    if (any(...HEM).length) return M("fever", ...HEM);
    return t("abroad") ? C("سفر لمنطقة موبوءة: ابحث عن أي نزف (أنف/قيء/براز/بصاق/جلد)", "fever", "abroad") : null; } },
  { k: "ebola", pg: 171, n: "إيبولا / حمى نزفية قادمة من الخارج", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    const sym = ["sheadache", "vomit", "loose3", "abd", "eyered", "myalgia", "rashMac", ...HEM];
    if (!(f && any(...sym).length)) return null;
    if (t("sudden") && any("abroad", "bloodAnimal").length) return M("fever", "sudden", ...sym, "abroad", "bloodAnimal");
    return t("abroad") ? C("تحقق من البداية المفاجئة وبلد القدوم والمخالطة؛ أبلغ فوراً عند أي اشتباه", "fever", "abroad", ...sym) : null; } },
  { k: "marburg", pg: 191, n: "حمى ماربورج", cat: "non", imm: "فوري", app: true,
    note: APP + "التعريف: حرارة مفاجئة لا تستجيب للعلاج مع إسهال أو نزيف لثة/بول/عين. التطبيق يُظهر «ينطبق» عند وجود النزيف، و«محتمل» عند الإسهال وحده لتقليل الإنذار الكاذب.",
    ev: ({ f, t, any, M, C }) => {
      if (!(f && t("sudden"))) return null;
      if (t("bleedother")) return M("fever", "sudden", "bleedother", "loose3", "watery");
      return any("loose3", "watery").length ? C("اسأل عن نزيف اللثة أو البول أو العين وعن السفر/التعرض", "fever", "sudden", "loose3", "watery") : null; } },
  { k: "cchf", pg: 193, n: "حمى القرم - الكونغو النزفية", cat: "non", imm: "فوري", ev: ({ f, any, M }) =>
    f && any("sheadache", "fatigue", "vomit", "loose3").length && any("ticks", "bloodAnimal").length ? M("fever", "sheadache", "fatigue", "vomit", "loose3", "ticks", "bloodAnimal") : null },
  { k: "yfever", pg: 175, n: "الحمى الصفراء", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!(f && t("abroad"))) return null;
    return t("sudden") && any("myalgia", "backpain", "headache", "vomit").length ? M("fever", "sudden", "abroad", "myalgia", "backpain", "headache", "vomit")
      : C("تحقق من البداية المفاجئة واسأل عن ألم العضلات/الظهر والصداع والقيء (خلال أسبوع من العودة)", "fever", "abroad"); } },
  { k: "dengue", pg: 178, n: "حمى الضنك", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!(f && t("sudden"))) return null;
    if (t("sheadache") && t("retro") && any("joint", "myalgia").length) return M("fever", "sudden", "sheadache", "retro", "joint", "myalgia", "vomit");
    return t("sheadache") || t("retro") ? C("اسأل عن الصداع الأمامي الشديد وألم خلف العين وآلام المفاصل والعضلات", "fever", "sudden", "sheadache", "retro") : null; } },
  { k: "chik", pg: 185, n: "حمى شيكونجونيا", cat: "non", imm: "فوري", ev: ({ f, t, M, C }) => {
    if (!(f && t("abroad") && t("joint"))) return null;
    return t("f385") ? M("f385", "joint", "abroad") : C("تحقق من الحرارة ≥38.5°م والتهاب مفصلين أو أكثر (خلال 15 يوماً من العودة)", "fever", "joint", "abroad"); } },
  { k: "zika", pg: 188, n: "فيروس زيكا", cat: "non", imm: "فوري", app: true,
    note: APP + "التعريف يسرد الأعراض معاً (حمى، التهاب ملتحمة، مفاصل/عضلات، خلف العين، صداع، طفح) مع سفر لبلد متوطن (يُستبعد الملاريا). عتبة «3 أعراض أو أكثر» من التطبيق.",
    ev: ({ f, t, cnt, M, C }) => {
      if (!(f && t("abroad"))) return null;
      const s = ["conj", "joint", "myalgia", "retro", "headache", "rashMac"], n = cnt(...s);
      return n >= 3 ? M("fever", "abroad", ...s) : n >= 1 ? C("ابحث عن بقية الأعراض (ملتحمة/مفاصل/عضلات/خلف العين/صداع/طفح) واستبعد الملاريا", "fever", "abroad", ...s) : null; } },
  { k: "bilh", pg: 198, n: "البلهارسيا", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, any, M, C }) => {
    if (t("hematuria")) return t("endemicB") ? M("hematuria", "endemicB") : C("اسأل عن الإقامة بمنطقة توطن", "hematuria");
    return any("abd", "loose3").length && t("bloodstool") && t("endemicB") ? M("abd", "loose3", "bloodstool", "organo", "endemicB") : null; } },
  { k: "fasc", pg: 202, n: "الفاشيولا", cat: "non", rep: "خلال 24 ساعة", ev: ({ f, t, M, C }) =>
    f && t("ruq") ? (t("endemicB") ? M("fever", "ruq", "endemicB") : C("اسأل عن الإقامة بمنطقة توطن", "fever", "ruq")) : null },
  { k: "filaria", pg: 207, n: "الفيلاريا", cat: "non", rep: "خلال 24 ساعة", ev: ({ f, any, t, M }) =>
    t("endemicFil") && f && t("headache") && t("myalgia") && t("cough") ? M("fever", "headache", "myalgia", "cough", "endemicFil") : null },
  { k: "leishv", pg: 212, n: "الليشمانيا الحشوية", cat: "non", rep: "خلال 24 ساعة", app: true,
    note: APP + "التعريف يسرد: حرارة >39 مرتين يومياً، تضخم كبد/طحال، تضخم غدد، شحوب، فقدان شهية، ألم أسفل الصدر الأيسر، أنيميا غير مفسرة. التطبيق يشترط الحمى المرتفعة مع تضخم كبد/طحال أو غدد.",
    ev: ({ t, any, M }) => t("f39x2") && any("organo", "lnodes").length ? M("f39x2", "organo", "lnodes", "anorexia") : null },
  { k: "leishc", pg: 212, n: "الليشمانيا الجلدية", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, M, C }) =>
    t("ulcer") ? (t("sandfly") ? M("ulcer", "sandfly") : C("اسأل عن السفر/الإقامة بمنطقة موبوءة بذبابة الرمل", "ulcer")) : null },
  { k: "malaria", pg: 216, n: "الملاريا", cat: "non", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!(f && t("travelMal"))) return null;
    return any("headache", "backpain", "chills", "nightsweat", "myalgia", "vomit").length ? M("fever", "travelMal", "headache", "backpain", "chills", "nightsweat", "myalgia", "vomit")
      : C("اسأل عن الصداع وآلام الظهر والرعشة والعرق والآلام العضلية والقيء", "fever", "travelMal"); } },
  // ---------- تنفسية تستدعي إبلاغاً خاصاً ----------
  { k: "ntet", pg: 68, n: "التيتانوس الوليدي", cat: "non", imm: "فوري", ev: ({ t, M, C }) => {
    if (!t("neonate")) return null;
    if (t("norefeed") && t("jawspasm")) return M("neonate", "norefeed", "jawspasm");
    return t("norefeed") || t("jawspasm") ? C("تحقق من الامتناع عن الرضاعة مع تقلصات الفك والرقبة", "neonate", "norefeed", "jawspasm") : null; } },
  { k: "hiv", pg: 288, n: "متلازمة نقص المناعة / الإيدز", cat: "non", imm: "فوري", ev: ({ t, any, M }) =>
    any("hivclin", "hivrisk", "hivmother").length ? M("hivclin", "hivrisk", "hivmother") : null },
  { k: "diarrhea", pg: 36, n: "أمراض الإسهال", cat: "non", rep: "خلال 24 ساعة", app: true,
    note: APP + "المرض مدرج بقائمة الإبلاغ، ولم يُعثر بالكتاب على تعريف حالة محدد له؛ التطبيق يستخدم 3 نوبات إسهال أو أكثر في اليوم بلا دم.",
    ev: ({ t, M }) => t("loose3") && !t("bloodstool") && !t("watery") ? M("loose3") : null },
  { k: "eptb", pg: 300, n: "الدرن خارج الرئة", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, any, M, C }) => {
    if (t("eptbsign")) return M("eptbsign", "lnodes", "wtloss", "nightsweat");
    return t("lnodes") && any("wtloss", "nightsweat").length ? C("ابحث عن علامات درن خارج الرئة", "lnodes", "wtloss", "nightsweat") : null; } },
  { k: "trachoma", pg: 226, n: "التراكوما (الرمد الحبيبي)", cat: "non", rep: "خلال 24 ساعة", ev: ({ t, M, C }) => {
    if (!t("eyeitch4w")) return null;
    return t("fbsens") && t("tearduct") ? M("eyeitch4w", "fbsens", "tearduct") : C("اسأل عن الإحساس بجسم غريب ونشاط القناة الدمعية", "eyeitch4w", "fbsens", "tearduct"); } },
  { k: "leprosy", pg: 308, n: "الجذام", cat: "non", rep: "خلال 24 ساعة", ev: ({ any, M }) =>
    any("skinpatch", "numb", "nerve", "nodule", "atrophy", "plulcer").length ? M("skinpatch", "numb", "nerve", "nodule", "atrophy", "plulcer") : null },
  { k: "diph", pg: 72, n: "الدفتيريا (الخناق)", cat: "respx", imm: "فوري", ev: ({ t, any, M, C }) => {
    if (!t("membrane")) return null;
    return any("sorethroat", "cough", "coryza").length ? M("membrane", "sorethroat", "cough", "coryza")
      : C("الغشاء الرمادي في التعريف مع التهاب بالجهاز التنفسي العلوي: ابحث عن التهاب حلق/سعال/رشح", "membrane"); } },
  { k: "pertussis", pg: 75, n: "السعال الديكي", cat: "respx", imm: "فوري", ev: ({ t, hasAge, ageY, M, C }) => {
    if (t("cough2w") && (t("whoop") || (t("cyanosis") && hasAge && ageY < 1))) return M("cough2w", "whoop", "cyanosis");
    if (t("whoop")) return C("التعريف: سعال أسبوعين أو أكثر مع نوبة بشهقة عالية النبرة (أو زرقة/انقطاع نفس لأقل من سنة): تحقق من المدة", "whoop", "cough");
    return t("cough2w") && t("cyanosis") && !hasAge ? C("أدخل العمر: الزرقة تُعدّ معياراً لأقل من سنة", "cough2w", "cyanosis") : null; } },
  { k: "avian", pg: 88, n: "إنفلونزا الطيور", cat: "respx", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!t("birds")) return null;
    if (f && any("cough", "dyspnea", "sorethroat", "myalgia").length) return M("fever", "birds", "cough", "dyspnea", "sorethroat", "myalgia");
    return any("cough", "dyspnea", "sorethroat", "coryza").length ? C("تحقق من الحرارة ≥38°م (أعراض الإنفلونزا مع مخالطة الطيور خلال أسبوعين)", "birds", "cough", "dyspnea", "sorethroat", "coryza") : null; } },
  { k: "mers", pg: 94, n: "متلازمة الشرق الأوسط التنفسية (MERS-CoV)", cat: "respx", imm: "فوري", ev: ({ f, t, any, M, C }) => {
    if (!(f && t("cough") && t("dyspnea") && t("pneumo"))) return null;
    return any("abroad", "contactConf", "hcw", "cluster", "camel", "ventilated").length ? M("fever", "cough", "dyspnea", "pneumo", "abroad", "contactConf", "hcw", "cluster", "camel", "ventilated")
      : C("ابحث عن سفر/إقامة بمنطقة مبلّغ بها خلال 14 يوماً / مخالطة مؤكدة / عمل صحي مع مرضى تنفسيين / تجمع حالات / مخالطة الجمال خلال 14 يوماً / التهاب رئوي مجهول السبب على جهاز تنفس", "fever", "cough", "dyspnea", "pneumo"); } },
  { k: "covid", pg: 100, n: "الكورونا المستجد (COVID-19)", cat: "respx", rep: "خلال 24 ساعة", app: true,
    note: APP + "تعريف المشتبهة في الكتاب واسع: أي من (أعراض تنفسية حادة، حرارة ≥38، فقدان مفاجئ للشم والتذوق). المحتملة: مشتبهة مع مخالطة محتملة/مؤكدة (PCR) أو ارتباط بتجمع أُكدت منه حالة أو عمل/تردد على منشأة بها حالات مؤكدة أو مخالطة حالة وفاة بأعراض تنفسية حادة، أو أشعة صدر بخصائص تشخيصية. المؤكدة بالـPCR أو المستضد: معملية وخارج نطاق التطبيق. تخفيفاً للتنبيه (قرار الدكتور 2026-12-04): التطبيق يعرض «ينطبق» فقط عند حمى مع سعال/ضيق تنفس أو فقدان الشم ومعها ظرف وبائي (مخالطة / تجمع / عمل صحي / مخالطة وفاة تنفسية / أشعة صدر تشخيصية)، وإلا «محتمل».",
    ev: ({ f, t, any, M, C }) => {
      const sus = (f && any("cough", "dyspnea").length) || t("anosmia");
      if (sus && any("contactConf", "cluster", "hcw", "deathResp", "ctChest").length) return M("fever", "cough", "dyspnea", "anosmia", "contactConf", "cluster", "hcw", "deathResp", "ctChest");
      if (t("anosmia")) return C("فقدان مفاجئ للشم/التذوق: اسأل عن مخالطة حالة محتملة/مؤكدة أو تجمع حالات أو عمل بمنشأة صحية أو مخالطة وفاة بأعراض تنفسية حادة أو أشعة صدر مميزة", "anosmia");
      return null; } },
  { k: "anthraxp", pg: 147, n: "الجمرة الخبيثة الرئوية", cat: "respx", imm: "فوري", ev: ({ t, M }) =>
    t("sudden") && t("dyspnea") && t("cyanosis") ? M("sudden", "dyspnea", "cyanosis") : null },
  { k: "tb", pg: 300, n: "الدرن (السل)", cat: "respx", rep: "خلال 24 ساعة", app: true,
    note: APP + "التعريف: سعال أكثر من أسبوعين لا يستجيب للعلاج أو أعراض/علامات تدل على الدرن؛ يُطلب فحص بصاق. التطبيق يستخدم السعال أسبوعين فأكثر فقط.",
    ev: ({ t, M }) => t("cough2w") ? M("cough2w", "fever", "wtloss", "nightsweat") : null },
  // ---------- تنفسية ----------
  { k: "pneu", pg: 82, n: "الالتهاب الرئوي", cat: "resp", ev: ({ t, M }) => t("pneumo") ? M("pneumo") : null },
  { k: "ili", rep: "خلال 24 ساعة", pg: 82, n: "مرض شبيه بالإنفلونزا (ILI) — مريض عيادة خارجية", cat: "resp", ev: ({ f, t, M, C }) => {
    if (!(f && t("cough")) || t("hosp")) return null;
    return t("otherCause") ? C("وُجد سبب آخر يفسر الحمى: لا يصح تصنيف ILI", "fever", "cough") : M("fever", "cough"); } },
  { k: "sari", rep: "خلال 24 ساعة", pg: 82, n: "مرض تنفسي حاد شديد (SARI) — مريض محجوز", cat: "resp", ev: ({ f, t, M, C }) => {
    if (!(f && t("cough") && t("hosp"))) return null;
    return t("otherCause") ? C("وُجد سبب آخر يفسر الحمى: لا يصح تصنيف SARI", "fever", "cough", "hosp") : M("fever", "cough", "hosp"); } },
  { k: "rsv", pg: 104, n: "الفيروس المخلوي التنفسي (RSV)", cat: "resp", rep: "خلال 24 ساعة", ev: ({ f, t, hasAge, ageY, M }) =>
    t("hosp") && t("cough") && t("dyspnea") && (f || (hasAge && ageY < 2)) ? M("fever", "cough", "dyspnea", "hosp") : null }
];

// أرقام الأمراض في «قائمة الأمراض المعدية الخاضعة لنظام الترصد» (جدول 3): 1-34 فوري، 35-55 خلال 24 ساعة
const LIST = { afp: [1], diph: [2], mumps: [3], pertussis: [4], ntet: [5], measles: [6], rubella: [7], enceph: [8], bactmen: [9, 10, 11, 12, 13, 14, 15], rvf: [16], dengue: [17], zika: [18], ebola: [19], wnile: [20], cchf: [21], yfever: [22], marburg: [23], chik: [24], cholera: [25], botulism: [26], foodpois: [27], rabies: [28], anthraxc: [29], anthraxp: [29], plague: [30], avian: [31], mers: [32], malaria: [33], hiv: [34], varicella: [35], mpox: [36], diarrhea: [37], dysentery: [38], typhoid: [39], ili: [40], sari: [40], rsv: [41], covid: [42], hepatitis: [43, 44, 45, 46], brucella: [47], tb: [48], eptb: [49], fasc: [50], filaria: [51], leishv: [52], leishc: [52], trachoma: [53], bilh: [54], leprosy: [55] };
RULES.forEach(r => { r.list = LIST[r.k] || []; });

// وزن العرض: كلما قلّ عدد الأمراض التي يدخل في تعريفها زادت دلالته
const KEYSOF = r => { const src = r.ev.toString(); const ks = [...src.matchAll(/"([A-Za-z0-9]+)"/g)].map(m => m[1]); if (/\bHEM\b/.test(src)) ks.push(...HEM); return new Set(ks); };
let DF = null;
function weight(k) {
  if (!DF) { DF = {}; RULES.forEach(r => KEYSOF(r).forEach(x => { DF[x] = (DF[x] || 0) + 1; })); }
  return ["fever", "f385", "f39x2"].includes(k) ? 0 : 1 / (DF[k] || 1);
}
// الاشتباه الأكثر احتمالاً: ترتيب بحسب تطابق الأعراض مع تعريف الحالة (وليس نسبة إحصائية)
function suspicion(hits) {
  if (!hits.length) return null;
  const tier = h => h.l === "c" ? 2 : (h.cat === "resp" ? 1 : 0);
  const ranked = hits.slice().sort((a, b) => tier(a) - tier(b) || b.score - a.score);
  const first = ranked[0];
  const top = ranked.filter(h => tier(h) === tier(first) && h.score >= first.score * 0.95).slice(0, 3);
  const names = top.map(h => h.n);
  return { l: first.l, keys: top.map(h => h.k), names,
    title: (first.l === "m" ? "اشتباه مرض: " : "اشتباه محتمل (التعريف لم يكتمل): ") + names.join(" أو "),
    sub: "الأكثر احتمالاً طبقاً للأعراض" };
}

function evaluate(S) {
  const t = id => !!S[id];
  const any = (...ids) => ids.filter(t);
  const cnt = (...ids) => any(...ids).length;
  const hasAge = S.age !== undefined && S.age !== "" && !isNaN(Number(S.age));
  const ageY = !hasAge ? 99 : (S.ageUnit === "m" ? Number(S.age) / 12 : Number(S.age));
  const ctx = {
    t, any, cnt, hasAge, ageY, f: t("fever"), days: Number(S.days) || 0,
    M: (...w) => ({ l: "m", w: any(...w) }),
    C: (a, ...w) => ({ l: "c", a, w: any(...w) })
  };
  const hits = [];
  RULES.forEach(r => {
    const x = r.ev(ctx);
    if (x) hits.push({ k: r.k, n: r.n, cat: r.cat, l: x.l, a: x.a || "", why: x.w.map(i => LABELS[i] || i), imm: r.imm || "", rep: r.rep || "", sub: r.sub || "", score: x.w.reduce((a, k) => a + weight(k), 0), app: !!r.app, note: r.note || "", pg: r.pg || 0 });
  });
  const f = ctx.f;
  const nonM = hits.filter(h => h.cat === "non" && h.l === "m");
  const nonC = hits.filter(h => h.cat === "non" && h.l === "c");
  const rx = hits.filter(h => h.cat === "respx");
  const respSym = ["cough", "coryza", "sorethroat", "dyspnea"].some(t);
  let v;
  if (!f && !hits.length) v = { lvl: "none", title: "أدخل بيانات المريض", text: "التطبيق مخصص للمريض الحموي (حرارة 38°م أو أكثر). علّم الحمى وأي أعراض." };
  else if (nonM.length) v = { lvl: "red", title: "تنطبق معايير تعريف حالة لمرض غير تنفسي", text: "لا تُصنَّف الحالة كمرض تنفسي. أبلغ مسؤول الترصد، وسجّل الحالة وأجرِ التقصي حسب المرض." };
  else if (nonC.length) v = { lvl: "amber", title: "لا يمكن استبعاد مرض غير تنفسي بعد", text: "استكمل الأسئلة المقترحة أدناه قبل اعتماد التصنيف التنفسي." };
  else if (f && respSym) v = { lvl: "green", title: "لا توجد مؤشرات على مرض غير تنفسي", text: "المدخلات متسقة مع مسار تنفسي ولا تنطبق عليها تعريفات الأمراض غير التنفسية في القائمة. القرار النهائي للطبيب." };
  else if (f) v = { lvl: "grey", title: "حمى بلا أعراض تنفسية ولا معيار مرض محدد", text: "لا ينطبق تعريف حالة. استكمل الفحص والتحاليل وفق تقدير الطبيب، وأعد التقييم إذا ظهرت أعراض." };
  else v = { lvl: "none", title: "لا توجد حمى مسجلة", text: "علّم الحمى إن وُجدت. بعض التعريفات (مثل الكوليرا والشلل الرخو) لا تشترط الحمى." };
  const order = { m: 0, c: 1 };
  hits.sort((a, b) => order[a.l] - order[b.l]);
  return { hits, suspicion: suspicion(hits), verdict: v, rxAlerts: rx.filter(h => h.l === "m"), noFever: !f };
}

function summaryText(S, res) {
  const L = ["نتيجة فرز الحمى (أداة مساعدة — القرار للطبيب)", res.suspicion ? "• " + res.suspicion.title + " — " + res.suspicion.sub : "لا يوجد اشتباه محدد", res.verdict.title, res.verdict.text];
  res.hits.forEach(h => L.push((h.l === "m" ? "• ينطبق: " : "• محتمل: ") + h.n + (h.imm || h.rep ? " [" + (h.imm || h.rep) + "]" : "") + (h.a ? " — " + h.a : "")));
  return L.join("\n");
}

if (typeof module !== "undefined") module.exports = { SECTIONS, LABELS, RULES, evaluate, summaryText };
