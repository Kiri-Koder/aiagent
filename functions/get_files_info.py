import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir != True:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif os.path.isdir(target_dir) != True:
            return f'Error: "{directory}" is not a directory'
        elif valid_target_dir == True:
            #return f'Success: "{directory}" is within the working directory'
            items = os.listdir(target_dir)
            final_string = "Result for current directory:"
            for item in items:
                item_path = "/".join([target_dir, item])
                item_string = f"- {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}"
                final_string = "\n".join([final_string, item_string])
            return final_string

    except Exception as e:
        return f"Error: {e}"

