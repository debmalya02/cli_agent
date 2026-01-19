import os


def get_files_info(working_directory: str, directory: str) -> str:
    """
    Get information about files and directories in the specified directory.
    
    Args:
        working_directory: The base working directory that must contain the target directory
        directory: The directory to list files from (relative to working_directory)
    
    Returns:
        A string containing file information or an error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct the full path to the target directory
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        # Check if target_dir falls within the absolute working_directory path
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # Check if the target directory is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        # Iterate over items in the target directory
        items = []
        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)
            
            # Get file size
            file_size = os.path.getsize(item_path)
            
            # Check if it's a directory
            is_dir = os.path.isdir(item_path)
            
            # Format the item information
            items.append(f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}")
        
        # Return the formatted string
        return "\n".join(items)
    
    except Exception as e:
        return f"Error: {str(e)}"
