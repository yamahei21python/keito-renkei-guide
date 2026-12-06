#!/usr/bin/env python3
"""fields.json + rules.json から単一ファイルのシミュレーター index.html を生成する。"""
import json, pathlib

BASE = pathlib.Path(__file__).parent
fields = json.loads((BASE / "data/fields.json").read_text(encoding="utf-8"))
rules = json.loads((BASE / "data/rules.json").read_text(encoding="utf-8"))
data = {"fields": fields, "rules": rules}

HTML = r"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>接続検討申込書シミュレーター（様式1〜6）</title>
<style>
  :root{ --ink:#1a1a1a; --line:#444; --thin:#bbb; --req:#b3261e; --warn:#9a6a00; --warnbg:#fff6dd; --errbg:#fdecea; --infobg:#eef3fb; --paper:#fff; --bg:#eceae5; }
  *{ box-sizing:border-box; }
  body{ margin:0; background:var(--bg); color:var(--ink); font-family:"Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP",sans-serif; font-size:14px; line-height:1.55; }
  header.top{ max-width:1180px; margin:0 auto; padding:18px 16px 6px; }
  header.top h1{ font-size:20px; margin:0 0 4px; }
  header.top p{ margin:2px 0; color:#444; font-size:12.5px; }
  .layout{ max-width:1180px; margin:0 auto; padding:10px 16px 40px; display:grid; grid-template-columns:minmax(0,1fr) 320px; gap:16px; align-items:start; }
  @media (max-width:900px){ .layout{ grid-template-columns:1fr; } }
  .tabs{ display:flex; gap:6px; margin:8px 0 12px; flex-wrap:wrap; }
  .tabs button{ border:1px solid var(--line); background:#fff; padding:7px 14px; font-size:13.5px; cursor:pointer; border-radius:3px; }
  .tabs button.on{ background:#263238; color:#fff; }
  .sheet{ background:var(--paper); border:1.5px solid var(--ink); padding:22px 22px 26px; box-shadow:0 1px 4px rgba(0,0,0,.15); }
  .sheet h2.formtitle{ text-align:center; font-size:19px; letter-spacing:.35em; margin:2px 0 2px; font-weight:700; }
  .sheet .formsub{ text-align:center; font-size:12px; color:#333; margin-bottom:14px; }
  table.form{ width:100%; border-collapse:collapse; margin:0 0 14px; }
  table.form th, table.form td{ border:1px solid var(--line); padding:6px 8px; vertical-align:top; }
  table.form th{ background:#f0efe9; text-align:left; font-weight:600; width:38%; font-size:13px; }
  td.cell{ background:#fff; }
  tr.sect th{ background:#dfe3e6; font-size:13.5px; letter-spacing:.06em; }
  tr.subsect th{ background:#f5f4ef; font-size:12.5px; color:#333; }
  .fid{ color:#777; font-size:11px; margin-right:6px; }
  .tag{ display:inline-block; font-size:10.5px; padding:0 6px; border-radius:8px; margin-left:6px; vertical-align:1px; white-space:nowrap; }
  .tag.req{ background:var(--req); color:#fff; }
  .tag.cond{ background:#e8a13a; color:#3a2a00; }
  .tag.unk{ background:#e3e3e3; color:#555; }
  tr.is-req td.cell{ box-shadow:inset 3px 0 0 var(--req); }
  input[type=text], input[type=number], input[type=date], select, textarea{ width:100%; border:1px solid var(--thin); border-radius:2px; padding:6px 7px; font-size:14px; font-family:inherit; background:#fff; }
  input:focus, select:focus, textarea:focus{ outline:2px solid #7aa7d9; outline-offset:0; border-color:#7aa7d9; }
  .unit{ color:#555; font-size:12px; margin-left:6px; white-space:nowrap; }
  .numwrap{ display:flex; align-items:center; }
  .note{ font-size:11.5px; color:#666; margin-top:3px; }
  .hint{ font-size:12px; color:#1c4e79; background:#eef4fb; border-left:3px solid #7aa7d9; padding:3px 7px; margin-top:4px; }
  tr.is-off th, tr.is-off td{ background:#ececea !important; color:#9a9a9a; }
  tr.is-off input, tr.is-off select, tr.is-off textarea{ background:#e2e2e0; color:#999; }
  .apptype{ display:flex; align-items:center; gap:8px; margin:6px 0 2px; flex-wrap:wrap; }
  .apptype .lbl{ font-size:13.5px; font-weight:700; }
  .apptype button{ border:1.5px solid var(--line); background:#fff; padding:8px 18px; font-size:14px; cursor:pointer; border-radius:3px; }
  .apptype button.on{ background:#263238; color:#fff; border-color:#263238; }
  .apptype .cap{ font-size:12px; color:#666; }
  .cond{ font-size:11.5px; color:#8a5a00; margin-top:3px; }
  .src{ font-size:10.5px; color:#999; margin-top:2px; }
  .msg{ font-size:12px; margin-top:4px; padding:3px 7px; border-radius:2px; display:none; }
  .msg.error{ display:block; background:var(--errbg); color:#8c1d18; }
  .msg.warning{ display:block; background:var(--warnbg); color:#6d4c00; }
  .calcval{ font-size:16px; font-weight:700; padding:4px 2px; }
  .calcval small{ font-weight:400; color:#555; font-size:11.5px; display:block; }
  aside.panel{ position:sticky; top:12px; }
  .card{ background:#fff; border:1px solid #c9c6bf; border-radius:4px; padding:12px 14px; margin-bottom:12px; }
  .card h3{ margin:0 0 8px; font-size:14px; }
  .counts{ display:flex; gap:8px; margin-bottom:8px; }
  .counts div{ flex:1; text-align:center; border-radius:3px; padding:5px 0; font-size:12px; }
  .c-err{ background:var(--errbg); } .c-warn{ background:var(--warnbg); } .c-info{ background:var(--infobg); }
  .counts b{ display:block; font-size:17px; }
  ul.issues{ list-style:none; margin:0; padding:0; max-height:46vh; overflow:auto; }
  ul.issues li{ padding:6px 7px; border-left:4px solid #ccc; margin-bottom:5px; font-size:12.5px; background:#fafafa; cursor:pointer; }
  ul.issues li.error{ border-color:var(--req); }
  ul.issues li.warning{ border-color:#e8a13a; }
  ul.issues li.info{ border-color:#7aa7d9; cursor:default; }
  ul.issues li .where{ color:#777; font-size:11px; }
  .flash{ animation:fl 1.6s; } @keyframes fl{ 0%,60%{ background:#fff3b0; } 100%{ background:transparent; } }
  .refbox{ font-size:12.5px; } .refbox li{ margin-bottom:6px; }
  .view{ display:none; } .view.on{ display:block; }
  .stagebar{ display:flex; gap:6px; margin-bottom:12px; flex-wrap:wrap; }
  .stagebar button{ border:1px solid var(--line); background:#fff; padding:6px 12px; cursor:pointer; border-radius:3px; font-size:13px; }
  .stagebar button.on{ background:#263238; color:#fff; }
  .catlist{ display:grid; gap:8px; }
  .cat{ text-align:left; border:1px solid #c9c6bf; background:#fff; padding:10px 12px; cursor:pointer; border-radius:3px; font-size:13.5px; width:100%; }
  .cat:hover{ border-color:#263238; }
  .cat .res{ float:right; font-weight:700; }
  .result{ margin-top:14px; border:1.5px solid #263238; padding:14px 16px; background:#fcfcf9; display:none; }
  .result.on{ display:block; }
  .result .big{ font-size:17px; font-weight:700; margin-bottom:6px; }
  .result p{ margin:5px 0; font-size:13px; }
  .result .basis{ color:#555; font-size:12px; }
  .disclaimer{ font-size:11.5px; color:#666; margin-top:10px; }
  .toolbar{ margin:10px 0; display:flex; gap:8px; }
  .toolbar button{ border:1px solid var(--line); background:#fff; padding:6px 12px; cursor:pointer; border-radius:3px; font-size:12.5px; }
  @media print{ body{ background:#fff; } aside.panel, .tabs, .toolbar, header.top p.sub{ display:none; } .layout{ display:block; padding:0; } .sheet{ box-shadow:none; border:none; } .view{ display:block !important; } }
</style>
</head>
<body>
<header class="top">
  <h1>接続検討申込書シミュレーター（様式1〜6）</h1>
  <p class="sub">対象: 東京電力パワーグリッド・高圧・系統用蓄電池単独（様式AP2高圧-202504／202604）／入力内容はこの端末内にだけ保存され、外部送信されません</p>
  <p class="sub">検証は公式資料（送配電等業務指針・各社技術要件・様式記載例）に基づく目安です。実際の申込みは各社の最新様式と案内で確認してください。</p>
</header>
<div class="layout">
  <main>
    <div class="apptype">
      <span class="lbl">申込みの種類:</span>
      <button data-apptype="新規">新規</button>
      <button data-apptype="有［増設］">増設・変更</button>
    </div>
    <div class="apptype" id="voltype">
      <span class="lbl">電圧種別:</span>
      <button data-voltage="高圧">高圧</button>
      <button data-voltage="特高">特別高圧</button>
    </div>
    <div class="tabs" id="tabs"></div>
    <div id="formmounts"></div>
    <div id="view-change" class="view">
      <div class="sheet">
        <h2 class="formtitle" style="letter-spacing:.12em;">変更影響チェック</h2>
        <div class="formsub">提出後の変更が A（申込書の修正）／B（手続き不要）／C（接続検討の要否確認）／D（再度の接続検討）のどれに当たるか</div>
        <p class="note" id="change-meta"></p>
        <div class="stagebar" id="stagebar"></div>
        <div class="catlist" id="catlist"></div>
        <div class="result" id="changeresult"></div>
        <div id="changerefs"></div>
      </div>
    </div>
    <div class="toolbar">
      <button id="btn-clear">入力をすべて消す</button>
      <button onclick="window.print()">印刷する</button>
    </div>
  </main>
  <aside class="panel">
    <div class="card">
      <h3>検証結果</h3>
      <div class="counts">
        <div class="c-err">エラー<b id="n-err">0</b></div>
        <div class="c-warn">警告<b id="n-warn">0</b></div>
        <div class="c-info">要確認<b id="n-unk">0</b></div>
      </div>
      <ul class="issues" id="issues"></ul>
    </div>
    <div class="card">
      <h3>参考情報（エラーにしないもの）</h3>
      <ul class="refbox" id="refbox" style="margin:0; padding-left:18px;"></ul>
    </div>
  </aside>
</div>

<script id="logic">
"use strict";
const PF_FIELDS = ["2-44", "2-46"]; // 自家消費電力の力率（受電点力率の本則を目安として適用）
function num(v){ if (v === null || v === undefined || v === "") return null; const n = Number(v); return Number.isFinite(n) ? n : null; }
function computeCD(values){
  const A = num(values["2-29"]), B = num(values["2-31"]), E = num(values["2-43"]), F = num(values["2-45"]);
  return { A, B, E, F, C: (A !== null && F !== null) ? A - F : null, D: (B !== null && E !== null) ? B - E : null };
}
// 申込みの条件から「入力不要」になる欄を求める（グレーアウトと検証の両方で使う）
function disabledFields(values, DATA){
  const dis = new Set();
  const blank = (id) => { const v = values[id]; return v === undefined || v === null || String(v).trim() === "" || v === "なし"; };
  if (values["1-17"] === "新規"){ ["2-23","2-24","2-25","2-26","2-37","1-18"].forEach(id => dis.add(id)); }
  if (values["2-6"] === "無"){ dis.add("2-7"); dis.add("2-8"); }
  if (values["1-16"] === "無"){ dis.add("1-40"); }
  if (blank("2-23")) dis.add("2-24");
  if (blank("2-25")) dis.add("2-26");
  if (blank("2-13")){ dis.add("2-14"); dis.add("2-15"); }
  if (blank("2-17")) dis.add("2-18");
  if (blank("2-20")) dis.add("2-21");
  if (blank("2-35")) dis.add("2-36");
  if (values["2-48"] !== "その他（以下に氏名等を記載）") dis.add("2-49");
  if (DATA && DATA.fields){ // 蓄電池で使わない項目（battery_na）は常時無効
    const walk = arr => (arr || []).forEach(x => { if (x.battery_na) dis.add(x.id); });
    DATA.fields.forms.forEach(fm => fm.sections.forEach(sec => { walk(sec.fields); (sec.subsections || []).forEach(s => walk(s.fields)); }));
  }
  return dis;
}

// 電圧種別（未設定時は「高圧」）と、表示対象の様式かどうか
function voltageOf(values){ return values["__voltage"] === "特高" ? "特高" : "高圧"; }
function formVisible(fm, voltage){ return !fm.voltage || fm.voltage === "両方" || fm.voltage === voltage; }

function validate(values, DATA){
  const issues = [];
  const fields = [];
  const voltage = voltageOf(values);
  const visibleFormIds = new Set();
  DATA.fields.forms.forEach(fm => { if (formVisible(fm, voltage)) visibleFormIds.add(fm.id); });
  DATA.fields.forms.forEach(fm => { if (!visibleFormIds.has(fm.id)) return; fm.sections.forEach(sec => {
    (sec.fields || []).forEach(x => fields.push(x));
    (sec.subsections || []).forEach(sub => (sub.fields || []).forEach(x => fields.push(x)));
  }); });
  const byId = {}; fields.forEach(x => byId[x.id] = x);
  const calc = computeCD(values);
  const dis = disabledFields(values, DATA);
  for (const f of fields){
    const v = values[f.id];
    const empty = v === undefined || v === null || String(v).trim() === "";
    if (f.role === "C" || f.role === "D") continue; // 自動計算欄
    if (dis.has(f.id)) continue; // 入力不要の欄は検証しない
    if (empty){
      if (f.required === "必須") issues.push({ field: f.id, kind: "error", rule: "v-blank-required", text: "必須の欄が空欄です。空欄があると不備として受付されません。" });
      else if (f.required === "条件付き必須") issues.push({ field: f.id, kind: "warning", rule: "v-blank-conditional", text: "条件に該当する場合は必須の欄です（条件: " + (f.condition || "") + "）。該当するのに空欄だと不備になります。" });
      else issues.push({ field: f.id, kind: "info", rule: "v-blank-unconfirmed", text: "必須かどうか様式の注記だけでは断定できない欄です（任意という意味ではありません）。空欄でよいかは提出先に確認してください。" });
      continue;
    }
    if (f.role === "B"){
      const n = num(v);
      if (n !== null && n > 0) issues.push({ field: f.id, kind: "error", rule: "v-sign-charge", text: "充電側の定格出力はマイナス表記で記載します（様式の記入ルール）。" });
    }
    if (PF_FIELDS.includes(f.id)){
      const n = num(v);
      if (n !== null){
        if (n < 80) issues.push({ field: f.id, kind: "error", rule: "v-pf-error", text: "力率が80%未満です。受電点の力率は原則として遅れ85%以上・進みとならないこととされ、電圧上昇防止上やむを得ない場合でも遅れ80%までが下限です（ここでは自家消費電力の力率に目安として表示しています）。" });
        else if (n < 85) issues.push({ field: f.id, kind: "warning", rule: "v-pf-warning", text: "力率が85%未満です。受電点の力率は原則として遅れ85%以上とされています（ここでは自家消費電力の力率に目安として表示しています）。" });
      }
    }
  }
  // 最大受電電力の上限チェックは高圧のときだけ（特高では発火させない）
  if (voltage === "高圧" && calc.C !== null && calc.C >= 2000) issues.push({ field: "2-38", kind: "error", rule: "v-cap-koatu", text: "最大受電電力が " + calc.C + " kW です。高圧の申込書では受電電力の最大値は1,999.5kW未満となるように記載し、原則として2,000kW以上は特別高圧への申込みとなります。" });
  // 様式またぎの整合チェック（両方の値が入っている場合だけ判定。対象様式が表示中のときだけ）
  if (visibleFormIds.has("form3-5")){
    const v357 = num(values["35-7"]);
    if (v357 !== null && calc.A !== null && v357 !== calc.A) issues.push({ field: "35-7", kind: "error", rule: "v-xform-35-d", text: "様式2の定格出力合計と同一の数値を記載します（同一記載箇所）" });
    const v358 = num(values["35-8"]);
    if (v358 !== null && calc.B !== null && v358 !== calc.B) issues.push({ field: "35-8", kind: "error", rule: "v-xform-35-c", text: "様式2の定格出力合計と同一の数値を記載します（同一記載箇所）" });
    const h35t = num(values["35-27"]);
    if (h35t !== null && h35t > 5) issues.push({ field: "35-27", kind: "error", rule: "v-harmonic-total", text: "総合電流歪率は5%以下が要件です" });
    const h35e = num(values["35-28"]);
    if (h35e !== null && h35e > 3) issues.push({ field: "35-28", kind: "error", rule: "v-harmonic-each", text: "各次は3%以下が要件です" });
  }
  if (visibleFormIds.has("form4")){
    const v41 = num(values["4-1"]);
    if (v41 !== null && calc.E !== null && v41 !== calc.E) issues.push({ field: "4-1", kind: "error", rule: "v-xform-41", text: "様式2 6．自家消費電力の最大と同一数値で記載します" });
  }
  const h32t = num(values["32-32"]);
  if (h32t !== null && h32t > 5) issues.push({ field: "32-32", kind: "error", rule: "v-harmonic-total", text: "総合電流歪率は5%以下が要件です" });
  const h32e = num(values["32-33"]);
  if (h32e !== null && h32e > 3) issues.push({ field: "32-33", kind: "error", rule: "v-harmonic-each", text: "各次は3%以下が要件です" });
  const v322 = num(values["32-2"]), v228 = num(values["2-28"]);
  if (v322 !== null && v228 !== null && v322 !== v228) issues.push({ field: "32-2", kind: "warning", rule: "v-xform-32-units", text: "様式2 4．（２）変更後・第1行の台数（" + v228 + "台）と異なります。発電機台数（PCSまたは逆変換装置の台数）は様式2と同一の台数を記載します" });
  return { issues, calc };
}
if (typeof module !== "undefined") module.exports = { validate, computeCD, num, PF_FIELDS, disabledFields, voltageOf, formVisible };
</script>

<script>
"use strict";
const DATA = __DATA__;
const LS_KEY = "moushikomi-sim-v1";
let values = {};
try { values = JSON.parse(localStorage.getItem(LS_KEY) || "{}"); } catch (e) { values = {}; }
if (!values["1-17"]) values["1-17"] = "新規"; // 申込みの種類のデフォルトは新規

const fieldIndex = {};
const fieldForm = {};
DATA.fields.forms.forEach(fm => fm.sections.forEach(sec => {
  (sec.fields || []).forEach(x => { fieldIndex[x.id] = x; fieldForm[x.id] = fm.id; });
  (sec.subsections || []).forEach(sub => (sub.fields || []).forEach(x => { fieldIndex[x.id] = x; fieldForm[x.id] = fm.id; }));
}));

function tagFor(f){
  if (f.required === "必須") return '<span class="tag req">必須</span>';
  if (f.required === "条件付き必須") return '<span class="tag cond">条件付き必須</span>';
  return '<span class="tag unk">要確認</span>';
}
function inputFor(f){
  const v = values[f.id] != null ? String(values[f.id]).replace(/"/g, "&quot;") : "";
  if (f.role === "C" || f.role === "D"){
    return '<div class="calcval" id="calc-' + f.id + '">―<small>自動計算（' + (f.role === "C" ? "最大受電電力 = 放電側定格出力合計 − 自家消費電力の最小値" : "最小受電電力 = 充電側定格出力合計 − 自家消費電力の最大値") + '）</small></div>';
  }
  let h = "";
  if (f.input_type === "日付") h = '<input type="date" data-fid="' + f.id + '" value="' + v + '">';
  else if (f.input_type === "数値") h = '<div class="numwrap"><input type="number" step="any" data-fid="' + f.id + '" value="' + v + '">' + (f.unit ? '<span class="unit">' + f.unit + '</span>' : '') + '</div>';
  else if (f.input_type === "選択" && Array.isArray(f.options) && f.options.length === 1 && !f.allow_other){
    h = '<label style="display:flex; gap:7px; align-items:center; padding:5px 0;"><input type="checkbox" data-fid="' + f.id + '" value="' + String(f.options[0]).replace(/"/g, "&quot;") + '"' + (values[f.id] === f.options[0] ? " checked" : "") + '>' + f.options[0] + '</label>';
  }
  else if (f.input_type === "選択" && Array.isArray(f.options) && f.options.length){
    const inOpts = f.options.includes(values[f.id]);
    h = '<select data-fid="' + f.id + '__sel" data-for="' + f.id + '"><option value=""></option>' + f.options.map(o => '<option value="' + String(o).replace(/"/g, "&quot;") + '"' + (values[f.id] === o ? " selected" : "") + '>' + o + '</option>').join("") + (f.allow_other ? '<option value="__other__"' + (values[f.id] && !inOpts ? " selected" : "") + '>その他（直接入力）</option>' : '') + '</select>';
    if (f.allow_other) h += '<div class="numwrap" id="otherwrap-' + f.id + '" style="margin-top:5px;' + (values[f.id] && !inOpts ? "" : "display:none;") + '"><input type="' + (f.other_type === "数値" ? "number" : "text") + '"' + (f.other_type === "数値" ? ' step="any"' : '') + ' data-fid="' + f.id + '" value="' + (values[f.id] && !inOpts ? v : "") + '">' + (f.unit ? '<span class="unit">' + f.unit + '</span>' : '') + '</div>';
    else h = h.replace('data-fid="' + f.id + '__sel"', 'data-fid="' + f.id + '"').replace(' data-for="' + f.id + '"', '');
  }
  else if ((f.label || "").includes("特記事項")) h = '<textarea rows="3" data-fid="' + f.id + '">' + v.replace(/</g, "&lt;") + '</textarea>';
  else h = '<input type="text" data-fid="' + f.id + '" value="' + v + '">' + (f.unit ? '<span class="unit">' + f.unit + '</span>' : '');
  return h;
}
function rowFor(f){
  let extra = "";
  if (f.hint) extra += '<div class="hint">' + f.hint + '</div>';
  if (f.condition) extra += '<div class="cond">条件: ' + f.condition + '</div>';
  if (f.note) extra += '<div class="note">' + f.note + '</div>';
  if (f.source) extra += '<div class="src">出典: ' + f.source + '</div>';
  return '<tr id="row-' + f.id + '"' + (f.required === "必須" ? ' class="is-req"' : '') + '><th><span class="fid">' + f.id + '</span>' + f.label + tagFor(f) + '</th><td class="cell">' + inputFor(f) + extra + '<div class="msg" id="msg-' + f.id + '"></div></td></tr>';
}
function renderForm(formId, mountId){
  const fm = DATA.fields.forms.find(x => x.id === formId);
  let h = '<div class="sheet"><h2 class="formtitle">' + fm.title + '</h2><div class="formsub">' + fm.number + (fm.voltage === "特高" ? '（系統用蓄電池単独）' : '（様式AP2高圧・系統用蓄電池単独）') + '</div>';
  if (fm.voltage_note && voltageOf(values) === "特高") h += '<p class="note" style="background:#f7f5ee; padding:6px 9px;">' + fm.voltage_note + '</p>';
  for (const sec of fm.sections){
    h += '<table class="form"><tr class="sect"><th colspan="2">' + sec.title + '</th></tr>';
    if (sec.guide) h += '<tr><td colspan="2" style="background:#f7f5ee; font-size:12.5px; color:#444;">' + sec.guide + '</td></tr>';
    h += (sec.fields || []).map(rowFor).join("");
    for (const sub of (sec.subsections || [])){
      h += '<tr class="subsect"><th colspan="2">' + sub.title + '</th></tr>' + (sub.fields || []).map(rowFor).join("");
    }
    h += '</table>';
  }
  h += '</div>';
  document.getElementById(mountId).innerHTML = h;
}
// タブとビューは選択中の電圧種別で表示される様式から動的生成する（変更影響チェックは最後）
let currentView = "form1";
function visibleForms(){ const v = voltageOf(values); return DATA.fields.forms.filter(fm => formVisible(fm, v)); }
function buildTabs(){
  const vis = visibleForms();
  if (!vis.some(fm => fm.id === currentView) && currentView !== "change") currentView = "form1";
  document.getElementById("tabs").innerHTML =
    vis.map(fm => '<button data-view="' + fm.id + '"' + (fm.id === currentView ? ' class="on"' : '') + '>' + fm.number + " " + fm.title + '</button>').join("") +
    '<button data-view="change"' + (currentView === "change" ? ' class="on"' : '') + '>変更影響チェック</button>';
  document.getElementById("formmounts").innerHTML =
    vis.map(fm => '<div id="view-' + fm.id + '" class="view' + (fm.id === currentView ? " on" : "") + '"></div>').join("");
  vis.forEach(fm => renderForm(fm.id, "view-" + fm.id));
  document.getElementById("view-change").classList.toggle("on", currentView === "change");
}
buildTabs();

function save(){ try { localStorage.setItem(LS_KEY, JSON.stringify(values)); } catch (e) {} }
function refresh(){
  const { issues, calc } = validate(values, DATA);
  const cEl = document.getElementById("calc-2-38"), dEl = document.getElementById("calc-2-40");
  if (cEl) cEl.innerHTML = (calc.C === null ? "―" : calc.C + ' <small style="display:inline">kW</small>') + '<small>自動計算（最大受電電力 = 放電側定格出力合計 − 自家消費電力の最小値）</small>';
  if (dEl) dEl.innerHTML = (calc.D === null ? "―" : calc.D + ' <small style="display:inline">kW</small>') + '<small>自動計算（最小受電電力 = 充電側定格出力合計 − 自家消費電力の最大値）</small>';
  document.querySelectorAll(".msg").forEach(m => { m.className = "msg"; m.textContent = ""; });
  let nErr = 0, nWarn = 0, nUnk = 0;
  const ul = document.getElementById("issues"); ul.innerHTML = "";
  for (const is of issues){
    if (is.kind === "error") nErr++; else if (is.kind === "warning") nWarn++; else nUnk++;
    const f = fieldIndex[is.field];
    const msg = document.getElementById("msg-" + is.field);
    if (msg && is.kind !== "info"){ msg.className = "msg " + is.kind; msg.textContent = is.text; }
    const li = document.createElement("li");
    li.className = is.kind;
    li.innerHTML = '<span class="where">' + is.field + ' ' + (f ? f.label : "") + '</span><br>' + is.text;
    if (is.kind !== "info") li.addEventListener("click", () => {
      const row = document.getElementById("row-" + is.field);
      if (row){ switchView(fieldForm[is.field] || "form1"); row.scrollIntoView({ behavior: "smooth", block: "center" }); row.classList.remove("flash"); void row.offsetWidth; row.classList.add("flash"); }
    });
    ul.appendChild(li);
  }
  document.getElementById("n-err").textContent = nErr;
  document.getElementById("n-warn").textContent = nWarn;
  document.getElementById("n-unk").textContent = nUnk;
  // 入力不要の欄のグレーアウト
  const dis = disabledFields(values, DATA);
  document.querySelectorAll("tr[id^='row-']").forEach(tr => {
    const id = tr.id.slice(4);
    const off = dis.has(id);
    tr.classList.toggle("is-off", off);
    tr.querySelectorAll("input, select, textarea").forEach(el => { el.disabled = off; });
  });
  // 申込みの種類（上部セレクタ）の表示同期
  document.querySelectorAll(".apptype button").forEach(b => b.classList.toggle("on", values["1-17"] === b.getAttribute("data-apptype")));
  // 電圧種別セレクタの表示同期
  document.querySelectorAll("#voltype button").forEach(b => b.classList.toggle("on", voltageOf(values) === b.getAttribute("data-voltage")));
}
function applySel(sel){
  const id = sel.getAttribute("data-for");
  const wrap = document.getElementById("otherwrap-" + id);
  if (sel.value === "__other__"){
    if (wrap) wrap.style.display = "";
    const inp = wrap ? wrap.querySelector("input") : null;
    values[id] = inp ? inp.value : "";
  } else {
    if (wrap) wrap.style.display = "none";
    values[id] = sel.value;
  }
  save(); refresh();
}
document.addEventListener("input", e => {
  const t = e.target;
  if (t.getAttribute && t.getAttribute("data-for")){ applySel(t); return; }
  const fid = t.getAttribute && t.getAttribute("data-fid");
  if (fid){ values[fid] = t.value; save(); refresh(); }
});
document.addEventListener("change", e => {
  const t = e.target;
  if (t.getAttribute && t.getAttribute("data-for")){ applySel(t); return; }
  const fid = t.getAttribute && t.getAttribute("data-fid");
  if (fid){
    if (t.type === "checkbox") values[fid] = t.checked ? t.value : "";
    else values[fid] = t.value;
    save(); refresh();
  }
});
document.getElementById("btn-clear").addEventListener("click", () => {
  if (confirm("入力をすべて消します。よろしいですか。")){ values = { "1-17": "新規" }; save(); buildTabs(); document.querySelectorAll("[data-fid]").forEach(el => { if (el.type === "checkbox") el.checked = false; else el.value = ""; }); const s17 = document.querySelector('select[data-fid="1-17"]'); if (s17) s17.value = "新規"; document.querySelectorAll('[id^="otherwrap-"]').forEach(w => w.style.display = "none"); refresh(); }
});

// 参考情報
(function(){
  const infos = DATA.rules.validation.filter(r => r.kind === "info");
  document.getElementById("refbox").innerHTML = infos.map(r => "<li><b>" + r.target + "</b>: " + r.message + '<br><span style="color:#888; font-size:11px;">根拠: ' + r.basis + "／出典: " + r.source + "</span></li>").join("");
})();

// 変更影響チェック
(function(){
  const ci = DATA.rules.changeImpact;
  document.getElementById("change-meta").textContent = ci.meta && ci.meta.note ? ci.meta.note : "";
  const stages = ci.stages;
  let curStage = stages[0];
  const bar = document.getElementById("stagebar");
  function renderCats(){
    bar.innerHTML = stages.map(s => '<button data-stage="' + s + '"' + (s === curStage ? ' class="on"' : '') + '>' + s + '</button>').join("");
    const cats = ci.categories.filter(c => c.stage === curStage && c.kind === "category");
    document.getElementById("catlist").innerHTML = cats.map(c => '<button class="cat" data-cat="' + c.id + '">' + c.label + '<span class="res">' + c.result + '</span></button>').join("");
    const refs = ci.categories.filter(c => c.stage === curStage && c.kind === "reference");
    document.getElementById("changerefs").innerHTML = refs.length ? '<h3 style="font-size:14px; margin:18px 0 6px;">参考: 契約申込み後の軽微な変更の典型例（OCCTO）</h3>' + refs.map(c => '<p class="note" style="margin:4px 0;">・' + c.label + '<br><span style="color:#888;">' + c.detail + "（根拠: " + c.basis + "）</span></p>").join("") : "";
    document.getElementById("changeresult").className = "result";
  }
  bar.addEventListener("click", e => { const s = e.target.getAttribute("data-stage"); if (s){ curStage = s; renderCats(); } });
  document.getElementById("catlist").addEventListener("click", e => {
    const btn = e.target.closest("[data-cat]"); if (!btn) return;
    const c = ci.categories.find(x => x.id === btn.getAttribute("data-cat"));
    const r = document.getElementById("changeresult");
    r.innerHTML = '<div class="big">' + c.result + '</div><p>' + c.detail + '</p><p class="basis">根拠: ' + c.basis + '<br>出典: ' + c.source + '</p>';
    r.className = "result on";
  });
  renderCats();
})();

function switchView(v){
  currentView = v;
  document.querySelectorAll(".tabs button").forEach(b => b.classList.toggle("on", b.getAttribute("data-view") === v));
  visibleForms().forEach(fm => document.getElementById("view-" + fm.id).classList.toggle("on", fm.id === v));
  document.getElementById("view-change").classList.toggle("on", v === "change");
}
document.querySelector(".tabs").addEventListener("click", e => { const v = e.target.getAttribute("data-view"); if (v) switchView(v); });
document.getElementById("voltype").addEventListener("click", e => { const v = e.target.getAttribute("data-voltage"); if (v){ values["__voltage"] = v; save(); buildTabs(); refresh(); } });
document.querySelector(".apptype").addEventListener("click", e => { const v = e.target.getAttribute("data-apptype"); if (v){ values["1-17"] = v; const sel = document.querySelector('select[data-fid="1-17"]'); if (sel) sel.value = v; save(); refresh(); } });
refresh();
</script>
</body>
</html>
"""

out = HTML.replace("__DATA__", json.dumps(data, ensure_ascii=False))
(BASE / "index.html").write_text(out, encoding="utf-8")
print("wrote", BASE / "index.html", len(out), "bytes")
