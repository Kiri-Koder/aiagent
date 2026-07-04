import os
from config import *

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        #determining absolute path for working directory and comparing it to file_path to ensure we are only working with files in the working directory.
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir != True:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_dir) != True:
            return f'Error: File not found or is not a regular file: "{file_path}"'
    
        #reading file. will add a string to the content if truncated.
        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        return file_content_string
    except Exception as e:
        return f"Error: {e}"