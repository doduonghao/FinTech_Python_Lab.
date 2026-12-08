#Bài 3 Sửa lỗi dữ liệu và phát tín hiệu cành báo
vnm_prices = [68000, 68500, 0, 69000, 70000]
vnm_prices[2] = 68200
vnm_prices[3:5] = [69500, 71000]
print("Dữ liệu giá VNM sau khi đính chính:", vnm_prices)
nguong_muc_tieu = 70000

if vnm_prices[-1] >= nguong_muc_tieu:
    print("CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("TIẾP TỤC NẮM GIỮ")
