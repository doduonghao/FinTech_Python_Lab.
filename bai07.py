import random
import datetime
def bien_lai_bao_cao(
        von_ban_dau: float,
        nam_nghi_huu: int,
        so_kich_ban: int
)-> None: 
    """
    Tính thời gian chính xác ngày đáo hạn số hưu trí và tổng số tài sản sau 20 năm của mỗi kịch bản 
    Tham số:
        - von_ban_dau (float): Vốn ban đầu 
        - nam_nghi_huu (float): Năm dự kiến nghỉ hưu 
        - so_kich_ban (int): Kịch bản thị trường
    Trả về:
        - float: thời gian chính xác ngày đáo hạn số hưu trí và tổng số tài sản sau 20 năm của mỗi kịch bản
    """
    so_nam = int(nam_nghi_huu)
    # Nhập thời gian hiện tại để tính ngày đáo hạn số hưu trí
    thoi_gian_hien_tai = datetime.datetime.now()
    timestamp = thoi_gian_hien_tai.strftime("%d:%m:%Y %H:%M:%S")
    # Cộng số năm vào thời điểm hiện tại(xử lí an toàn cho ngày 29/02)
    try: 
        ngay_dao_han_dt = thoi_gian_hien_tai. replace(year = thoi_gian_hien_tai.year + so_nam)
    except ValueError:
        ngay_dao_han_dt = thoi_gian_hien_tai.replace(year = thoi_gian_hien_tai.year + so_nam, day = 28, )
    so_huu_tri = ngay_dao_han_dt.strftime("%d:%m:%Y %H:%M:%S") 
    
    # Tiến hành mô phỏng Monte Carlo
    ket_qua = []
    for i in range(1, so_kich_ban + 1):
        tai_san = von_ban_dau 
        for nam in range(1, so_nam + 1):
            # Biến động lãi suất ngẫu nhiên mỗi năm
            bien_dong = random.uniform(-0.02, 0.12)
            tai_san = tai_san * (1 + bien_dong)
        ket_qua.append(tai_san) 
        print(f"Kịch bản {i}: {tai_san:,.0f} VNĐ")
    # Tài sản cao nhất và tài sản thấp nhất
    tai_san_thap_nhat = min(ket_qua)
    tai_san_cao_nhat = max(ket_qua)
    # In kết quả
    print("=" * 25)
    print("---BIÊN LAI BÁO CÁO---")
    print("=" * 25)
    print(f"Ngày lập kế hoạch: {timestamp}")
    print(f"Ngày đáo hạn hưu trí: {so_huu_tri}")
    print(f"Tài sản thấp nhất: {tai_san_thap_nhat:,.0f} VNĐ")
    print(f"Tài sản cao nhất: {tai_san_cao_nhat:,.0f} VNĐ")
# Kiểm tra qua dữ liệu đầu vào
bien_lai_bao_cao(500000000, 20, 10)
