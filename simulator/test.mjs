// SPEC.md 受け入れ条件の自動テスト（index.html 内の logic スクリプトと data を使う）
import fs from "node:fs";
import vm from "node:vm";

const html = fs.readFileSync(new URL("./index.html", import.meta.url), "utf-8");
const m = html.match(/<script id="logic">([\s\S]*?)<\/script>/);
if (!m) { console.error("logic script not found"); process.exit(1); }
const sandbox = { module: { exports: {} } };
vm.runInNewContext(m[1], sandbox);
const { validate, computeCD } = sandbox.module.exports;

const DATA = {
  fields: JSON.parse(fs.readFileSync(new URL("./data/fields.json", import.meta.url), "utf-8")),
  rules: JSON.parse(fs.readFileSync(new URL("./data/rules.json", import.meta.url), "utf-8")),
};

let pass = 0, fail = 0;
function check(name, cond) { if (cond) { pass++; console.log("PASS", name); } else { fail++; console.log("FAIL", name); } }

// 1. 項目数
let n1 = 0, n2 = 0;
for (const fm of DATA.fields.forms) {
  let n = 0;
  for (const sec of fm.sections) { n += (sec.fields || []).length; for (const s of sec.subsections || []) n += (s.fields || []).length; }
  if (fm.id === "form1") n1 = n; else if (fm.id === "form2") n2 = n;
}
check("様式1=40", n1 === 40);
check("様式2=49", n2 === 49);

// 2. 算定式
const c1 = computeCD({ "2-29": 1800, "2-45": 50, "2-31": -1500, "2-43": 100 });
check("C=1750", c1.C === 1750);
check("D=-1600", c1.D === -1600);

// 必須を全部埋めた基準ケース（必須＋role入力のみ）
function baseValues() {
  const v = {};
  for (const fm of DATA.fields.forms) for (const sec of fm.sections) {
    const walk = (arr) => arr.forEach(x => { if (x.required === "必須" && !x.role) v[x.id] = x.input_type === "数値" ? 100 : "x"; });
    walk(sec.fields || []); (sec.subsections || []).forEach(s => walk(s.fields || []));
  }
  return v;
}

// 3. 力率: 84 → 警告のみ / 79 → エラー
let v = baseValues(); v["2-29"] = 1800; v["2-31"] = -1500; v["2-43"] = 100; v["2-45"] = 50; v["2-44"] = 84;
let r = validate(v, DATA);
check("力率84は警告", r.issues.some(i => i.field === "2-44" && i.kind === "warning"));
check("力率84はエラーでない", !r.issues.some(i => i.field === "2-44" && i.kind === "error"));
v = { ...v, "2-44": 79 };
r = validate(v, DATA);
check("力率79はエラー", r.issues.some(i => i.field === "2-44" && i.kind === "error"));

// 4. 充電側プラス → 符号エラー
v = baseValues(); v["2-29"] = 1800; v["2-31"] = 1500; v["2-43"] = 100; v["2-45"] = 50;
r = validate(v, DATA);
check("充電側プラスは符号エラー", r.issues.some(i => i.field === "2-31" && i.kind === "error" && i.rule === "v-sign-charge"));

// 5. C>=2000 → 上限エラー
v = baseValues(); v["2-29"] = 2100; v["2-31"] = -1500; v["2-43"] = 100; v["2-45"] = 50;
r = validate(v, DATA);
check("C=2050で上限エラー", r.issues.some(i => i.rule === "v-cap-koatu" && i.kind === "error"));

// 6. 必須の空欄 → エラー / 未確認の空欄 → エラーでない
v = baseValues(); delete v["1-1"];
r = validate(v, DATA);
check("必須空欄はエラー", r.issues.some(i => i.field === "1-1" && i.kind === "error"));
v = baseValues(); // 1-2（宛先・未確認）は baseValues に含まれない＝空欄
r = validate(v, DATA);
check("未確認空欄はエラーでない", !r.issues.some(i => i.field === "1-2" && i.kind === "error"));
check("未確認空欄はinfo", r.issues.some(i => i.field === "1-2" && i.kind === "info"));

// 7. 変更影響カテゴリ
const cats = DATA.rules.changeImpact.categories;
const find = (kw) => cats.find(c => c.label.includes(kw));
check("増設→D", (find("増設") || {}).result?.startsWith("D"));
check("記載事項に変更が生じない→B", (find("記載事項に変更が生じない") || {}).result?.startsWith("B"));
check("保護装置の変更→C", cats.some(c => c.label.includes("保護装置") && c.result.startsWith("C")));

// 8. 新規申込みでは変更前の欄は空欄でも issue にならない
v = baseValues(); v["1-17"] = "新規";
r = validate(v, DATA);
check("新規では変更前2-23が無言", !r.issues.some(i => i.field === "2-23"));
check("新規では変更前2-37が無言", !r.issues.some(i => i.field === "2-37"));
v = { ...v, "1-17": "有［増設］" };
r = validate(v, DATA);
check("増設では変更前2-23が要確認に出る", r.issues.some(i => i.field === "2-23" && i.kind === "info"));

// 9. 入力不要（グレーアウト）の判定
const { disabledFields } = sandbox.module.exports;
check("新規→変更前が入力不要", disabledFields({ "1-17": "新規" }).has("2-37"));
check("新規→変更内容1-18が入力不要", disabledFields({ "1-17": "新規" }).has("1-18"));
check("予備電線路なし→予備送電2-7が入力不要", disabledFields({ "2-6": "無" }).has("2-7"));
check("予備電線路あり→2-7は入力可", !disabledFields({ "2-6": "有" }).has("2-7"));
check("電源種別なし→特別措置2-14が入力不要", disabledFields({ "2-13": "なし" }).has("2-14"));
check("管理責任者が連絡先と同じ→2-49が入力不要", disabledFields({ "2-48": "様式1（8）連絡先の記載と同じ" }).has("2-49"));
v = baseValues(); v["2-6"] = "無"; delete v["2-7"]; delete v["2-8"];
r = validate(v, DATA);
check("入力不要の欄は空欄でも issue にならない", !r.issues.some(i => i.field === "2-7" || i.field === "2-8"));

// 10. 新様式の項目数（材料 fields-3456.md の各表の行数と一致するか）
// 数え方: 材料ファイルの各表で「項目名」を持つ行を1件として数えた。
// 様式3の5は（３）定格容量・（４）定格出力を放電側／充電側の別項目に分けたため、表の行数より各1件多い。
// 様式4は様式4の1本体18行＋様式4別紙の添付有無1件。
function countForm(id) { const fm = DATA.fields.forms.find(f => f.id === id); let n = 0; for (const sec of fm.sections) { n += (sec.fields || []).length; for (const s of sec.subsections || []) n += (s.fields || []).length; } return n; }
check("様式3の2=34", countForm("form3-2") === 34);
check("様式3の3=28", countForm("form3-3") === 28);
check("様式3の5=34", countForm("form3-5") === 34);
check("様式4の1=19", countForm("form4") === 19);
check("様式5=12", countForm("form5") === 12);
check("様式6=9", countForm("form6") === 9);
check("様式3の5特高=10", countForm("form3-5t") === 10);
check("様式4の1特高=13", countForm("form4-1t") === 13);
check("様式4の2特高=16", countForm("form4-2t") === 16);
check("様式4の3特高=5", countForm("form4-3t") === 5);
check("様式5特高=19", countForm("form5t") === 19);
check("様式3の4特高=40", countForm("form3-4t") === 40);

// 11. 様式またぎの整合チェック
r = validate({ "2-29": 2000, "35-7": 2000 }, DATA);
check("35-7 一致→無言", !r.issues.some(i => i.field === "35-7"));
r = validate({ "2-29": 2000, "35-7": 1900 }, DATA);
check("35-7 不一致→error", r.issues.some(i => i.field === "35-7" && i.kind === "error"));
r = validate({ "2-31": -1900, "35-8": -1900 }, DATA);
check("35-8 一致→無言", !r.issues.some(i => i.field === "35-8"));
r = validate({ "2-31": -1900, "35-8": 1900 }, DATA);
check("35-8 不一致→error", r.issues.some(i => i.field === "35-8" && i.kind === "error"));
r = validate({ "2-43": 40, "4-1": 40 }, DATA);
check("4-1 一致→無言", !r.issues.some(i => i.field === "4-1"));
r = validate({ "2-43": 40, "4-1": 50 }, DATA);
check("4-1 不一致→error", r.issues.some(i => i.field === "4-1" && i.kind === "error"));

// 12. 高調波チェック
r = validate({ "32-32": 5.5 }, DATA);
check("高調波総合5超→error", r.issues.some(i => i.field === "32-32" && i.kind === "error"));
r = validate({ "32-32": 5, "32-33": 3 }, DATA);
check("高調波 5以下・3以下→無言", !r.issues.some(i => (i.field === "32-32" || i.field === "32-33") && i.kind === "error"));
r = validate({ "35-28": 3.5 }, DATA);
check("高調波各次3超→error（様式3の5）", r.issues.some(i => i.field === "35-28" && i.kind === "error"));

// 13. 発電機台数 vs 様式2 PCS台数
r = validate({ "32-2": 4, "2-28": 4 }, DATA);
check("台数一致→無言", !r.issues.some(i => i.field === "32-2"));
r = validate({ "32-2": 3, "2-28": 4 }, DATA);
check("台数不一致→warning", r.issues.some(i => i.field === "32-2" && i.kind === "warning"));

// 14. battery_na の常時無効化
const disAll = disabledFields({}, DATA);
check("DSRはbattery_naで無効", disAll.has("33-14"));
check("UPRはbattery_naで無効", disAll.has("33-20"));
check("様式3の5（21）はbattery_naで無効", disAll.has("35-29"));
check("様式5の1はbattery_naで無効", disAll.has("5-7"));

// 15. 電圧フィルタ
r = validate({}, DATA); // __voltage 未設定 = 高圧
check("高圧時: 特高様式は対象外", !r.issues.some(i => i.field.startsWith("35t-") || i.field.startsWith("41t-") || i.field.startsWith("5t-")));
check("高圧時: 様式3の5は対象", r.issues.some(i => i.field === "35-11"));
r = validate({ "__voltage": "特高" }, DATA);
check("特高時: 高圧専用の様式3の5は対象外", !r.issues.some(i => i.field === "35-11" || i.field === "35-7"));
check("特高時: 様式4の1高圧版は対象外", !r.issues.some(i => i.field === "4-1"));
check("特高時: 特高様式は対象", r.issues.some(i => i.field === "35t-1"));

// 16. 特高では最大受電電力の上限チェックが発火しない
v = { "2-29": 2600, "2-45": 100 }; // C = 2500
r = validate(v, DATA);
check("高圧: C=2500で上限エラー", r.issues.some(i => i.rule === "v-cap-koatu"));
r = validate({ ...v, "__voltage": "特高" }, DATA);
check("特高: C=2500でも上限エラーなし", !r.issues.some(i => i.rule === "v-cap-koatu"));

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
