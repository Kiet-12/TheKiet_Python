import mysql.connector
from mysql.connector import Error

from ketnoidb.ketnoi_mysql import ket_noi_mysql

# from ketnoi_mysql import ket_noi_mysql # Cần đảm bảo hàm này đã được import

# --- CẤU HÌNH KẾT NỐI (Sử dụng lại cấu hình từ hàm INSERT) ---
HOST = "localhost"
USER = "root"
PASSWORD = "your_password"
DATABASE = "your_database_name"


# -----------------------------------------------------------

def delete_danhmuc_by_id(id_danhmuc):
    """
    Xóa một danh mục từ bảng 'danhmuc' dựa trên ID và tự động xử lý kết nối.

    :param id_danhmuc: ID (INT) của danh mục cần xóa.
    :return: True nếu xóa thành công, False nếu thất bại.
    """
    connection = None
    cursor = None

    # 1. Câu lệnh SQL DELETE
    sql_delete = "DELETE FROM danhmuc WHERE id_danhmuc = %s"
    data = (id_danhmuc,)

    try:
        # 2. Thiết lập kết nối
        # CHÚ Ý: Hàm ket_noi_mysql() phải được truyền đủ 4 tham số
        connection = ket_noi_mysql(HOST, USER, PASSWORD, DATABASE)

        if connection is None:
            print("❌ Không thể kết nối đến Database.")
            return False

        # 3. Tạo đối tượng cursor
        cursor = connection.cursor()

        # 4. Thực thi câu lệnh SQL
        cursor.execute(sql_delete, data)
        rows_affected = cursor.rowcount

        # 5. Commit (lưu) thay đổi vào database
        connection.commit()

        if rows_affected > 0:
            print(f"✅ Đã xóa thành công danh mục có ID: {id_danhmuc}.")
            return True
        else:
            print(f"⚠️ Không tìm thấy danh mục có ID: {id_danhmuc} hoặc danh mục không tồn tại.")
            return False

    except Error as e:
        # Xử lý lỗi (Thường là lỗi Foreign Key nếu danh mục còn sản phẩm)
        print(f"❌ Lỗi khi xóa danh mục ID {id_danhmuc}: {e}")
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