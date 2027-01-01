# Blotato campaign autopilot

Review once, then the whole campaign is queued on Blotato's servers. Nothing needs to stay running.

1. `cp config.example.json config.json`, then check the affiliate link and landing page in it
2. `export BLOTATO_API_KEY=...` (the 7-day trial now includes API access, but caps you at 5 published and 5 queued
   posts; the full campaign is 8 posts per platform, so it needs a paid plan)
3. `python3 autopilot.py accounts`, then copy the IDs into `config.json`; delete platforms you don't use
4. `python3 autopilot.py preview`, edit `posts.json` until every line is true for you
5. `python3 autopilot.py approve all`
6. `python3 autopilot.py run --start YYYY-MM-DD` (dry run), then again with `--live`
7. `python3 autopilot.py status`

Each post has a still image in `images/`. Editing a post's text or image cancels its approval.
To change images, edit `art/render.js`, run `node art/render.js`, commit, push, and set
`image_base` in `config.json` to the new commit (Blotato fetches images from that public URL).
 Links without an affiliate disclosure are refused.
Submitted posts are never sent twice; cancel queued ones in Blotato's calendar.

The API format came from search summaries of Blotato's docs. Schedule one post first
(`approve api-demo`) and confirm it in Blotato's calendar before approving the rest.
