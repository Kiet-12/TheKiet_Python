

from ketnoidb.ketnoi_mysql import ket_noi_mysql
from mysql.connector import Error

# from ketnoi_mysql import ket_noi_mysql # Cần đảm bảo hàm này đã được import

# --- CẤU HÌNH KẾT NỐI (Bạn cần thay thế bằng thông tin của mình) ---
HOST = "localhost"
USER = "root"
PASSWORD = ""
DATABASE = "qlthuocankhang"


# -----------------------------------------------------------------

def insert_danhmuc(ten_danhmuc, mo_ta=None):
    """
    Chèn một danh mục mới vào bảng 'danhmuc' và tự động xử lý kết nối.

    :param ten_danhmuc: Tên danh mục (ví dụ: 'Chăm sóc da').
    :param mo_ta: Mô tả chi tiết về danh mục (tùy chọn).
    :return: id_danhmuc vừa được chèn, hoặc None nếu thất bại.
    """
    connection = None
    cursor = None
    last_id = None

    # 1. Câu lệnh SQL INSERT
    sql_insert = "INSERT INTO danhmuc (ten_danhmuc, mo_ta) VALUES (%s, %s)"
    data = (ten_danhmuc, mo_ta)

    try:
        # 2. Thiết lập kết nối
        # CHÚ Ý: Hàm ket_noi_mysql() phải được truyền đủ 4 tham số
        connection = ket_noi_mysql(HOST, USER, PASSWORD, DATABASE)

        if connection is None:
            print("❌ Không thể kết nối đến Database.")
            return None

        # 3. Tạo đối tượng cursor
        cursor = connection.cursor()

        # 4. Thực thi câu lệnh SQL
        cursor.execute(sql_insert, data)

        # 5. Commit (lưu) thay đổi vào database
        connection.commit()

        # 6. Lấy ID cuối cùng được chèn
        last_id = cursor.lastrowid
        print(f"✅ Đã chèn thành công danh mục: '{ten_danhmuc}'. ID mới là: {last_id}")

    except Error as e:
        print(f"❌ Lỗi MySQL khi chèn danh mục '{ten_danhmuc}': {e}")
        # Quan trọng: Rollback nếu có lỗi
        if connection:
            connection.rollback()

    finally:
        # 7. Đóng cursor và kết nối
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("☑️ Đã đóng kết nối.")

    return last_id