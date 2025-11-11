# test_update.py

from common.update_danhmuc import update_danhmuc
# Cần import thêm hàm insert_danhmuc để tạo ID test
from common.insert_danhmuc import insert_danhmuc  # <--- Cần thiết!

# --- 1. Tạo ID (Bước này thiếu trong code của bạn, nên phải thêm vào) ---
# Tạo một danh mục tạm thời và lấy ID của nó
TEST_TEN_GOC = "Temp Test Name"
TEST_MO_TA_GOC = "Temp Test Description"
new_category_id = insert_danhmuc(TEST_TEN_GOC, TEST_MO_TA_GOC)

if new_category_id is None:
    print("❌ Lỗi: Không thể tạo danh mục ban đầu để test.")
    exit()

# --- 2. Nhập Dữ liệu MỚI cho việc Cập nhật ---
# Nhập ID cần cập nhật (Ở đây là ID vừa tạo)
id_danhmuc = new_category_id  # Sử dụng ID vừa tạo
ten_danhmuc_moi = input("Nhập vào tên danh mục MỚI: ")
mo_ta_moi = input("Nhập vào mô tả MỚI: ")

# --- 3. Gọi hàm UPDATE với đúng tên tham số ---
# Hàm update_danhmuc nhận: (id_danhmuc, ten_danhmuc_moi, mo_ta_moi)

update_success = update_danhmuc(
    id_danhmuc=id_danhmuc,
    ten_danhmuc_moi=ten_danhmuc_moi,  # <-- Sửa từ ten_danhmuc/mo_ta thành ten_danhmuc_moi/mo_ta_moi
    mo_ta_moi=mo_ta_moi
)

if update_success:
    print(f"✅ Cập nhật ID {id_danhmuc} thành công.")
    # In ra ID danh mục VỪA ĐƯỢC CẬP NHẬT, không phải ID vừa tạo
    print(f"ID danh mục vừa được cập nhật: {id_danhmuc}")
else:
    print(f"❌ Cập nhật thất bại cho ID: {id_danhmuc}")

# ... (Nên thêm delete_danhmuc_by_id(id_danhmuc) để dọn dẹp sau khi test)