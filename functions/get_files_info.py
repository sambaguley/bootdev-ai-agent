import os
from google.genai import types
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

def get_files_info(working_directory, directory="."):
    wd = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(wd, directory))
    if not os.path.commonpath([wd, full_path]) == wd:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
       return f'Error: "{directory}" is not a directory'
    try:
        all_files = os.listdir(full_path)
        all_files.sort()
        output = "\n".join(map(lambda x: f" - {x}: file_size={os.path.getsize(os.path.join(full_path, x))} bytes, is_dir={os.path.isdir(os.path.join(full_path,x))}",all_files))
        directory_name = directory
        # if directory_name == ".":
        #     directory_name = "current"
        # return f"Result for {directory} directory:\n{output}"
        return output
    except Exception as error:
        return f"Error: {error}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)