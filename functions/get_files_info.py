import os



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
        target_dir_ls_info = ""
        for element in target_dir_ls:
            name = element
            element_path = os.path.normpath(os.path.join(target_dir_path, element))
            element_size = os.path.getsize(element_path)
            is_element_dir = os.path.isdir(element_path)
            element_info = f"{name}: file_size={element_size}, is_dir={is_element_dir}"
            target_dir_ls_info += element_info + "\n"
            
        log_message = f"Result for {directory if directory != "." else "current"} directory:\n"
        return log_message + target_dir_ls_info

    except Exception as e:
        return log_message + f"Error: {e}"

            



# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths


# os.listdir(): List the contents of a directory
# os.path.isdir(): Check if a path points to an existing directory
# os.path.isfile(): Check if a path points to an existing regular file
# os.path.getsize(): Get the size of a file (in bytes)
# .join(): Join a list of strings together with a given separator
