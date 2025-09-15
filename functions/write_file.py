import os

def write_file(working_directory, file_path, content):
    wd = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(wd, file_path))
    full_directory_path = os.path.dirname(full_path)
    if not os.path.commonpath([wd, full_path]) == wd:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        if not os.path.exists(full_directory_path):
            os.makedirs(full_directory_path)
        with open(full_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as error:
        return f"Error: {error}"

