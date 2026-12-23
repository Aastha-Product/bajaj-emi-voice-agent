# Bajaj Finance EMI reminder voice agent

An outbound voice agent on Bolna. It calls a borrower, verifies them, says what is due, then records a payment date, creates a payment link or transfers to a human.

Mesa School case study with a mock API and mock data. Not affiliated with or endorsed by Bajaj Finance.

## Architecture

```mermaid
flowchart LR
  B[Borrower] <--> T[Telephony / web call]
  T --> S[STT: Deepgram nova-3 en, Sarvam saaras v4 hi]
  S --> L[LLM: GPT-4.1 mini, temperature 0.2]
  L --> V[TTS: Sarvam bulbul v3]
  V --> T
  L <--> A[Loan API: verify_loan, record_promise_to_pay, send_payment_link]
  L --> H[transfer_call to a human]
```

## Call flow

1. Greet as an AI on a recorded line and ask for the account holder. Anyone else hears nothing about the loan.
2. Ask for loan ID and date of birth, then `verify_loan`. Two failures: share nothing, offer a person.
3. Say the EMI and due date. If already paid, thank them and stop.
4. Pay later: read back date and amount, record only after a clear yes. Pay now: confirm amount, then send the link.
5. Dispute, job loss, hardship or a request for a person: transfer.

## Files

| Path | What it is |
|---|---|
| [agent/prompt.md](agent/prompt.md) | System prompt |
| [agent/tools/](agent/tools) | Tool JSON (keys and phone number are placeholders) |
| [agent/config.json](agent/config.json) | Voice, model and call settings |
| [deploy.py](deploy.py) | Creates or updates the agent through the Bolna API |
| [tests/eval_set.md](tests/eval_set.md) | Eval set |
| [tests/test_log.md](tests/test_log.md) | Test log |
| [deck/](deck) | Pitch deck source |

## Run it

Copy `.env.example` to `.env`, fill in the three values, then:

```
python deploy.py
```

## Status and limits

Text chat tests only so far (see the test log). Voice, latency and a real phone transfer are not yet measured. GPT-4.1 mini is being retired by Bolna on 31 December 2026, so the model needs to change after that.
