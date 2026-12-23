class Transaction:
    def __init__(self, amount, date):
        self.amount = amount
        self.date = date

    def process(self):
        print("Đang xử lý giao dịch cơ bản...")


class Transfer(Transaction):
    def process(self):
        print(f"Đang xử lý chuyển khoản liên ngân hàng: {self.amount:,} VNĐ")


class BillPayment(Transaction):
    def process(self):
        print(f"Đang xử lý thanh toán hóa đơn dịch vụ: {self.amount:,} VNĐ")


if __name__ == "__main__":
    giao_dich = [Transfer(2000000, "23/12/2026"), BillPayment(350000, "23/12/2026")]
    for gd in giao_dich:
        gd.process()  # cùng tên hàm, hành vi khác nhau (đa hình)
