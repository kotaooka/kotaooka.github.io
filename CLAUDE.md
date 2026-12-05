# Claude 向けの作業規則

## 作業の規則
- 作業の進め方・確かめ方・Issue・コミットの規則は app-dev-workflow スキルに従う。ここにはこのリポジトリ固有のことだけを書く。
- コミットの作者・コミッタは `kotaooka <115392256+kotaooka@users.noreply.github.com>`。コミット前にこのリポジトリで次を実行する。
  ```
  git config user.name "kotaooka"
  git config user.email "115392256+kotaooka@users.noreply.github.com"
  ```

## 消してはいけないファイル
- `googlede6a9549483e5636.html` は Google Search Console の所有権確認ファイル。消すと所有権が外れる。

## 新しいツールを載せるとき
- `index.html` の `tools` 配列に 1 件足し（`section`・`fig`・`name`・`desc`・`std`・`open`・`repo`）、`figs` に図を足す。文言は `DESIGN.md` 3.2、図は 5 章。
- `<meta name="description">` と `og:description` の列挙にツールを足し、`sitemap.xml` に url を足して `lastmod` を更新する。

## 自動で作るもの
- `README.md` のツール表は、`index.html` の `tools` 配列から `tools/make_readme.py` が作る（main への push で `.github/workflows/readme.yml` が動く）。表は手で直さず、`index.html` を直す。

## qc-workbench-new-tool スキル
- 元のファイルは `skill/qc-workbench-new-tool/`（SKILL.md と references/）。claude.ai に登録しているスキルはここから作る。登録済みのものを直接直さない。
- 直したら `bash tools/build_skill.sh` で `dist/qc-workbench-new-tool.skill`（git の管理外）を作り、ユーザーに claude.ai のスキルの画面で差し替えてもらう。
- 各ツールのリポジトリに、このスキルの中身（確認の手順・照合役）の写しを置かない。

## 見た目と言葉づかい
- 色・字体・文言の規則は `DESIGN.md` にある。このサイトと各ツールの色や文言を変えるときは、先に `DESIGN.md` を読んで合わせる。
- 規則そのものを変えるときは、`DESIGN.md` を直してから全ツールに反映する。
