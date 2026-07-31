import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_work_dir, file_path))

        if abs_work_dir != os.path.commonpath(([abs_work_dir, target_file])):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error writing to file "{file_path}": {e}'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write text content to a given file within the working directory (overwriting if the file exists)",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path write content to, relative to the working directory"
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to file"
                }
            },
            "required": ["file_path", "content"],
        },
    },
}
