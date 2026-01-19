import os
from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if directory == ".":
        directory_string = "current"
    else:
        directory_string = f"'{directory}'"
    content_string = f"Result for {directory_string} directory:"

    if not valid_target_dir:
        content_string += f"\n    Error: Cannot list '{directory}' as it is outside the permitted working directory"
        return content_string

    if not os.path.isdir(target_dir):
        content_string += f"\n    Error: '{directory}' is not a directory"
        return content_string

    dir_list = os.listdir(target_dir)
    for item in dir_list:
        if item.startswith("__pycache__"):
            continue
        try:
            is_dir = os.path.isdir(os.path.join(target_dir, item))
            if not is_dir:
                size = os.path.getsize(os.path.join(target_dir, item))
            else:
                size = "44"  # Default size for directories
        except OSError:
            return f"Error: unable to get file info for '{item}'"

        content_string += f"\n  - {item}: file_size={size} bytes, is_dir={is_dir}"

    return content_string