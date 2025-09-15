import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    print(f"sys.argv:{sys.argv}")
    user_prompt = None
    is_verbose = False
    if len(sys.argv) > 1:
        user_prompt = sys.argv[1]
    else:
        raise Exception("No prompt found")
        exit(1)
    if sys.argv[2] == "--verbose":
        is_verbose = True
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]   
    repsonse = client.models.generate_content(model="gemini-2.0-flash-001", contents=messages)
 
    print(f"is_verbose:{is_verbose}")
    
    if is_verbose == True:
        print(repsonse.text)
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {repsonse.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {repsonse.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

