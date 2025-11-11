import mysql.connector
from mysql.connector import Error

from ketnoidb.ketnoi_mysql import ket_noi_mysql

# --- CẤU HÌNH KẾT NỐI (Sử dụng lại cấu hình) ---
HOST = "localhost"
USER = "root"
PASSWORD = ""
DATABASE = "qlthuocankhang"


# -----------------------------------------------------------

# Giả định: Hàm ket_noi_mysql đã được định nghĩa và có thể import

def get_all_danhmuc():
    """
    Lấy tất cả các danh mục từ bảng 'danhmuc'.

    :return: Danh sách các tuple chứa dữ liệu danh mục, hoặc một danh sách rỗng nếu thất bại.
    """
    connection = None
    cursor = None
    results = []

    try:
        # 1. Thiết lập kết nối
        connection = ket_noi_mysql(HOST, USER, PASSWORD, DATABASE)

        if connection is None:
            print("❌ Không thể kết nối đến Database.")
            return results

        # 2. Câu lệnh SQL SELECT
        sql_select = "SELECT id_danhmuc, ten_danhmuc, mo_ta FROM danhmuc"

        # 3. Tạo đối tượng cursor và cấu hình để trả về tên cột (Optional, giúp dễ đọc)
        # Bổ sung: Nếu bạn muốn kết quả trả về dưới dạng dictionary thay vì tuple,
        # bạn có thể dùng connection.cursor(dictionary=True) nếu sử dụng PyMySQL.
        # Với mysql.connector, bạn có thể thiết lập cursor.fetch_keys=True
        # hoặc sử dụng dictionary=True trong cursor() (Nếu phiên bản hỗ trợ).
        cursor = connection.cursor()

        # 4. Thực thi câu lệnh SQL
        cursor.execute(sql_select)

        # 5. Lấy tất cả kết quả
        results = cursor.fetchall()

        print(f"✅ Đã lấy thành công {len(results)} danh mục.")

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục: {e}")

    finally:
        # 6. Đóng cursor và kết nối
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("☑️ Đã đóng kết nối.")

    return results