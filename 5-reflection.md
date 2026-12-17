# Reflection

## What AI did well

- AI helped me understand how customer support tickets can be classified into different categories such as Billing, Technical, Account, Feature Request and Other.
- It helped identify ticket priority levels from P1 to P4 based on the urgency of the issue.
- AI generated professional reply suggestions that could save time for customer support teams.
- It helped me structure the project and generate Python code for features such as ticket classification and CSV processing.
- It made it easier to experiment with prompts and improve the output format.

## Where AI failed

- Sometimes AI returned invalid JSON, which caused errors when processing the results in Python.
- Some responses did not follow the exact output format expected by the application.
- AI could sometimes misunderstand the context of a ticket and assign an incorrect category or priority.
- Groq API rate limits interrupted testing and prevented me from processing more tickets at once.
- AI-generated replies sometimes needed human review to make sure they were appropriate and accurate.

## What I will do differently

- I will write clearer prompts with specific instructions and expected output formats.
- I will validate AI responses before using them in the application.
- I will test the project with different types of support tickets, including unclear and complex cases.
- I will use smaller batches when working with API limits.
- I will add proper error handling so that one failed AI response does not affect the entire application.
- I will keep human review as an important part of the workflow, especially for urgent or sensitive customer issues.

## Final Learning

This project taught me that building an AI application is not just about writing prompts or connecting an API. It also requires testing, debugging, validation and handling unexpected situations. I learned that AI can improve productivity, but human judgment is still important for reliable results.
