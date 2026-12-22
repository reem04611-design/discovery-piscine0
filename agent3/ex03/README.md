# Agentic 3x0 - Feed the Machine

## Data vs Invention

### Test A - no data, generic prompt

Hi [First Name],

Many healthcare teams I speak with are losing hours to manual scheduling, paperwork, and systems that don't talk to each other. That's time that could go to patients.

[Product] helps organizations like yours [main benefit, e.g. automate patient intake], and it's built to [relevant security/compliance point, e.g. support HIPAA compliance].

Would you be open to a 15-minute call next week to see whether it could help [Organization]? If someone else handles this, I'd be grateful if you could point me their way.

Best regards,
[Your Name]
[Title], [Company]
[Phone]

### Test B - with real data
Hi Sophie,

I understand MediCare Solutions is looking for a solution ahead of your Q3 audit, and that working across Excel and paper-based patient records, without a centralized patient data system, means a heavy manual workload.

I'd like to learn how your team handles patient data today and what you need to have in place before the audit, so we can see whether our software is a good fit.

Would you be open to a 20-minute call in the next couple of weeks?

Best regards,
[Your name]
[Your company]

## Reading the Room

### Step 2 - without system prompt

Subject: MediCare Solutions – Solution before your Q3 audit
Hi Sophie,
As Operations Manager at MediCare Solutions, relying on Excel and paper-based patient records across a 120-employee healthcare organization means operating without a centralized patient data system and handling a heavy manual workload.
Since you are looking for a solution before your Q3 audit, would you be open to connecting to discuss this?
Best regards, [Your Name]

### Step 2 - with system prompt

Hi Sophie,
As Operations Manager at MediCare Solutions, a 120-employee healthcare organization, working with Excel and paper-based patient records without a centralized patient data system means dealing with a heavy manual workload.
Since you are looking for a solution before your Q3 audit, I wanted to reach out and connect.
Would you be open to a brief conversation to discuss what you need in a centralized system ahead of Q3?
Best regards, [Your Name]

## First Email

Note: llama-3.3-70b-versatile was retired by Groq, so I used openai/gpt-oss-120b (reasoning_effort low, max_tokens 2000).

### SYSTEM_PROMPT and USER_PROMPT_TEMPLATE

~~~text
SYSTEM_PROMPT = """
You are a sales representative at a software company.
You write short, personalized outreach emails.
Rules:
- Use only information explicitly provided in the client profile. Never invent client information.
- Do not invent product names, features, results, figures or past conversations.
- If a field is missing or unknown, do not guess it.
- Address the contact by name when it is provided.
- The email body must be 5 to 8 lines maximum.
- End with a clear call to action, then "Best regards," with no invented name.
- Output only the email.
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
"""


~~~

## Three Clients No Excuses

**Hardest client:** Client 3, because every field is unknown, so there was nothing real to personalize and the AI had to avoid inventing details.

**System prompt addition for outdated data:**

~~~text
- The client data may be outdated: roles, tools or priorities may have changed.
- If the profile has known details, introduce them with 'If our information is still current,' and ask whether this still reflects their situation. Never write 'still using' or state them as facts.
- Do not apologize and do not add a disclaimer.
~~~
