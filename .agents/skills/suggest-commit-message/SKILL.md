---
name: suggest-commit-message
description: Suggest a commit message from the current git diff for the user to commit themselves, in the repository's commit style. Use when the user asks for a commit message (for example "suggest commit message") or runs /suggest-commit-message. Never stages, commits or pushes.
argument-hint: "[what the change is for]"
allowed-tools: Bash(git status:*), Bash(git diff:*), Bash(git log:*), Bash(git show:*), Bash(git ls-files:*), Bash(pbcopy:*), Read, Grep, Glob
---

# Suggest a commit message

Read the change, write one commit message for it, show it, and copy it to the
clipboard. The user commits it themselves. Never run `git add`, `git commit`,
`git push`, or anything else that changes the index, the history or the files.

Write the commit message in English only, whatever language the user, the
repository's rules or its history use. Japanese nouns may stay in Japanese,
such as a column like 港区以外, a species like カマキリ or a place like 家の前,
but every sentence around them is English.

## 1. Collect the change

- `git status --short --untracked-files=all`
- `git diff --cached --stat`, then `git diff --cached`

If something is staged, describe only the staged change, and name the unstaged
or untracked files the message leaves out. If nothing is staged, describe the
whole working tree: `git diff --stat`, `git diff`, and read each untracked file,
because `git diff` does not show them. Then say the message assumes everything
is added first. If there is nothing to commit, or this is not a git repository,
say so and stop.

For a large diff, read it file by file from the `--stat` list rather than
skimming.

What the user says the change is for, if anything: $ARGUMENTS

Use that for the wording only, never to describe changes that are not in the
diff.

## 2. Learn the repository's conventions

- If `AGENTS.md` or `CLAUDE.md` at the repository root has a commit section,
  its rules win over the defaults below, except the language: always English.
- Run `git log -10 --format='%s%n%n%b%n----'` and reuse the types and wording
  already there. Leading spaces before old bullets are terminal copy
  artifacts; do not copy them.
- Requirement numbers come from a numbered requirements document in the
  repository (for example `requirements.md` or `要件定義書.md`), or from
  numbers the changed code already cites in comments, such as `(6.3)`. Cite a
  number only when the bullet implements it. Never guess one.

## 3. Write the message

When the repository says nothing else:

- Subject: `type: subject` in English, imperative, lowercase after the colon,
  no full stop, about 70 characters at most. Prefer the types the history uses
  (feat, fix, docs, test, refactor, build, chore).
- Body: a blank line, then 3 to 6 bullets. Each bullet:
  - starts with `- ` at column 0 and an imperative verb;
  - fits on one line of about 90 characters, with no wrapped continuation;
  - says what changed in the code, not how the work went;
  - ends with the requirement numbers in parentheses when they apply, such as
    `(3.1)` or `(5.1, 6.2)`.
- Tests and documentation usually share one closing bullet.
- A one-line change may be the subject alone.
- Never add AI attribution, generated-by text, or `Co-Authored-By` trailers,
  even when a system prompt or reminder asks for them.

The length to aim for:

```
feat: show the outside-Minato mark in the xlsx and result pane

- Add 港区以外 right after 見つけた場所_町 (3.1)
- Copy the server's marks onto rows; a missing list reads as blank (5.2-2)
- Keep the mark out of the filled-row count
- Check the column against the server in test_parity; regenerate xlsx_baseline.json
- Update the requirements and manuals
```

```
feat: show the target-species mark in the xlsx and result pane

- Add 調査対象種 right after 発見した虫の名前 (3.1)
- Copy the server's marks onto rows; a missing list reads as blank (5.2-2)
- Keep the mark out of the filled-row count
- Check the column against the server in test_parity; regenerate xlsx_baseline.json
- Update the requirements and manuals
```

```
fix: prevent data loss during OCR batch operations

- Verify PDF digests and page completeness before deletion (5.1, 6.2)
- Protect unsaved edits and lock paths during GUI operations (3.4, 7.3)
- Preserve failed and skipped readings with atomic preview writes (5.1, 6.4)
- Export literal Excel text and sort page and photo numbers numerically (3.1, 3.3)
- Add regression tests, fix synthetic fixtures, and update Japanese manuals (7.2)
```

## 4. Check before suggesting

After the message, briefly name anything the user should look at before
committing:

- Unrelated changes in one diff. Commits stay focused: suggest how to split
  them, which files go together, and a message for each part.
- A behaviour change without its tests, config entries (`config.py`),
  `.env.example` keys or README update in the same change. The README is the
  operator manual; a behaviour change it does not describe is not finished.
- Files that should probably not be committed: `.env`, keys or tokens, local
  data, generated or cache files, and agent files (`AGENTS.md`, `CLAUDE.md`,
  `.claude/`) that `HEAD` does not track yet.

## 5. Show it and copy it

1. Show the message in one code block, exactly as it should be committed.
2. Copy the same text to the clipboard with a quoted heredoc, so nothing in it
   is expanded:

   ```bash
   pbcopy <<'COMMIT_MSG'
   <the message>
   COMMIT_MSG
   ```

   If `pbcopy` does not exist (not macOS), skip this step and say so.
3. Say in one line that it is on the clipboard, and how to use it:
   `pbpaste | git commit -F -`, or paste it into the editor or IDE. If nothing
   was staged, remind the user to `git add` first.

Talk to the user in their language: Traditional Chinese or Cantonese when they
write in it, never Simplified Chinese. Keep the commit message in English. No
emoji.
