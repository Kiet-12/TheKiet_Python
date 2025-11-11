import mysql.connector
from mysql.connector import Error


def ket_noi_mysql(host_name, user_name, user_password, db_name=None):
    """
    Tạo và trả về đối tượng kết nối (connection) đến cơ sở dữ liệu MySQL.

    :param host_name: Địa chỉ máy chủ (ví dụ: 'localhost')
    :param user_name: Tên người dùng MySQL
    :param user_password: Mật khẩu người dùng MySQL
    :param db_name: Tên cơ sở dữ liệu muốn kết nối (tùy chọn)
    :return: Đối tượng kết nối MySQL (connection object) hoặc None
    """
    connection = None
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            passwd='',
            database='qlthuocankhang'
        )
        if connection.is_connected():
            # In ra thông báo kết nối thành công (tùy chọn)
            print(f"✅ Kết nối MySQL thành công tới Host: {host_name}")
            if db_name:
                print(f"   Đã kết nối tới Database: {db_name}")

    except Error as e:
        print(f"❌ Lỗi kết nối MySQL: '{e}'")

    return connection

#