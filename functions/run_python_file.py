import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    wd = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(wd, file_path))
    if not os.path.commonpath([wd, full_path]) == wd:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(full_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        result = subprocess.run(
        ["python", file_path, *args],  
        capture_output=True,           
        text=True,                   
        cwd=wd,                      
        timeout=30
        )
        if not result:
            return "No output produced."
        output_string = f'STDOUT: {result.stdout} STDERR: {result.stderr}'
        return output_string
    except Exception as error:
        return f"Error: executing Python file: {error}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file and returns the result.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run, relative to the working directory.",
            ),
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_run_python_file,
    ]
)