import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the python file within the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "the path in which the file exists.",
                },
                "args": {
                    "type": {
                        "array": {
                            "items": "string"
                        },
                    },
                    "description": "additional arguments to be run within the program.",
                },
            },
            "required": ["file_path"],
        },
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        #determining absolute path for working directory and comparing it to file_path to ensure we are only working with files in the working directory.
        working_dir_abs = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_abs_path]) == working_dir_abs
        if valid_target_dir != True:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_abs_path) != True:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.endswith(".py") != True:
            return f'Error: "{file_path}" is not a Python file'
        
        #declaring command variable for AI to run python code.
        command = ["python", target_abs_path]
        if args != None:
            command.extend(args)


        process_results = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_dir_abs)
        result_string = ""
        if process_results.returncode != 0:
            result_string += f"Process exited with code {process_results.returncode}"
        elif len(process_results.stdout) == 0 and len(process_results.stderr) == 0:
            result_string += "No output produced"
        else:
            if len(process_results.stdout) != 0:
                result_string += f"STDOUT: {process_results.stdout}\n"
            if len(process_results.stderr) != 0:
                result_string += f"STDERR: {process_results.stderr}"
        return result_string
    except Exception as e:
        return f"Error: executing Python file: {e}"
