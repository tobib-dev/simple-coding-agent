import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_work_dir, directory))

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        if abs_work_dir != os.path.commonpath([abs_work_dir, target_dir]):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        return f'Success: "{directory}" is within the working directory'

    except Exception as e:
        return f'Error listing files: {e}'

