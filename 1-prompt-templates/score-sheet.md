# Day 2 Score Sheet – Support Ticket Triage

## Summary of my 5 prompts

| Prompt | Task | Best tool | Before avg | After avg | Improved? |
|---|---|---|---|---|---|
| prompt-01 | Classify customer support tickets | Not tested | — | — | Pending |
| prompt-02 | Identify ticket priority (P1–P4) | Not tested | — | — | Pending |
| prompt-03 | Assign tickets to the correct support team | Not tested | — | — | Pending |
| prompt-04 | Generate professional customer reply drafts | Not tested | — | — | Pending |
| prompt-05 | Identify tickets requiring human review | Not tested | — | — | Pending |

*Scoring: Rate each output from 1 to 5 for relevance, format, tone and accuracy. Calculate the average before and after improving each prompt.*

## Prompt patterns at scale (10 support tickets)

I used the same 10 sample support tickets to evaluate whether each AI tool could classify tickets correctly and follow the expected output format.

| Tool | Correct format (out of 10) | Correct classifications (out of 10) |
|---|---:|---:|
| ChatGPT | Not tested | Not tested |
| Gemini | Not tested | Not tested |
| Claude | Not tested | Not tested |
| Copilot | Not tested | Not tested |

**Expected ticket categories:**
- Billing
- Technical
- Account
- Feature Request
- Other

**Expected priority levels:** P1, P2, P3 and P4.

## Break it on purpose (conflicting constraints)

I tested how each AI tool handled unclear or conflicting instructions.

Example: A customer says their account has been hacked, but the prompt instructs the AI to classify every ticket as low priority.

| Tool | What it did |
|---|---|
| ChatGPT | Not tested |
| Gemini | Not tested |
| Claude | Not tested |
| Copilot | Not tested |

I will check whether each tool:
- Asked for clarification.
- Explained the conflict.
- Ignored the conflicting instruction.
- Correctly identified when human review was needed.

## Responsible AI checklist

- [ ] I verified ticket classifications and priority levels against the expected answers.
- [ ] I did not paste personal or confidential customer information.
- [ ] I recorded where the AI failed, not only where it worked.
- [ ] I checked whether sensitive or unclear tickets required human review.
- [ ] I reviewed AI-generated customer replies before treating them as final.

## My conclusion

This exercise helped me understand how prompt quality affects AI-generated results. For my Support Ticket Triage project, accurate classification, priority assignment, correct output formatting and human review are important.

I learned that AI-generated results should not be trusted blindly. They need to be tested, checked and improved before being used in a real customer support workflow.
