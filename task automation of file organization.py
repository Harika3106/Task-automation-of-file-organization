import os
import shutil

# Define file type categories and their extensions
FILE_TYPES = {
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
    "Documents": ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    "Videos": ['.mp4', '.mkv', '.mov', '.avi'],
    "Music": ['.mp3', '.wav', '.aac'],
    "Archives": ['.zip', '.rar', '.tar', '.gz'],
    "Scripts": ['.py', '.js', '.html', '.css'],
    "Others": []
}

def organize_folder(folder_path):
    """Organizes files in the given folder by their types."""
    if not os.path.exists(folder_path):
        print("Folder path does not exist!")
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Get file extension
        _, ext = os.path.splitext(filename)

        # Find the right category for the file
        moved = False
        for folder, extensions in FILE_TYPES.items():
            if ext.lower() in extensions:
                target_folder = os.path.join(folder_path, folder)
                os.makedirs(target_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(target_folder, filename))
                print(f"Moved: {filename} ➡️ {folder}")
                moved = True
                break
        
        # If the file type is unknown, move it to "Others"
        if not moved:
            target_folder = os.path.join(folder_path, "Others")
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(target_folder, filename))
            print(f"Moved: {filename} ➡️ Others")

    print("\n✅ Folder organization completed!")


# Example usage
folder_path = "C:/path/to/your/folder"  # Change to your folder path
organize_folder(folder_path)
