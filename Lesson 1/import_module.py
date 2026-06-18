import math
def tinh_khoang_cach_an_toan(van_toc):
    ket_qua = math.sqrt(van_toc) * 2.5
    return ket_qua
while True:
    print("--- HỆ THỐNG RADAR ĐANG QUÉT ---")
    van_toc = float(input("Nhập vận tốc hiện tại của xe (m/s): "))
    d_thuc_te = float(input("Nhập khoảng cách tới vật cản phía trước (mét): ")) 
    if van_toc < 0:
        print("Lỗi!")
        break
    d_gioi_han = tinh_khoang_cach_an_toan(van_toc)
    print(f"-> Khoảng cách an toàn tối thiểu tính được là: {d_gioi_han:.2f} mét")
    if d_thuc_te <= d_gioi_han:
        print("NGUY HIỂM! KÍCH HOẠT PHANH TỰ ĐỘNG!!!")
        with open ("nhat_ky_xe", "w",encoding="utf-8", errors="ignore", buffering=1) as n:
            n.write('nguy hiểm \n')
        with open("nhat_ky_xe","r", encoding="utf-8", errors="ignore", buffering=1) as n:
            result= n.read()
        print(result)
    else:
        print("An toàn. Xe tiếp tục di chuyển")
