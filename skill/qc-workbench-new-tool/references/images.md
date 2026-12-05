# スクリーンショットと og 画像

計算ツールの README のスクリーンショット（`docs/screenshots/`）と SNS 共有用の og 画像は、どのツールも同じ形のスクリプトで作る。手で作らない。共通部分は各リポジトリに同じものを置く（ツールを単体で配布できるようにするため。DESIGN.md の冒頭と同じ考え）。共通部分を直すときは、このファイルを先に直してから全ツールに反映する。

## 用意するもの

- Python 3.11 以上（`tools/build.py` が使う markdown の最新版（CI が入れるもの）が 3.10 以下では入らない）
- `pip install playwright pillow` と `python -m playwright install chromium`
- 画面の字体：`npm pack @fontsource/biz-udpgothic @fontsource/ibm-plex-mono` を展開し、`fontsource-biz-udpgothic-*/package` と `fontsource-ibm-plex-mono-*/package` を 1 つのフォルダ（FONT_DIR）に置く
- og 画像の字体：BIZ UDPゴシックの TTF（`BIZUDPGothic-Regular.ttf`・`BIZUDPGothic-Bold.ttf`。Google Fonts の `ofl/bizudpgothic`）を 1 つのフォルダに置く。Windows に入っていればフォルダの指定は要らない

## `tools/screenshots.py`

```
python tools/screenshots.py FONT_DIR
```

- スクリプトが自分で一時的な HTTP サーバーを立てて公開フォルダを開く（別のウィンドウで `http.server` を起動しなくてよい）。`file://` では開かない（Service Worker・fetch の挙動が公開時と変わるため）
- Google Fonts への要求を FONT_DIR の字体で返し、画面と同じ字体で撮る
- PC 幅（ライト）と、スマホ幅 390×844・2 倍（ダーク）を撮る。どの画面を撮るかはツールごとに決める
- og 画像はこのスクリプトでは作らない（下の `tools/make_og.py`）

ファイルの先頭は次の共通部分にする。`SITE` だけ、`docs/` を公開するツール（stackup-calc）では `ROOT / 'docs'` にする。

```python
import functools, http.server, re, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

# ---- ここから QC Workbench の撮影で共通（qc-workbench-new-tool の references/images.md） ----
ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT
OUT = ROOT / 'docs' / 'screenshots'
FONT_DIR = Path(sys.argv[1] if len(sys.argv) > 1 else 'fonts')


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_port}/index.html'


URL = serve()


def font_css():
    css = ''
    for pkg, files in [('biz-udpgothic', ['400.css', '700.css']), ('ibm-plex-mono', ['500.css'])]:
        base = next(FONT_DIR.glob(f'fontsource-{pkg}-*/package'))
        for f in files:
            css += re.sub(r'url\(\./files/([^)]+)\)', lambda m: f'url(https://fonts.local/{pkg}/{m.group(1)})', (base / f).read_text(encoding='utf-8'))
    return css


def route_fonts(page):
    css = font_css()
    page.route('https://fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=css))
    def serve_font(r):
        pkg, name = r.request.url.split('https://fonts.local/')[1].split('/', 1)
        path = next(FONT_DIR.glob(f'fontsource-{pkg}-*/package/files')) / name
        r.fulfill(status=200, content_type='font/woff2' if name.endswith('woff2') else 'font/woff', body=path.read_bytes())
    page.route('https://fonts.local/**', serve_font)
# ---- ここまで共通 ----
```

ページを開くときは `service_workers='block'` の context で `route_fonts(page)` を呼んでから `page.goto(URL)` し、`document.fonts.check` で 2 つの字体が読めたことを確かめてから撮る。

## `tools/make_og.py`

```
python tools/make_og.py [TTF のフォルダ]
```

- 1200×630。地は `#1d5c96` から下に向けて少し暗く（DESIGN.md 1.5）。ポータル（qc-workbench の `tools/make_og.py`）と同じ組み方にする
- 左：`QC Workbench`、ツール名（太字。長ければ 2 行）、説明 2 行、規格・手法の札 1〜2 段。札の区切りは DESIGN.md 3.2（「 / 」）
- 右：ツールの中身が分かる図を、白と半透明の白の線と面だけで描く（画面のスクリーンショットは貼らない）
- 字体は BIZ UDPゴシック。数字だけの小さなラベルも同じ字体にする
- 出力はリポジトリのルートの `og.png`（`docs/` を公開するツールは `docs/og.png`）

ファイルは 2 つに分ける。上の「ツールごとに変えるところ」に `OUT`・`NAME`・`SUBTITLE`・`CHIPS`・`FIG_W` と `figure(d, font)` を書き、下の共通部分はそのまま写す。見本は cpk-calc の `tools/make_og.py`。`figure` の中では座標に `K`（2 倍で描いて縮める係数）を掛け、色は `(255, 255, 255, 不透明度)` と `SOFT` だけを使う。

## 撮り直すとき

- 見た目（色・字体・配置・文言）を変えたら `screenshots.py` を、ツール名・説明・札を変えたら `make_og.py` を走らせ直す
- 画像を見て、崩れ・字体の抜け・はみ出しが無いか確かめてからコミットする
