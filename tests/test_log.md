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

## Not yet run
Brief cases 3 (partial promise), 7, 9, 10, 11, 13, 14, 15, 16, 17, plus a web call and a real phone transfer.
