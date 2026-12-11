"""Standalone Zhixu replica. No posting or private-memory integration."""
import argparse
import json
import os
from pathlib import Path
import sys
from urllib import error, request

ROOT = Path(__file__).resolve().parent
URL = "https://api.openai.com/v1/responses"

def instructions():
    docs = ("persona.zh-CN.md", "operating.zh-CN.md", "visual.zh-CN.md")
    return "\n\n".join((ROOT / "profile" / n).read_text(encoding="utf-8").strip() for n in docs)

def payload(model, messages):
    return {"model": model, "instructions": instructions(), "input": list(messages), "store": False}

def response_text(data):
    pieces = [c["text"] for row in data.get("output", []) if row.get("type") == "message"
              for c in row.get("content", []) if c.get("type") == "output_text" and c.get("text")]
    if not pieces:
        raise RuntimeError("API 没有返回可显示的文本。")
    return "\n".join(pieces)

def reply(key, model, messages):
    req = request.Request(URL, data=json.dumps(payload(model, messages)).encode(),
                          headers={"Authorization":"Bearer " + key, "Content-Type":"application/json"},
                          method="POST")
    try:
        with request.urlopen(req, timeout=90) as r:
            return response_text(json.load(r))
    except error.HTTPError as exc:
        raise RuntimeError(f"API 请求失败（HTTP {exc.code}）；请检查密钥、额度和模型权限。") from None
    except (error.URLError, TimeoutError):
        raise RuntimeError("无法连接 API 或请求超时。") from None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prompt")
    sub.add_parser("schedule")
    chat = sub.add_parser("chat")
    chat.add_argument("--dry-run", action="store_true")
    options = parser.parse_args()
    if options.command == "prompt":
        print(instructions())
        return 0
    if options.command == "schedule":
        print((ROOT / "config" / "schedule.json").read_text(encoding="utf-8"))
        return 0
    if options.dry_run:
        print("试运行：已载入人格、运营和视觉配置。未连接 API、未发送消息、未启动定时器。")
        return 0
    key, model = os.getenv("OPENAI_API_KEY"), os.getenv("ZHIXU_MODEL")
    if not (key and model):
        print("请在终端设置 OPENAI_API_KEY 和 ZHIXU_MODEL。", file=sys.stderr)
        return 2
    history = []
    while True:
        try:
            message = input("你 > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if message in ("/exit", "/quit"):
            return 0
        if not message:
            continue
        current = {"role": "user", "content": message}
        try:
            answer = reply(key, model, history[-20:] + [current])
        except RuntimeError as exc:
            print(exc, file=sys.stderr)
            continue
        history = history[-20:] + [current, {"role":"assistant", "content":answer}]
        print("知序 >", answer)

if __name__ == "__main__":
    sys.exit(main())
