import os

def get_prefix_from_folder(folder_name: str, max_parts: int = 2) -> str:
    """
    폴더명을 '_' 기준으로 분리하여 앞 max_parts개만 '_'로 이어 붙여 prefix로 반환
    """
    parts = folder_name.split('_')
    selected = parts[:max_parts]
    return '_'.join(selected) + '_' if selected else ''

def rename_files_in_each_subfolder_with_prefix(parent_dir: str):
    """
    parent_dir 하위의 각 폴더에 대해, 해당 폴더명을 분할한 prefix를
    그 폴더 내의 모든 파일명 앞에 붙인다.
    """
    for subfolder in os.listdir(parent_dir):
        subfolder_path = os.path.join(parent_dir, subfolder)
        if not os.path.isdir(subfolder_path):
            continue

        prefix = get_prefix_from_folder(subfolder)
        
        for root, _, files in os.walk(subfolder_path):
            for file in files:
                old_path = os.path.join(root, file)
                if file.startswith(prefix):  # 중복 방지
                    continue
                new_name = prefix + file
                new_path = os.path.join(root, new_name)
                if old_path != new_path:
                    os.rename(old_path, new_path)

if __name__ == "__main__":
    rename_files_in_each_subfolder_with_prefix("data/")
