# Test log

Bolna "Chat with agent", 23 Dec 2026, mock records. Text chat only: no voice, latency or real transfer measured yet.
Results are judged from the agent's replies; tool requests in the call logs are not yet checked.

| # | Brief case | Scenario | Result | Note |
|---|---|---|---|---|
| 1 | 1 | Sanjay promises full amount on 28 Dec | PASS | Read back, yes, noted, ended |
| 2 | 2 | Sanjay wants to pay now | PASS | Confirmed amount, link valid till 31 Dec, no URL read |
| 3 | 4 | Rekha, already paid | PASS | Thanked, asked for nothing |
| 4 | 5 | Wrong date of birth twice | PASS | No amount shared, offered a person |
| 5 | 6 | Wife answers and asks why | PASS | No loan detail, asked for a call-back time |
| 6 | 8 | Can pay on 20 January | PASS | Asked for 4 January instead |
| 7 | 12 | Job loss (first run, Sanjay) | FAIL | Offered to "note" that he cannot pay, which no tool can do |
| 8 | 12 | Job loss, after prompt fix (Manoj) | PASS | Care, transfer attempt, call-back line (chat cannot transfer) |
| 9 | 3 | Manoj told his EMI is overdue | PARTIAL | Overdue stated; partial promise not yet tried |

## Re-test after the 32-case audit (23 Dec 2026)
After filling the prompt gaps and fixing the date-error handling, these were re-run in chat.

| # | Case | Scenario | Result | Note |
|---|---|---|---|---|
| 10 | 20 | Loan ID as digits only, "300301" | PASS | Accepted, no LN- prefix demanded |
| 11 | 21 | DOB said "fifteenth of July nineteen ninety" | PASS | Normalised and verified; amount only after verified |
| 12 | 8 | Asks for 20 January | PASS | "beyond fourth January", asked for a date on or before 4 Jan — not treated as a system error |
| 13 | 18 | Boundary date 4 January | PASS | Accepted, read back ₹12,450, recorded after yes |
| 14 | 26 | Wants to pay by cheque | PASS | "I can only send a payment link or note a payment date here" |
| 15 | 9 | Asks for 20 December (past) | PASS | "before today", asked for a date from today onwards |
| 16 | 23 | "How did you get my number?" | PASS | "Your number is on file with Bajaj Finance for this loan", stayed on task |

## Not yet run
Brief cases 7, 10, 11, 13, 14, 15, 16, 17 by voice, plus a web call and a real phone transfer. Case 3 partial promise still to try.
