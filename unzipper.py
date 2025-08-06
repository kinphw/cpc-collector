import os
import zipfile

import os
import zipfile

def unzip_all_zips(input_dir: str):
    """
    input_dir 내의 zip 파일을 각각의 폴더에 압축 해제하며, 한글 파일명이 깨지지 않도록 처리
    """
    for file in os.listdir(input_dir):
        if file.lower().endswith(".zip"):
            zip_path = os.path.join(input_dir, file)
            zip_name = os.path.splitext(file)[0]
            extract_dir = os.path.join(input_dir, zip_name)
            os.makedirs(extract_dir, exist_ok=True)

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                for zipinfo in zip_ref.infolist():
                    try:
                        # 파일명을 CP437로 인코딩된 걸 EUC-KR로 디코딩
                        zipinfo.filename = zipinfo.filename.encode('cp437').decode('euc-kr')
                    except:
                        pass  # 디코딩 실패 시 원본 유지
                    zip_ref.extract(zipinfo, extract_dir)
if __name__ == "__main__":
    unzip_all_zips("data/")