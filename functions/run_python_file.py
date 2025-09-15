import os
import subprocess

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
        print(">>>>>>>>>>>>>>>>: ", result.stderr)
        print("++++++++++++++++: ", result.stdout)
        return output_string
    except Exception as error:
        return f"Error: executing Python file: {error}"