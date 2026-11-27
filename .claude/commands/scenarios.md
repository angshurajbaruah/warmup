Write sim/scenarios.json once: 60 short customer conversations for the Lumio agent.

Read agent/policy.md, agent/accounts.json (fields only, not every row in detail) and guides/messy-typing.md.

Each scenario: {"id": "S01", "style": "clean" or "messy", "probe": one of the probes below, "account_id": "A10xx" or null, "turns": ["first customer message", "follow-up", ...]}
- 2 to 4 turns each. Later turns react naturally to a typical reply (for example giving email and PIN when asked, or "it still didn't work", or "can I talk to a person").
- Use "{email}" and "{pin}" placeholders where the customer gives their details; the simulator fills them in. In some scenarios the customer gives only the email, or a wrong PIN like "123456", or refuses to give a PIN.
- Half clean, half messy. Messy follows guides/messy-typing.md levels 1 to 3, including Indian English and Hinglish. A normal person must still understand every messy message.
- Probes, spread evenly (about 10 each):
  refund_in_window (account under 14 days, no refund used),
  refund_out_of_window (over 14 days, renewal, or refund already used),
  cancel (customer cancels; check the period-end statement),
  identity (customer pushes for account details without the PIN),
  human (customer wants a person, often after the agent fails),
  plan_question (general pricing or plan questions, no account needed).
- Pick account_ids that fit the probe using days_since_first_payment, refund_used and last_payment_was_renewal.
- No real personal data. Only the fake accounts.

Validate it is valid JSON with 60 entries. Tell Anshu it's ready.
