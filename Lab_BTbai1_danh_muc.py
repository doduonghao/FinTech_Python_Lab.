#Bài 1 Phân tích danh mục đầu tư
tai_san = [150_000_000, 162_000_000, 158_000_000, 170_000_000, 175_000_000, 180_000_000]
tong_so_thang = len(tai_san)
tai_san_trung_binh = sum(tai_san) / tong_so_thang
tai_san_cao_nhat = max(tai_san)
thang_cao_nhat = tai_san.index(tai_san_cao_nhat) + 1
tang_truong = tai_san[-1] - tai_san[0]
print(f"Tong so thang theo doi      : {tong_so_thang} tháng")
print(f"Gia tri tai san trung binh hang thang     : {tai_san_trung_binh:,.0f} VNĐ")
print(f"Thang co tai san cao nhat    : Tháng {thang_cao_nhat} ({tai_san_cao_nhat:,.0f} VNĐ)")
print(f"Muc tang truong tai san(thang1 - 6): {tang_truong:,.0f} VNĐ")
