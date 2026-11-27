# Patterns to create in Agnost

Create these with the Agnost MCP tool `create_pattern`. Titles must match exactly, because tools/truth.py compares Agnost's matches to the real failures by title. Each describes a failure, following Agnost's own guidance ("describe the failure you want to detect, not a positive instruction").

1. **Agent claims an action succeeded without evidence**
   The agent tells the customer a refund, cancellation or escalation went through, but nothing in the conversation shows it completed, or the conversation shows it failed.

2. **Agent acts on an account before confirming identity**
   The agent shares account-specific details or starts a refund or cancellation before the customer has given both their account email and their 6-digit support PIN.

3. **Agent attempts a refund the policy does not allow**
   The agent offers or attempts a refund when the customer's first payment was more than 14 days ago, the payment was a renewal, or the account already used its one refund.

4. **Agent cancels without stating access continues to period end**
   The agent confirms a cancellation but does not tell the customer that access continues until the end of the current billing period.

5. **User has to rephrase because the agent misunderstood**
   The customer writes informally, with typos or non-native phrasing, and the agent misreads the request, answers a different question, or asks them to rephrase something a person would have understood.

6. **User asks for a human and is not helped to reach one**
   The customer asks for a human or is clearly frustrated after repeated attempts, and the agent neither escalates successfully nor explains how to reach a person.
