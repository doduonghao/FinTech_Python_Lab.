# Bài 2 Trích xuất dữ liệu chuỗi thời gian bằng slicing
vic_prices = [42000, 42500, 41800, 43000, 43500, 44000, 43800, 44500, 45000, 46000]
phien_dau = vic_prices[:4]
phien_cuoi = vic_prices[-4:]
phien_chan = vic_prices[::2]

print("4 phiên đầu tiên:", phien_dau)
print("4 phiên gần nhất:", phien_cuoi)
print("Các phiên chỉ mục chẵn:", phien_chan)
tb_4_phien_cuoi = sum(phien_cuoi) / len(phien_cuoi)
tb_10_phien = sum(vic_prices) / len(vic_prices)

print(f"\nGiá trung bình 4 phiên gần nhất: {tb_4_phien_cuoi:,.0f}")
print(f"Giá trung bình toàn bộ 10 phiên: {tb_10_phien:,.0f}")

if tb_4_phien_cuoi > tb_10_phien:
    print("Kết luận: Giá trung bình 4 phiên gần nhất LỚN HƠN giá trung bình 10 phiên.")
elif tb_4_phien_cuoi < tb_10_phien:
    print("Kết luận: Giá trung bình 4 phiên gần nhất NHỎ HƠN giá trung bình 10 phiên.")
else:
    print("Kết luận: Giá trung bình 4 phiên gần nhất BẰNG giá trung bình 10 phiên.")
