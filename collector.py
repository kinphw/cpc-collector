import os
import shutil

def collect_all_files(src_root: str, dest_folder: str):
    """
    src_root 하위 모든 폴더에서 파일들을 dest_folder로 평탄화하여 이동
    """
    os.makedirs(dest_folder, exist_ok=True)
    for root, _, files in os.walk(src_root):
        for file in files:
            src_path = os.path.join(root, file)
            dst_path = os.path.join(dest_folder, file)
            if os.path.abspath(src_path) != os.path.abspath(dst_path):
                shutil.move(src_path, dst_path)

if __name__== "__main__":
    collect_all_files("data/", "collected_files/")