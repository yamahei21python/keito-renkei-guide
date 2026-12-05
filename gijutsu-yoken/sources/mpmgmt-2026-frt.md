[RE](https://energy.mpmgmt.co.jp/)
[RE ENERGY BUSINESS NAVI再エネビジネスナビ](https://energy.mpmgmt.co.jp/)[運営：マッサパワーマネジメント株式会社 ↗](https://mpmgmt.co.jp/)

サイト内検索
検索

太陽光・蓄電池・PPA・補助金から探す

エネルギーの課題に、現場の答えを。

太陽光

蓄電池

電力市場

補助金

[記事一覧](https://energy.mpmgmt.co.jp/blog)[無料相談](https://energy.mpmgmt.co.jp/#consultation)

[TOP](https://energy.mpmgmt.co.jp/)/[記事一覧](https://energy.mpmgmt.co.jp/blog)/[自家消費太陽光](https://energy.mpmgmt.co.jp/category/solar)

GUIDE[自家消費太陽光](https://energy.mpmgmt.co.jp/category/solar)公開 2026/10/13 ・ 更新 2026/11/21 ・ 10分

# FRT要件とは？太陽光・蓄電池PCSの電圧低下・周波数変動時の確認点

系統連系のFRT（事故時運転継続）要件について、電圧低下・周波数変動時のPCS動作、保護リレー整定、接続検討資料、改修・交換時の確認点を解説します。

執筆・編集：[再エネビジネスナビ編集部](https://energy.mpmgmt.co.jp/about)最終確認日：2026年10月13日

FIELD

NOTE自家消費太陽光

この記事のテーマ
自家消費太陽光

目次
1. GFMの採用とFRTへの適合は別に確認する2. 先に結論｜FRTは『事故でも切れない』ではなく、指定範囲で系統を支える要件3. 電圧低下時は残電圧と継続時間を適用資料で照合する4. 周波数変動は運転範囲と保護リレー整定を別に見る5. 接続検討申込ではPCS型式とFRT適用の有無を明記する6. PCS交換・蓄電池増設では既設の適用世代を引き継げるとは限らない7. 受入時は設定値表・試験成績書・現地設定を一致させる8. よくある質問
記事の内容について相談する →

FRT（Fault Ride Through）は、系統事故による短時間の電圧低下や周波数変動が起きても、対象となる発電設備・蓄電設備が直ちに解列せず、定められた条件で運転を継続するための要件です。設備全体を無条件に運転し続ける意味ではなく、連系電圧、電源種別、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の型式、連系時期、一般送配電事業者の技術要件によって適用条件が変わります。[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)交換や蓄電池増設では、カタログの『FRT対応』表示だけで済ませず、適用要件、保護リレー整定、解列箇所、試験資料を一組で確認します。

01

## GFMの採用とFRTへの適合は別に確認する

[グリッドフォーミング](https://energy.mpmgmt.co.jp/blog/grid-forming-gfm-gfl-inverter-battery-specification)は、インバータが自ら電圧を形成する制御方式です。[GFM](https://energy.mpmgmt.co.jp/blog/grid-forming-gfm-gfl-inverter-battery-specification)という呼称だけでFRTへの適合や停電時の給電を判断せず、事故時の電流制限、保護協調、機器・設定の試験結果を確認します。電力中央研究所の解説も事故時運転継続の課題を挙げています。2026年11月21日追記。

02

## 先に結論｜FRTは『事故でも切れない』ではなく、指定範囲で系統を支える要件

電力系統で事故が起きると、事故点から離れた場所でも電圧低下や周波数変動が生じます。多数の太陽光・蓄電池が同時に停止すると、需給バランスや電圧がさらに崩れるため、対象設備には一定範囲で運転を継続する性能が求められます。これがFRT要件です。

一方、設備内部の事故、[単独運転](https://energy.mpmgmt.co.jp/blog/solar-pcs-islanding-passive-active-detection)、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の保護範囲を超える異常まで運転継続させるものではありません。『継続すべき事象』と『速やかに解列すべき事象』を分け、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)内蔵保護と外部の[OVR](https://energy.mpmgmt.co.jp/blog/high-voltage-ovr-uvr-relay-difference-settings)・[UVR](https://energy.mpmgmt.co.jp/blog/high-voltage-ovr-uvr-relay-difference-settings)・OFR・UFR・[OVGR](https://energy.mpmgmt.co.jp/blog/gr-dgr-ovgr-ground-fault-relay-difference)・RPR、[遮断器](https://energy.mpmgmt.co.jp/blog/circuit-breaker-load-switch-disconnector-difference)の整定を協調させます。

FRT確認で分ける四つの要素
確認対象主な資料確認すること

適用要件連系エリアの系統連系技術要件電圧・周波数・電源種別・連系時期

[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)性能仕様書・FRT適合資料電圧低下時の継続、復帰、出力応答

外部保護[単線結線図](https://energy.mpmgmt.co.jp/blog/single-line-diagram-high-voltage-solar-battery)・整定表検出値、時限、解列箇所、[再閉路](https://energy.mpmgmt.co.jp/blog/solar-transfer-trip-automatic-reclosing-coordination)との協調

現地確認試験要領書・成績書設定値、警報・遮断、復旧、記録

03

## 電圧低下時は残電圧と継続時間を適用資料で照合する

FRTの電圧要件は、事故中の残電圧と継続時間、事故除去後の電圧復帰を組み合わせて示されます。数値は設備区分や適用時期で異なるため、古い設計例や別電圧階級の図を流用せず、連系する一般送配電事業者が現在公開している技術要件と、採用[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の適合資料を照合します。

[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)が電圧低下を検出したとき、ゲートブロックしてから運転へ復帰する方式、出力を抑えながら継続する方式など、内部動作は型式で異なります。FRT対応の有無だけでなく、対応する電圧・時間領域、復帰時間、無効電力・力率制御、事故時電流制限をメーカーへ確認します。

04

## 周波数変動は運転範囲と保護リレー整定を別に見る

東京電力パワーグリッドが公開する高圧発電者向け要件では、連続運転可能周波数、運転可能周波数、周波数低下時の運転継続時間を分けて示しています。また、FRT適用設備の周波数低下リレー整定は、[自動再閉路](https://energy.mpmgmt.co.jp/blog/solar-transfer-trip-automatic-reclosing-coordination)との協調を考慮する考え方が示されています。数値は連系エリアと設備条件により確認が必要です。

[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の運転可能範囲が広くても、外付けUFR・OFRの整定が狭ければ先に解列します。逆に、保護リレーだけを遅くすればよいわけではありません。系統事故、[単独運転](https://energy.mpmgmt.co.jp/blog/solar-pcs-islanding-passive-active-detection)、構内事故の保護目的を分け、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)設定値と外部リレーの検出値・時限を一つの整定表で確認します。

05

## 接続検討申込ではPCS型式とFRT適用の有無を明記する

OCCTOの高圧[接続検討](https://energy.mpmgmt.co.jp/blog/grid-connection-construction-cost-payment-timeline)申込書の記載例は、逆変換装置について、運転可能電圧・周波数、周波数低下時の継続時間、系統並解列箇所、事故時運転継続要件の適用有無などを記載する構成です。太陽光と蓄電池を併設する場合、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)が同一か別系統か、各[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の定格と制御範囲を分けます。

型式未定のまま代表値で[接続検討](https://energy.mpmgmt.co.jp/blog/grid-connection-construction-cost-payment-timeline)を進めた場合、機器決定時に仕様差が出ることがあります。見積段階から候補[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)のFRT適合資料、連系保護機能一覧、[単線結線図](https://energy.mpmgmt.co.jp/blog/single-line-diagram-high-voltage-solar-battery)、設定可能範囲を集め、申込値と発注仕様を照合するゲートを工程へ入れます。

06

## PCS交換・蓄電池増設では既設の適用世代を引き継げるとは限らない

既設[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)が故障して同容量へ交換する場合でも、旧型と新型でFRT性能、内蔵保護、[出力制御](https://energy.mpmgmt.co.jp/blog/renewable-output-curtailment-priority-online-control)通信、整定可能範囲が同じとは限りません。認定・連系契約上の変更手続き、一般送配電事業者への届出や協議、[保安規程](https://energy.mpmgmt.co.jp/blog/electrical-safety-rules-hoan-kitei-factory-basics)・[単線結線図](https://energy.mpmgmt.co.jp/blog/single-line-diagram-high-voltage-solar-battery)の更新要否を事前に確認します。

太陽光へ蓄電池を追加すると、充放電による潮流方向、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)台数、合成出力、[逆潮流](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-reverse-power-relay)条件、解列箇所が変わります。FRT対応機器を選ぶだけでなく、停電・事故時に各[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)がどの順序で停止・復帰するか、[EMS](https://energy.mpmgmt.co.jp/blog/ems-bems-fems-hems-basics)通信断や[出力制御](https://energy.mpmgmt.co.jp/blog/renewable-output-curtailment-priority-online-control)中の動作まで含めたシーケンスを確認します。

07

## 受入時は設定値表・試験成績書・現地設定を一致させる

現地で系統事故そのものを再現できない場合もあるため、メーカーの型式試験・適合資料と、現地で確認できる設定値・[保護連動試験](https://energy.mpmgmt.co.jp/blog/high-voltage-protective-relay-testing-single-interlock)を分けます。[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)パラメータ一覧、外部リレー整定表、[遮断器](https://energy.mpmgmt.co.jp/blog/circuit-breaker-load-switch-disconnector-difference)のトリップ先、遠隔監視の警報、復帰条件を記録し、提出図書と実機表示を照合します。

運転開始後にファームウェア、設定値、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)、保護リレーを変更したときは、変更理由、旧値・新値、承認者、試験結果を残します。FRT要件と[出力制御](https://energy.mpmgmt.co.jp/blog/renewable-output-curtailment-priority-online-control)、力率制御、[単独運転防止](https://energy.mpmgmt.co.jp/blog/solar-pcs-islanding-passive-active-detection)の設定が相互に影響することがあるため、一項目だけを単独で変更しません。

✓
連系エリア・電圧・電源種別・連系時期

✓
[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)メーカー・型式・FRT適合資料

✓
内蔵保護と外部リレーの整定表

✓
系統並解列箇所と遮断シーケンス

✓
設定変更履歴・試験成績書・現地画面の記録

08

## よくある質問

Q.[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)に『FRT対応』とあれば、そのまま接続できますか？

A.いいえ。対応する要件の世代・電圧階級・電源種別、外部保護との整合、一般送配電事業者の技術要件を確認します。

Q.FRT対象なら停電中も工場へ給電できますか？

A.いいえ。FRTは系統事故時の運転継続要件で、[自立運転](https://energy.mpmgmt.co.jp/blog/solar-battery-island-operation-backup-load)やBCP給電とは別です。停電時給電には解列、切替盤、重要負荷、接地・保護、[ブラックスタート](https://energy.mpmgmt.co.jp/blog/battery-black-start-auxiliary-power-restoration)など別の設計が必要です。

Q.既設[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)を同容量で交換するだけなら再協議は不要ですか？

A.容量が同じでも型式、保護機能、FRT性能、通信、認定・連系条件が変わる場合があります。発注前に[電気主任技術者](https://energy.mpmgmt.co.jp/blog/electrical-chief-engineer-selection-outsourcing-factory)と一般送配電事業者へ確認します。

Q.FRTの数値は全国共通ですか？

A.基本的な考え方は共通していても、連系エリア、電圧階級、設備区分、適用時期で確認すべき資料と条件が変わります。最新の公開要件を優先してください。

POINT

## この記事のまとめ

FRTは、系統事故時に対象設備が指定された電圧・周波数条件で運転を継続し、系統の安定を損なわないための要件です。[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)の対応表示だけで判断せず、連系エリアの最新技術要件、[PCS](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)適合資料、外部保護リレー整定、解列箇所、試験・設定記録を一組で確認してください。

PROJECT CONSULTATION

## 太陽光発電の計画について相談する

電力データ、屋根・土地、受変電設備などを確認し、設備容量と工事条件を整理します。計画に合わせて、設計から施工まで対応します。
資料がすべて揃っていなくても、現在分かる範囲からご相談いただけます。
相談窓口：マッサパワーマネジメント株式会社。[運営者情報・編集方針を確認する](https://energy.mpmgmt.co.jp/about)

[確認事項を整理する3分診断](https://energy.mpmgmt.co.jp/diagnosis)の回答は、この相談フォームに引き継げます。

REFERENCES

## 参考にした一次情報

[電力中央研究所「インバータ電源の系統安定化とGFM」↗](https://criepi.denken.or.jp/press/journal/denkizemi/2023/230329.html)

[電力広域的運営推進機関（OCCTO）「系統アクセス手続きで用いる様式集」↗](https://www.occto.or.jp/institution/access/kentou/youshiki.html)

[電力広域的運営推進機関（OCCTO）「記載例（太陽光・系統用蓄電池・蓄電池併設）」↗](https://www.occto.or.jp/access/kentou/files/AK1T_kisairei_taiyoukou_20240410.pdf)

[東京電力パワーグリッド株式会社「系統連系技術要件」↗](https://www.tepco.co.jp/pg/consignment/notification/pdf/keitou_renkei20250131.pdf)

[東京電力パワーグリッド株式会社「送配電系統利用に関するルール」↗](https://www.tepco.co.jp/pg/consignment/rule-tr-dis/)

NEXT STEP

## 次の判断に役立つ記事

[GFMとGFLの違い・仕様確認→](https://energy.mpmgmt.co.jp/blog/grid-forming-gfm-gfl-inverter-battery-specification)

[高圧太陽光の系統連系申込に必要な資料→](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-grid-interconnection-documents)

[高圧自家消費太陽光の逆潮流と連系保護→](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-reverse-power-relay)

[PCSとは？太陽光用・蓄電池用の違い→](https://energy.mpmgmt.co.jp/blog/pcs-power-conditioning-system-solar-battery-basics)

[太陽光増設時の保安規程・変更届→](https://energy.mpmgmt.co.jp/blog/solar-addition-security-regulation-notification)

RE:ENERGY LETTER

## 新しい記事と実務資料を、まとめて受け取れます。

工場・倉庫・公共施設の担当者向けに、設備投資の判断に役立つ記事や資料を週1回程度お送りします。情報収集の段階でもお使いいただけます。

[配信内容を見て登録する →](https://energy.mpmgmt.co.jp/newsletter)

本記事は各社・公的機関が公表した情報をもとに、一般的な検討ポイントを独自に整理・解説したものです。掲載組織との提携・推奨関係を示すものではなく、個別案件の設計・法令判断を代替しません。設備条件や最新制度は案件ごとにご確認ください。

本記事の文章・図表・構成の著作権は運営者に帰属します。無断転載・複製・再配布はできません。引用や利用については[コンテンツ利用条件](https://energy.mpmgmt.co.jp/content-policy)をご確認ください。

RELATED ARTICLES

## あわせて読みたい

蓄電池2026/11/21

### [グリッドフォーミング（GFM）とは？GFLとの違いと蓄電池PCSの仕様確認](https://energy.mpmgmt.co.jp/blog/grid-forming-gfm-gfl-inverter-battery-specification)
[READ ↗](https://energy.mpmgmt.co.jp/blog/grid-forming-gfm-gfl-inverter-battery-specification)
自家消費太陽光2026/10/06

### [高圧太陽光の系統連系に必要な書類｜申込前のチェックリスト](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-grid-interconnection-documents)
[READ ↗](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-grid-interconnection-documents)
自家消費太陽光2026/09/28

### [高圧自家消費太陽光の逆潮流あり・なしの違い｜RPR・OVGR・連系保護を整理](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-reverse-power-relay)
[READ ↗](https://energy.mpmgmt.co.jp/blog/high-voltage-solar-reverse-power-relay)

[RE](https://energy.mpmgmt.co.jp/)
[RE ENERGY BUSINESS NAVI再エネビジネスナビ](https://energy.mpmgmt.co.jp/)[by MASSA POWER MANAGEMENT ↗](https://mpmgmt.co.jp/)

[エネルギーの課題に、現場の答えを。 ↗](https://mpmgmt.co.jp/)

再エネの情報収集から、比較・設備導入まで。

[知る再エネ記事を読むニュース・実務解説](https://energy.mpmgmt.co.jp/blog)[比べるPPA比較ナビ単価・契約条件を比較](https://ppa.mpmgmt.co.jp)[更新するキュービクル更新ナビ更新範囲・停電条件を相談](https://cubicle.mpmgmt.co.jp/?utm_source=energy&utm_medium=referral&utm_campaign=cubicle-renewal&utm_content=footer#consultation)[導入する設備導入のご相談設計から施工まで](https://energy.mpmgmt.co.jp/#consultation)

[資料ダウンロード](https://energy.mpmgmt.co.jp/downloads)[メルマガ](https://energy.mpmgmt.co.jp/newsletter)[運営者・編集方針](https://energy.mpmgmt.co.jp/about)[RSS](https://energy.mpmgmt.co.jp/feed.xml)[コンテンツ利用条件](https://energy.mpmgmt.co.jp/content-policy)[プライバシーポリシー](https://energy.mpmgmt.co.jp/privacy)

© 2026 マッサパワーマネジメント株式会社本サイトの文章・図表・資料の無断転載、複製、再配布を禁じます。[コンテンツ利用条件](https://energy.mpmgmt.co.jp/content-policy)
