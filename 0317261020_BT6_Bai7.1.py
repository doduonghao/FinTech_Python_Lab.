def tinh_tien_tra_gop(so_tien_vay, lai_suat_nam, so_thang):
    # Lãi suất theo tháng
    lai_suat_thang = lai_suat_nam / 12

    # Trường hợp lãi suất 0% thì chia đều gốc
    if lai_suat_thang == 0:
        return so_tien_vay / so_thang, 0

    # Công thức tính số tiền trả góp hàng tháng:
    # Tiền trả góp = Gốc * [r * (1 + r)^n] / [(1 + r)^n - 1]
    tu_so = lai_suat_thang * ((1 + lai_suat_thang) ** so_thang)
    mau_so = ((1 + lai_suat_thang) ** so_thang) - 1
    tien_tra_gop = so_tien_vay * (tu_so / mau_so)

    # Tổng tiền lãi phải trả = (Tiền trả góp * Số tháng) - Số tiền vay ban đầu
    tong_tien_lai = (tien_tra_gop * so_thang) - so_tien_vay

    return tien_tra_gop, tong_tien_lai


so_tien_vay = 1_000_000_000   # 1 tỷ VNĐ
lai_suat_nam = 0.12           # 12%/năm
so_thang = 12                 # 12 tháng

# Gán nhiều giá trị trả về cùng lúc
tien_tra_moi_thang, tong_lai_phai_tra = tinh_tien_tra_gop(so_tien_vay, lai_suat_nam, so_thang)

print(f"Trả mỗi tháng: {round(tien_tra_moi_thang):,} VNĐ | Tổng lãi phải trả: {round(tong_lai_phai_tra):,} VNĐ")
