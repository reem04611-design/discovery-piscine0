# Study Notes Summarizer

## Task Name
Study Notes Summarizer

## Context
During my studies I read long articles and documentation pages before exercises and evaluations. I summarize them so I can review the key ideas quickly.

## Input
A block of text pasted by the user (an article, a lesson or a documentation page).

## Expected Output
Plain English in three parts: "Main idea" (one sentence), "Key points" (3 to 5 bullets) and "Check yourself" (2 questions). Simple tone for a beginner, 150 words maximum.

## Constraints
- Use only information found in the input text.
- Explain any technical term in simple words, based on the text.
- If the input is too short to summarize, say so instead of adding content.
- No greetings and no introduction.

## Example
**Input:**
Git is a version control system. It records changes to files over time. A commit is a saved snapshot of the project. Pushing sends local commits to a remote server such as GitHub.

**Ideal output:**
Main idea: Git tracks the history of a project and lets you share it.

Key points:
- Git is a version control system, a tool that records file changes over time.
- A commit is a saved snapshot of the project.
- Pushing sends your commits to a remote server such as GitHub.

Check yourself:
1. What is a commit?
2. What does pushing do?
