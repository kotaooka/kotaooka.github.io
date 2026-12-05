import argparse
import pathlib
import sys

BEGIN = "<!-- common-rules:begin kotaooka/kotaooka.github.io の rules/common.md から tools/sync_rules.py で同期する。この区画は直接直さない -->"
END = "<!-- common-rules:end -->"
SOURCE = pathlib.Path(__file__).resolve().parent.parent / "rules" / "common.md"


def block():
    body = SOURCE.read_text(encoding="utf-8").strip("\n")
    return f"{BEGIN}\n{body}\n{END}"


def render(text, new_block):
    start = text.find("<!-- common-rules:begin")
    end = text.find(END)
    if start < 0 or end < 0 or end < start:
        return None
    return text[:start] + new_block + text[end + len(END):]


def main():
    parser = argparse.ArgumentParser(description="rules/common.md の内容を各リポジトリの CLAUDE.md の共通区画に書き込む")
    parser.add_argument("repos", nargs="+", help="リポジトリのフォルダ（CLAUDE.md に共通区画の印が無いものは飛ばす）")
    parser.add_argument("--check", action="store_true", help="書き換えず、ずれていれば終了コード 1")
    args = parser.parse_args()
    new_block = block()
    stale = []
    for repo in args.repos:
        path = pathlib.Path(repo) / "CLAUDE.md"
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        updated = render(text, new_block)
        if updated is None:
            print(f"印なし  {repo}")
            continue
        if updated == text:
            print(f"最新    {repo}")
            continue
        stale.append(repo)
        if args.check:
            print(f"ずれ    {repo}")
        else:
            path.write_text(updated, encoding="utf-8", newline="\n")
            print(f"更新    {repo}")
    if args.check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
