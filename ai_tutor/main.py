import ollama
from openai import OpenAI

from .config import MODEL_GPT, MODEL_LLAMA
from helpers.helpers import load_api_key

# load API keys from .env file
api_key = load_api_key("OPENAI_API_KEY")

# initialize OpenAI client
openai = OpenAI()

# define the tutor system prompt
SYSTEM_PROMT = """
You are a helpful assistant that answers technical questions.
The questions are mainly about programming, software development, and large language models.
Answer in a concise and clear manner. Examples should be provided where appropriate.
"""


def get_gpt_response(question: str) -> str:
    stream = openai.chat.completions.create(
        model=MODEL_GPT,
        messages=[
            {"role": "system", "content": SYSTEM_PROMT},
            {"role": "user", "content": question},
        ],
        stream=True,
    )

    response = ""
    for chunk in stream:
        response += chunk.choices[0].delta.content or ''
    return response


def main():
    while True:
        question = input("Input your question here: ")
        if question.lower() in ["exit", "quit"]:
            break

        print(get_gpt_response(question))




if __name__ == "__main__":
    print(main())
