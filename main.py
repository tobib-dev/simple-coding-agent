import os
import argparse
import sys

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS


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

    for _ in range(MAX_ITERS):
        try:
            final_response = tools(client, msgs, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in tools: {e}")

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)

def tools(client: OpenAI, messages: list, verbose: bool = False) -> str | None:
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
    messages.append(msg)

    if not msg.tool_calls:
        return msg.content

    for tool_call in msg.tool_calls:
        if tool_call.type != "function":
            continue

        result = call_function(tool_call, verbose)
        if not result.get("content"):
            raise RuntimeError(f"Empty function respnose for {tool_call.function.name}")
        if verbose:
            print(f"-> {result['content']}")
        messages.append(result)

    return None 

if __name__ == "__main__":
    main()
