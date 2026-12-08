import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from logging import raiseExceptions
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="chatbot")

def main():

    parser.add_argument("user_prompt", type=str, help="help prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Agent Loop
    # Step 1: User prompt
    user_prompt = args.user_prompt
    if args.verbose:
        print(f"User prompt: {user_prompt}")

    # Step 2: Register starter prompts
    messages =[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    # Step 3: Loop on create
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions
        )
        usage = response.usage
        if not usage:
            raise RuntimeError("API response appears to be malformed")
        if args.verbose:
            if usage is not None:
                print(f"Prompt tokens: {usage.prompt_tokens}")
                print(f"Response tokens: {usage.completion_tokens}")


        # Step 4 - repeated: Store Assitant message
        message = response.choices[0].message
        messages.append(message)
        if not message.tool_calls:
            print(f"Final Response:\n{message.content}")
            return

        for tool_call in message.tool_calls:
            if tool_call.type != "function":
                continue
            result_message = call_function(tool_call, args.verbose)
            if not result_message.get("content"):
                raise RuntimeError(f"Empty function response for {tool_call.function.name}")
            # Step 5 - repeated: Store Tool message
            messages.append(result_message)
            if args.verbose:
                print(f"-> {result_message['content']}")

    print("Error: Maximum number of messages reached without a final response.")
    exit(1)

if __name__ == "__main__":
    main()
