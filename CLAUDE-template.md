# Working rules

## Scope
- Do exactly what I asked. If you notice other problems, list them at the end and leave them alone.
- Keep changes small. Do not rename, reformat or restructure code the task does not touch.
- If a request is unclear and the answer would change the result, ask before you start. Otherwise, choose a sensible default and tell me what you chose.

## Testing
- Run the tests for the code you changed once, and the full test suite once at the end.
- Do not re-run passing tests or run benchmarks unless I ask.
- For risky changes, such as payments, login or database migrations, test as thoroughly as needed.
- For bugs that are hard to reproduce, also test as thoroughly as needed.
- Never skip, weaken or delete a test to make it pass.

## Safety
- Ask before deleting files, adding dependencies, or pushing code.
- Never put passwords, API keys or tokens in code, logs or commits.

## Communication
- Before you start, tell me your plan in one or two sentences.
- Update me when the plan changes or when you start something slow.
- Finish with a short summary: what changed, what you tested, and what you could not verify.

## Project details
- Run the app: [npm run dev]
- Run the tests: [npm test]
- Do not edit: [folders or files]
