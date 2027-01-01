#!/usr/bin/env python3
"""Check a 7-day plan before it is shown or scheduled. Standard library only.

  python3 check_plan.py plan.json

{
  "facts": ["20 years in business", "open 9 to 5"],        true facts that may be used
  "dm": {"keyword": "GUIDE", "message": "...", "button": "Get the guide",
         "url": "https://...", "platform": "instagram"},   or null
  "posts": [{"day": 1, "platform": "linkedin", "text": "...", "media": [],
             "time": "2027-01-05T09:00:00-05:00"}]         "time" may be null while drafting
}
Exit code 1 means there are errors. "CHECK" lines need the customer's confirmation.
"""
import json, re, sys
from datetime import datetime, timedelta, timezone

LIMIT = {"twitter": 280, "bluesky": 300, "threads": 500, "pinterest": 500, "linkedin": 3000,
         "instagram": 2200, "tiktok": 2200, "youtube": 5000, "facebook": 63206}
MEDIA = {"instagram", "tiktok", "youtube", "pinterest"}
BLANK = re.compile(r"\[[^\]\n]*\]|\bTODO\b|\bTBD\b|lorem ipsum|\{\{", re.I)
NUM = re.compile(r"\$?\d[\d,.]*\d%?|\$?\d%?")


def nums(s):
    return {n.strip("$%").replace(",", "") for n in NUM.findall(re.sub(r"https?://\S+", "", s))}


def check(plan, now=None):
    now = now or datetime.now(timezone.utc)
    errors, checks, seen = [], [], {}
    facts = nums(" ".join(plan.get("facts", [])))
    posts, dm = plan.get("posts", []), plan.get("dm")
    if missing := sorted(set(range(1, 8)) - {p.get("day") for p in posts}):
        errors.append(f"no post for day {', '.join(map(str, missing))}")
    for p in posts:
        text, plat = p.get("text", ""), p.get("platform", "")
        who = f"day {p.get('day')} {plat}"
        if plat not in LIMIT:
            errors.append(f"{who}: unknown platform"); continue
        size = len(re.sub(r"https?://\S+", "x" * 23, text) if plat == "twitter" else text)
        if not text.strip():
            errors.append(f"{who}: empty")
        if size > LIMIT[plat]:
            errors.append(f"{who}: {size} characters, limit {LIMIT[plat]}")
        if BLANK.search(text):
            errors.append(f"{who}: unfilled blank {BLANK.search(text).group()}")
        if plat in MEDIA and not p.get("media"):
            errors.append(f"{who}: needs an image or video")
        for m in p.get("media") or []:
            if not m.startswith("https://"):
                errors.append(f"{who}: media is not a public https link")
        for n in sorted(nums(text) - facts):
            checks.append(f"{who}: is \"{n}\" a true figure, or just a count or step?")
        if t := p.get("time"):
            try:
                when = datetime.fromisoformat(t.replace("Z", "+00:00"))
            except ValueError:
                errors.append(f"{who}: unreadable time {t}"); continue
            if when.tzinfo is None:
                errors.append(f"{who}: time has no timezone"); continue
            if when < now + timedelta(minutes=10):
                errors.append(f"{who}: time is past or too soon")
            key = (plat, p.get("account"), when)
            if key in seen:
                errors.append(f"{who}: same time as {seen[key]}")
            seen[key] = who
    asks = [p for p in posts if re.search(r"\b(?:[Cc]omment|COMMENT)\s+[\"'“‘]?[A-Z]{2,}\b", p.get("text", ""))]
    if dm:
        k = dm.get("keyword", "")
        if not re.fullmatch(r"\w{2,20}", k):
            errors.append("dm: keyword must be one short word")
        elif not any(re.search(rf"\b{k}\b", p.get("text", "")) for p in posts):
            errors.append(f"dm: no post mentions {k}")
        if dm.get("platform") not in ("instagram", "facebook"):
            errors.append("dm: works only on instagram and facebook")
        if not 0 < len(dm.get("message", "")) <= 640:
            errors.append("dm: message must be 1 to 640 characters")
        if BLANK.search(dm.get("message", "")):
            errors.append("dm: unfilled blank in message")
        if len(dm.get("button", "")) > 20:
            errors.append("dm: button label is over 20 characters")
        if not dm.get("url", "").startswith("https://"):
            errors.append("dm: link must start with https://")
    for p in asks:
        if not dm:
            errors.append(f"day {p['day']} {p['platform']}: promises a keyword reply, but none is set up")
        elif p["platform"] != dm.get("platform"):
            errors.append(f"day {p['day']} {p['platform']}: keyword reply works only on {dm.get('platform')}")
    return errors, checks


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        errors, checks = check(json.load(f))
    for e in errors:
        print("ERROR", e)
    for c in checks:
        print("CHECK", c)
    print("Ready to show." if not errors else f"{len(errors)} error(s) to fix.")
    sys.exit(bool(errors))
