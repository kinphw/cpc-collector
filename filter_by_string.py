import os
import shutil

def move_files_containing_keyword(src_folder: str, keyword: str, dest_folder: str):
    """
    src_folder 내의 파일 중 keyword 또는 keyword의 언더바 치환 버전이 포함된 경우 dest_folder로 이동
    예: keyword="PG가맹점의 준수사항 이행현황" 이면,
        "PG가맹점의_준수사항_이행현황"도 포함 대상
    """
    os.makedirs(dest_folder, exist_ok=True)
    alt_keyword = keyword.replace(" ", "_")

    for file in os.listdir(src_folder):
        if keyword in file or alt_keyword in file:
            shutil.move(
                os.path.join(src_folder, file),
                os.path.join(dest_folder, file)
            )

if __name__ == "__main__":
    move_files_containing_keyword("collected_files/", "PG가맹점의 준수사항 이행현황", "filtered_files/")