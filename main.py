from unzipper import unzip_all_zips
from renamer import rename_files_in_each_subfolder_with_prefix
from collector import collect_all_files
from filter_by_string import move_files_containing_keyword
from filter_by_ext import move_files_with_extension_pattern

# 경로 및 필터 변수 선언
DATA_DIR = "data/"
COLLECTED_DIR = "collected_files/"
FILTERED_DIR = "filtered_files/"
FINAL_DIR = "filtered_filtered_files/"
KEYWORD = "PG가맹점의 준수사항 이행현황"
EXT_PATTERN = "*.xls*"

def main():
    # 1. 압축 해제
    unzip_all_zips(DATA_DIR)
    # 2. 하위폴더 파일명 prefix 붙이기
    rename_files_in_each_subfolder_with_prefix(DATA_DIR)
    # 3. 모든 파일을 단일 폴더로 평탄화
    collect_all_files(DATA_DIR, COLLECTED_DIR)
    # 4. 특정 문자열 포함 파일 필터링
    move_files_containing_keyword(COLLECTED_DIR, KEYWORD, FILTERED_DIR)
    # 5. 특정 확장자 필터링
    move_files_with_extension_pattern(FILTERED_DIR, EXT_PATTERN, FINAL_DIR)

if __name__ == "__main__":
    main()