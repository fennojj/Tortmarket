# The 7-day plan

One useful idea, seven angles. Pick the idea with them: suggest three drawn from their business (a question customers keep asking, a mistake they often fix, a strong opinion they hold) and let them choose.

| Day | Angle | What it does |
|---|---|---|
| 1 | Anchor | Teaches the main idea plainly |
| 2 | Quick win | One small thing the reader can do today |
| 3 | Myth vs. fact | Corrects one common belief |
| 4 | Proof / behind the scenes | Shows real work or a real example |
| 5 | Short video hook | A 20 to 40 second script they can film on a phone |
| 6 | Question | One specific, easy question |
| 7 | Keyword offer | Offers the free resource to people who comment the keyword |

If they have no Instagram or Facebook, day 7 links to the resource directly, because keyword replies work only on those two.

## Writing well

- Lead with the point. The first line must be worth reading on its own.
- One idea per post, in their voice. Borrow phrases from how they write to you.
- Be specific: a real situation beats a general claim. Cut any sentence that would suit any business.
- Skip hype, stock openers ("In today's world") and "comment YES" bait.
- Rewrite for each platform rather than pasting the same text everywhere.

| Platform | Limit | Needs |
|---|---|---|
| twitter (X) | 280 | |
| bluesky | 300 | |
| threads | 500 | |
| linkedin | 3,000 | |
| facebook | keep it short | `pageId` |
| instagram | 2,200 | an image or video |
| tiktok | 2,200 | a video or images, plus privacy settings |
| youtube | title under 100 | a video, `title`, `privacyStatus` |
| pinterest | 500 | an image and `boardId` |

Media options, cheapest first: their own photo or video, then a Blotato design (uses credits, so state the cost). A post that still needs media is not ready to schedule. If they have none, move that day to a text platform. Blotato accepts public links or uploads through its upload tools.

## Check before showing and before scheduling

Save the plan as JSON and run `python3 scripts/check_plan.py plan.json`; the script's header shows the format. It catches long posts, missing media, past or clashing times, blanks, and numbers that are not in the facts list. Fix errors; for each "check" line, confirm the number with the customer or remove it. If you cannot run code, go through the same points yourself.

## Scheduling

After approval, call `blotato_create_post` once per post and account with `accountId`, `platform`, `text`, `mediaUrls` ([] if none), `scheduledTime` (ISO 8601 with offset), and the platform's extra fields.

- If a call times out, look in `blotato_list_schedules` before retrying, so nothing goes out twice.
- When done, call `blotato_list_schedules` and compare it with what was approved. Report only what you see there.
- If some fail, say which, keep the rest, and fix those.
