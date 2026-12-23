"""Tool 01 - Lesson Plan Builder"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "dashboard", "index.html")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
START = "<!-- TOOL_01_OUTPUT_START -->"
END = "<!-- TOOL_01_OUTPUT_END -->"

SYSTEM_PROMPT = """
You are a lesson planner for a school digital skills teacher.
Write a 45-minute lesson plan with these parts in this order:
Objectives, Warm-up, Explanation, Practice, Exit Question.
Rules:
- Write each timed part heading like this: Warm-up (5 min):
- Objectives has no time. The timed parts add up to exactly 45 minutes.
- Use only activities that fit a normal school computer lab.
- Match the language and difficulty to the grade level.
- Answer in the same language as the input.
- Do not invent page numbers, names or statistics.
- Plain text only, no Markdown, maximum 250 words.
- No greetings or closing remarks.
- Student safety: use only made-up practice examples. Students never share real passwords or personal data, and never type them into any website.
"""


def stop(message):
    print(f"\n  [ERROR] {message}\n")
    sys.exit(1)


def get_api_key():
    for folder in (BASE_DIR, os.path.dirname(BASE_DIR)):
        path = os.path.join(folder, ".env")
        if os.path.exists(path):
            with open(path, encoding="utf-8-sig") as f:
                for line in f:
                    name, _, value = line.strip().partition("=")
                    if name == "GROQ_API_KEY" and value.strip():
                        return value.strip()
    stop("GROQ_API_KEY not found. Check your .env file.")


def ask(label):
    value = input(f"  {label}: ").strip()
    if not value:
        stop(f"{label} cannot be empty.")
    return value


def call_ai(api_key, user_prompt):
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.4,
        "max_completion_tokens": 2000,
        "reasoning_effort": "low",
    }).encode("utf-8")
    request = urllib.request.Request(GROQ_URL, data=payload, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "python-urllib/3",
    })
    print("\n  Sending your request to the AI...")
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        stop(f"HTTP {error.code}: {error.read().decode('utf-8', 'replace')}")
    except OSError as error:
        stop(f"Could not connect to Groq: {error}")
    content = (data["choices"][0]["message"].get("content") or "").strip()
    if not content:
        stop("The AI returned an empty answer. Run the tool again.")
    return content


def check_minutes(plan):
    total = sum(int(n) for n in re.findall(r"\((\d+)\s*min", plan))
    if total != 45:
        print(f"  [WARNING] Minutes total {total}, not 45. Check the plan.")


def inject(plan):
    with open(HTML_FILE, encoding="utf-8") as f:
        page = f.read()
    if START not in page or END not in page:
        stop("Output markers not found in dashboard/index.html.")
    lines = "\n".join(
        f"<p>{html.escape(line.strip())}</p>"
        for line in plan.splitlines() if line.strip()
    )
    block = f"{START}\n{lines}\n{END}"
    pattern = re.escape(START) + ".*?" + re.escape(END)
    page = re.sub(pattern, lambda match: block, page, flags=re.DOTALL)
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(page)
    print("\n  Saved to dashboard/index.html")


def main():
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8", errors="replace")
    api_key = get_api_key()
    if not os.path.exists(HTML_FILE):
        stop("dashboard/index.html not found next to this script.")
    print("\n  Lesson Plan Builder\n")
    topic = ask("Lesson topic")
    grade = ask("Grade level")
    goals = ask("Learning goals")
    plan = call_ai(api_key, f"Topic: {topic}\nGrade: {grade}\nGoals: {goals}")
    print("\n" + plan + "\n")
    check_minutes(plan)
    inject(plan)


if __name__ == "__main__":
    main()
