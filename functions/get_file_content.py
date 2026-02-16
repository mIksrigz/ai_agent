import os
from config import MAXIMUM_NUMBER_OF_CHARACTER


def get_file_content(working_directory, file_path):
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        common_path = os.path.commonpath((working_dir_abspath, target_file_path))

        if common_path != working_dir_abspath:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file_content = ""
        with open(target_file_path) as f:
            read_data = f.read(MAXIMUM_NUMBER_OF_CHARACTER)
            file_content += read_data
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAXIMUM_NUMBER_OF_CHARACTER} characters]'

        return file_content

    except Exception as e:
        return f"Error: {e}"




# os.path.isfile(): Check if a path points to an existing regular file
# open(): Open a file for reading or writing
# .read(): Read a text file to a string, optionally specifying a maximum number of characters


# os.path.abspath(): Get an absolute path from a relative path
# os.path.join(): Join two paths together safely (handles slashes)
# os.path.normpath(): Normalize a path (handles things like ..)
# os.path.commonpath(): Get the common sub-path shared by multiple paths


# os.listdir(): List the contents of a directory
# os.path.isdir(): Check if a path points to an existing directory
# os.path.isfile(): Check if a path points to an existing regular file
# os.path.getsize(): Get the size of a file (in bytes)
# .join(): Join a list of strings together with a given separator
