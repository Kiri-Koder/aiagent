import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Reads contents of a file within the working directory, returning a string of its contents up to the first 10000 characters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path in which the file exists.",
                },
                "content": {
                    "type": "string",
                    "description": "the information that will be written into the file.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        #determining absolute path for working directory and comparing it to file_path to ensure we are only working with files in the working directory.
        working_dir_abs = os.path.abspath(working_directory)
        target_abs_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_abs_path]) == working_dir_abs
        if valid_target_dir != True:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_abs_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
    
        #checking if directories exist for the write, if not, creating directories.
        os.makedirs(os.path.dirname(target_abs_path), exist_ok=True)

        #opening and writing to file.
        with open(target_abs_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
