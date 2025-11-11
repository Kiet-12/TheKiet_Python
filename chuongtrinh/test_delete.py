# Ví dụ trong file test_delete.py
from common.delete_danhmuc import delete_danhmuc_by_id

try:
    id_can_xoa = int(input("Nhập ID danh mục cần xóa: "))

    ket_qua = delete_danhmuc_by_id(id_can_xoa)

    if ket_qua:
        print(f"Thao tác xóa thành công cho ID: {id_can_xoa}")
    else:
        print(f"Thao tác xóa thất bại hoặc ID không hợp lệ.")

except ValueError:
    print("Vui lòng nhập một số nguyên hợp lệ cho ID.")