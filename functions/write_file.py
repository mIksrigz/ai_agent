import os
from google.genai import types


def write_file(working_directory, file_path, content):

    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        common_path = os.path.commonpath((working_dir_abspath, target_file_path))

        if common_path != working_dir_abspath:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        dirs_to_make_path = "/".join(target_file_path.split("/")[:-1])
        os.makedirs(dirs_to_make_path, exist_ok=True)
        with open(target_file_path, "w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"



schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description=f"write provided content to a File in a specified directory relative to the working directory.",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="file path relative to the working directory to where provided content is written.",
                    ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="content to write to a provided file_path",
                    ),
                },
            required=["file_path", "content"],
            ),
        )

