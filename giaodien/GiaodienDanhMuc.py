import tkinter as tk
from tkinter import ttk, messagebox


# --- 1. LỚP MÔ PHỎNG DỮ LIỆU (THAY THẾ KẾT NỐI MYSQL) ---
class DanhMucModel:
    def __init__(self):
        self.data = [
            (1, "Thuốc", "Các loại thuốc điều trị"),
            (2, "Thực phẩm chức năng", "Sản phẩm bổ sung"),
            (3, "Thiết bị y tế", "Máy đo huyết áp, nhiệt kế"),
        ]
        self.next_id = 4
        # self.db_connector = ket_noi_mysql(...) # Ở môi trường thực, bạn sẽ dùng cái này

    def get_all(self):
        # Mô phỏng hàm get_all_danhmuc()
        return self.data

    def create(self, ten_danhmuc, mo_ta):
        # Mô phỏng hàm insert_danhmuc()
        new_item = (self.next_id, ten_danhmuc, mo_ta)
        self.data.append(new_item)
        self.next_id += 1
        return self.data[-1]

    def update(self, id_danhmuc, ten_danhmuc_moi, mo_ta_moi):
        # Mô phỏng hàm update_danhmuc()
        for i, item in enumerate(self.data):
            if item[0] == id_danhmuc:
                self.data[i] = (id_danhmuc, ten_danhmuc_moi, mo_ta_moi)
                return True
        return False

    def delete(self, id_danhmuc):
        # Mô phỏng hàm delete_danhmuc_by_id()
        initial_length = len(self.data)
        self.data = [item for item in self.data if item[0] != id_danhmuc]
        return len(self.data) < initial_length

    def get_by_id(self, id_danhmuc):
        for item in self.data:
            if item[0] == id_danhmuc:
                return item
        return None


# --- 2. LỚP GIAO DIỆN TKINTER ---
class DanhMucApp:
    def __init__(self, master):
        self.model = DanhMucModel()
        self.master = master
        master.title("Quản Lý Danh Mục (Tkinter)")

        # Khung chứa các thành phần
        self.frame = ttk.Frame(master, padding="10")
        self.frame.pack(fill='both', expand=True)

        # -----------------------------------------------------------------
        # A. KHUNG NHẬP LIỆU
        # -----------------------------------------------------------------
        self.input_frame = ttk.LabelFrame(self.frame, text="Thông Tin Danh Mục", padding="10")
        self.input_frame.pack(fill='x', pady=5)

        # Biến điều khiển
        self.id_var = tk.StringVar()
        self.ten_var = tk.StringVar()
        self.mota_var = tk.StringVar()

        # Input ID (Chỉ dùng để hiển thị và truy vấn)
        ttk.Label(self.input_frame, text="ID:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        self.id_entry = ttk.Entry(self.input_frame, textvariable=self.id_var, state='readonly', width=10)
        self.id_entry.grid(row=0, column=1, sticky='w', padx=5, pady=2)

        # Input Tên
        ttk.Label(self.input_frame, text="Tên Danh Mục:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        self.ten_entry = ttk.Entry(self.input_frame, textvariable=self.ten_var, width=40)
        self.ten_entry.grid(row=1, column=1, sticky='w', padx=5, pady=2)

        # Input Mô tả
        ttk.Label(self.input_frame, text="Mô Tả:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        self.mota_entry = ttk.Entry(self.input_frame, textvariable=self.mota_var, width=40)
        self.mota_entry.grid(row=2, column=1, sticky='w', padx=5, pady=2)

        # -----------------------------------------------------------------
        # B. KHUNG CHỨC NĂNG (BUTTONS)
        # -----------------------------------------------------------------
        self.button_frame = ttk.Frame(self.frame, padding="5")
        self.button_frame.pack(fill='x', pady=5)

        ttk.Button(self.button_frame, text="Thêm (Create)", command=self.add_item).pack(side='left', padx=5)
        ttk.Button(self.button_frame, text="Sửa (Update)", command=self.update_item).pack(side='left', padx=5)
        ttk.Button(self.button_frame, text="Xóa (Delete)", command=self.delete_item).pack(side='left', padx=5)
        ttk.Button(self.button_frame, text="Làm Mới", command=self.clear_fields).pack(side='left', padx=15)

        # -----------------------------------------------------------------
        # C. HIỂN THỊ DANH SÁCH (Treeview)
        # -----------------------------------------------------------------
        columns = ("#1", "#2", "#3")
        self.tree = ttk.Treeview(self.frame, columns=columns, show='headings', selectmode='browse')
        self.tree.pack(fill='both', expand=True, pady=10)

        # Thiết lập tiêu đề cột
        self.tree.heading("#1", text="ID")
        self.tree.heading("#2", text="Tên Danh Mục")
        self.tree.heading("#3", text="Mô Tả")

        # Định nghĩa độ rộng cột
        self.tree.column("#1", width=50, anchor='center')
        self.tree.column("#2", width=200)
        self.tree.column("#3", width=350)

        # Bắt sự kiện khi chọn một dòng
        self.tree.bind('<<TreeviewSelect>>', self.on_select_item)

        # Tải dữ liệu ban đầu
        self.load_data()

    # -----------------------------------------------------------------
    # D. CÁC HÀM XỬ LÝ SỰ KIỆN VÀ CHỨC NĂNG
    # -----------------------------------------------------------------

    def load_data(self):
        """Hiển thị tất cả dữ liệu danh mục lên Treeview."""
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Thêm dữ liệu mới
        for row in self.model.get_all():
            self.tree.insert('', 'end', values=row)

    def clear_fields(self):
        """Xóa nội dung trong các ô nhập liệu."""
        self.id_var.set("")
        self.ten_var.set("")
        self.mota_var.set("")

    def on_select_item(self, event):
        """Xử lý khi người dùng click chọn một dòng trên Treeview."""
        selected_item = self.tree.focus()
        if selected_item:
            values = self.tree.item(selected_item, 'values')
            self.id_var.set(values[0])
            self.ten_var.set(values[1])
            self.mota_var.set(values[2])

    def add_item(self):
        """Thêm danh mục mới."""
        ten = self.ten_var.get().strip()
        mota = self.mota_var.get().strip()

        if not ten:
            messagebox.showerror("Lỗi", "Tên danh mục không được để trống!")
            return

        new_item = self.model.create(ten, mota)
        messagebox.showinfo("Thành công", f"Đã thêm danh mục: {new_item[1]} (ID: {new_item[0]})")
        self.load_data()
        self.clear_fields()

    def update_item(self):
        """Cập nhật thông tin danh mục."""
        try:
            item_id = int(self.id_var.get())
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng chọn một danh mục để sửa!")
            return

        ten = self.ten_var.get().strip()
        mota = self.mota_var.get().strip()

        if not ten:
            messagebox.showerror("Lỗi", "Tên danh mục không được để trống!")
            return

        if self.model.update(item_id, ten, mota):
            messagebox.showinfo("Thành công", f"Đã cập nhật danh mục ID: {item_id}")
            self.load_data()
            self.clear_fields()
        else:
            messagebox.showerror("Lỗi", f"Không tìm thấy danh mục ID: {item_id}")

    def delete_item(self):
        """Xóa danh mục."""
        try:
            item_id = int(self.id_var.get())
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng chọn một danh mục để xóa!")
            return

        if messagebox.askyesno("Xác nhận Xóa", f"Bạn có chắc chắn muốn xóa danh mục ID {item_id} không?"):
            if self.model.delete(item_id):
                messagebox.showinfo("Thành công", f"Đã xóa danh mục ID: {item_id}")
                self.load_data()
                self.clear_fields()
            else:
                messagebox.showerror("Lỗi", f"Không tìm thấy danh mục ID: {item_id} để xóa.")


# --- 3. KHỞI CHẠY CHƯƠNG TRÌNH ---
if __name__ == '__main__':
    root = tk.Tk()
    app = DanhMucApp(root)
    root.mainloop()