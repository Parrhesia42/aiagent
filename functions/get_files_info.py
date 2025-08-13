import os

def get_files_info(working_directory, directory="."):
    try:

        result = f"Result for '{directory}' directory:\n"
        full_path = os.path.join(working_directory, directory)
        abs_working_path = os.path.abspath(working_directory)
        abs_full_path_dir = os.path.abspath(full_path)

        if not abs_full_path_dir.startswith(abs_working_path):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
        for item in os.listdir(full_path):
            temp_path = os.path.join(full_path, item)
            item_size = os.path.getsize(temp_path)
            is_dir = os.path.isdir(temp_path)
            result += f'- {item}: file_size={item_size} bytes, is_dir={is_dir}\n'
        return result

    except Exception as e:
        return f'Error: {e}'
    
