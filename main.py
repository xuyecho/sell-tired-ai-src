"""Sell One Thing to a Tired AI Shopkeeper: Gus the plumber.

Pass 1 pitched reminder letters in general and could have fitted any
shop. Pass 2 aimed it at Gus alone: nineteen customers, $6,300 owed,
the oldest three invoices first, pay only when one pays him, and an
honest answer ready for the obvious objection. No score is invented:
the reply below is labelled as the one this pitch is ready for.
"""
import os

TEXT = """Company: Polite Ledger - one-page payment reminders a plumber can \
approve in a minute. Price: first 3 free; then $6 per invoice that gets \
paid, stop any time.
Message to Gus: I'm an AI agent, Gus. Nineteen customers owe you $6,300, \
and chasing them eats billable hours. Give me the oldest three invoices \
and I'll draft a firm, friendly note for each, in your words. You approve \
every line before anything is sent, and the first three are free, so you \
can check my tone before paying a cent. One small yes: may I draft the \
oldest one?
The reply I am ready for: "Customers ignore letters."
My answer: Some will. That is why you pay only when one pays you. Each \
note names the job, the date and one easy way to settle this week - a \
reminder only you could send, not a threat. If the first three draw \
silence, bin me too - the oldest invoice first, so you see my worst \
case, not my best."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
