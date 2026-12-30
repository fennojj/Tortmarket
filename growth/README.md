# Blotato campaign autopilot

Review once, then the whole campaign is queued on Blotato's servers. Nothing needs to stay running.

1. `cp config.example.json config.json`, then check the affiliate link and landing page in it
2. `export BLOTATO_API_KEY=...` (generating a key reportedly ends the free trial and starts billing)
3. `python3 autopilot.py accounts`, then copy the IDs into `config.json`; delete platforms you don't use
4. `python3 autopilot.py preview`, edit `posts.json` until every line is true for you
5. `python3 autopilot.py approve all`
6. `python3 autopilot.py run --start YYYY-MM-DD` (dry run), then again with `--live`
7. `python3 autopilot.py status`

Editing a post cancels its approval. Links without an affiliate disclosure are refused.
Submitted posts are never sent twice; cancel queued ones in Blotato's calendar.

The API format came from search summaries of Blotato's docs. Schedule one post first
(`approve api-demo`) and confirm it in Blotato's calendar before approving the rest.
