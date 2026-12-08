# Claude 向けの作業規則

QC Workbench のサイトのルート（`https://kotaooka.github.io/`）。ポータルは `kotaooka/qc-workbench`、各ツールは別のリポジトリ。

## 作業の規則
- 作業の進め方・確かめ方・Issue・コミットの規則は app-dev-workflow スキルに従う。ここにはこのリポジトリ固有のことだけを書く。
- コミットの作者・コミッタは `kotaooka <115392256+kotaooka@users.noreply.github.com>`。コミット前にこのリポジトリで次を実行する。
  ```
  git config user.name "kotaooka"
  git config user.email "115392256+kotaooka@users.noreply.github.com"
  ```

## 消してはいけないファイル
- `googlede6a9549483e5636.html` は Google Search Console の所有権確認ファイル。消すと所有権が外れる。

## サイトマップ
- ページの一覧は `pages.json`。ツールを足した・更新したら、`path`・`lastmod`（更新日）・`en`（英語版 `<path>en/` があるか）を直し、`python tools/make_sitemap.py` で `sitemap.xml` を作り直す。
- `en` が true のページは、日本語版と英語版の両方を、hreflang（ja・en・x-default＝日本語版）で結んで書き出す。

## push する前に
```
python tools/make_sitemap.py --check
python scripts/check-leaks.py .
```
