"""資料ファイルから Gemini で記事の下書きを作る（標準ライブラリのみ）。

使い方（プロジェクトのフォルダで実行）:
  python -X utf8 tools/gemini_draft.py --material _text/<slug>-material.txt --slug <slug> --date 2026-12-18 --topic "記事のテーマ"

必要な環境変数（キーはファイルやGitに書かない）:
  GEMINI_API_KEY   Google AI Studio で作ったAPIキー
  GEMINI_MODEL     使うモデル名（AI Studio の公式一覧で確認して設定する）

出力: _text/<slug>-gemini-draft.md（下書き。公開前に必ず資料と照合する）
送るもの: 指示文（plan/gemini-prompt.md）と資料ファイルだけ。公式の公開資料以外は入れないこと。
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPT = ROOT / "plan" / "gemini-prompt.md"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--material", required=True, help="公式資料から抜き出したテキスト")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--date", required=True, help="記事の日付 YYYY-MM-DD")
    ap.add_argument("--topic", required=True, help="記事のテーマ（1行）")
    args = ap.parse_args()

    key = os.environ.get("GEMINI_API_KEY")
    model = os.environ.get("GEMINI_MODEL")
    if not key or not model:
        print("GEMINI_API_KEY と GEMINI_MODEL を環境変数に設定してください。", file=sys.stderr)
        return 2

    material = Path(args.material).read_text(encoding="utf-8")
    instruction = PROMPT.read_text(encoding="utf-8")
    text = (
        f"{instruction}\n\n"
        f"# 今回の依頼\n- テーマ: {args.topic}\n- 日付(date): {args.date}\n\n"
        f"# 資料（これだけを根拠にする）\n{material}\n"
    )
    body = json.dumps(
        {"contents": [{"role": "user", "parts": [{"text": text}]}],
         "generationConfig": {"temperature": 0.4}}
    ).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT.format(model=model),
        data=body,
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        print(f"APIエラー {e.code}: {e.read().decode('utf-8', 'replace')[:500]}", file=sys.stderr)
        return 1
    try:
        out = "".join(p.get("text", "") for p in res["candidates"][0]["content"]["parts"])
    except (KeyError, IndexError):
        print("応答に本文がありません:", json.dumps(res, ensure_ascii=False)[:500], file=sys.stderr)
        return 1

    dest = ROOT / "_text" / f"{args.slug}-gemini-draft.md"
    dest.write_text(out, encoding="utf-8")
    print(f"下書きを書きました: {dest}（{len(out)}字）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
