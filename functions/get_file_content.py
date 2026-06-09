import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        file_path_absolute = os.path.normpath(os.path.join(working_dir_absolute, file_path))

        if not os.path.commonpath([working_dir_absolute, file_path_absolute]) == working_dir_absolute:
            return f'\tError: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path_absolute):
            return f'\tError: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        with open(file_path_absolute, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            # After reading the first MAX_CHARS...
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

            return file_content_string
    
    except ValueError:
        print("\tError: Value Error os.path.commonpath")

    except Exception as e:
        print(f"\tError: Unexpected Error {e}")
