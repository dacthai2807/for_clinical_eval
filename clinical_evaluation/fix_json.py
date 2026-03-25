import os
import json
from pathlib import Path

def try_parse_json_string(data):
    """
    Nếu data là string và bản thân nó chứa JSON hợp lệ
    thì parse tiếp. Parse lặp cho đến khi ra object/list thực.
    """
    while isinstance(data, str):
        data_strip = data.strip()
        if not data_strip:
            break
        try:
            data = json.loads(data_strip)
        except json.JSONDecodeError:
            break
    return data

def fix_json_file(file_path: str) -> bool:
    """
    Sửa 1 file json nếu nó đang bị lưu dưới dạng string JSON.
    Ghi đè lại file nếu sửa thành công.

    Returns:
        True nếu file đã được sửa/ghi lại
        False nếu không cần sửa hoặc lỗi
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        fixed_data = try_parse_json_string(data)

        # Chỉ ghi đè nếu dữ liệu sau parse khác kiểu string ban đầu
        if fixed_data != data or isinstance(data, str):
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(fixed_data, f, ensure_ascii=False, indent=4)
            print(f"[FIXED] {file_path}")
            return True
        else:
            print(f"[SKIP]  {file_path} (đã là JSON object/list bình thường)")
            return False

    except Exception as e:
        print(f"[ERROR] {file_path}: {e}")
        return False

def fix_all_json_in_folder(folder_path: str, recursive: bool = True):
    """
    Duyệt toàn bộ file json trong folder và sửa tại chỗ.
    """
    folder = Path(folder_path)

    if recursive:
        json_files = folder.rglob("*.json")
    else:
        json_files = folder.glob("*.json")

    total = 0
    fixed = 0

    for file_path in json_files:
        total += 1
        if fix_json_file(str(file_path)):
            fixed += 1

    print("\n===== DONE =====")
    print(f"Tổng file json: {total}")
    print(f"Đã sửa:        {fixed}")
    print(f"Bỏ qua/lỗi:    {total - fixed}")

if __name__ == "__main__":
    folder_path = "/workdir/radish/thaind/ctvit_qwen_instruct_onlypet"  # đổi path này
    fix_all_json_in_folder(folder_path, recursive=True)