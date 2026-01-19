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
    response = openai.chat.completions.create(
        model=MODEL_GPT,
        messages=[
            {"role": "system", "content": SYSTEM_PROMT},
            {"role": "user", "content": question},
        ],
    )

    return response.choices[0].message.content


def get_llama_response(question: str) -> str:
    response = ollama.chat(
        MODEL_LLAMA,
        messages=[
            {"role": "system", "content": SYSTEM_PROMT},
            {"role": "user", "content": question},
        ],
    )

    return response["message"].content


def main() -> None:
    selected_model = input("Select model (gpt/llama): ").strip().lower()

    while True:
        question = input("Input your question here: ")
        if question.lower() in ["exit", "quit"]:
            break

        if selected_model == "gpt":
            print(get_gpt_response(question))
        elif selected_model == "llama":
            print(get_llama_response(question))


if __name__ == "__main__":
    main()
