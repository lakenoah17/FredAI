import os

def get_files_info(working_directory: str, directory: str = ".", recursive: bool=False) -> str:
    try:
        working_dir_absolute = os.path.abspath(working_directory)
        dir_absolute = os.path.normpath(os.path.join(working_dir_absolute, directory))

        if not os.path.commonpath([working_dir_absolute, dir_absolute]) == working_dir_absolute:
            return f'\tError: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(dir_absolute):
            return f'\tError: "{directory}" is not a directory'

        dir_list = os.listdir(dir_absolute)
        info = ""
        for item in dir_list:
            joined = os.path.join(dir_absolute, item)
            item_is_dir = os.path.isdir(joined)
            if item_is_dir and recursive:
                info += get_files_info(dir_absolute, item)
            else:
                info += f"\t- {item}: file_size={os.path.getsize(joined)} bytes, is_dir={item_is_dir}"

            info += "\n"

        return info[:-1:]
    
    except ValueError:
        print("\tError: Value Error os.path.commonpath")

    except Exception as e:
        print(f"\tError: Unexpected Error {e}")
