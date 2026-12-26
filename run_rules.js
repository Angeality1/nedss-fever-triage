"use strict";
// جسر بين بايثون و rules.js (الملف الأصلي بلا أي تعديل). الاستخدام:
//   node run_rules.js meta          -> {sections, labels}
//   node run_rules.js eval < S.json -> {res, text}
const path = require("path");
const R = require(path.join(__dirname, "rules.js"));
const mode = process.argv[2];
if (mode === "meta") {
  process.stdout.write(JSON.stringify({ sections: R.SECTIONS, labels: R.LABELS }));
} else {
  let raw = "";
  process.stdin.setEncoding("utf8");
  process.stdin.on("data", c => raw += c);
  process.stdin.on("end", () => {
    const S = JSON.parse(raw || "{}");
    const res = R.evaluate(S);
    const HEM = ["epistaxis", "hemoptysis", "hematemesis", "bloodstool", "purpura", "bleedother"];
    const keysOf = r => { const src = r.ev.toString(); const ks = new Set([...src.matchAll(/"([A-Za-z0-9]+)"/g)].map(m => m[1]).filter(k => k in R.LABELS));
      if (/\bHEM\b/.test(src)) HEM.forEach(k => ks.add(k)); return ks.size; };
    const TOT = {}; R.RULES.forEach(r => { TOT[r.k] = keysOf(r); });
    res.hits.forEach(h => { h.nm = h.why.length; h.total = Math.max(TOT[h.k] || 1, h.nm); });
    process.stdout.write(JSON.stringify({ res, text: R.summaryText(S, res) }));
  });
}
