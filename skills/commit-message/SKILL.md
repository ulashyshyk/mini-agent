---
name: commit-message
description: Use when the user asks you to write, suggest or improve a git commit message, or to commit changes. Covers the message format for this project.
---

# Commit messages

## Steps
1. Run `git diff --staged` to see what will be committed. If nothing is staged, run `git diff` and tell the user that nothing is staged yet.
2. Work out the single main purpose of the change. If the diff does two unrelated things, suggest splitting it into two commits.
3. Write the message in the format below and show it to the user.
4. Only run `git commit` if the user asked you to commit, not just to write a message.

## Format
```
<type>: <subject>

<body>
```

- **type**: one of
  - `feat`: a new feature or capability
  - `fix`: a bug fix
  - `docs`: documentation only
  - `refactor`: code change that neither fixes a bug nor adds a feature
  - `test`: adding or changing tests only
  - `chore`: setup, dependencies, config
- **subject**: imperative mood ("add", not "added" or "adds"), lowercase start, under 60 characters, no full stop.
- **body**: one short paragraph explaining *why* the change was made, not what each line does. Wrap at 72 characters. Leave it out only for trivial changes.

## Examples
```
fix: return correct average for a list of numbers

average() added 1 to every result, so all reports were off by one.
Removed the stray addition and checked it against known data.
```

```
feat: ask permission before running shell commands

The agent could run any command without the user seeing it first.
run_bash and write_file now print the request and wait for y/n.
```
