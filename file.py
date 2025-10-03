import os, shutil

path = input("Enter folder path: ")
for file in os.listdir(path):
    ext = file.split(".")[-1]
    folder = os.path.join(path, ext.upper())
    os.makedirs(folder, exist_ok=True)
    shutil.move(os.path.join(path, file), os.path.join(folder, file))

print("✅ Files organized by extension!")
