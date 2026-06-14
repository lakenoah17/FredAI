import os

from google.genai import types

schema_write_to_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a given file path. Gives the status of the write",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of the file to write to, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="A string of the content that we want to write to the file",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        file_path_absolute = os.path.normpath(os.path.join(working_dir_absolute, file_path))

        if not os.path.commonpath([working_dir_absolute, file_path_absolute]) == working_dir_absolute:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path_absolute):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(working_dir_absolute, exist_ok=True)

        with open(file_path_absolute, "w") as f:
            f.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except ValueError:
        return "Error: Value Error os.path.commonpath"

    except Exception as e:
        return f"Error: Unexpected Error {e}"