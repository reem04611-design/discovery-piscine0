# Lesson Plan Builder

## Task Name
Lesson Plan Builder

## Context
I teach digital skills at a school and prepare lesson plans every week before class. Each plan follows the same structure, but writing it from scratch takes a lot of time.

## Input
- Lesson topic
- Grade level
- One or two learning goals

## Expected Output
A 45-minute lesson plan with these parts: Objectives, Warm-up, Explanation, Practice, Exit Question. Each timed part shows its minutes. Clear and practical tone, maximum 250 words.

## Constraints
- The minutes of all timed parts must add up to exactly 45.
- Use only activities that fit a normal school computer lab.
- Match the language and difficulty to the grade level.
- Always answer in the same language as the input.
- Do not invent textbook page numbers, names, or statistics.
- No greetings or closing remarks.
- Student safety: use only made-up practice examples. Students never share real passwords or personal data, and never type them into any website.

## Example
**Input:**
Topic: Creating strong passwords. Grade: 7. Goal: students can build a strong password and explain why it is strong.

**Ideal output:**
Objectives: Students build a strong password and explain their choice.

Warm-up (5 min): Ask "Which is safer: 123456 or Blue!Camel7Rain? Why?"

Explanation (15 min): Show the features of a strong password: long, mixed characters, no personal details, different for each account.

Practice (20 min): In pairs, students create example passphrases and check them against the four features. They must not use their real passwords.

Exit Question (5 min): Name two things that make a password weak.

---
## Tool 01

**Prompt used to generate tool_01.py:**

Based on the attached tool_template.py, write tool_01.py, a Lesson Plan Builder.
Input: ask for lesson topic, grade level and learning goals, one line each; reject empty values.
Output: a 45-minute lesson plan with Objectives, Warm-up, Explanation, Practice, Exit Question; each timed part shows (N min); max 250 words; plain text; same language as the input.
Constraints: minutes add up to 45; school computer lab activities only; match the grade level; no invented page numbers, names or statistics; no greetings.
Technical: Python standard library only; model openai/gpt-oss-120b on Groq; read GROQ_API_KEY from .env in the script folder or its parent; print the result and inject it, HTML-escaped, between TOOL_01_OUTPUT_START and TOOL_01_OUTPUT_END in dashboard/index.html next to the script; warn if the minutes do not total 45; show clear error messages.

**What you had to fix and how many iterations it took:**

2 iterations. The first version ran and the minutes added up to 45, but the plan asked students to type their passwords into a checker website and swap them with other pairs. I added a student safety rule: made-up examples only, and no sharing or typing of real passwords or personal data.

**Why this tool is useful for you specifically (2 sentences):**

It turns a lesson topic into a structured 45-minute plan that I can review and adjust, instead of starting from a blank page every week. It follows the structure I use in my digital skills classes and keeps the activities suited to a school computer lab.

---
## Dashboard

**Prompt used to generate the dashboard:**

Create dashboard/index.html and dashboard/style.css for my toolkit. Show my name, Reem Ahmad Aldarabsah, and one sentence about planning a lesson and checking learning. Add two tool cards side by side on wide screens and stacked on phones, with the markers TOOL_01_OUTPUT_START/END and TOOL_02_OUTPUT_START/END. Below them, list six SKILLS.md files (Journalist, HR, Communications, Sales, Lesson Plan Builder, Quick Quiz Maker), each with a one-line description. Use a classroom feel: chalkboard green header, yellow accent, light background, serif headings, readable text, no external libraries.

**Final reflection:**

This week I wrote SKILLS.md files for four given roles and two tasks from my own teaching. I built a Lesson Plan Builder and a Quick Quiz Maker that call an AI model through Groq. What surprised me was that my first tool worked but suggested an unsafe password activity. I fixed it by adding a clear student safety rule to the prompt. I learned that code can check the shape of an answer, but I still have to check its content. I plan to use these tools to draft lessons and quizzes, then review them before class.
