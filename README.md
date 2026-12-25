# LinkedIn GhostWriter

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A skill for Claude that interviews you, keeps your stories in a private file, and turns them into LinkedIn posts in your own voice.

Most AI-written posts sound alike because the model has nothing specific to work with. This skill collects the specifics first: real scenes, opinions and mistakes, in your words. It drafts only from what you told it, asks when a detail is missing, and leaves reviewing and posting to you.

**Contents:** [How it works](#how-it-works) · [Example](#example) · [Installation](#installation) · [Usage](#usage) · [Privacy](#privacy) · [Customisation](#customisation) · [Contributing](#contributing)

## How it works

| Step | What happens | What you get |
|---|---|---|
| 1. Profile | Claude asks about your work, readers and limits, and learns your voice from things you have written | `profile.md` |
| 2. Interview | It asks a few questions at a time and follows up on vague answers | `story_bank.md` |
| 3. Draft | It picks one moment per post and writes two hook options, the post and a suggested visual | `drafts/` |
| 4. Edit | It removes common signs of AI writing, such as stock openers, filler contrasts and overused words | A cleaner draft |
| 5. Review | You check the facts, edit and post | Your post |

Each draft names the story it came from, so you can check it against what really happened.

## Example

This person and story are invented.

**What was said in the interview**

> A bakery owner tried our stock app for a week and said, "I still count the trays myself, because the app doesn't know it rained."

**Hook options**

> A bakery owner told me our app doesn't know when it rains.

> She used our app for a week. She still counted the trays by hand.

**Closing line**

> Ask what people still do by hand. That's your roadmap.

## Installation

### Claude Code

Clone the repository into your skills folder, then start a new session. The same command works in PowerShell and in macOS and Linux terminals.

```
git clone https://github.com/BharadwajNB/linkedin-ghostwriter.git ~/.claude/skills/linkedin-ghostwriter
```

To update later:

```
git -C ~/.claude/skills/linkedin-ghostwriter pull
```

### claude.ai

Download this repository as a ZIP and upload it as a skill in your settings. Files don't carry over between chats there, so save your `profile.md` and `story_bank.md` and attach them each time.

## Usage

Run the setup once:

```
Use the linkedin-ghostwriter skill to set me up.
```

After that, ask in plain language:

| Goal | Prompt |
|---|---|
| Add new stories | `Interview me for 10 minutes.` |
| Use a recording | `Turn this transcript into 4 posts.` |
| Keep a rhythm | `Write my next 2 posts from the backlog.` |
| Fix a draft | `Rewrite this so it doesn't sound like AI.` |

Fixing a draft works without the setup.

### Before you post

- Did it happen exactly as written?
- Would you say every sentence out loud to someone you respect?
- Is everyone named in it happy to be named?
- Have you changed at least one line into your own words?

## Privacy

Your profile, stories and drafts are saved in `~/linkedin-ghostwriter/`, separate from the skill, so updating or forking the skill doesn't touch them.

Every story carries a flag that tells Claude how it may be used:

| Flag | Meaning |
|---|---|
| `PUBLIC` | Can be used as it is |
| `ANONYMISE` | Can be used without names or identifying details |
| `PRIVATE` | Background only, never used in a draft. This is the default |

The flags are instructions to Claude, not a technical lock, so read each draft before you post it. As in any Claude conversation, what you type is sent to Claude. Leave out anything you aren't free to share.

## Customisation

The bundled [playbook](references/playbook.md) summarises what high-performing posts had in common across 1,862 posts by 35 education founders and creators. It shows patterns in one field, not guaranteed results.

If you work in another field, you can [build your own playbook](references/build_your_own_playbook.md). The included script ranks posts within each author, so large accounts don't drown out small ones. It needs Python 3 and no other packages.

## Repository structure

```
linkedin-ghostwriter/
├── SKILL.md                         Instructions Claude follows
├── references/
│   ├── playbook.md                  Patterns in high-performing posts
│   ├── interview_questions.md       40 questions, plus a two-week check-in
│   ├── profile_template.md          Starting point for your profile
│   ├── story_bank_template.md       Starting point for your stories
│   └── build_your_own_playbook.md   Guide to studying your own field
└── scripts/
    └── build_dataset.py             Ranks posts within each author
```

## Contributing

Issues and pull requests are welcome, especially:

- interview questions that draw out specific stories
- signs of AI writing the edit step misses
- playbooks from other fields, as summary findings only

Please use invented examples. Don't include your own private stories, customer details or posts collected from other people.

## License

Released under the [MIT License](LICENSE).
