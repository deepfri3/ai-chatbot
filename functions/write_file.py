
import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write content to a specified file path relative to the working directory, which returns string indicating Success or Error",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to write content, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the provided file path",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        # print(f"absolute path: {abs_wd}")
        abs_wd_file = os.path.join(abs_wd, file_path)
        # print(f"working_directory+file_path: {abs_wd_file}")
        target_file = os.path.normpath(abs_wd_file)
        # print(f"target file: {target_file}")
        valid_target_dir = os.path.commonpath([abs_wd, target_file]) == abs_wd
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
    except Exception as e:
        return f'Error: exception caught verifying "{file_path}": {e}'

    try:
        with open(target_file, "w") as f:
            f.write(content)
    except Exception as e:
        return f'Error: exception caught writing "{file_path}": {e}'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
