import os

def delete_file(working_directory:str, file_path:str) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot delete "{file_path}" as it is a directory'

        
        os.remove(target_file)
        return(f"{target_file} successfully deleted")

    except Exception as e:
            return (f"File Error:{e}")
    

schema_delete_file = {
    "type": "function",
    "function": {
        "name": "delete_file",
        "description": "Deletes a filepath in the working directory and returns a message.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The filepath of the file to be deleted.",
                },
            },
            "required": ["filepath"],
        },
    },
}



    #    for folders, subfolders, filenames in os.walk(directory):
    #             for filename in filenames:
    #                 filepath = os.path.join(folders, filename)
    #                 if target_file == filepath:
    #                      os.remove(target_file)