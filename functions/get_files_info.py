import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_work_dir, directory))

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        if abs_work_dir != os.path.commonpath([abs_work_dir, target_dir]):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        subpaths = os.listdir(target_dir)
        res: str = ""

        for sb in subpaths:
            file = target_dir + "/" + sb
            res += f"- {sb}: file_size={os.path.getsize(file)}, is_dir={os.path.isdir(file)}\n"

        return res 

    except Exception as e:
        return f'Error listing files: {e}'

