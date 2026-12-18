import json 
import ollama 

model = "qwen3.5:4b"


# todo for future: Check the system prompt, it is alligns with the project aim ? Cant say it, since i dont have domain knowladge

system_promt = """You find biology names in a question.
Return every gene name or small RNA (sRNA) name that appears in the question.
Copy each name exactly as written, with the same upper and lower case letters.
Do not add names that are not in the question. If there are none, return an empty list."""

map = {
    "type": "object",
    "properties": {
        "names": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["names"],
}

def extract_names(question):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system_promt},
            {"role": "user", "content": question},
        ],
        format=map,
        think=False,
        options={"temperature": 0}, 
    )
    data = json.loads(response.message.content)
    return data["names"]

if __name__ == "__main__":
    questions = [
        "Who controls csgF?",                 
        "Which genes does GcvB regulate?",    
        "What does RprA do to csgF?",         
        "Do OmrA and OmrB both target csgD?", 
        "What is an apple",                   
        "Who controls zzzQ?",                 
    ]
    for q in questions:
        print(q, "->", extract_names(q))