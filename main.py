import os
from dotenv import load_dotenv
from google import genai

MODEL_NAME = "gemini-2.5-flash"

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key == None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)

    result: GenerateContentResponse = client.models.generate_content(model=MODEL_NAME, contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    
    if result.usage_metadata != 1:
        print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {result.usage_metadata.candidates_token_count}")
    
    print(result.text)


if __name__ == "__main__":
    main()
