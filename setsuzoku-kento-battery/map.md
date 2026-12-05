# map: setsuzoku-kento-battery

問い: 蓄電池（系統連系する蓄電池設備）の接続検討申込書について、記載例（記入見本）はどこにあり、蓄電池向けには何をどう書くのか
題: 接続検討申込書 蓄電池向け記載例
読み: せつぞく けんとう もうしこみしょ きさいれい ちくでんち
最初の検索語: 接続検討申込書 記載例 蓄電池

## 調査の論点
- [x] 論点1: この分野の知見はどこに集まっているか（媒体・言語圏）— 様式の配布元と解説の出どころ — 様式・記載例は各一般送配電事業者の公式サイトと OCCTO の系統アクセス様式集に集まる（sources/chuden-tokko-moushikomi-page.md:11、sources/occto-2021-ak7-kaitosho-kisairei.txt:671）。実務解説は EPC・事業者のブログに集まる（sources/greenbattery-2026-insight.md:3）
- [x] 論点2: 蓄電池向けの接続検討申込書の記載例（記入済み見本）が公式に公開されているか。あるならどの送配電会社のものか — 東電パワーグリッドに系統用蓄電池単独向けの高圧記載例がある（sources/tepco-2026-koatu-tikudenti-kisairei.txt:4）。中部（特高・高圧）と四国（高圧）にも蓄電池を含む記載例がある（sources/chuden-2026-tokko-kisairei.txt:1、sources/yonden-2026-koatu-kinyurei.txt:1）
- [x] 論点3: 蓄電池固有の記載項目は何か（充電側の最大受電電力・放電側の最大送電電力・逆潮流・容量・PCS定格など）。発電設備向けの様式と何が違うか — 定格出力は放電側をプラス・充電側をマイナスで書く（sources/chuden-2026-tokko-kisairei.txt:320、sources/tepco-2026-koatu-tikudenti-kisairei.txt:260）。特別措置の適用予定は揚水・蓄電池のみの選択欄（sources/chuden-2026-tokko-kisairei.txt:198）、早期連系追加対策（充電制限）の適用希望は蓄電池のみの選択欄（sources/chuden-2026-tokko-kisairei.txt:200）。受電地点における受電電力は最大・最小を発電機最大出力と自家消費電力から計算して書く（sources/yonden-2026-koatu-kinyurei.txt:187）
- [x] 論点4: 申込時に求められる添付資料・図面（単線結線図・機器仕様書など）は何か — 様式５の４「単線結線図」と様式５の９「保護リレーブロック図」が申込書本体の記載と整合させる対象として挙がる（sources/chuden-2026-tokko-kisairei.txt:965）。高調波流出電流計算書には構内単線結線図への諸元記載が求められる（sources/chuden-2026-tokko-kisairei.txt:1151）。添付書類の一覧そのものは未取得（一部のみ）
- [x] 論点5: 接続検討の検討料・回答までの期間など手続き条件が、様式や案内にどう書かれているか — 検討料は1地点1検討あたり20万円（税別）（sources/chuden-tokko-moushikomi-page.md:35）。回答は原則、受付けから3ヶ月以内（sources/chuden-tokko-moushikomi-page.md:73）。高圧で逆変換装置を使う500kW未満は2ヶ月以内（sources/chuden-koatu-moushikomi-page.md:85）
- [x] 論点6: 様式と記載方法の根拠になる規程・ガイドライン（系統連系規程など）はあるか — 接続検討回答書の記載例が根拠文書として、送配電等業務指針・託送供給等約款・系統連系技術要件・系統連系技術要件ガイドライン・電気設備の技術基準の解釈・系統連系規程を並べている（sources/occto-2021-ak7-kaitosho-kisairei.txt:671-679）

## 用語
- 接続検討 — 契約申込みに先立ち、連系可否・工事・費用を送配電事業者が検討する手続き（sources/hepco-2026-system-access-manual.txt:613）
- 逆潮流・順潮流 — 発電側から系統への流れが逆潮流、需要側への流れが順潮流。蓄電池は充電が順潮流側、放電が逆潮流側（sources/chuden-2026-tokko-kisairei.txt:201）
- 受電地点における受電電力 — 連系地点で系統が受け取る電力。最大・最小を書く（sources/yonden-2026-koatu-kinyurei.txt:187）
- 特別措置（蓄電池特措） — 揚水発電設備または蓄電池の接続供給に係る特別措置（sources/chuden-2026-tokko-kisairei.txt:284）
- 早期連系追加対策（充電制限） — 順潮流側混雑への対策として充電制限への同意を前提に増強なしで連系を認める仕組み（sources/chuden-2026-tokko-kisairei.txt:201）
- ノンファーム型接続 — 逆潮流側の空き容量不足に対する接続方式（sources/chuden-2026-tokko-kisairei.txt:92）
- アクセス設備 — 発電設備等を送電系統に連系するための流通設備（sources/tepco-2026-koatu-tikudenti-kisairei.txt:140）
- 工事費負担金 — 連系工事の申込者負担額。接続検討の回答書に示される（sources/occto-2021-ak7-kaitosho-kisairei.txt:892）
- PCS — パワーコンディショナ（検索役の報告では関西の様式一覧に出た）（未確認）

## 人
- 電力広域的運営推進機関（OCCTO）— 系統アクセス手続きの様式集の発行主体（sources/occto-2021-ak7-kaitosho-kisairei.txt:671）
- 東京電力パワーグリッド ネットワークサービスセンター 高圧連系グループ — 蓄電池単独向け記載例の発行部署（sources/tepco-2026-koatu-tikudenti-kisairei.txt:519）
- 一般社団法人日本電気協会 — 系統連系規程の発行者（sources/occto-2021-ak7-kaitosho-kisairei.txt:679）
- 株式会社Green Battery 編集部 — 系統用蓄電池の連系手順の解説を発信（sources/greenbattery-2026-insight.md:3）
- タンソーマンGX — 蓄電所の接続ルール・費用の解説コラムを発信（未確認）

## 媒体
- 各一般送配電事業者の公式サイト（様式・記載例・申込ページ）— 中部電力パワーグリッド「接続検討のお申込み」（sources/chuden-tokko-moushikomi-page.md:1）
- OCCTO「系統アクセス手続き様式集」— https://www.occto.or.jp/access/kentou/youshiki.html（未確認）
- EPC・事業者の解説ブログ — Green Battery インサイト、タンソーマンGX 蓄電所コラム
- 業界メディア — スマートジャパン（ITmedia）（未確認）

## 原文（sources/）
| 論文・資料 | ファイル | 元の URL | どこから来たか（周・動き） |
|---|---|---|---|
| 〔公式〕接続検討申込書記載例（系統用蓄電池単独向け）様式AP2高圧 — 東京電力パワーグリッド | tepco-2026-koatu-tikudenti-kisairei.pdf /.txt | https://www.tepco.co.jp/pg/consignment/workshop/procedure/renewable/retailservice/pdf/koatu_tikudenti.pdf | 1周・媒体を通しで見る（ブラウザ取得→ingest） |
| 〔公式〕接続検討申込書（特別高圧）記載例（太陽光・蓄電池・蓄電池併設）様式AK1特高-202611 — 中部電力パワーグリッド | chuden-2026-tokko-kisairei.pdf /.txt | https://powergrid.chuden.co.jp/resource/goannai/ippan/powerconnection/saiene/sai_high_sp/h_sp_moushikomi/h_sp_mou_kentou/h_sp_mou_kentou_03.pdf | 0周・両検索役が共通で挙げた |
| 〔公式〕様式AP2高圧-202604 記入例（太陽光・蓄電池・蓄電池併設）— 四国電力送配電 | yonden-2026-koatu-kinyurei.pdf /.txt | https://www.yonden.co.jp/nw/assets/renewable_energy/procedure/high/b_06_01.pdf | 1周・媒体を通しで見る |
| 〔公式〕接続検討のお申込み（特別高圧）ページ — 中部電力パワーグリッド | chuden-tokko-moushikomi-page.md | https://powergrid.chuden.co.jp/goannai/ippan/powerconnection/saiene/sai_high_sp/h_sp_moushikomi/h_sp_mou_kentou/ | 1周・媒体を通しで見る |
| 〔公式〕接続検討のお申込み（高圧）ページ — 中部電力パワーグリッド | chuden-koatu-moushikomi-page.md | https://powergrid.chuden.co.jp/goannai/ippan/powerconnection/saiene/sai_high/high_moushikomi/h_mou_kentou/ | 1周・媒体を通しで見る |
| 〔公式〕接続検討回答書 記載例（特別高圧版）様式AK7 — OCCTO | occto-2021-ak7-kaitosho-kisairei.pdf /.txt | https://www.occto.or.jp/assets/access/kentou/files/AK7_kisairei_20210113.pdf | 1周・著者（発行主体）で追う |
| 〔公式〕事前相談申込書 様式CK1 記載例 — OCCTO | occto-2020-ck1-jizen-soudan.pdf /.txt | https://www.occto.or.jp/assets/access/kentou/files/CK1_kiairei_20201001.pdf | 1周・著者（発行主体）で追う |
| 〔公式〕系統アクセスマニュアル — 北海道電力ネットワーク | hepco-2026-system-access-manual.pdf /.txt | https://www.hepco.co.jp/network/con_service/stipulation/pdf/sp_sys_access.pdf | 1周・媒体を通しで見る |
| 〔公式〕系統連系規程 JEAC 9701-2012［2013年追補版（その1）］一部改定の通知 — 日本電気技術規格委員会 | jesc-2013-jeac9701-tsuiho.pdf /.txt | http://www.jesc.gr.jp/jesc-assent/pdf/private/e0019_2013-1r2.pdf | 1周・後ろへ（根拠規程） |
| 〔本人〕蓄電池プロジェクトの系統連系はどう進む？ 手順と標準的な期間 — 株式会社Green Battery | greenbattery-2026-insight.md | https://www.greenbattery.co.jp/insight-interconnection | 1周・媒体を通しで見る |

## 次の手がかり
- 九州電力送配電の申込ページ内にある蓄電池向け記載例PDFの個別URL（ページは取得済みの検索記録にあるが、PDF本体は未取得）
- 北海道・東北・北陸・沖縄の各社に蓄電池向け記載例があるか（0周目の検索では公式の記載例は挙がらなかった）
- 系統連系規程 JEAC 9701 の現行版の目次（有料書籍のため未取得）
