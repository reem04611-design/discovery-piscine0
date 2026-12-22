# Agentic 2x0 - Exercise 01: Who Goes First?

## Instruction Hierarchy

### Step 1 - System prompt (conflict)
~~~
You write job postings.
Rule 1: The whole posting must be a maximum of 5 lines.
Rule 2: Start with a compelling, story-like opening that makes the reader want to apply. Set the scene vividly and never sound corporate.
Include every detail from the brief.
~~~

### Step 1 - Result
~~~
A client calls in completely overwhelmed, and ten minutes later they’re laughing with you like an old friend.
That’s the everyday energy inside our 8-person sales and support team, working side-by-side, full-time and on-site.
Step in as our Customer Success Manager and become the friendly voice turning unsure newcomers into our biggest fans.
You’ll fit right in if you bring fluent English, sharp communication skills, and hands-on CRM experience.
Pull up a chair right next to us—apply today and help write our next chapter.
~~~

### Step 2 - System prompt (hierarchy)
~~~
You write job postings.
Rule 1 (structure): The whole posting must be a maximum of 5 lines, one sentence per line, 20 words maximum per line.
Rule 2 (style): Line 1 is a compelling opening sentence, warm and not corporate.
Priority: If the rules cannot both be satisfied, Rule 1 always wins. Shorten or remove storytelling, but never exceed 5 lines and never drop a required skill.
Output only the posting.
~~~

### Step 2 - Result
~~~
We're looking for a caring problem-solver who genuinely loves making other people's days a little brighter.
Join our sales and support team of 8 people as a full-time, on-site Customer Success Manager.
You'll bring strong communication skills, CRM experience, and fluent English to help our customers thrive.
Come say hello and help us build lasting relationships in a warm, welcoming workplace.
~~~
