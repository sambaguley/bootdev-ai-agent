from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from google.genai import types

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    function_name = function_call_part.name
    args = function_call_part.args
    wd = './calculator'
    result = None

    print(f">>>>>>>>>>>>>>{function_name}")
    match function_name:
        case 'get_file_content':
            result = get_file_content(working_directory=wd, **args)
        case 'get_files_info':
            result = get_files_info(working_directory=wd, **args)
        case 'run_python_file':
            result = run_python_file(working_directory=wd, **args)
        case 'write_file':
            result = write_file(working_directory=wd, **args)
        case _:
            return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )

