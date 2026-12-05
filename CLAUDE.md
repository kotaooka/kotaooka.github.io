# Claude 向けの作業規則

<!-- common-rules:begin kotaooka/kotaooka.github.io の rules/common.md から tools/sync_rules.py で同期する。この区画は直接直さない -->
## 共通の規則
- 返答は日本語。コード内コメントは書かない。
- 頼まれていない機能・画面要素・変更は足さない。範囲外の変更が必要なら、先に理由を添えて確認する。
- 作業中に依頼の範囲外の問題・改善点を見つけたら、直さずに Issue に起票して報告する。ラベルはリポジトリにあるもの（不具合・改善など）から選ぶ。`.github/ISSUE_TEMPLATE/` があれば、本文はその欄（現象・期待する動き・根拠・完了の条件など）に沿って書く。
- テストを通すために期待値・許容差を緩めたり、テストを消したり飛ばしたりしない。合わないときは原因を調べ、直せなければ報告する。
- Issue の「完了の条件」を満たしたことを確かめてから閉じる。満たせない点が残れば、Issue にコメントで書いて開いたままにする。
- コミットの作者・コミッタは `kotaooka <115392256+kotaooka@users.noreply.github.com>`。コミット前にこのリポジトリで次を実行する。
  ```
  git config user.name "kotaooka"
  git config user.email "115392256+kotaooka@users.noreply.github.com"
  ```
- Issue を直すコミットには `Fixes #番号` を付ける。1 つのコミットに複数の Issue の修正を混ぜない。
<!-- common-rules:end -->

## 消してはいけないファイル
- `googlede6a9549483e5636.html` は Google Search Console の所有権確認ファイル。消すと所有権が外れる。

## 新しいツールを載せるとき
- `index.html` の `tools` 配列に 1 件足し（`section`・`fig`・`name`・`desc`・`std`・`open`・`repo`）、`figs` に図を足す。文言は `DESIGN.md` 3.2、図は 5 章。
- `<meta name="description">` と `og:description` の列挙にツールを足し、`sitemap.xml` に url を足して `lastmod` を更新する。

## 自動で作るもの
- `README.md` のツール表は、`index.html` の `tools` 配列から `tools/make_readme.py` が作る（main への push で `.github/workflows/readme.yml` が動く）。表は手で直さず、`index.html` を直す。

## 見た目と言葉づかい
- 色・字体・文言の規則は `DESIGN.md` にある。このサイトと各ツールの色や文言を変えるときは、先に `DESIGN.md` を読んで合わせる。
- 規則そのものを変えるときは、`DESIGN.md` を直してから全ツールに反映する。

## 共通の規則を変えるとき
- 自作のリポジトリの CLAUDE.md にある「共通の規則」の区画は、`rules/common.md` が原本。区画を直接直さず、`rules/common.md` を直してから `python tools/sync_rules.py <リポジトリのフォルダ>...` で各リポジトリに書き込み、それぞれコミットする。`--check` を付けると書き換えずにずれだけを調べる。
- 区画は `<!-- common-rules:begin ... -->` と `<!-- common-rules:end -->` の印で囲む。印の無い CLAUDE.md は飛ばす。新しいリポジトリの CLAUDE.md には、この 2 つの印を入れてから同期する。
