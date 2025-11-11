import mysql.connector
from mysql.connector import Error

from ketnoidb.ketnoi_mysql import ket_noi_mysql

# from ketnoi_mysql import ket_noi_mysql # Cần đảm bảo hàm này đã được import

# --- CẤU HÌNH KẾT NỐI (Sử dụng lại cấu hình từ các hàm trước) ---
HOST = "localhost"
USER = "root"
PASSWORD = ""
DATABASE = "qlthuocankhang"


# -----------------------------------------------------------

def update_danhmuc(id_danhmuc, ten_danhmuc_moi, mo_ta_moi=None):
    """
    Cập nhật tên và mô tả của một danh mục dựa trên ID.

    :param id_danhmuc: ID (INT) của danh mục cần cập nhật.
    :param ten_danhmuc_moi: Tên danh mục mới.
    :param mo_ta_moi: Mô tả mới (có thể là None).
    :return: True nếu cập nhật thành công, False nếu thất bại.
    """
    connection = None
    cursor = None

    # 1. Câu lệnh SQL UPDATE
    # Cập nhật cả ten_danhmuc và mo_ta dựa trên id_danhmuc
    sql_update = "UPDATE danhmuc SET ten_danhmuc = %s, mo_ta = %s WHERE id_danhmuc = %s"
    data = (ten_danhmuc_moi, mo_ta_moi, id_danhmuc)

    try:
        # 2. Thiết lập kết nối
        connection = ket_noi_mysql(HOST, USER, PASSWORD, DATABASE)

        if connection is None:
            print("❌ Không thể kết nối đến Database.")
            return False

        # 3. Tạo đối tượng cursor
        cursor = connection.cursor()

        # 4. Thực thi câu lệnh SQL
        cursor.execute(sql_update, data)
        rows_affected = cursor.rowcount

        # 5. Commit (lưu) thay đổi vào database
        connection.commit()

        if rows_affected > 0:
            print(f"✅ Đã cập nhật thành công danh mục có ID: {id_danhmuc}. Số hàng bị ảnh hưởng: {rows_affected}")
            return True
        else:
            print(f"⚠️ Không có thay đổi nào được thực hiện hoặc không tìm thấy danh mục có ID: {id_danhmuc}")
            return False

    except Error as e:
        # Xử lý lỗi (Ví dụ: Tên danh mục bị trùng)
        print(f"❌ Lỗi khi cập nhật danh mục ID {id_danhmuc}: {e}")
        if connection:
            connection.rollback()  # Hoàn tác giao dịch nếu có lỗi
        return False

    finally:
        # 6. Đóng cursor và kết nối
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("☑️ Đã đóng kết nối.")