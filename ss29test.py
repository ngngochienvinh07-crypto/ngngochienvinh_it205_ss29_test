# CLASS PRODUCT
class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""

        # Tự động tính toán ngay khi khởi tạo
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        if revenue < 0:
            revenue = 0
        self.total_revenue = revenue
        return self.total_revenue

    def classify_revenue(self):
        revenue = self.total_revenue
        if revenue < 5_000_000:
            self.revenue_type = "Thấp"
        elif revenue < 20_000_000:
            self.revenue_type = "Trung bình"
        elif revenue < 50_000_000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"
        return self.revenue_type

    def update_info(self, price=None, quantity_sold=None, discount=None):
        if price is not None:
            self.price = price
        if quantity_sold is not None:
            self.quantity_sold = quantity_sold
        if discount is not None:
            self.discount = discount

        # Sau khi cập nhật, tính lại doanh thu và phân loại
        self.calculate_revenue()
        self.classify_revenue()

    def to_row(self):
        return (
            self.id,
            self.name,
            f"{self.price:,.0f}",
            self.quantity_sold,
            f"{self.discount:,.0f}",
            f"{self.total_revenue:,.0f}",
            self.revenue_type,
        )


# CLASS PRODUCT MANAGER
class ProductManager:
    def __init__(self):
        self.products = []

    # Hàm hỗ trợ nội bộ
    def find_by_id(self, product_id):
        """Tìm sản phẩm theo mã, trả về object Product hoặc None."""
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def is_id_exist(self, product_id):
        return self.find_by_id(product_id) is not None

    # 1. Hiển thị danh sách sản phẩm
    def show_all(self):
        if len(self.products) == 0:
            print("\nDanh sách sản phẩm đang rỗng!")
            return

        headers = ["Mã SP", "Tên sản phẩm", "Giá bán", "SL bán",
                   "Giảm giá", "Tổng doanh thu", "Loại DT"]
        col_widths = [8, 22, 14, 8, 14, 16, 12]

        print()
        self._print_separator(col_widths)
        self._print_row(headers, col_widths)
        self._print_separator(col_widths)
        for product in self.products:
            self._print_row(product.to_row(), col_widths)
        self._print_separator(col_widths)

    @staticmethod
    def _print_row(values, widths):
        cells = []
        for value, width in zip(values, widths):
            cells.append(str(value).ljust(width))
        print("| " + " | ".join(cells) + " |")

    @staticmethod
    def _print_separator(widths):
        line = "+-" + "-+-".join("-" * w for w in widths) + "-+"
        print(line)

    # 2. Thêm sản phẩm mới
    def add_product(self):
        print("\n--- THÊM SẢN PHẨM MỚI ---")

        product_id = input_non_empty("Nhập mã sản phẩm: ")
        if self.is_id_exist(product_id):
            print("Mã sản phẩm đã tồn tại! Vui lòng nhập mã khác.")
            return

        name = input_non_empty("Nhập tên sản phẩm: ")
        price = input_valid_float("Nhập giá bán: ", min_value=0)
        quantity_sold = input_valid_int(
            "Nhập số lượng đã bán: ", min_value=0, max_value=10_000
        )
        discount = input_valid_float("Nhập giảm giá: ", min_value=0)

        new_product = Product(product_id, name, price, quantity_sold, discount)
        self.products.append(new_product)
        print("Thêm sản phẩm thành công.")

    # 3. Cập nhật sản phẩm
    def update_product(self):
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        product_id = input_non_empty("Nhập mã sản phẩm cần cập nhật: ")
        product = self.find_by_id(product_id)

        if product is None:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        print(f"Sản phẩm hiện tại: {product.name} - Giá: {product.price:,.0f} "
              f"- SL bán: {product.quantity_sold} - Giảm giá: {product.discount:,.0f}")
        print("(Bỏ trống và nhấn Enter nếu không muốn thay đổi giá trị đó)")

        price = input_optional_float("Nhập giá bán mới: ", min_value=0)
        quantity_sold = input_optional_int(
            "Nhập số lượng đã bán mới: ", min_value=0, max_value=10_000
        )
        discount = input_optional_float("Nhập giảm giá mới: ", min_value=0)

        product.update_info(price=price, quantity_sold=quantity_sold, discount=discount)
        print("Cập nhật sản phẩm thành công!")

    # 4. Xóa sản phẩm
    def delete_product(self):
        print("\n--- XÓA SẢN PHẨM ---")
        product_id = input_non_empty("Nhập mã sản phẩm cần xóa: ")
        product = self.find_by_id(product_id)

        if product is None:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        while True:
            confirm = input(
                f"Bạn có chắc muốn xóa sản phẩm '{product.name}' này không? (Y/N): "
            ).strip().lower()
            if confirm == "y":
                self.products.remove(product)
                print("Xóa sản phẩm thành công!")
                break
            elif confirm == "n":
                print("Đã hủy thao tác xóa!")
                break
            else:
                print("Lựa chọn không hợp lệ! Vui lòng nhập Y hoặc N.")

    # 5. Tìm kiếm sản phẩm
    def search_product(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        keyword = input_non_empty("Nhập từ khóa tìm kiếm (theo tên): ").lower()

        results = [p for p in self.products if keyword in p.name.lower()]

        if len(results) == 0:
            print("Không tìm thấy sản phẩm phù hợp!")
            return

        headers = ["Mã SP", "Tên sản phẩm", "Giá bán", "SL bán",
                   "Giảm giá", "Tổng doanh thu", "Loại DT"]
        col_widths = [8, 22, 14, 8, 14, 16, 12]

        print(f"\nTìm thấy {len(results)} sản phẩm phù hợp:")
        self._print_separator(col_widths)
        self._print_row(headers, col_widths)
        self._print_separator(col_widths)
        for product in results:
            self._print_row(product.to_row(), col_widths)
        self._print_separator(col_widths)

    # 6. Thống kê doanh thu
    def statistics(self):
        print("\n--- THỐNG KÊ DOANH THU ---")
        if len(self.products) == 0:
            print("Chưa có dữ liệu để thống kê!")
            return

        counter = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for product in self.products:
            counter[product.revenue_type] += 1

        col_widths = [18, 16]
        headers = ["Phân loại doanh thu", "Số lượng SP"]
        self._print_separator(col_widths)
        self._print_row(headers, col_widths)
        self._print_separator(col_widths)
        for revenue_type, count in counter.items():
            self._print_row([revenue_type, count], col_widths)
        self._print_separator(col_widths)


# CÁC HÀM NHẬP LIỆU HỢP LỆ (VALIDATE INPUT)
def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("Giá trị không được để trống! Vui lòng nhập lại.")
            continue
        return value


def input_valid_float(prompt, min_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập một con số.")
            continue
        if min_value is not None and value < min_value:
            print(f"Giá trị phải lớn hơn hoặc bằng {min_value}!")
            continue
        return value


def input_valid_int(prompt, min_value=None, max_value=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập một số nguyên.")
            continue
        if min_value is not None and value < min_value:
            print(f"Giá trị phải lớn hơn hoặc bằng {min_value}!")
            continue
        if max_value is not None and value > max_value:
            print(f"Giá trị phải nhỏ hơn hoặc bằng {max_value}!")
            continue
        return value


def input_optional_float(prompt, min_value=None):
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None
        try:
            value = float(raw)
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập một con số hoặc để trống.")
            continue
        if min_value is not None and value < min_value:
            print(f"Giá trị phải lớn hơn hoặc bằng {min_value}!")
            continue
        return value


def input_optional_int(prompt, min_value=None, max_value=None):
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None
        try:
            value = int(raw)
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập một số nguyên hoặc để trống.")
            continue
        if min_value is not None and value < min_value:
            print(f"Giá trị phải lớn hơn hoặc bằng {min_value}!")
            continue
        if max_value is not None and value > max_value:
            print(f"Giá trị phải nhỏ hơn hoặc bằng {max_value}!")
            continue
        return value


def input_menu_choice():
    while True:
        raw = input("Nhập lựa chọn của bạn: ").strip()
        if raw in ("1", "2", "3", "4", "5", "6", "7"):
            return int(raw)
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 7.")

def load_sample_data(manager):
    """Nạp dữ liệu mẫu để tiện kiểm thử chương trình."""
    sample_data = [
        ("SP001", "Laptop Dell", 15_000_000, 3, 2_000_000),
        ("SP002", "Chuột Logitech", 350_000, 20, 500_000),
        ("SP003", "Bàn phím cơ AKKO", 1_200_000, 10, 1_000_000),
        ("SP004", "Màn hình Samsung", 4_500_000, 5, 0),
        ("SP005", "Tai nghe Sony", 2_500_000, 1, 0),
    ]
    for product_id, name, price, quantity_sold, discount in sample_data:
        manager.products.append(
            Product(product_id, name, price, quantity_sold, discount)
        )


# HÀM MAIN
def main():
    manager = ProductManager()
    load_sample_data(manager)  # Có thể bỏ dòng này nếu không muốn dữ liệu mẫu

    while True:
        choice = input(""" ================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_product()
            case '3':
                manager.update_product()
            case '4':
                manager.delete_product()
            case '5':
                manager.search_product()
            case '6':
                manager.statistics()
            case '7':
                print("\nCảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()