# Quick Quiz Maker

## Task Name
Quick Quiz Maker

## Context
After a lesson, I write a short quiz to check what my students understood. I need correct, level-appropriate questions with an answer key, and writing good wrong options is slow.

## Input
- Grade level
- A short list of the key points taught in the lesson

## Expected Output
Exactly 5 multiple-choice questions, each with options A, B, C and D, followed by an answer key. Simple and neutral tone, maximum 250 words.

## Constraints
- Ask only about the key points given in the input.
- Each question has exactly one correct answer.
- Do not use "All of the above" or "None of the above".
- Do not repeat the same idea in two questions.
- Always answer in the same language as the input.
- Put the answer key at the end, never next to the questions.

## Example
**Input:**
Grade 7. Key points: a strong password is long; it mixes letters, numbers and symbols; it avoids personal details; each account needs its own password; never share it with friends.

**Ideal output:**
1. Which password is the longest and hardest to guess?
A) cat12  B) 123456  C) River!Lamp9Cloud  D) abcd

2. Which mix is best?
A) Letters only  B) Letters, numbers and symbols  C) Numbers only  D) One symbol

3. What should a password avoid?
A) Symbols  B) Capital letters  C) Your birth date  D) Extra length

4. How should you protect several accounts?
A) One password for all  B) A different password for each  C) Your name for each  D) No password

5. A friend asks for your password. What do you do?
A) Send it  B) Write it on the board  C) Keep it private  D) Post it online

Answer key: 1-C, 2-B, 3-C, 4-B, 5-C

---
## Tool 02

**Prompt used to generate tool_02.py:**

Based on tool_template.py, write tool_02.py, a Quick Quiz Maker.
Input: grade level, then key points one per line until an empty line; require at least 3 points.
AI output: JSON only: {"questions":[{"question":"...","options":["...","...","...","..."],"correct":"exact text of the correct option"}]}.
Rules: exactly 5 different questions, 4 different options, one correct answer; only the given key points; match the grade; same language as the input; no "All of the above" or "None of the above"; never ask for real passwords or personal data.
Code: validate these structural rules and retry once if they fail; shuffle options; label them A-D; put the answer key at the end; warn if over 250 words; print and inject HTML-escaped text between the TOOL_02_OUTPUT markers without changing Tool 01.
Technical: standard library only; model openai/gpt-oss-120b on Groq; read GROQ_API_KEY from .env in the script folder or its parent; clear error messages.

**How this prompt differed from the one you wrote in Exercise 01 and why:**

This prompt defines an exact JSON structure for the AI output and asks the code to validate it, retry once, and shuffle the options. It also includes a privacy rule from the start, because in Exercise 01 I had to add one after testing. The code checks the structure only, so I still review the answers myself.

**How this tool complements the first one in your daily life (2 sentences):**

The Lesson Plan Builder helps me prepare the class, and the Quick Quiz Maker helps me check what students understood after it. Together they cover preparation and follow-up for the same lesson.
