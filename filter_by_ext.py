import os
import shutil
import fnmatch

def move_files_with_extension_pattern(src_folder: str, pattern: str, dest_folder: str):
    """
    src_folder 내에서 파일명이 pattern (*.xls, *.xls*, 등)과 매치되면 dest_folder로 이동
    """
    os.makedirs(dest_folder, exist_ok=True)
    for file in os.listdir(src_folder):
        if fnmatch.fnmatch(file.lower(), pattern.lower()):
            shutil.move(os.path.join(src_folder, file), os.path.join(dest_folder, file))

if __name__ == "__main__":
    # .xls, .xlsx, .xlsm 등 모든 xls로 시작하는 확장자 대응
    move_files_with_extension_pattern("filtered_files/", "*.xls*", "filtered_filtered_files/")
