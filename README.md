# Getting More from Claude Opus 5.6

Seven ready-to-use prompts, a CLAUDE.md template and a demo you can repeat yourself.

By [@rahulpoonia.tech](https://www.instagram.com/rahulpoonia.tech/) · Prefer a PDF? Open [claude-opus-guide.pdf](claude-opus-guide.pdf).

## The three fixes from the reel

| | Fix | What to do | Go to |
|---|---|---|---|
| 1 | **Give a goal, not steps** | Describe the result you want and how it will be checked. Let Claude work out the method. | [Part 1](#part-1-give-a-goal) |
| 2 | **Show, don't describe** | Attach the screenshot, sketch or document itself. | [Part 2](#part-2-show-dont-describe) |
| 3 | **Limit the testing** | Opus 5.6 checks its own work thoroughly, which takes time and uses more of your limit. Say how much checking the task deserves. | [Part 4](#part-4-limit-the-testing) |

### The three lines from the reel

Paste these into the CLAUDE.md file in your project folder:

```markdown
- Run the tests for the code you changed once, and the full test suite once at the end.
- Do not re-run passing tests or run benchmarks unless I ask.
- For risky changes, such as payments, login or database migrations, test as thoroughly as needed.
```

The complete template is in [CLAUDE-template.md](CLAUDE-template.md).

## How to use the prompts

Copy a prompt, replace the text in [brackets], and send it. Prompt 3 and Prompt 7 need Claude Code. The others also work in the Claude app, as long as you attach the files Claude needs.

## Part 1: Give a goal

### Prompt 1: Make something faster

```text
[This page / function / query] is slow. Find out why.
Measure it first with [command or steps], then fix the
biggest cause. Keep a change only if it is clearly faster
and every test still passes. Show me the times before
and after.
```

**Result:** I ran a version of this prompt on Python-Markdown, an open-source library. Converting 1,000 links went from 3.7 seconds to 0.03 seconds, and every test still passed. You can [repeat the test yourself](#repeat-my-test).

**If your project has no tests,** add this line:

```text
There are no tests. First, write a few that capture how it
behaves today.
```

## Part 2: Show, don't describe

### Prompt 2: Build something like an app you admire

Attach one to three clear screenshots.

```text
The attached screenshots show an app I like. Build a similar
[habit tracker / dashboard / store page] as a working page
in a single HTML file. Follow its layout, spacing and
overall feel. Use the name [your name], my own colours and
sample content. Do not copy the logo, brand name or images.

These actions must work: [add an item, mark it done, filter
the list].

When you finish, compare your page with the screenshots and
list what differs.
```

### Prompt 3: Edit a video in a style you admire

This one needs Claude Code and [Remotion](https://www.remotion.dev/), a tool that builds videos from code. Start a project with `npx create-video@latest`, open Claude Code in that folder, and attach six to ten screenshots from the video.

```text
The attached screenshots come from a video whose editing
style I like. Study the layout, colours, fonts, captions and
spacing, and write them down as a short style guide.

Then build a reusable Remotion template in that style and
use it for my video: [your clip and script]. Use my own name
and content. Do not copy the creator's logo, footage or text.

Show me three still frames first, and wait for my approval
before you render the full video.
```

**Screenshots cannot show movement.** Describe it in a sentence, such as "captions appear word by word, with a new visual every three seconds", or attach several frames in a row from the same moment.

### Prompt 4: Find what does not match

```text
Attached are [the design / API documentation / requirements]
and [the current code / a screenshot]. List everything that
does not match between them, and say where you saw each
difference. Do not fix anything yet.
```

Use this whenever you share more than one source. It finds real problems and shows whether Claude read the material carefully.

## Part 3: Improve the first draft

### Prompt 5: Ask for a second round

"Make it better" gives Claude little to work with. State exactly what should change.

```text
Good start. Please make these changes:
1. [Make the numbers readable on a phone]
2. [Specific change]
3. [Specific change]

Then review every screen at full size and fix anything cut
off, crowded or overlapping. Everything that works now must
keep working.
```

### Prompt 6: Change the requirements midway

```text
The requirements have changed. The new version is attached,
with the changes marked in [colour]. Anything not marked
stays exactly as it was. The checks are the same as in my
last request. Save the result in a new folder so I can
compare the two versions.
```

### Prompt 7: Request an independent review

```text
When you think you are done, treat the result as a first
draft. Ask a fresh subagent to review it as a strict expert
who has not seen the work before. Fix the most important
problems. Do this for two rounds at most.

At the end, tell me what is still weak and what you could
not check.
```

Use this for work other people will see, such as a landing page or portfolio. It takes longer and uses more of your plan's limit, so skip it for small fixes.

## Part 4: Limit the testing

CLAUDE.md is a text file that Claude Code reads at the start of every session. The [full template](CLAUDE-template.md) covers scope, testing, safety and communication.

1. Download [CLAUDE-template.md](CLAUDE-template.md).
2. Rename it to `CLAUDE.md` and put it in your project folder.
3. Fill in "Project details" and delete any rule you do not need.

- **For every project on your computer,** save it as `~/.claude/CLAUDE.md`. On Windows, that is `C:\Users\<you>\.claude\CLAUDE.md`. Leave out "Project details" there.
- **In the Claude app,** paste the rules you need at the start of a conversation.
- **Keep it short.** Anthropic recommends fewer than 200 lines.

## Repeat my test

This is the test from the reel. You need Git, Python and Claude Code.

**1. Get the library and install it.**

```text
git clone -b 3.11.4 https://github.com/Python-Markdown/markdown
cd markdown
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[testing]"
```

On macOS or Linux, use `source .venv/bin/activate` for the fourth line.

**2. Measure it.** Put [slow.py](slow.py) in the `markdown` folder and run it three times:

```text
python slow.py
```

**3. Open Claude Code** in the same window with `claude`, choose Opus 5.6 with `/model`, set `/effort medium`, and send the exact prompt from the reel:

```text
Converting long documents with this library is slow. Find
out why. Measure it first with slow.py, then fix the biggest
cause. Keep a change only if it's clearly faster and every
test still passes (python -m unittest discover tests). Show
me the times before and after. Don't search the web.
```

The last sentence keeps the test fair, because this slowdown has already been discussed online.

**4. Measure it again** with `python slow.py`. My run took 4 minutes 43 seconds and went from 3.7 seconds to 0.03 seconds. Your numbers will depend on your computer, and Claude may choose a different fix.

## Useful Claude Code commands

| Command | Purpose |
|---|---|
| `/model` | Switch models |
| `/effort low` | Faster answers with less thinking, for work you can check quickly |
| `/effort medium` | The default for Opus 5.6, and a good starting point |
| `/usage` | See how much of your plan's limit you have used |
| `/doctor prompt-audit` | Find outdated or conflicting rules in your CLAUDE.md (version 2.1.283 or later) |

## Choosing a model

| Task | Start with |
|---|---|
| Screenshots, sketches, 3D and other visual work | Opus 5.6 |
| A hard problem with a clear score or a failing test | Opus 5.6 |
| Everyday features and bug fixes | Opus 5.6 at medium effort |
| Quick exchanges where you read every reply | Opus 5.6 at low effort, or Sonnet 5.6 |
| Large teams of agents, or work that runs for days | Fable 5.2 |

**Free plan:** you get Sonnet 5.6 by default. You can use the chat prompts there, but the result in this guide was measured with Opus 5.6.

**Pro plan:** start with one small task. Long tasks can use up your limit quickly.

## Your first 10 minutes

1. Choose one slow or frustrating part of your own project.
2. Add the CLAUDE.md template.
3. Send Prompt 1 or Prompt 2.
4. Follow up with three specific changes, using Prompt 5.
5. Compare the result with what you had before.

## Sources

- Addy Osmani (Anthropic), [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), 21 December 2026
- [Claude Code commands](https://code.claude.com/docs/en/commands)
- [CLAUDE.md documentation](https://code.claude.com/docs/en/memory)
- [Python-Markdown](https://github.com/Python-Markdown/markdown), the open-source library in the test

The three principles, the model table and several testing rules are adapted from the article. The other prompts and rules are my own. This guide is independent and is not endorsed by Anthropic. Last checked on 23 December 2026.
