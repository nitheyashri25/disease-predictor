import zipfile

zip_file = "dataset/archive.zip"   # ZIP file inside dataset/
extract_to = "dataset"             # Folder to extract CSV

with zipfile.ZipFile(zip_file, 'r') as zip_ref:
    zip_ref.extractall(extract_to)

print("Dataset extracted successfully!")
