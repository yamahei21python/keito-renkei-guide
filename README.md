# 系統連系 実務ガイド（専用フォルダ）

系統連系まわりの調査と実務ガイドをここに集める。今後この関係の調査はこのフォルダ配下に足していく。

## 構成

- `index.html` — 表紙。各ガイドへのリンクカード
- `guide.css` — 全ガイド共通のCSS（B: カード型）。各HTMLには同じ内容を埋め込んであるので、デザインを変えるときは guide.css を直してから各HTMLの style に反映する
- `setsuzoku-kento-battery/` — 調査「接続検討申込書記載例 蓄電池向け」
  - `guide.html` — 申込書の書き方＋変更の仕分けの実務ガイド
  - `kakikata-guide.md` / `henkou-guide.md` — 原文（出典つき）
  - `sources/` — 収集した原文、`map.md` / `log.md` / `report.html` / `digest.html` — いもずる調査の記録
- `kouji-futankin/` — 調査「工事費負担金」
  - `futankin-guide.html` — 負担金のまとめガイド
  - `futankin-guide.md` — 同内容のMarkdown版
- `setsuzoku-keitai/` — 調査「接続形態と空容量の読み方」
  - `keitai-guide.html` — 接続形態・空容量・充電側の暫定措置のガイド
  - `keitai-guide.md` — 同内容のMarkdown版
- `gijutsu-yoken/` — 調査「技術要件の具体値」
  - `yoken-guide.html` — 電圧・力率・高調波・FRT・保護リレーの数値ガイド
  - `yoken-guide.md` — 同内容のMarkdown版
  - `sources/rpr-report/` — 本人の別調査「RPR（逆電力継電器）」の成果物（report.html / digest.html）
  - `sources/` — 収集した原文（監視等委員会「調達単価及び工事費負担金工事の分析」2019を含む）、`map.md` / `log.md` / `report.html` / `digest.html`
- `design-samples/` — デザイン検討時のサンプル（A: 文書型 / B: カード型。採用はB）
- `site/` — Vercel公開用ツリー（表紙・guide.css・ガイド4本だけ。相対リンク＋CSSファイル参照）。
- **生成の共通化（2026-12-05）**: 全ページは `build-site.py` が単一ビルダーとして生成する。各ガイドの編集対象はフラグメント（`<フォルダ>/body.html`、表紙は `index-body.html`）だけ。Markdown原稿のあるガイド（接続形態・技術要件）は `md2guide.py` が md→body.html 変換を担い、build-site.py が自動で呼ぶ。全文HTMLを手書き・手編集しない（構造のばらつき防止）。`python3 build-site.py` で再生成する

## 新しい調査を足すときの手順

1. このフォルダ配下に調査フォルダを作り、いもずる式に原文を集める（sources/、map.md、log.md）
2. ガイドHTMLを作る。CSSは guide.css の内容をそのまま埋め込む（UI統一のため）
3. `index.html`（表紙）にリンクカードを1枚足す

## 公開（Vercel）

- 本番URL: https://keito-renkei-guide.vercel.app （`/`・`/setsuzoku/`・`/futankin/`・`/guide.css`）
- Vercelプロジェクト: keito-renkei-guide（team: yamahei21pythons-projects）、Git連携 = このリポジトリの main、Root Directory = `site`
- main に push すれば自動で本番更新される。ガイドを直したら `python3 build-site.py` で site/ を再生成してから push する
- **裏取りゲート（2026-12-06）**: `build-site.py` は生成前に `check-extracts.py` を実行する。照合ルールの正準は imozuru の `report.py --check`（引用が原文の指定行にそのまま在るかを判定）で、`check-extracts.py` は独自ルールを持たず4フォルダ分をまとめて実行するだけ。1フォルダでも落ちれば生成を中止する。単独実行も可（`python3 check-extracts.py`、失敗時は終了コード1）
- **コミット作者の注意**: Vercel はコミット作者が連携アカウントでない private repo のデプロイを BLOCKED する。このrepoで作業するときは作者を `yamahei21python <yamahei21python@gmail.com>` に固定すること（repo-local の user.name / user.email、または `git -c user.name=... -c user.email=...`）

## 表記ルール（ガイド共通）

- 大見出し（h2）は「1. タイトル」形式の連番に統一する。「第◯部」「第◯章」は使わない
- 中見出し（h3）は番号を付けない
- チェックリストのような付属セクションも連番に含める（例: 申込書ガイドの「3. 提出前チェックリスト」）
