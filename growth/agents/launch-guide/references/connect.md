# Connecting Blotato

Check first: call `blotato_list_accounts`. The app may add a prefix to tool names.

**It returns accounts.** Name them in plain words ("Instagram: @name") and ask if they are the right ones.

**It returns an empty list.** Claude is connected, but no social account is. Guide them:
1. Open https://my.blotato.com/accounts
2. Choose to add an account and pick the platform.
3. Sign in, in the window that opens, with the account they want to post from, and approve.
4. Say "done". Then check again.

**The tool is missing or asks for sign-in.** Claude is not connected to Blotato:
1. In Claude, open Customize, then Connectors, then Browse connectors. (In some versions this is under Settings or Plugins.)
2. Search for Blotato and connect it.
3. Sign in to Blotato in the window that opens and approve.
4. Start a new chat and say "continue my setup".

They need a Blotato account first. The LawTegic setup requires a Team or Agency plan. If they have no account, they can start at https://blotato.com/?ref=johnnd. Tell them this is LawTegic's partner link and John earns a commission, at no extra cost to them.

## Common problems

- **Window does not open:** allow pop-ups for blotato.com and retry.
- **Instagram refuses:** it must be a Business or Creator account. Switching is free, in the Instagram app's account settings.
- **Facebook refuses:** it must be a Page they manage, not a personal profile.
- **Other:** https://help.blotato.com/start-with-an-ai-agent/mcp/setup

Start with one or two platforms. More can wait until the first week is running.
