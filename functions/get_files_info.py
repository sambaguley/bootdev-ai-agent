import os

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

