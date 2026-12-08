
import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Return content of the file relative to the working directory, providing content of the file as a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to get content from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },

    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        # print(f"absolute path: {abs_wd}")
        abs_wd_file = os.path.join(abs_wd, file_path)
        # print(f"working_directory+file_path: {abs_wd_file}")
        target_file = os.path.normpath(abs_wd_file)
        # print(f"target file: {target_file}")
        valid_target_dir = os.path.commonpath([abs_wd, target_file]) == abs_wd
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
    except Exception as e:
        return f'Error: exception caught verifying "{file_path}": {e}'

    try:
        with open(target_file, "r") as f:
            content = f.read(MAX_CHARS)

            # After reading the first MAX_CHARS...
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

            return content
    except Exception as e:
        return f'Error: exception caught reading "{file_path}": {e}'

