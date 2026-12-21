import os
import traceback

def search_in_file(working_directory:str, query:str, directory:str = ".",) -> str:
    try:
            working_dir_abs = os.path.abspath(working_directory)
            target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

            valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
            if not valid_target_dir:
                return(f"Error: cannot search {directory} as it is outside working directory")
            if not os.path.isdir(target_dir):
                return(f"{directory} is not a directory")

            matches = []
            for folders, subfolders, filenames in os.walk(target_dir):
                for filename in filenames:
                    filepath = os.path.join(folders, filename)
                try:
                    with open (filepath, 'r', encoding="utf-8") as f:
                        for line_num, line in enumerate(f, 1):
                            if query in line:
                                matches.append(f"{filepath} (Line {line_num}): {line.strip()}")
                except(UnicodeDecodeError, PermissionError):
                            continue

            if not matches:
                return f'No matches found for "{query}".'

            return "\n".join(matches)
        
    except Exception as e:
            traceback.print_exc()
            return (f"File Error:{e}")

                
# the most important thing is learning how to implicitly do pseudocode, i wnat to search in a file, how do i get from the directory, i have to read the contents and then search

# use this example and what was said above to ask ai how to debug a question like that using the logic above and subsequently general problems

schema_search_in_files = {
    "type": "function",
    "function": {
        "name": "search_in_files",
        "description": "Searches for a text query across files in the working directory and returns matching lines with file paths and line numbers.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The text string to search for inside files.",
                },
                "directory": {
                    "type": "string",
                    "description": "Optional subfolder relative to the working directory to limit the search. Defaults to '.' (entire project).",
                },
            },
            "required": ["query"],
        },
    },
}

