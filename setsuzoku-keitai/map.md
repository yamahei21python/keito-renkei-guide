# 接続形態と空容量の読み方 — いもずる調査マップ

系統連系の「接続形態」の選択肢と、系統の空容量の読み方を、公式原典と実務資料から掘る。対象は主に系統用蓄電池（高圧・特別高圧）。

## 論点
1. 接続形態の種類と違い（ファーム／ノンファーム型接続／N-1電制／早期連系追加対策との関係）
2. 系統の空容量はどう決まるか（熱容量、N-1基準、想定潮流）と、空容量情報（系統情報・空容量マップ）の公開と読み方
3. 順潮流側（充電側）の混雑管理（充電制限・充電制御装置・N-1充電停止）と逆潮流側の出力制御の違い
4. ノンファーム型接続の実績（制御の頻度・実績、適用エリア、蓄電池での扱い）
5. 接続形態の選び方と事業への影響（制御を受ける代わりに増強なし・早期連系、収益への影響）

## 原文
| ファイル | 出所 | 主に効く論点 |
|---|---|---|
| occto-2025-nonfirm | OCCTO「系統の接続および利用ルールについて ～ノンファーム型接続～」（2025-10-01版）https://www.occto.or.jp/assets/grid/business/documents/NF_setsuzokuriyou_20251001.pdf | 1, 4, 5 |
| occto-2025-battery-rule | OCCTO「系統の接続および利用ルールについて ～系統用蓄電池～」（2025-09-01版）https://www.occto.or.jp/assets/grid/business/documents/chikudenchi_20250901.pdf | 1, 3, 5 |
| occto-2020-n1densei | OCCTO「流通設備の整備計画の策定（送配電等業務指針第55条）におけるN-1電制の先行適用の考え方について」（2018作成・2020改定）https://www.occto.or.jp/access/oshirase/2018/files/20201001_n-1densei_r.pdf | 2 |
| occto-2026-seibi103 | OCCTO 第103回広域系統整備委員会 資料3「系統混雑に関する中長期見通し」https://www.occto.or.jp/assets/iinkai/kouikikeitouseibi/103/seibi_103_03_01.pdf | 4 |
| meti-2026-wg-battery | 経済産業省 次世代電力系統WG 資料1-1「系統用蓄電池をはじめとする発電等設備の迅速な系統連系に向けた対応について」https://www.meti.go.jp/shingikai/enecho/denryoku_gas/saisei_kano/smart_power_grid_wg/pdf/007_01_01.pdf | 3, 4, 5 |
| tepco-2026-tokyo23-map | 東京電力パワーグリッド「東京都(23区内) 系統構成マッピング・予想潮流等一覧表」（2026年11月2日時点）https://www.tepco.co.jp/pg/consignment/system/pdf/tokyo23_yosochoryu.pdf | 2 |
| hepco-2026-cc-battery | 北海道電力ネットワーク「充電制御装置を活用した系統用蓄電池の接続について」https://www.hepco.co.jp/network/con_service/sys_access/pdf/cc_grid_storage_battery.pdf | 3 |
| kyoto-u-2026-connect-manage | 京都大学 再生可能エネルギー経済学講座コラム No.324「我が国一般送配電事業者のネットワーク次世代化に向けた取り組み（中編）」http://www.econ.kyoto-u.ac.jp/renewable_energy/stage2/contents/column0324.html | 1, 2 |
| infrakaihatsu-2026-capacity-map | Infrakaihatsu「空き容量マップの見方と電力会社別一覧」https://infrakaihatsu.com/blog/ja/japan-grid-capacity-maps | 2 |
| eins-2026-charge-constraints | EINS「系統用蓄電池の充電制限と放電制約」https://eins-energy.jp/battery-charging-discharging-constraints/ | 3 |
| ownerside-2026-nonfirm | OwnerSide（LoM社）「ノンファーム型接続と出力制御：蓄電所の充放電と収益への効き方」https://ownerside.lom-inc.jp/media/nonfirm-curtailment/ | 1, 3, 5 |

## 届かなかったもの
- Revix BESSメディアのノンファーム型接続の入門解説（取得を2回試みて失敗）
- 送配電網協議会「再生可能エネルギーの最大限の利用に向けた取組み」（系統制約による出力制御の実績表）— 未取得
- 日経BP メガソーラービジネスの系統制約による出力制御の実施事例の報道 — 未取得
- 沖縄など他エリアの送配電事業者による空容量の公表資料 — 未取得（東電PGの実物のみで確認）
