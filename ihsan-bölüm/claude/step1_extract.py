# Step 1: the LLM pulls a "bag of names" (genes / sRNAs) out of a question.
# It does NOT decide what each name is. That is step 2's job.

import json
import ollama

MODEL = "qwen3.5:4b"

SYSTEM_PROMPT = """You find biology names in a question.
Return every gene name or small RNA (sRNA) name that appears in the question.
Copy each name exactly as written, with the same upper and lower case letters.
Do not add names that are not in the question. If there are none, return an empty list."""

# This schema forces the LLM to answer with JSON like {"names": ["GcvB", "csgF"]}
SCHEMA = {
    "type": "object",
    "properties": {
        "names": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["names"],
}


def extract_names(question):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        format=SCHEMA,
        think=False,
        options={"temperature": 0},  # 0 = same question gives the same answer
    )
    data = json.loads(response.message.content)
    return data["names"]


if __name__ == "__main__":
    questions = [
        "Who controls csgF?",                 # one gene
        "Which genes does GcvB regulate?",    # one sRNA
        "What does RprA do to csgF?",         # both
        "Do OmrA and OmrB both target csgD?", # several
        "What is an sRNA?",                   # no names -> []
        "Who controls zzzQ?",                 # made-up name, still extracted
    ]
    for q in questions:
        print(q, "->", extract_names(q))
