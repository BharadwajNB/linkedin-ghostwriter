# LinkedIn GhostWriter

A Claude skill that interviews you, keeps your stories in a private file, and turns them into LinkedIn posts that sound like you. It drafts only from what you told it, and never posts for you.

## Install

- **Claude Code:** clone it into your skills folder, then start a new session.

  ```
  git clone https://github.com/BharadwajNB/linkedin-ghostwriter.git ~/.claude/skills/linkedin-ghostwriter
  ```

- **claude.ai:** zip this folder and upload it as a skill in settings. Files don't carry over between chats there, so attach your `profile.md` and `story_bank.md` each time.

## Use

Start with:

> Use the linkedin-ghostwriter skill to set me up.

Claude asks about you, your readers and your voice, then interviews you a few questions at a time. After that:

> Interview me for 10 minutes.

> Turn this transcript into 4 posts.

> Write my next 2 posts from the backlog.

> Rewrite this so it doesn't sound like AI.

## Before you post

- Did it happen exactly as written? Fix anything that drifted.
- Would you say every sentence out loud to someone you respect?
- Is everyone named in it happy to be named?
- Change at least one line into your own words.

## Your data stays yours

Your profile, stories and drafts are saved in `~/linkedin-ghostwriter/`, outside this repository. Don't put them in this folder: if you push a fork, everyone could see them. As with any Claude chat, what you type is sent to Claude to write the drafts.

## Make it better

Improvements to the questions, hook types and de-AI list are welcome. Use invented examples in pull requests, never your own stories or a customer's.

## Licence

MIT. See [LICENSE](LICENSE).
