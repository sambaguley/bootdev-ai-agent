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
        if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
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

    response = None

    for n in range (1,20):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt
                ),
            )
            function_result = None
            if response.function_calls:
                function_result = call_function(response.function_calls[0], verbose=is_verbose)
                function_response = f"{function_result.parts[0].function_response.response}"
                print(f"function_response: {function_response}")
                if function_response:
                    response_message = types.Content(role="user", parts=[types.Part(text=function_response)])
                    messages.append(response_message)
                    if is_verbose == True:
                        print(f"-> {function_result.parts[0].function_response.response}")
                else:
                    raise Exception("No function response found.")
            else:
                print(response.text)
                if response.text:
                    print(f"Response: {response.text}")
                    break
        except Exception as error:
            return print(f"Error: {error}")

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    

    # print(f"User prompt: {user_prompt}")
    # print(f"Prompt tokens: {repsonse.usage_metadata.prompt_token_count}")
    # print(f"Response tokens: {repsonse.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

