import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        # print(f"absolute path: {abs_wd}")
        abs_wd_dir = os.path.join(abs_wd, directory)
        # print(f"working_directory+directory: {abs_wd_dir}")
        target_dir = os.path.normpath(abs_wd_dir)
        # print(f"target directory: {target_dir}")
        valid_target_dir = os.path.commonpath([abs_wd, target_dir]) == abs_wd
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as e:
        return f'Error: exception caught: {e}'

    if not os.path.isdir(abs_wd_dir):
        return f'Error: "{directory}" is not a directory'

    try:
        for file in os.listdir(abs_wd_dir):
            filename = os.path.join(abs_wd_dir, file)
            file_size = os.path.getsize(filename)
            is_dir = os.path.isdir(filename)
            print(f"- {file}: file_size={file_size} bytes, is_dir={is_dir}")
    except Exception as e:
        return f'Error: exception caught: {e}'

    return f'Success: "{directory}" is within the working directory'
