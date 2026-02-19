import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir_abspath = os.path.abspath(working_directory) 
        target_dir_path = os.path.normpath(os.path.join(working_dir_abspath, directory))
        dirs_commonpath = os.path.commonpath((working_dir_abspath, target_dir_path))
    
        is_target_path_valid = (dirs_commonpath == working_dir_abspath)
        if not is_target_path_valid:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        is_target_dir = os.path.isdir(target_dir_path)
        if not is_target_dir:
            return f'Error: "{directory}" is not a directory'
    
        target_dir_ls = os.listdir(target_dir_path)
        target_dir_dict = {"files": []}
        # target_dir_ls_info = ""
        for element in target_dir_ls:
            name = element
            element_path = os.path.normpath(os.path.join(target_dir_path, element))
            element_size = os.path.getsize(element_path)
            is_element_dir = os.path.isdir(element_path)
            # element_info = f"{name}: file_size={element_size}, is_dir={is_element_dir}"
            # target_dir_ls_info += element_info + "\n"
            target_dir_dict["files"].append({"name": name, "size": element_size, "is_dir": is_element_dir})

            
        # log_message = f"Result for {directory if directory != "." else "current"} directory:\n"
        return target_dir_dict 

    except Exception as e:
        return f"Error: {e}"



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
