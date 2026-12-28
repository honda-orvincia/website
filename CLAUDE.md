# orvincia.com 運用規約(honda-orvincia/website)

株式会社ORVINCIAコーポレートサイト。GitHub Pagesで https://orvincia.com/ に公開(mainへのpushで自動デプロイ、反映まで1〜2分)。

## 構成

```
index.html            トップ(会社概要・代表・問い合わせフォーム)
fc-package/           FC本部構築パッケージLP
fc-support/           FC本部運営支援LP
fc-lp/                FC加盟店募集LP制作（部品は fc-lp.css）。sample/ は架空の見本LP（noindex）
guide/                SEO記事セクション(一覧+記事)
guide/guide.css       ガイド共通CSS(本体のデザイントークンに準拠)
_templates/article.html  記事テンプレート
sitemap.xml           サイトマップ(手動管理)
google0d6eb41e0796d6d4.html  Search Console確認ファイル — 絶対に削除しない
CNAME                 orvincia.com — 削除しない
```

- SEO戦略の全体像: `~/Desktop/orvincia-fc-service/docs/seo-organic-strategy_20260805.md`
- 事業前提・表現制約の詳細: `~/Desktop/orvincia-fc-service/CLAUDE.md`

## 記事公開の手順(この順番で必ず全部やる)

1. `_templates/article.html` をコピーして `guide/<slug>/index.html` を作成し、プレースホルダを置換
2. 本文を書く。**必ず `.field-note`(現場からのメモ=本多さんの一次情報)を1つ以上入れる**。一次情報ブロックは本多さんの実体験の提供を受けてから書く — 創作は禁止
3. FAQを含む記事はFAQPage構造化データを追加
4. `guide/index.html` の `ARTICLE_LIST:START〜END` に記事カードを追加(新しい記事が上)。**初回記事の公開時のみ**: 同ファイルの `<meta name="robots" content="noindex">` を削除し、guide一覧をsitemap.xmlに追加し、トップ(index.html)のnav-linksに `<a href="/guide/">FC本部構築ガイド</a>` を追加する
5. 公開済み記事の `RELATED:START〜END` に相互リンクを設定(関連2〜3本)
6. `sitemap.xml` に記事URLを追加(`<lastmod>` は公開日)
7. commit(日本語1行でOK)→ push → 1〜2分待って本番URLをcurlで200確認
8. Search ConsoleのURL検査でインデックス登録をリクエスト(ブラウザ操作)

## 表現の制約(違反したら公開前に直す)

- ❌「現役で自分のFC本部を運営」「直営店を自分で回している」— 事実でない。本人が運営するのは**店舗**(店舗オーナーとして)。FC本部の現場は**支援先**での実働
- 支援先の名称は出さない。業種表現のみ(例: リラクゼーション業態の多店舗チェーン)
- 景表法: No.1表記・「必ず儲かる」等の断定・根拠のない実績数字は禁止。数字は事実のみ
- 記事はですます調。煽りタイトル(「〜はやめろ」等)は使わない。誠実さがブランド

## デザイン（2026-12-24 全面刷新）

- 共通CSSは `site2.css`（トップ・fc-package・fc-support）。ガイドは `guide/guide.css` が `site2.css` を @import して記事用の部品を足す。**各ページに <style> や style 属性を書かない**
- 方向：ふつうの、ちゃんとした会社のサイト。白・ごく薄いグレー（`--alt`）・紺の文字（`--ink`）。黄色（`--mark`）は「相談」ボタンと蛍光ペン（`.marker`）が中心
- 文字：Noto Sans JP の 400／500／700 だけ。900 は使わない。ロゴだけ Noto Serif
- 並べ方：カードを並べず、表とリストで見せる（`.spec` `.pkg` `.flow` `.price-table` `.faq`）。見せるのは実際に作った画面だけで、作り物の絵は置かない
- 使わないもの：グラデーション、ぼかし、金の文字、傾けた帯、リボン、ずらした影、見出しの上の小さなラベル、01〜05の飾り番号、スクロールで浮き出る動き
- ヘッダー/フッターの markup は、トップ以外のページで同一。変えるときは全ページ同時に
- 写真：他社ブランドの写真は使わない。代表写真が届いたら `#rep` に入れる
- `works/`（制作実績）は `works.css` が `site2.css` を @import して部品を足す。連絡先・相談ボタン・トップや運営メディアへのリンクは**意図的に置いていない**（ココナラから見せるページのため）。載せるのはFC本部を作りたい人に効くものだけ。架空の店で作ったものは「見本」と書く
- `fc-lp/sample/` `fc-lp/sample-omusubi/` `fc-lp/sample-kaitori/` は架空ブランドの見本（`sample-*` は `~/Desktop/orvincia-fc-service/delivery/lp-kata/` の `build.py` が書き出す。直すのは lp-kata 側）。デザインの決まりの例外で、中に自前の <style> を持つ。「見本・架空」の表示と noindex を外さない。制作実績からも開くので、中に連絡先や他ページへのリンクを置かない
- `site.css` は旧デザイン。いまどのページからも読んでいない

## デザイン（旧）

- 色: ネイビー #023a91 / ゴールド #cb9a08 / アイボリー #fcfaf2。見出しはNoto Serif JP
- ガイド配下は `/guide/guide.css` を使う。記事ごとのインラインCSSは書かない

## 検索・AI向けの対策（2026-12-24 追加）
- 構造化データは手で書かない。FAQ・記事・料金・制作実績を直したら `python3 _tools/build_schema.py` を実行する。FAQは画面の `<details>` から自動で取る。料金はスクリプトの `offer()` の数字も直す
- 画面に出ていない内容を構造化データに入れない。FAQのQ&Aは必ず画面にも出す
- 記事を直したら「更新」の日付と `sitemap.xml` の lastmod を直す。ページを足したら sitemap とスクリプトの一覧に足す
- `robots.txt` は検索・AIの巡回をすべて許可。`logo.png` と `og-image.png` は構造化データと共有画像で使うので消さない
- `llms.txt` は置いていない（Googleは、AI検索に出るために不要と明記している）
- 制作実績のポータルは、ブランド名・店名・URL・画面の写しを載せない
