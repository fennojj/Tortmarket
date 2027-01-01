# Landing page fixes: paste into Lovable

Paste everything below the line into the project's chat, check the preview, then publish.

---

Make only these changes. Keep the design, layout, form fields, validation, database calls and affiliate URL (https://blotato.com/?ref=johnnd) as they are.

Outdated trial terms (most important, appears in three places):
A. In BOTH disclosure paragraphs (under the hero buttons and under the pricing cards), replace "Trial excludes API/MCP, and generating an API key ends the trial immediately and starts a paid plan." with "The trial includes API and MCP access and is limited to 5 published posts."
B. In the "Zero Auto-Spam Guarantee" box, replace "(Connecting Claude via MCP requires a paid Blotato plan; included in our $97/mo+ DFY setup.)" with "(Blotato's trial includes MCP, so you can connect Claude yourself. We connect it for you in the $500 setup.)"

Copy, so the $500 clearly reads as a price and not a giveaway:
1. Hero secondary button: "Claim $500 DFY Setup (First 10)" becomes "Have Us Set It Up: $500".
2. Setup section heading: "Claim your $500 DFY setup." becomes "We set it up. You pay $500 once." Keep the separate waitlist heading.
3. Form submit button: "Claim My DFY Setup Spot" becomes "Request My $500 Setup". Keep "Join the Waitlist" for the waitlist state.
4. Team plan badge: "BEST FOR AGENCIES • QUALIFIES FOR $500 DFY SETUP" becomes "ADD SETUP FOR $500". It currently contradicts the separate Agency plan.
5. Agency plan badge: "QUALIFIES FOR $500 DFY SETUP" becomes "ADD SETUP FOR $500".
6. Remove the "Popular" label from the Team plan.
7. Footer: show the current year automatically instead of 2026.

Layout:
8. On desktop, the Solo plan's name and price sit lower than Agency's. Change the Solo card's `lg:pt-[4.75rem]` to `lg:pt-[3.875rem]` so they line up.

Links and metadata:
9. Add rel="sponsored noopener" to every link to blotato.com/?ref=johnnd (five links). Keep target="_blank".
10. Add `<link rel="canonical" href="https://blotato.lawtegic.solutions/">` and an og:url meta tag with the same URL.
11. The twitter:title tag is double-escaped (`&amp;amp;`), so "&" shows as "&amp;" in previews. Output a single "&".

When done, confirm that the form still submits and that the spots counter still loads.
