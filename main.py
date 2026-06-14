import argparse
import os

from call_function import available_functions
from call_function import call_function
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

    ended_properly = False
    for _ in range(20):
        generated_result: GenerateContentResponse = client.models.generate_content(
            model=MODEL_NAME, 
            contents=messages,
            config=config
        )

        if generated_result.candidates != None:
            for candidate in generated_result.candidates:
                messages.append(candidate.content)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")

            if generated_result.usage_metadata != 1:
                print(f"Prompt tokens: {generated_result.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {generated_result.usage_metadata.candidates_token_count}")

        if generated_result.function_calls == None:
            ended_properly = True
            print(generated_result.text)
            break;

        result = call_function(generated_result.function_calls[0], args.verbose)
        if len(result.parts) == 0:
            raise Exception("Error: Empty result parts")

        if result.parts[0].function_response == None:
            raise Exception("Error: function response is None")

        response = result.parts[0].function_response.response
        if response == None:
            raise Exception("Error: function response response is None")

        function_results = [result.parts[0]]

        if args.verbose:
            print(f"-> {result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_results))

    if not ended_properly:
        print("Too many iterations")
        sys.exit(1)


if __name__ == "__main__":
    main()
