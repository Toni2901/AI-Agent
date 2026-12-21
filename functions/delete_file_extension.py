import os

def delete_file_extension(working_directory: str, extension =".cd", directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        
        
        for folders, subfolders, filenames in os.walk(target_dir):
                for filename in filenames:
                    if filename.endswith(".cd"):
                        filepath = os.path.join(folders, filename)
                        os.remove(filepath)
                        return((f"{filename} successfully deleted")
)
                    
    except Exception as e:
        return (f"File Error:{e}")

schema_delete_file_extension= {
    "type": "function",
    "function": {
        "name": "delete_file_extension",
        "description": "Deletes a filepath that ends with a specified filepath in the working directory and returns a message.",
        "parameters": {
            "type": "object",
            "properties": {
                "extension": {
                    "type": "string",
                    "description": "The extension of the file(s) to be deleted.",
                },
            },
        },
    },
}