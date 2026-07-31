import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY not set!")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    msgs = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    generate_content(client, msgs, args.verbose)

def generate_content(client: OpenAI, messages: list, verbose: bool = False) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
        #temperature=0,
    )

    if not response.usage:
        raise RuntimeError("API respnose appears to be malformed")

    if verbose:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    msg = response.choices[0].message
    if not msg.tool_calls:
        print("Response:")
        print(msg.content)
        return

    for tool_call in msg.tool_calls:
        if tool_call.type != "function":
            continue

        result = call_function(tool_call, verbose)
        if not result.get("content"):
            raise RuntimeError(f"Empty function respnose for {tool_call.function.name}")
        if verbose:
            print(f"-> {result['content']}")

if __name__ == "__main__":
    main()
