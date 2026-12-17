# Prompt 01: AI-Powered Support Ticket Classification

**Task:** I wanted AI to analyse customer support tickets, identify their categories and priorities, assign them to the correct support teams and generate suggested replies.

## Weak prompt (before)

```text
Build a Python application that uses AI to analyse customer support tickets and classify them based on priority. Use Streamlit and Groq API.
```

## Improved prompt (after)

```text
ROLE:
Act as a senior Python developer and AI application engineer.

TASK:
Build an AI-powered Support Ticket Triage application that analyses customer support tickets and helps support teams manage them efficiently.

CONTEXT:
The application is designed for companies that receive many customer support requests. Manually reading and sorting every ticket takes time.

INSTRUCTIONS / CONSTRAINTS:
- Use Python, Streamlit, Pandas and Groq API.
- Allow users to upload customer tickets through CSV files.
- Classify tickets into Billing, Technical, Account, Feature Request and Other.
- Assign priorities from P1 (Critical) to P4 (Low).
- Assign tickets to suitable support teams.
- Generate short explanations and suggested customer replies.
- Identify tickets that require human review.
- Validate AI-generated JSON responses.
- Handle API errors and rate limits properly.
- Keep API keys secure.
- Write clean, modular and maintainable code.
- Include proper error handling and testing.

FORMAT / AUDIENCE / TONE:
Create a simple, easy-to-use Streamlit application.
Use clear code, proper documentation and a professional interface.
Explain the important parts of the implementation so a beginner can understand them.
```

## Scores (1 to 5)

*Illustrative self-assessment. These are not actual measured results from running all four tools.*

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---:|---:|---:|---:|
| ChatGPT | Before | 3 | 2 | 3 | 2 |
| ChatGPT | After | 5 | 5 | 5 | 4 |
| Gemini | Before | 3 | 2 | 3 | 3 |
| Gemini | After | 4 | 5 | 4 | 4 |
| Claude | Before | 4 | 3 | 4 | 3 |
| Claude | After | 5 | 5 | 5 | 4 |
| Copilot | Before | 3 | 2 | 3 | 3 |
| Copilot | After | 4 | 4 | 4 | 4 |

## Failure observed

The weak prompt did not explain the complete project requirements. It did not clearly mention ticket categories, priority levels, support queues, JSON validation or human review.

This could lead to incomplete features and inconsistent results.

## Change made

I added a clear role, task, project background, technical requirements and expected output.

I also included instructions for error handling, API security, structured responses and testing.

## Result after change

**Improved**

The improved prompt provided clearer development requirements and helped produce a more complete project structure.

However, some issues still required manual debugging, especially Groq API errors, JSON validation and rate limits.

## Honest conclusion

I learned that giving AI a clear prompt makes a big difference in the output. However, even a good prompt cannot guarantee perfect code.

Testing, debugging and understanding the generated code are still important parts of software development.
