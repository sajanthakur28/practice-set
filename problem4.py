import os

def print_directory_contents(directory_path="/"):
    """
    Prints the files and folders in the specified directory.
    Defaults to the current working directory (".").
    """
    try:
        # Fetch the list of all files and directories
        contents = os.listdir(directory_path)
        
        print(f"Contents of the directory '{directory_path}':\n")
        
        # Iterate through the list and print each item
        for item in contents:
            print(f" - {item}")
            
    except FileNotFoundError:
        print(f"Error: The directory '{directory_path}' was not found.")
    except PermissionError:
        print(f"Error: You do not have permission to access '{directory_path}'.")
    except NotADirectoryError:
        print(f"Error: '{directory_path}' is a file, not a directory.")

# --- Example Usage ---
if __name__ == "__main__":
    # 1. Print contents of the current directory
    print_directory_contents()
    
    # 2. To print contents of a specific folder, uncomment and modify the line below:
    # print_directory_contents("/path/to/your/folder")