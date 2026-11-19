"""Submit one PoYo Black Friday deal request, poll until it finishes, print the result URL(s).

    export POYO_API_KEY=your-key
    python examples/python/black_friday.py nano-banana-pro-bf "Product photo of a ceramic mug" --resolution 4K
    python examples/python/black_friday.py wan3.0-text-to-video "A paper boat on a calm pond" --resolution 480p

Standard library only (Python 3.8+).
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE = "https://api.poyo.ai"
IMAGE_MODELS = {"nano-banana-pro-bf", "nano-banana-pro-edit-bf", "nano-banana-2-bf", "nano-banana-2-edit-bf"}


def call(method, path, key, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={
        "Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {"code": e.code, "error": e.read().decode("utf-8", "replace")[:500]}


def build_input(args):
    is_image = args.model in IMAGE_MODELS
    payload = {"prompt": args.prompt}
    if args.image_url:
        payload["image_urls"] = args.image_url
    if is_image:
        payload["resolution"] = args.resolution or "1K"
        if args.size:
            payload["size"] = args.size
    else:
        payload["resolution"] = args.resolution or "720p"
        payload["duration"] = args.duration
        payload["aspect_ratio"] = args.aspect_ratio
    return payload


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", help="e.g. nano-banana-pro-bf, nano-banana-2-bf, wan3.0-text-to-video")
    ap.add_argument("prompt")
    ap.add_argument("--resolution", help="images: 1K / 2K / 4K; video: 480p / 720p / 1080p")
    ap.add_argument("--size", help="image aspect ratio, e.g. 16:9")
    ap.add_argument("--duration", type=int, default=5, help="video seconds")
    ap.add_argument("--aspect-ratio", default="16:9", help="video aspect ratio")
    ap.add_argument("--image-url", action="append", help="reference image URL (edit / image-to-video models)")
    ap.add_argument("--timeout", type=int, default=900, help="seconds to wait for the result")
    args = ap.parse_args()

    key = os.environ.get("POYO_API_KEY")
    if not key:
        sys.exit("Set POYO_API_KEY first (see .env.example).")

    submitted = call("POST", "/api/generate/submit", key, {"model": args.model, "input": build_input(args)})
    if submitted.get("code") != 200:
        sys.exit(f"Submit failed: {json.dumps(submitted)[:500]}")
    task_id = submitted["data"]["task_id"]
    print(f"task_id: {task_id}")

    deadline = time.time() + args.timeout
    while time.time() < deadline:
        time.sleep(5)
        status = call("GET", f"/api/generate/status/{task_id}", key)
        data = status.get("data") or {}
        state = data.get("status")
        print(f"status: {state}")
        if state == "finished":
            for f in data.get("files") or []:
                print(f.get("file_url"))
            print(f"credits: {data.get('credits_amount')}")
            return
        if state == "failed":
            sys.exit(f"Task failed: {data.get('error_message')}")
    sys.exit("Timed out; check the task later with GET /api/generate/status/<task_id>.")


if __name__ == "__main__":
    main()
