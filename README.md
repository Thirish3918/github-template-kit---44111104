# My AI Portfolio – Thirish Kesavan K

Welcome to my personal GitHub AI Portfolio!

This repository contains my learning activities, practical experiments, coding tasks, productivity work and AI mini-projects completed as part of the T.I.M.E. Generative AI Module.

## 👨‍🎓 Student Information

- **Name:** Thirish Kesavan K
- **Course:** BJDS
- **Programme:** T.I.M.E. Generative AI Module
- **Project ID:** AI-12
- **Project Name:** Support Ticket Triage

## About Me

I am Thirish Kesavan K, a Computer Science and Engineering student interested in Python programming, Artificial Intelligence, Data Science and Generative AI.

Through this module, I learned how to use AI tools for writing prompts, coding, debugging, data analysis and building simple AI applications.

I enjoy learning new technologies and building projects that solve real-world problems.

## Skills I Learned

- Python Programming
- Generative AI and Large Language Models (LLMs)
- Prompt Engineering
- AI-Assisted Coding and Debugging
- Streamlit Application Development
- Data Analysis using Pandas
- Groq API Integration
- JSON Processing and Validation
- CSV Data Processing
- Git and GitHub
- AI-Based Application Development
- Testing and Responsible AI Usage

## My Work

| Day | Folder | What is Inside |
|---|---|---|
| Day 1 | `day1/` | Hallucination log and AI tool comparison |
| Day 2 | `1-prompt-templates/` | Five useful prompts, before-and-after comparisons and score sheet |
| Day 3–4 | `2-ai-coding/` | AI-generated code, bug identification, fixes and explanations |
| Day 4 | `3-productivity/` | AI-generated summary, professional email and presentation outline |
| Day 5 | `4-ai-mini-project/` | Support Ticket Triage application |
| Day 5 | `5-reflection.md` | What AI did well, where it failed and what I learned |

## 🤖 Mini Project: AI-12 – Support Ticket Triage

**Project Description**

Support Ticket Triage is an AI-powered application built using Python, Streamlit, Pandas and the Groq API.

The application analyses customer support tickets and helps identify their category, priority and suitable support team.

It also generates explanations and suggested replies to help support teams manage customer issues more easily.

### Main Features

- Upload customer support tickets using CSV files.
- Automatically identify ticket categories.
- Classify tickets into P1, P2, P3 and P4 priorities.
- Assign tickets to suitable support queues.
- Generate AI-based reasoning for each ticket.
- Generate suggested customer replies.
- Identify tickets that need human review.
- Filter tickets based on priority.
- Download processed ticket data as a CSV file.

### Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- CSV
- Python-dotenv

### What I Learned from This Project

- How to connect a Python application with an AI API.
- How to process CSV files using Pandas.
- How to build a web application using Streamlit.
- How to generate structured JSON responses from an LLM.
- How to validate AI-generated responses.
- How to handle API errors and rate limits.
- How to debug application issues.
- Why human review is important in AI-based systems.

## My Learning Experience

During this module, I explored different AI tools and learned how they can help with coding, productivity and application development.

Building the Support Ticket Triage project gave me practical experience with Python, API integration, data processing and debugging.

I also understood that AI-generated results are not always correct and need proper validation and human review.

## Conclusion

This portfolio represents my learning journey through the T.I.M.E. Generative AI Module.

I look forward to improving my programming skills, exploring new AI technologies and building more real-world projects.
# Project Description

Support Ticket Triage System is an AI-powered web application developed using Python, Streamlit, Pandas and the Groq API.

The application helps support teams simplify the initial customer support ticket management process by analysing incoming tickets, identifying their categories and priorities, and assigning them to appropriate support queues.

It aims to reduce repetitive manual ticket classification, improve support team efficiency and provide AI-assisted ticket analysis and response suggestions.

## Objectives

- Simplify the initial customer support ticket triage process.
- Automatically analyse incoming support tickets.
- Classify tickets based on their categories.
- Identify ticket priority levels based on urgency.
- Assign tickets to appropriate support queues.
- Generate AI-assisted reasoning and draft replies.
- Identify tickets that require human review.
- Reduce repetitive manual ticket management tasks.

## Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- CSV
- Python-dotenv (if configured in the application)

## Features

**Ticket Processing:** Process customer support ticket information from the provided dataset.

**AI-Powered Classification:** Analyse ticket content and identify appropriate categories such as Technical, Billing, Account and other support-related issues.

**Priority Detection:** Classify tickets into priority levels (P1, P2, P3 and P4) based on their urgency and impact.

**Automatic Queue Assignment:** Assign classified tickets to suitable support teams or queues.

**AI-Assisted Reasoning:** Generate explanations for ticket classifications and priority decisions.

**Draft Reply Generation:** Generate suggested responses to help support teams respond to customer enquiries efficiently.

**Human Review Detection:** Identify tickets that require manual attention instead of relying entirely on automated decisions.

**Priority Filtering:** Filter tickets based on their assigned priority levels.

**Interactive Dashboard:** Display ticket statistics, classifications, priority distribution and triage results through a Streamlit interface.

**CSV Export:** Download the processed and triaged ticket information for further analysis.

## Project Files

| File Name | Description |
|---|---|
| app.py | Main Streamlit application |
| requirements.txt | Required Python libraries |
| README.md | Project documentation |
| .env | Environment variables and API configuration |
| sample_data/ | Sample customer support ticket dataset |
| screenshots/ | Application screenshots and output evidence |

*The file list above represents the documented project structure. Update it according to the actual files in your repository.*

## How to Run the Project

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Support-Ticket-Triage-System
```

### Step 3: Install the required libraries

```bash
pip install -r requirements.txt
```

### Step 4: Configure the Groq API key

Provide your Groq API key through the API-key input or environment variable configuration implemented in the application.

Never upload your private API key to GitHub.

### Step 5: Run the application

```bash
streamlit run app.py
```

### Step 6: Use the application

1. Upload the customer support ticket dataset.
2. Configure the AI model and API key.
3. Run the ticket triage process.
4. Review automatically classified tickets.
5. Examine priority levels and assigned support queues.
6. Review AI-generated reasoning and suggested replies.
7. Identify tickets requiring human intervention.
8. Download the processed ticket report as a CSV file.

## Testing and Improvement

The application was tested during development to identify errors and improve its functionality.

Some development improvements included:

- Improving ticket classification and priority detection.
- Refining automatic support queue assignments.
- Implementing structured AI responses.
- Improving JSON response validation.
- Handling invalid or incomplete AI responses.
- Troubleshooting Groq API integration.
- Handling API rate-limit errors.
- Implementing retry mechanisms for failed requests.
- Ensuring failed tickets remain available for manual review.
- Improving the dashboard and ticket filtering experience.

## Future Enhancements

- Support additional ticket input formats.
- Integrate email and customer support platforms.
- Improve classification accuracy.
- Implement advanced ticket filtering and sorting.
- Add ticket status tracking.
- Introduce historical ticket analytics.
- Support multiple AI models.
- Add role-based access for support teams.
- Implement database integration for persistent ticket storage.
- Improve automated testing and monitoring.

## Learning Outcomes

Through this project, I learned how to:

- Integrate Generative AI into a Python application.
- Develop interactive applications using Streamlit.
- Process structured datasets using Pandas.
- Integrate external AI APIs using Python.
- Design AI-powered classification workflows.
- Work with structured JSON responses and validation.
- Handle API failures, rate limits and retry mechanisms.
- Build practical data-processing pipelines.
- Debug and troubleshoot real-world application errors.
- Understand the importance of human oversight in AI-powered systems.

This project helped me understand how Generative AI can be applied to real-world customer support workflows by combining automated classification, prioritisation and intelligent ticket management.

📚 Learning and Experience
The T.I.M.E. Generative AI Module helped me improve my practical knowledge of AI tools, prompt engineering, Python programming and application development.

I learned that AI can improve productivity, but its outputs must be tested and verified before being used.

🙏 Acknowledgement
I would like to thank T.I.M.E. for providing the opportunity to learn and explore Generative AI through practical activities and individual project development.

This GitHub repository represents my individual learning journey, practical work and progress throughout the programme.
