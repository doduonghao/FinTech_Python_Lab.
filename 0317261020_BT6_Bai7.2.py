def xep_hang_tin_dung(thu_nhap, so_nam_lich_su_tin_dung, co_no_xau=False):
    # 1. Kiểm tra nợ xấu trước
    if co_no_xau:
        return "Từ chối"

    # 2. Kiểm tra nhóm rủi ro cao
    if thu_nhap < 10_000_000 or so_nam_lich_su_tin_dung < 1:
        return "Rủi ro cao"

    # 3. Kiểm tra nhóm khách hàng VIP
    if thu_nhap >= 20_000_000 and so_nam_lich_su_tin_dung >= 3:
        return "VIP"

    # 4. Các trường hợp còn lại
    return "Tiêu chuẩn"


print("xep_hang_tin_dung(15_000_000, 2, co_no_xau=True)")   # Kết quả: Từ chối (do có nợ xấu)
print("xep_hang_tin_dung(8_000_000, 5)")                    # Kết quả: Rủi ro cao (thu nhập < 10 triệu)
print("xep_hang_tin_dung(25_000_000, 4)")                   # Kết quả: VIP (thu nhập >= 20 triệu và lịch sử >= 3 năm)
print("xep_hang_tin_dung(15_000_000, 2)")                   # Kết quả: Tiêu chuẩn (các trường hợp còn lại)
