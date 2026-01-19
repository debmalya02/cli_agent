import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="CLI agent for interacting with Gemini API")
    parser.add_argument("prompt", help="The user-provided prompt to send to the model")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]


    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages)
    output = response.text
    metadata = response.usage_metadata
    
    if metadata is None:
        raise RuntimeError("API request failed: usage_metadata is None. This likely indicates a failed API request.")
    if args.verbose:
        print(f"User prompt: {messages[0].parts[0].text}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
        print(f"Total tokens: {metadata.total_token_count}")
        print(f"Response:\n{output}")

    else:
        print(f"Response:\n{output}")


if __name__ == "__main__":
    main()
