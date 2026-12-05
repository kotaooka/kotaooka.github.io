---
name: qc-workbench-new-tool
description: QC Workbench（kotaooka.github.io/qc-workbench）に載せる Web ツールを作る・直すときに使う。進め方は app-dev-workflow に従い、見た目・言葉づかい・README・リポジトリの形は QC Workbench の DESIGN.md にそろえ、作ったツールはポータルに載せる。
---

# QC Workbench のツール

進め方は app-dev-workflow に従う。見た目と言葉づかいは、kotaooka/qc-workbench の `DESIGN.md` が決めている部分をそのまま使い、app-dev-workflow の決まりより優先する。値はこのファイルに写さず、作業のたびに DESIGN.md を読む（DESIGN.md が直されても食い違わないように）。

## DESIGN.md で決まっていること（選び直さない）

- **色**（1 章）：基本色・判定色・系列色、ダークモードの書き方、`theme-color` と manifest、表示切替の保存キー `qc-workbench-theme`（1.5）。表に無い意味の色が要るときだけツールの中で足し、DESIGN.md の 1.4 に書き足す
- **字体**（2 章）：画面の文字と数値の字体は決まっている。書体の候補は出さない
- **言葉づかい**（3 章）：ツール名とリポジトリ名、画面の文言、和文と英数字の間、`<title>` と `og:title`、データの扱いの書き方。app-dev-workflow の文言の決まりと違うところは DESIGN.md に従う
- **README**（3.7）：`##` の見出しは「できること／計算の定義／使うときの注意／計算の検証／開発者向け／ライセンス」の 6 つだけ。app-dev-workflow の README の決まりより優先する
- **フッター**（4 章）：決まった項目だけを置く。リポジトリへのリンクはフッターの「GitHub」で満たす。画面に版番号は出さない（app-dev-workflow の既定の「バージョン情報とリンク」より優先。版番号はリポジトリの版番号のファイルとリリースで管理する）。新しいリポジトリには `.github/FUNDING.yml` を置く
- **配置**（5 章）：左上の `QC Workbench › ツール名`（3.1）、本文の最大幅、スマホ幅でも主な結果がスクロールせずに見えること、表示切替

## リポジトリの形

ルートの `index.html` と `js/` をビルドせずに公開する。スクリーンショットは `docs/screenshots/`、開発メモは `docs/development.md`。ページを 1 ファイルにまとめる必要があるもの（Android に同梱するドリル、エンジンを Web Worker に渡す stackup-calc）だけ、`src/` から `tools/build.py` で `docs/index.html` を作って `docs/` を公開する。

## push の前の確認

QC Workbench のツール（計算ツール・2 つのドリル）では、push の前に `references/verify.md` の手順を必ず行う。そのリポジトリの `CLAUDE.md` の「push する前に」のコマンドに加え、sw.js の更新漏れ・README の記載・スクリーンショットと og 画像を確かめ、計算や規格の表・期待値を変えたときは `references/standard-checker.md` を別のエージェントに渡して照合させる。各リポジトリに確認の手順や照合役の写しを置かない。

## スクリーンショットと og 画像

`docs/screenshots/` は `tools/screenshots.py`、og 画像は `tools/make_og.py` で作る（手で作らない）。スクリプトの共通部分・用意するもの・撮り直す時機は `references/images.md`。Python は 3.11 以上を使う。

## app-dev-workflow の手順の読み替え

- **表現の強さ**：聞かない。既存のツール（例：`cpk-calc`）の画面を開いて、同じ程度の飾りと密度にそろえる。画面の目的は「操作する」（app-dev-workflow の design.md の 11 章）
- **デザイン案**：色と字体はどの案も同じ。案どうしで変えるのは、配置（入力と結果の並べ方、主な結果の見せ方）と見せ場だけにする。書体の見本は添えない
- **アイコン・og 画像**：地の色は DESIGN.md 1.5 のとおり。案どうしで変えるのは図柄だけ
- **外部への送信**：README の書き方は DESIGN.md 3.6 と 2 章（Google Fonts の一文）に従う

## ツールを公開したら

新しいツールは、公開したら QC Workbench のポータルに載せる。手順は kotaooka/qc-workbench の `CLAUDE.md` の「新しいツールを載せるとき」。ポータルの文言は DESIGN.md 3.2、図は 5 章。ツールとは別のリポジトリなので、作業用ブランチと PR も別に作り、リリース前の確認でユーザーの OK をもらってからマージする。
