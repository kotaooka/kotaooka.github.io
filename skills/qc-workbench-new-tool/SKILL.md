---
name: qc-workbench-new-tool
description: QC Workbench（kotaooka.github.io/qc-workbench）に載せる Web ツールを作る・直すときに使う。進め方は app-dev-workflow に従い、見た目と言葉づかいは QC Workbench の DESIGN.md にそろえ、作ったツールはポータルに載せる。
---

# QC Workbench のツール

進め方は app-dev-workflow に従う。見た目と言葉づかいは、kotaooka/qc-workbench の `DESIGN.md` が決めている部分をそのまま使い、app-dev-workflow の決まりより優先する。値はこのファイルに写さず、作業のたびに DESIGN.md を読む（DESIGN.md が直されても食い違わないように）。

## DESIGN.md で決まっていること（選び直さない）

- **色**（1 章）：基本色・判定色・系列色、ダークモードの書き方、`theme-color` と manifest、表示切替の保存キー `qc-workbench-theme`（1.5）。表に無い意味の色が要るときだけツールの中で足し、DESIGN.md の 1.4 に書き足す
- **字体**（2 章）：画面の文字と数値の字体は決まっている。書体の候補は出さない
- **言葉づかい**（3 章）：ツール名とリポジトリ名、画面の文言、和文と英数字の間、`<title>` と `og:title`、データの扱いの書き方、README の構成（3.7）。app-dev-workflow の文言・README の決まりと違うところは DESIGN.md に従う
- **フッター**（4 章）：決まった 3 つの項目だけを置く。リポジトリへのリンクはフッターの「GitHub」で満たす。画面に版番号は出さない（app-dev-workflow の既定の「バージョン情報とリンク」より優先。版番号はリポジトリの版番号のファイルとリリースで管理する）。新しいリポジトリには `.github/FUNDING.yml` を置く
- **配置**（5 章）：左上の `QC Workbench › ツール名`（3.1）、スマホ幅でも主な結果がスクロールせずに見えること、表示切替

## リポジトリの形（選び直さない）

- ルートの `index.html` と `js/` を、ビルドせずにそのまま GitHub Pages で公開する。アイコンは `icons/`、`sw.js`・`manifest.webmanifest`・`og.png` はルートに置く
- 「解説」タブがあるツールは、原稿を `docs/explanation.md` に書き、`tools/build.py` で `index.html` に埋め込む
- 例外：ページを 1 つのファイルにまとめる必要があるもの（Android アプリに同梱する 2 つのドリル、計算エンジンを Web Worker にも渡す `stackup-calc`）だけは、`src/` から `tools/build.py` で `docs/index.html` を作り、`docs/` を公開する
- README のスクリーンショットは `docs/screenshots/`、開発メモは `docs/development.md`、画像やスクリーンショットを作るスクリプトは `tools/` に置く
- 開発メモの見出しは「ファイル構成／更新して公開するとき／テスト／実装のメモ／ツールの使い方／コードの根拠（規格・資料）」の順にし、無い節は省く。箇条書きは常体、文章は「です・ます」で書く
- README の構成は DESIGN.md の 3.7 に従う

## app-dev-workflow の手順の読み替え

- **表現の強さ**：聞かない。既存のツール（例：`cpk-calc`）の画面を開いて、同じ程度の飾りと密度にそろえる。画面の目的は「操作する」（design.md の 11 章）
- **デザイン案**：色と字体はどの案も同じ。案どうしで変えるのは、配置（入力と結果の並べ方、主な結果の見せ方）と見せ場だけにする。書体の見本は添えない
- **アイコン・og 画像**：地の色は DESIGN.md 1.5 のとおり。案どうしで変えるのは図柄だけ
- **外部への送信**：README の書き方は DESIGN.md 3.6 と 2 章（Google Fonts の一文）に従う

## ツールを公開したら

新しいツールは、公開したら QC Workbench のポータルに載せる。手順は qc-workbench の `CLAUDE.md` の「新しいツールを載せるとき」（`index.html` の `tools` と図、description、`sitemap.xml`）。ポータルの文言は DESIGN.md 3.2、図は 5 章。ツールとは別のリポジトリなので、作業用ブランチと PR も別に作り、リリース前の確認でユーザーの OK をもらってからマージする。
