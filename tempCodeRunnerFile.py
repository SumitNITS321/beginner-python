import os

# Get current directory (same as where this script is saved)
current_dir = os.getcwd()

# Loop through all files in current directory
for filename in os.listdir(current_dir):
    if filename.endswith(".py") and filename != __file__.split(os.sep)[-1]:
        new_name = filename[:2].upper() + filename[2:]
        os.rename(filename, new_name)
        print(f"Renamed: {filename} -> {new_name}")

print("Renaming completed!")
# Note: This script renames all .py files in the current directory by capitalizing the first two letters of each filename.