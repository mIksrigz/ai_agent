# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths
# os.listdir(): List the contents of a directory
# os.path.isdir(): Check if a path points to an existing directory
# os.path.isfile(): Check if a path points to an existing regular file
# os.path.getsize(): Get the size of a file (in bytes)
# .join(): Join a list of strings together with a given separator

import os

def get_files_info(working_directory, directory="."):

    absolute_path = os.path.abspath(working_directory)
    directory_absolute_path = os.path.abspath(directory)
    target_directory_absolute_path = os.path.normpath(os.path.join(absolute_path, directory_absolute_path))
    common_path = os.path.commonpath((absolute_path, target_directory_absolute_path))
    
    is_path_valid = common_path == absolute_path
    if not is_path_valid:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    is_directory = os.path.isdir(target_directory_absolute_path) 
    if not is_directory:
        return f'Error: "{directory}" is not a directory' 

    directory_content = os.listdir(absolute_path)
    directory_content_message = ""
    for item in directory_content:
        #item_path = f"{target_directory_absolute_path}/{item}"
        #item_path = os.path.normpath(item_path)
        item_absolute_path = os.path.abspath(item)
        item_path = os.path.commonpath((target_directory_absolute_path, item_absolute_path))

        item_message = f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}\n"
        directory_content_message += item_message

    print(f"{directory_content_message}")
    return directory_content_message


# print(get_files_info("calculator"))
# get_files_info("calculator")
get_files_info("calculator", "pkg")

# :%s/old/new/g
