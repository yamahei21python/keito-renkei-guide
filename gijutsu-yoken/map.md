# 技術要件の具体値 — いもずる調査マップ

系統連系技術要件（JEAC 9701 系統連系規程が中心）の具体的な数値・条件を、公式原典と実務資料から掘る。対象は主に系統用蓄電池（高圧・特別高圧、逆変換装置経由）。

## 論点
1. 電圧の維持と変動対策（電圧変動の許容、力率の基準値、電圧調整の方法）
2. 力率の具体値（受電点力率、PCSの力率調整範囲、遅れ・進みの扱い）
3. 高調波の許容値と対策（総合電圧ひずみ率、高調波電流の限度）
4. 単独運転防止（検出方式、能動的方式、FRT要件との関係、再連系の条件）
5. FRT（事故時運転継続）要件の具体的内容（電圧低下時の運転継続、周波数変動時の要件）
6. 保護協調と周波数・電圧の保護リレー整定（OFR/UFR/OVR/UVR の考え方）、出力制御（オンライン制御）の技術仕様

## 原文（sources/）
| ファイル | 内容 | 元の URL |
|---|---|---|
| jesc-2026-jeac9701-amd | JEAC 9701-2024 追補版 改定通知（JESC、2026年追補。蓄電設備の出力変化速度・運転力率の規定追加） | https://www.jesc.gr.jp/jesc-assent/pdf/private/e0019_2025amd2.pdf |
| meti-2026-hinshitsu-gl | 電力品質確保に係る系統連系技術要件ガイドライン（資源エネルギー庁、最新版） | https://public-comment.e-gov.go.jp/pcm/download?seqNo=0000322029 |
| tepco-2026-renkei-yoken | 系統連系技術要件【託送供給等約款別冊】（東京電力パワーグリッド、令和8年10月1日実施） | https://www.tepco.co.jp/pg/consignment/notification/pdf/keitou_renkei20260722.pdf |
| tepco-2023-setsubi-sekkei | 系統連系に係る設備設計について＜発電設備（高圧・低圧）＞（東京電力パワーグリッド、2023年） | https://www4.tepco.co.jp/pg/consignment/rule-tr-dis/pdf/setuse3-j20230403.pdf |
| kansai-2022-renkei-yoken | 系統連系技術要件〔託送供給等約款別冊〕（関西電力送配電、2022年） | https://www.kansai-td.co.jp/consignment/agreement/pdf/202201_ktrenkei_dt.pdf |
| jet-2025-hogo-tebiki | 系統連系保護装置等認証の手引き（電気安全環境研究所 JET。整定範囲例の代替原典） | https://www.jet.or.jp/common/data/products/protection/tebiki_202505.pdf |
| chuden-2023-seigyo-spec | 出力制御機能付PCS等技術仕様書（中部電力パワーグリッド、2023年） | https://powergrid.chuden.co.jp/resource/goannai/ippan/powerconnection/facility/fcl_koukai/fcl_koukai_02.pdf |
| chuden-2026-online-spec | オンライン制御（専用線オンライン蓄電所）の技術仕様（中部電力パワーグリッド） | https://powergrid.chuden.co.jp/resource/anteikyokyu/choseiryoku/jukyuchosei/cho_online/cho_online_06.pdf |
| occto-2025-gridcode22 | 第22回グリッドコード検討会 資料3（OCCTO。FRT要件見直し・RoCoF耐量） | https://www.occto.or.jp/assets/iinkai/gridcode/22/gridcode_22_03.pdf |
| mpmgmt-2026-frt | FRT要件の実務解説（MPマネジメント、太陽光・蓄電池PCS） | https://energy.mpmgmt.co.jp/blog/grid-interconnection-frt-voltage-frequency-pcs |
| rpr-report/（report.html・digest.html） | **本人の別調査の成果物**（系統連系規程のRPR＝逆電力継電器についての抜き書き・詳細レポート。今回の調査の一次資料ではなく、RPRの論点の補助参照として置く） | （本人の調査成果物。外部URLなし） |

## 論点ごとの原文ポインタ
- 論点1（電圧）: meti-2026-hinshitsu-gl.txt:512-532（適正値101±6V・202±20V、対策は進相無効電力制御・力率一定制御・出力制御）、tepco-2023-setsubi-sekkei.txt:391-395（自動電圧調整の対策一覧）
- 論点2（力率）: tepco-2026-renkei-yoken.txt:249-255（遅れ85%以上、やむを得ない場合80%まで）、同:744（PCS力率一定制御80%〜100%・1%刻み）、meti-2026-hinshitsu-gl.txt:483-491（逆変換装置は遅れ95%、蓄電池の充電時は進み力率も可）
- 論点3（高調波）: kansai-2022-renkei-yoken.txt:272（総合電流歪率5%以下・各次3%以下）、tepco-2026-renkei-yoken.txt:266（同、東電版）、tepco-2023-setsubi-sekkei.txt:127-132（流出電流の上限値の決め方）
- 論点4（単独運転防止）: tepco-2026-renkei-yoken.txt:569-587（受動＋能動の組合せ、整定値例は系統連系規程）、同:1371-1389（逆潮流なしはRPR＋周波数低下リレー、省略条件）、jet-2025-hogo-tebiki.txt:600-628（検出機能の仕様及び整定値）
- 論点5（FRT）: tepco-2026-renkei-yoken.txt:365-486（FRT要件表。蓄電池行は電圧低下継続時間0.3秒以下・復帰後1.0秒以内、RPR設置時は0.4秒以内の復帰でもよい）、jet-2025-hogo-tebiki.txt:574-577（FRT適用品のUFR標準値 47.5Hz/57.0Hz・2秒）、occto-2025-gridcode22.txt:125-157（RoCoF耐量等の見直し）
- 論点6（保護リレー整定・出力制御）: jet-2025-hogo-tebiki.txt:579-585（整定範囲例: OVR 110〜120%、UVR 80〜90%、OFR 50.5〜51.5Hz/60.6〜61.8Hz、UFR 47.5〜49.5Hz/57.0〜59.4Hz、時限0.5〜2秒）、chuden-2023-seigyo-spec.txt:750-776（出力制御: 1%単位、変化時間5〜10分、偏差+5%以内）、chuden-2026-online-spec.txt（専用線オンライン蓄電所への需給制御指令）

## 届かなかったもの
- JEAC 9701 系統連系規程の本体（有料書籍のため全文は未取得。無料で引ける範囲はJESC追補版・JET認証の手引き・各社の系統連系技術要件で代替）
- 沖縄電力の系統連系技術要件（低圧版。403で取得できず）
- 九州電力送配電の保護リレー整定値一覧表 記載例（404で取得できず）
