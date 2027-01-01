#!/usr/bin/env python3
"""Schedule a reviewed affiliate campaign through the Blotato API. Stdlib only.

  python3 autopilot.py accounts                 list connected account ids
  python3 autopilot.py preview                  validate and print every post
  python3 autopilot.py approve all | ID [ID..]  approve the exact text and image shown by preview
  python3 autopilot.py run --start YYYY-MM-DD   dry run; add --live to schedule
  python3 autopilot.py status                   check submitted posts
  python3 autopilot.py forecast N               commission estimate for N customers
"""
import argparse, hashlib, json, os, re, sys, time
import urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
API = "https://backend.blotato.com/v2"
LIMITS = {"twitter": 280, "threads": 500, "linkedin": 3000}
DISCLOSURE = re.compile(r"affiliate links?\b|#ad\b", re.I)


def load(name, default=None):
    p = HERE / name
    if not p.exists():
        if default is not None:
            return default
        sys.exit(f"Missing {p}. Copy config.example.json to config.json and fill it in.")
    return json.loads(p.read_text())


def save_state(state):
    tmp = HERE / "state.json.tmp"
    tmp.write_text(json.dumps(state, indent=2))
    tmp.replace(HERE / "state.json")


def api(method, path, body=None):
    key = os.environ.get("BLOTATO_API_KEY")
    if not key:
        sys.exit("Set BLOTATO_API_KEY in your environment first.")
    req = urllib.request.Request(
        API + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"blotato-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def length(text, platform):
    # X counts every URL as 23 characters.
    return len(re.sub(r"https?://\S+", "x" * 23, text) if platform == "twitter" else text)


def render(cfg):
    """Return [(post, platform, text, digest)], refusing anything unsafe to publish."""
    link = cfg["affiliate_link"]
    if not link.startswith("https://") or "YOUR" in link:
        sys.exit("Set affiliate_link in config.json (from https://blotato.tolt.io).")
    page = cfg["landing_page"]
    if not page.startswith("https://"):
        sys.exit("Set landing_page in config.json.")
    out, errors, seen = [], [], set()
    for post in load("posts.json"):
        if post["id"] in seen:
            errors.append(f"duplicate id {post['id']}")
        seen.add(post["id"])
        image = HERE / post["image"]
        if not image.is_file():
            errors.append(f"{post['id']}: missing {post['image']}")
            continue
        for platform in post["platforms"]:
            if platform not in cfg["accounts"]:
                continue
            text = post["text"].replace("{link}", link).replace("{page}", page)
            if (link in text or page in text) and not DISCLOSURE.search(text):
                errors.append(f"{post['id']}: link without affiliate disclosure")
            if length(text, platform) > LIMITS[platform]:
                errors.append(f"{post['id']}: too long for {platform}")
            out.append((post, platform, text, hashlib.sha256(text.encode() + image.read_bytes()).hexdigest()))
    if errors:
        sys.exit("\n".join(errors))
    return out


def image_url(cfg, post):
    return cfg["image_base"].rstrip("/") + "/" + post["image"]


def check_image(cfg, post):
    """The public image must be byte-for-byte the one that was approved."""
    url = image_url(cfg, post)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            same = r.read() == (HERE / post["image"]).read_bytes()
    except OSError as e:
        sys.exit(f"Cannot fetch {url}: {e}. Nothing sent for {post['id']}.")
    if not same:
        sys.exit(f"{url} differs from the local image. Commit, push and update image_base.")


def payload(cfg, post, platform, text, when):
    return {"post": {"accountId": str(cfg["accounts"][platform]),
                     "content": {"text": text, "mediaUrls": [image_url(cfg, post)], "platform": platform},
                     "target": {"targetType": platform}},
            # Must be top level: nested inside "post" it is ignored and publishes at once.
            "scheduledTime": when.isoformat().replace("+00:00", "Z")}


def run(cfg, state, start, live):
    base = datetime.strptime(start, "%Y-%m-%d").replace(
        hour=cfg["post_hour_utc"], tzinfo=timezone.utc)
    for post, platform, text, digest in render(cfg):
        key = f"{post['id']}:{platform}"
        when = base + timedelta(days=post["day"])
        if key in state["sent"]:
            print("skip (already submitted)", key); continue
        if state["approved"].get(post["id"]) != digest:
            print("skip (not approved, or edited since)", key); continue
        if when <= datetime.now(timezone.utc) + timedelta(minutes=5):
            print("skip (time has passed)", key); continue
        print("SCHEDULE" if live else "would schedule", key, when.isoformat())
        if not live:
            continue
        check_image(cfg, post)
        # Record first: a crash or timeout must never cause a double post.
        state["sent"][key] = {"when": when.isoformat(), "id": None}
        save_state(state)
        try:
            state["sent"][key]["id"] = api("POST", "/posts", payload(cfg, post, platform, text, when)).get("postSubmissionId")
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code < 500:  # definitely rejected, so safe to retry later
                del state["sent"][key]
                save_state(state)
            sys.exit(f"Blotato returned {e.code} for {key}: {detail}")
        except OSError as e:
            sys.exit(f"No confirmation for {key} ({e}). Check Blotato's calendar; "
                     "if it is absent, remove the entry from state.json and rerun.")
        save_state(state)
        time.sleep(2.5)  # documented limit: 30 requests a minute


def forecast(n, price=29):
    monthly = n * price * 0.5
    print(f"{n} active Solo customers (${price}/mo): ${monthly:,.2f}/mo, "
          f"${monthly * 12:,.2f} over 12 months if none cancel.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("accounts", "preview", "status"):
        sub.add_parser(c)
    sub.add_parser("approve").add_argument("ids", nargs="+")
    r = sub.add_parser("run")
    r.add_argument("--start", required=True)
    r.add_argument("--live", action="store_true")
    sub.add_parser("forecast").add_argument("n", type=int)
    a = ap.parse_args()
    if a.cmd == "forecast":
        return forecast(a.n)
    if a.cmd == "accounts":
        return print(json.dumps(api("GET", "/users/me/accounts"), indent=2))
    state = load("state.json", {"approved": {}, "sent": {}})
    if a.cmd == "status":
        for key, s in state["sent"].items():
            print(key, s["when"], json.dumps(api("GET", f"/posts/{s['id']}")) if s["id"] else "UNCONFIRMED")
            time.sleep(1)
        return
    cfg = load("config.json")
    if a.cmd == "run":
        return run(cfg, state, a.start, a.live)
    posts = {p["id"]: (p, t, d) for p, _, t, d in render(cfg)}
    if a.cmd == "preview":
        for i, (p, t, d) in posts.items():
            ok = "approved" if state["approved"].get(i) == d else "NOT APPROVED"
            print(f"--- {i} | day {p['day']} | {', '.join(p['platforms'])} | {ok}\n[{p['image']}]\n{t}\n")
        return
    ids = list(posts) if a.ids == ["all"] else a.ids
    if bad := [i for i in ids if i not in posts]:
        sys.exit(f"Unknown ids: {bad}")
    state["approved"].update({i: posts[i][2] for i in ids})
    save_state(state)
    print("Approved:", ", ".join(ids))


if __name__ == "__main__":
    main()
