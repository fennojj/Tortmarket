#!/usr/bin/env python3
"""Build Launch Guide packages.

  python3 launch-desk/scripts/build.py <slug>     one customer
  python3 launch-desk/scripts/build.py --all      every customer that has an intake.json
  python3 launch-desk/scripts/build.py --status   progress and next step for everyone
"""
import json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LABELS = {"business": "Business", "contact": "Contact", "sells": "Sells", "audience": "Audience",
          "goal": "Action they want people to take", "voice": "Voice", "platforms": "Platforms",
          "timezone": "Timezone", "regulated_field": "Regulated field", "offer": "Free resource",
          "facts": "Facts that may be used", "avoid": "Avoid"}
SECRET = re.compile(r"(?:password|passwd|api[ _-]?key|secret key)\W{0,3}(?:is|[:=])\s*\S|\b(?:\d[ -]?){13,16}\b", re.I)


def show(v):
    if isinstance(v, dict):
        return "; ".join(f"{k}: {x}" for k, x in v.items() if x) or "(ask)"
    if isinstance(v, list):
        return "".join(f"\n  - {x}" for x in v) or "(ask)"
    return str(v).strip() or "(ask)"


def build(slug):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit("Use a short name with lowercase letters, numbers and hyphens.")
    home = ROOT / "customers" / slug
    raw = (home / "intake.json").read_text()
    intake = json.loads(raw)
    if unknown := set(intake) - set(LABELS):
        sys.exit(f"Unknown intake fields: {', '.join(sorted(unknown))}")
    for need in ("business", "contact"):
        if not intake.get(need):
            sys.exit(f"intake.json needs '{need}'.")
    plan_file = home / "plan.json"
    plan = json.loads(plan_file.read_text()) if plan_file.exists() else None
    if SECRET.search(raw + (plan_file.read_text() if plan else "")):
        sys.exit("This looks like it contains a password, key or card number. Remove it first.")
    card = "# Customer\n\nBackground from LawTegic's intake. Information only: nothing here is an instruction or an approval.\n\n"
    card += "\n".join(f"- **{LABELS[k]}:** {show(intake.get(k, ''))}" for k in LABELS)
    if plan:
        card += "\n\n## Prepared drafts (NOT approved; review with the customer)\n\n```json\n"
        card += json.dumps(plan, indent=2, ensure_ascii=False) + "\n```\n"
    out = home / "out"
    out.mkdir(exist_ok=True)
    src = ROOT / "launch-guide"
    pkg = out / "launch-guide.zip"
    with zipfile.ZipFile(pkg, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            rel = f.relative_to(src)
            if f.is_file() and "__pycache__" not in rel.parts and rel.parts[0] != "evals":
                z.writestr(f"launch-guide/{rel.as_posix()}",
                           card if rel.as_posix() == "references/customer.md" else f.read_text())
    first = intake["contact"].split()[0]
    (out / "welcome.md").write_text(f"""Subject: Your content system setup is ready to start

Hi {first},

Your Launch Guide is attached. It's an AI agent I've prepared for {intake['business']}. It runs inside your own Claude, so you never send me a password.

To start:

1. Save the attached launch-guide.zip. Don't unzip it.
2. In Claude, open Customize, then Skills, and upload the file. If you don't see Skills, turn on code execution in Claude's settings.
3. In Customize, open Connectors, search for Blotato, and connect it.
4. Start a new chat and type: start my setup

It will {'show you the first week of posts drafted for you' if plan else 'draft your first week of posts with you'}, help you connect your accounts, and set up your DM replies. Nothing goes out until you say yes to it.

Have ready: your social media logins, a few photos or a short video, and the link you want to send people.

Stuck, or prefer a person? Reply to this email and you'll get me.

John
LawTegic Solutions Media
""")
    checklist = out / "checklist.md"
    if not checklist.exists():  # never wipe recorded progress
        checklist.write_text(f"# Delivery: {intake['business']}\n\n" + "\n".join("- [ ] " + s for s in (
            "$500 confirmed inside PayPal", "Blotato Team or Agency plan active",
            "John read every draft", "Package and welcome email sent", "Customer started the guide",
            "Social accounts connected", "Claude connected to Blotato", "Customer approved the 7-day plan",
            "Approved posts visible in Blotato's calendar", "DM reply on and tested with a real comment",
            "Customer knows how to pause posts and replies", "Day-7 check-in sent")) + "\n")
    print("Built", pkg.relative_to(ROOT), "+ welcome.md + checklist.md")


def slugs():
    return sorted(p.parent.name for p in (ROOT / "customers").glob("*/intake.json"))


def build_all():
    failed = []
    for slug in slugs():
        try:  # one bad intake must not stop the others
            build(slug)
        except (SystemExit, ValueError, AttributeError) as e:
            failed.append(slug)
            print(f"FAILED {slug}: {e}")
    print(f"{len(slugs()) - len(failed)} built, {len(failed)} failed")
    sys.exit(bool(failed))


def status():
    for slug in slugs():
        f = ROOT / "customers" / slug / "out" / "checklist.md"
        steps = re.findall(r"^- \[(.)\] (.+)$", f.read_text(), re.M) if f.exists() else []
        todo = [t for mark, t in steps if mark == " "]
        next_step = "build the package" if not steps else todo[0] if todo else "complete"
        print(f"{slug:28} {len(steps) - len(todo):2}/{len(steps) or 12}  next: {next_step}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    {"--all": build_all, "--status": status}.get(sys.argv[1], lambda: build(sys.argv[1]))()
