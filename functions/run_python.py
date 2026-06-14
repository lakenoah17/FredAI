import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python files based on a given file path. Gives the STDOUT and STDERR produced by the execution of the program",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the python script to execute, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items={
                    "type": types.Type.STRING,
                },
                description="An arbitrary list of strings parsed as arguments and passed into the execution of the executed file",
            ),
        },
    ),
)

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        file_path_absolute = os.path.normpath(os.path.join(working_dir_absolute, file_path))

        if not os.path.commonpath([working_dir_absolute, file_path_absolute]) == working_dir_absolute:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path_absolute):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path_absolute.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_path_absolute]
        if args != None:
            command.extend(args)
        
        process_result = subprocess.run(command, capture_output=True, text=True, timeout=30)

        output = ""
        if process_result.returncode != 0:
            output += f"Process exited with code {process_result.returncode}\n"

        if len(process_result.stdout) == 0 and len(process_result.stderr) == 0:
            output += "No output produced\n"
        else:
            new_line = False
            if len(process_result.stdout) != 0:
                output += f"STDOUT: {process_result.stdout}"
                new_line = True

            if len(process_result.stderr) != 0:
                output += f"{'\n' if new_line else ''}STDERR: {process_result.stderr}"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"