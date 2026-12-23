
"""Tool 02 - Quick Quiz Maker"""
import html
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "dashboard", "index.html")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
START = "<!-- TOOL_02_OUTPUT_START -->"
END = "<!-- TOOL_02_OUTPUT_END -->"

SYSTEM_PROMPT = """
You write short quizzes for a school digital skills teacher.
Return JSON only, in this shape:
{"questions":[{"question":"...","options":["...","...","...","..."],
"correct":"exact text of the correct option"}]}
Rules:
- Exactly 5 questions, each testing a different idea.
- Exactly 4 different options and only one correct answer.
- Ask only about the given key points.
- Match the grade level and the language of the input.
- Never use "All of the above" or "None of the above".
- Never ask students for real passwords or personal data.
- Keep the whole quiz under 220 words.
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


def get_input():
    grade = input("  Grade level: ").strip()
    if not grade:
        stop("Grade level cannot be empty.")
    print("  Key points (one per line, empty line to finish):")
    points = []
    while True:
        point = input("  - ").strip()
        if not point:
            break
        points.append(point)
    if len(points) < 3:
        stop("Enter at least 3 key points.")
    return "Grade: " + grade + "\nKey points:\n- " + "\n- ".join(points)


def call_ai(api_key, user_prompt):
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.4,
        "max_completion_tokens": 3000,
        "reasoning_effort": "low",
        "response_format": {"type": "json_object"},
    }).encode("utf-8")
    request = urllib.request.Request(GROQ_URL, data=payload, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "python-urllib/3",
    })
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        stop(f"HTTP {error.code}: {error.read().decode('utf-8', 'replace')}")
    except OSError as error:
        stop(f"Could not connect to Groq: {error}")
    return data["choices"][0]["message"].get("content") or ""


def validate(text):
    questions = json.loads(text)["questions"]
    if len(questions) != 5:
        raise ValueError("not 5 questions")
    if len({q["question"].strip().lower() for q in questions}) != 5:
        raise ValueError("repeated question")
    for q in questions:
        options = [o.strip() for o in q["options"]]
        if len(options) != 4 or len({o.lower() for o in options}) != 4:
            raise ValueError("options must be 4 different values")
        if q["correct"].strip() not in options:
            raise ValueError("correct answer is not in the options")
        if any("of the above" in o.lower() for o in options):
            raise ValueError("forbidden option")
        q["options"] = options
        q["correct"] = q["correct"].strip()
    return questions


def make_quiz(api_key, user_prompt):
    for attempt in (1, 2):
        print(f"\n  Generating quiz (attempt {attempt})...")
        try:
            return validate(call_ai(api_key, user_prompt))
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            print(f"  Rejected: {error}")
    stop("The AI did not return a valid quiz. Run the tool again.")


def format_quiz(questions):
    lines, key = [], []
    for number, q in enumerate(questions, 1):
        options = q["options"]
        random.shuffle(options)
        lines.append(f"{number}. {q['question']}")
        for letter, option in zip("ABCD", options):
            lines.append(f"{letter}) {option}")
        key.append(f"{number}-{'ABCD'[options.index(q['correct'])]}")
    lines.append("Answer key: " + ", ".join(key))
    return "\n".join(lines)


def inject(quiz):
    with open(HTML_FILE, encoding="utf-8") as f:
        page = f.read()
    if START not in page or END not in page:
        stop("TOOL_02 markers not found in dashboard/index.html.")
    lines = "\n".join(f"<p>{html.escape(l)}</p>" for l in quiz.splitlines())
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
    print("\n  Quick Quiz Maker\n")
    quiz = format_quiz(make_quiz(api_key, get_input()))
    print("\n" + quiz + "\n")
    if len(quiz.split()) > 250:
        print("  [WARNING] The quiz is over 250 words.")
    inject(quiz)


if __name__ == "__main__":
    main()
