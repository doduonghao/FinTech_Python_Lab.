class Item:
    def __init__(self, ten_sp, gia_tien):
        self.ten_sp = ten_sp
        self.gia_tien = gia_tien


class Cart:
    def __init__(self, chu_gio_hang):
        self.chu_gio_hang = chu_gio_hang
        self.danh_sach_sp = []  # list chứa các đối tượng Item

    def them_sp(self, item):
        self.danh_sach_sp.append(item)

    def tinh_tong_tien(self):
        tong = 0
        print(f"=== HÓA ĐƠN CỦA {self.chu_gio_hang} ===")
        for sp in self.danh_sach_sp:
            print(f"• {sp.ten_sp:<20} {sp.gia_tien:>12,} VNĐ")
            tong += sp.gia_tien
        print(f"TỔNG CỘNG: {tong:,} VNĐ")
        return tong


if __name__ == "__main__":
    gio = Cart("Nguyễn Văn A")
    gio.them_sp(Item("Bàn phím", 450000))
    gio.them_sp(Item("Chuột không dây", 250000))
    gio.them_sp(Item("Tai nghe", 600000))
    gio.tinh_tong_tien()
