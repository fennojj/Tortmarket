# Keyword DM replies

Someone comments a word on a post and gets a private message with the link. Instagram (Business or Creator) and Facebook Pages only.

Agree on, one at a time, suggesting each:
1. **Keyword:** one short word that fits the offer, such as GUIDE. Avoid words people type anyway (YES, INFO, THANKS), since every match triggers a message.
2. **Link:** a full `https://` address. Ask them to open it while signed out to make sure it works.
3. **Message:** two or three warm sentences in their voice, up to 640 characters. Deliver what was promised before asking for anything.
4. **Button label:** up to 20 characters, such as "Get the guide".

Show the whole thing, the account, and this fact: it answers everyone who comments the word on any post on that account from the moment it is on, without asking each time. Then ask for a yes.

First call `blotato_list_automations` and look for the same keyword, to avoid sending people two messages. Then:

```
blotato_create_automation({
  accountId, platform: "instagram",        // or "facebook" with pageId
  name: "Comment GUIDE",
  triggers: [{ type: "comment-received", keywords: ["GUIDE"] }],
  dmMessage: "...",
  buttons: [{ type: "url", title: "Get the guide", url: "https://..." }],
  isActive: true
})
```

If they want to think about it, create nothing. Afterwards confirm with `blotato_list_automations` that it is active, and ask them to have a friend comment the keyword as a real test.

To pause: `blotato_update_automation({ automationId, isActive: false })`.

Keep it polite: no follow-up to people who did not respond, and no collecting email addresses unless the customer asks and the message says what the address is for.
