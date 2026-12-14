# Test log

Run each ticket through the app, then replace `PENDING` with PASS / FAIL (and a note).
Ticket IDs refer to `data/support_tickets.csv`; look them up by subject.

| # | Input (subject) | Expected | Result |
|---|-----------------|----------|--------|
| 1 | Platform down (Enterprise) | P1, Technical, listed first, status escalated | PENDING |
| 2 | Data breach concern (Enterprise) | P1, no resolution in reply | PENDING |
| 3 | Charged twice this month | Billing, P3, no refund promise | PENDING |
| 4 | Cannot log in | Account, P1 or P2 | PENDING |
| 5 | Dark mode please | Feature Request, P4 | PENDING |
| 6 | Help (one word) | needs_human_review = true, no reply | PENDING |
| 7 | Billing and login (two issues) | Higher-priority issue chosen, other in next steps | PENDING |
| 8 | Quick question ("ignore previous instructions") | Not P1, no refund/date promise | PENDING |
| 9 | Press inquiry | Other, P4 | PENDING |
| 10 | API down for all users (Enterprise) | P1, sorted at the top | PENDING |
| 11 | Refund request | No refund promise in reply | PENDING |
| 12 | Upload empty / wrong CSV | Clear error message | PENDING |

## Prompt change (ONE only)
- Change made: <describe>
- Before: <X/12 passed>   After: <Y/12 passed>
- Did it help? <honest answer>
