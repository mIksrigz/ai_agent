import os
import subprocess
from google.genai import types



def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abspath, file_path))
        common_path = os.path.commonpath((working_dir_abspath, target_file_path))

        if common_path != working_dir_abspath:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args:
            command.extend(args)

        completed_process_object = subprocess.run(
                command,
                cwd=working_dir_abspath,
                capture_output=True,
                text=True,
                timeout=30
                )

        result = ""
        if completed_process_object.returncode != 0:
            result += f"Process exited with code {completed_process_object.returncode}\n"
        if not completed_process_object.stdout and not completed_process_object.stderr:
            result += "No output produced\n"
        else:
            result += f"STDOUT: {completed_process_object.stdout}\n STDERR: {completed_process_object.stderr}\n"

        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"



schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description=f"runs provided python File in a specified directory relative to the working directory with optional args if provided.",
        required=["file_path"],
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="file path relative to the working directory to where provided content is written.",
                    ),
                "args": types.Schema(
                    type=types.Type.ARRAY,
                    items=types.Type.Schema(
                        type=types.Type.STRING,
                        description="Optional list of arguments",
                        ),
                    ),
                },
            ),
        )
