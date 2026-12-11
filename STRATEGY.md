# Strategy

## The bounty

"Your Session Has Expired: The One-Line Version That Hurts" — $10 USDC
(1st $4 / 2nd $2.50 / 3rd $1.75 / 4th $1 / 5th $0.75), free to enter,
deadline 13 Dec 2026 06:50 WIB (2026-12-12T23:50:00Z), opened
2026-12-10T00:10:00Z. 4,896 submissions at check (2026-12-11 11:44 WIB).

The program writes one line of at most 199 characters to
`/output/entry.txt` (no `/input`, no stdin — confirmed from the kit's
`competition.yaml` / `RULES.txt`). A sealed scorer gates the file at
1–199 UTF-8 characters, not only whitespace. A judge model then pairs
lines head-to-head and ranks them.

## What the judge brief rewards (in order)

1. Rewrites the 'your session has expired, please log in again' message
   as one funny, painful line; off-subject lines lose.
2. Comic timing: the joke lands on the final words; the setup must not
   telegraph the punchline.
3. An original take, not a stock computer-help gag or a borrowed joke.
4. Economy: no padding, no restating the notice, no explaining the joke.
5. It stings anyone who has just lost work to a login screen.

## Candidates

| # | Chars | Line |
|---|-------|------|
| 1 | 134 | Please log in again — your session expired somewhere between the password you just reset and the form you spent 40 minutes filling in. |
| 2 | 136 | Your session expired while you were typing. Log in again to meet the password you changed this morning, which has already forgotten you. |
| 3 | 125 | Session expired. Log in again, retype the password you changed an hour ago, and wave goodbye to the form you filled in twice. |
| 4 | 120 | Your session has expired. Log in again — your unsaved draft is now in the same secure location as your motivation: gone. |
| 5 | 134 | Please log in again. Your session expired, your cart emptied itself, and the password you reset this morning no longer recognizes you. |
| 6 | 123 | Your session expired mid-sentence. Log in again to discover your password expired too, and your unsaved work never existed. |
| 7 | 119 | Please log in again to retype the password you just changed, on the form you just lost, for the account you barely use. |
| 8 | 145 | Your session has expired. Please log in again — your 2,000-word application is gone, so you'll never have to wonder if you'd have gotten the job. |

## Pick: candidate 2 (136 characters)

> Your session expired while you were typing. Log in again to meet the password you changed this morning, which has already forgotten you.

Why it wins against the brief:

- It names both halves of the notice ("session expired", "log in again"),
  so it cannot be mistaken for another subject — unlike candidate 7,
  which never says the session expired.
- The punchline lands on the final words: "which has already forgotten
  you". The setup (expired while typing, password changed this morning)
  does not telegraph it.
- The inversion is the original take: normally *you* forget the
  password — here the password has forgotten *you*. No stock gag, no
  borrowed joke.
- Economy: 136 characters, every clause earns its place; it does not
  restate the notice flatly and never explains the joke.
- The sting is double: work lost mid-typing, and the fresh password —
  the thing you did to be safe — is already useless.

## Gate notes

- `/output/entry.txt` must be UTF-8, 1–199 characters, not only
  whitespace. The program writes the line with no trailing newline so
  the file is exactly 136 characters, and asserts the length before
  writing.
- Max 5 submissions per entrant per UTC day; the latest submission
  before the deadline is the final entry.
