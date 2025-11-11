from common.insert_danhmuc import insert_danhmuc
# Gọi hàm chèn
new_category_id = insert_danhmuc(
    ten_danhmuc=input("Nhập vào tên danh mục"),
    mo_ta=input("Nhập vào mô tả")
)

if new_category_id:
    print(f"ID danh mục vừa tạo: {new_category_id}")
