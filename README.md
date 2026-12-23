# Getting More from Claude Opus 5.6

Twelve ready-to-use prompts, a formula for writing your own, a CLAUDE.md template and a demo you can repeat yourself.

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

## Start here

**New to Claude? Pick one:**

| | Claude app | Claude Code |
|---|---|---|
| **What it is** | A chat in your browser or on your phone | An assistant that works inside your project folder: it reads files, edits code and runs commands |
| **Good for** | Learning, planning, screenshots, short pieces of code | Real projects with many files |
| **Plan** | Free or paid | A paid plan or a Claude Console account. The free plan does not include it |

**Install Claude Code.** On Windows, open PowerShell and run:

```powershell
irm https://claude.ai/install.ps1 | iex
```

On macOS or Linux, open a terminal and run:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

**Start your first session.**

1. Open a new terminal in your project folder, type `claude`, and log in when it asks.
2. Ask "What does this project do, and how do I run it?" This changes nothing and shows you how Claude works.
3. Give it one small task, then read what it changed before you accept it.

**Two shortcuts to know.** Type `@` to point Claude to a file. To add a screenshot, drag it into the window, or copy it and press `Ctrl+V` (`Alt+V` on Windows).

## A formula for any prompt

A good prompt answers four questions:

| Part | Question | Example |
|---|---|---|
| **Goal** | What should be true at the end? | Users stay logged in after a refresh |
| **Context** | What does Claude need to see? | The login file, the error, a screenshot |
| **Limits** | What must not change? | Keep the design and the database as they are |
| **Check** | How will we know it works? | Log in, refresh, and still see the dashboard |

**Weak prompt:**

```text
Fix my login page.
```

**Strong prompt:**

```text
Users are logged out whenever they refresh the page. Find
out why and fix it, so they stay logged in until they log
out themselves.

The login code is in [file], and the console error is
attached. Do not change the design or the database.

To check it: log in, refresh, and confirm the dashboard
still opens. Then log out and confirm it does not.
```

The strong prompt never says how to fix the bug. It describes the result and the check, and leaves the method to Claude.

### Optional lines for any prompt

| When you want to | Add this line |
|---|---|
| Limit the time | "Aim for about 20 minutes." On long tasks, check that it finished, because it can stop early |
| Get a quick draft | "A quick rough version is fine." |
| Get polished work | "Other people will see this, so review it once more before you finish." |
| Know the wait | "Before you start, tell me roughly how long this will take." |

## How to use the prompts

Copy a prompt, replace the text in [brackets], and send it. Prompts 3, 7 and 9 need Claude Code. The others also work in the Claude app, as long as you attach the files Claude needs.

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
style I like. Using Remotion, make my video, [your clip and
script], look like it came from the same editor, and make
the style reusable for my next videos.

I will judge it by placing your frames next to the
screenshots: layout, colours, fonts, captions and spacing
should feel the same. Use my own name and content. Do not
copy the creator's logo, footage or text.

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

## Part 5: Everyday prompts

### Prompt 8: Find the real cause of a bug

```text
Expected: [what should happen]

Actual: [what happens instead]

Steps to repeat it: [steps]

The full error message is attached.

Find the root cause and fix it. It is fixed when the steps
above give the expected result, a new test fails without
your fix and passes with it, and all other tests still pass.

Keep the change small, and show me the evidence for the root
cause. If you are not sure of it, say so instead of guessing.
```

### Prompt 9: Understand an unfamiliar codebase

Use this in your first week on a team, or before your first open-source contribution.

```text
I am new to this codebase. Do not change anything.

Explain what it does and its main parts. Then follow one
real action, [a user logging in], from start to finish, and
name the file and function at each step.

End with the three files I should read first, and anything
that looks surprising or risky.
```

### Prompt 10: Review my code before I submit it

```text
Review [my changes / this file] as a careful senior
engineer. The goal of this change is [goal].

Look for bugs, missed edge cases, security problems and
missing tests. For each one, give the location, an input
that breaks it, and how serious it is. Skip matters of
style. If you find nothing serious, say so. Do not fix
anything yet.
```

### Prompt 11: Learn a concept properly

```text
Teach me [database indexing]. I already know [basic SQL].

Start with the problem it solves, then give one small
example and explain when not to use it. After that, ask me
five questions, one at a time, from easy to hard. Wait for
each answer. If I am wrong, give me a hint before you give
me the answer.
```

### Prompt 12: Practise a system design interview

```text
Act as the interviewer in a 45-minute system design
interview for a [junior backend] role. The question is
[design a URL shortener].

Let me lead. Ask one question at a time, challenge my weak
choices, and do not give me the solution. When I say "done",
score me on requirements, design, scaling and trade-offs.
Quote what I said, and name the two things I should practise
next.
```

## Common mistakes

| Mistake | What to do instead |
|---|---|
| Using one endless chat for everything | Start fresh for each new task. In Claude Code, type `/clear` |
| Accepting code you have not read | Ask "Explain this change to me in simple words", then read it yourself |
| Repeating "still not working" | Paste the exact error, and say what you tried and what you saw |
| Starting a big change with no plan | Type `/plan` before the task, and agree on the plan first |
| Asking for five things at once | Finish and check one, then ask for the next |
| Pasting passwords, API keys or customer data | Use placeholders. If a key has already leaked, replace it |
| Sharing your employer's code without asking | Check your company's rules on AI tools first |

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
| `/effort low` | Faster answers with less thinking, for simple work |
| `/effort medium` | The default for Opus 5.6, and a good starting point |
| `/usage` | See how much of your plan's limit you have used |
| `/plan` | Get a plan before Claude starts the work |
| `/clear` | Start a new conversation with an empty memory |
| `/compact` | Summarise a long conversation to free up space |
| `/rewind` | Go back to an earlier point in the conversation or the code |
| `/init` | Create a first CLAUDE.md for your project |
| `/doctor prompt-audit` | Find outdated or conflicting rules in your CLAUDE.md (2.1.283+) |

## Choosing a model

| Task | Start with |
|---|---|
| Screenshots, sketches, 3D and other visual work | Opus 5.6 |
| A hard problem with a clear score or a failing test | Opus 5.6 |
| Everyday features and bug fixes | Opus 5.6 at medium effort |
| Quick exchanges where you read every reply | Opus 5.6 at low effort, or Sonnet 5.6 |
| Large teams of agents, or work that runs for days | Fable 5.2 |

**Free plan:** you get Sonnet 5.6 by default, without Claude Code. The chat prompts work there, but I measured my result with Opus 5.6.

**Pro plan:** start with one small task. Long tasks can use up your limit quickly.

## Your first 10 minutes

1. Choose one slow or frustrating part of your own project.
2. Add the CLAUDE.md template.
3. Send Prompt 1 or Prompt 2.
4. Follow up with three specific changes, using Prompt 5.
5. Compare the result with what you had before.

## Sources

- Addy Osmani (Anthropic), [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), 21 December 2026
- [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) and [setup](https://code.claude.com/docs/en/setup)
- [Claude Code commands](https://code.claude.com/docs/en/commands)
- [CLAUDE.md documentation](https://code.claude.com/docs/en/memory)
- [Python-Markdown](https://github.com/Python-Markdown/markdown), the open-source library in the test

The three principles, the model table, the optional lines, several prompts and several testing rules are adapted from the article. The other prompts and rules are my own. This guide is independent and is not endorsed by Anthropic. Last checked on 23 December 2026.
