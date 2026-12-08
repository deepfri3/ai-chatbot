
import subprocess
import os

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",

                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"]
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_wd = os.path.abspath(working_directory)
        # print(f"absolute path: {abs_wd}")
        abs_wd_file = os.path.join(abs_wd, file_path)
        # print(f"working_directory+file_path: {abs_wd_file}")
        target_file = os.path.normpath(abs_wd_file)
        # print(f"target file: {target_file}")
        valid_target_dir = os.path.commonpath([abs_wd, target_file]) == abs_wd
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if ".py" not in file_path:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        output = subprocess.run(command, text=True, capture_output=True, cwd=abs_wd)
        result = ""
        if output.returncode != 0:
            result += f'Process exited with code "{output.returncode}"\n'
        if output.stdout is None and output.stderr is None:
            result += f'No output produced\n'
        result += f'STDOUT:\n"{output.stdout}"\nSTDERR:\n"{output.stderr}"'
        return result
    except Exception as e:
        return f'Error: executing Python file: {e}'
