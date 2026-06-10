import argparse
import os

from call_function import available_functions
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

MODEL_NAME = "gemini-2.5-flash"

def main():
    parser = argparse.ArgumentParser(description="Fredbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )

    result: GenerateContentResponse = client.models.generate_content(
        model=MODEL_NAME, 
        contents=messages,
        config=config
    )
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")

        if result.usage_metadata != 1:
            print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {result.usage_metadata.candidates_token_count}")
    
    if result.function_calls != None:
        for function_call in result.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")

    print(result.text)


if __name__ == "__main__":
    main()
