import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import available_functions
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def main():
    print(f"sys.argv:{sys.argv}")
    user_prompt = None
    is_verbose = False
    if len(sys.argv) > 1:
        user_prompt = sys.argv[1]
        if sys.argv[2] == "--verbose":
            is_verbose = True
    else:
        raise Exception("No prompt found")
        exit(1)

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
    model_name = "gemini-2.0-flash-001"
    repsonse = client.models.generate_content(
        model=model_name,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        ),
    )       
    
    function_result = None
    if repsonse.function_calls:
        function_result = call_function(repsonse.function_calls[0], verbose=is_verbose)
        if function_result.parts[0].function_response.response:
            if is_verbose == True:
                print(f"-> {function_result.parts[0].function_response.response}")
        else:
            raise Exception("No function response found.")

    else:
        print(repsonse.text)
    # print(f"User prompt: {user_prompt}")
    # print(f"Prompt tokens: {repsonse.usage_metadata.prompt_token_count}")
    # print(f"Response tokens: {repsonse.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

