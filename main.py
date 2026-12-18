import os
import json
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function


def generate_response(client, messages, verbose: bool = False):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
    )

    if verbose and response.usage is not None:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    # Always append the assistant's response before appending tool results
    messages.append(message)

    if message.content:
        print(message.content)

    if not message.tool_calls:
        return True  # Done; no more tools to run

    for tool_call in message.tool_calls:
        result_message = call_function(tool_call, verbose=verbose)

        content = (
            result_message.get("content")
            if isinstance(result_message, dict)
            else getattr(result_message, "content", None)
        )

        if not content:
            raise Exception("Empty tool result content")

        if verbose:
            print(f"-> {content}")

        messages.append(result_message)

    return False  # Tools were called; loop again so the model sees the results


def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key was not found")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    # Simple agent loop with a safety cap so it doesn't run forever
    for _ in range(20):
        done = generate_response(client, messages, verbose=args.verbose)
        if done:
            break
    else:
        print("Reached maximum iterations without a final response.")


if __name__ == "__main__":
    main()