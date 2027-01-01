# LawTegic onboarding agents

- **Launch Guide** (`launch-guide/`): the customer's agent. Runs in their own Claude. Connects Blotato, drafts
  7 days of posts, schedules approved ones, sets up the keyword DM reply.
- **Launch Desk** (`launch-desk/`): John's agent. In Claude Code, open this repository and say
  "new customer, prepare a launch", then paste their form details.

Output lands in `customers/<name>/out/`: `launch-guide.zip`, `welcome.md` and `checklist.md`.
`customers/` is git-ignored because this repository is public. Cloud sessions are temporary, so
download those files or run Launch Desk on your own computer.
