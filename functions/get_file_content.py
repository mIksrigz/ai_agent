import os
from google.genai import types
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
        with open(target_file_path, "r") as f:
            read_data = f.read(MAXIMUM_NUMBER_OF_CHARACTER)
            file_content += read_data
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAXIMUM_NUMBER_OF_CHARACTER} characters]'

        return file_content

    except Exception as e:
        return f"Error: {e}"



schema_get_file_content = types.FunctionDeclaration(
        name="get_file_content",
        description=f"Returns content of a File up to {MAXIMUM_NUMBER_OF_CHARACTER} in a specified directory relative to the working directory.",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="File path to read contents from, relative to the working directory",
                    ),
                },
            required=["file_path"],
            ),
        )
