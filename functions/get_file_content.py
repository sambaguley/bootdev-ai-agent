from config import MAX_CHARS
import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        wd = os.path.abspath(working_directory)
        full_path = os.path.abspath(os.path.join(wd, file_path))
        if not os.path.commonpath([wd, full_path]) == wd:
            return f'Error: Cannot read "{full_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{full_path}"'
        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) >= MAX_CHARS:
                return f'{file_content_string} [...File "{full_path}" truncated at 10000 characters]'
            return file_content_string
    except Exception as error:
        return f"Error: {error}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of specified file constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read the contents of, relative to the working directory.",
            ),
        },
    ),
)