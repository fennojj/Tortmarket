# Landing page fixes: paste into Lovable

Final version, with the PayPal link included. Replaces all earlier versions.
Paste everything below the line, check the preview, submit a test request, then publish.

---

Make only these changes. Keep the design, form fields, validation, database calls and affiliate URL (https://blotato.com/?ref=johnnd) as they are. If a text was already changed, set it to the version below.

TRIAL TERMS
A. In BOTH disclosure paragraphs (under the hero buttons and under the pricing cards), replace "Trial excludes API/MCP, and generating an API key ends the trial immediately and starts a paid plan." with "The trial includes API and MCP access and is limited to 5 published posts."
B. In the "Zero Auto-Spam Guarantee" box, replace the sentence in parentheses with "(Blotato's trial includes MCP, so you can connect Claude yourself. It's also part of the $500 setup.)"

SETUP OFFER
1. Hero secondary button: "Get It Set Up for Me: $500"
2. Setup section heading: "Get up and running for $500, once." Keep the separate waitlist heading.
3. Replace the paragraph under the spots badge with: "You get complete onboarding with a dedicated AI agent that takes you from a new Blotato account to a working content system. I'm John. I run this myself with a team of AI agents, so you'll know when you're talking to AI and you can reach me directly at john@lawtegic.solutions."
4. Under it, add a checklist in the same style as the pricing card checkmarks:
   - Your social accounts connected to Blotato
   - Claude connected to Blotato through MCP
   - Your first 7-day content plan drafted for your approval
   - Instagram/Facebook keyword DM replies set up for your approval
5. Under the checklist, add in small text: "Requires a paid Blotato Team ($97/mo) or Agency ($197/mo) plan, billed separately by Blotato, and your own Claude account. Setup starts once your plan is active and your $500 payment is received."
   Below that, add: "Working-system guarantee: I test your workflow on your account and confirm it runs cleanly, or I fix it free until it does. No revenue or view guarantees. The $500 is non-refundable once setup work begins."
6. Form submit button: "Request My $500 Setup". Keep "Join the Waitlist" for the waitlist state.
7. Team and Agency plan badges: both become "ADD SETUP FOR $500". Remove the "Popular" label from the Team plan.
8. Anywhere else on the page or in form messages that says "our team" or "we'll email you", use "I" / "I'll email you".

PAYPAL
9. On the success screen for applicants who got a spot (status "spot" only, never "waitlist"), replace the message with: "Your request is in. Two steps to start: pay the $500 setup fee, and start your Blotato Team or Agency plan. I'll email you once both are done."
10. On that screen, make the main button "Pay $500 with PayPal", linking to https://www.paypal.com/ncp/payment/XJHVBKF6Y8U62 , opening in a new tab with rel="noopener". Keep the existing Blotato link as the second button. Under the button, add in small text: "PayPal will show the seller as Pro Bono Legal, LLC aka LawTegic Solutions Media." Do not build a card form or store any payment details.
11. In the privacy policy, add PayPal to the list of services with their own privacy practices, and add: "Payments are handled by PayPal. This site does not receive or store your card details."

LAYOUT, LINKS AND METADATA
12. Solo pricing card: change lg:pt-[4.75rem] to lg:pt-[3.875rem] so its name and price line up with Agency's.
13. Add rel="sponsored noopener" to all links to blotato.com/?ref=johnnd. Keep target="_blank".
14. Add a canonical link and an og:url tag, both https://blotato.lawtegic.solutions/
15. twitter:title is double-escaped (&amp;amp;). Output a single "&".
16. Footer: show the current year automatically.

When done, confirm that the form still submits, that the spots counter loads, and that the PayPal button shows only to applicants who got a spot.
