import numpy as np

# ==========================================
# PHẦN 1: CHUẨN BỊ DỮ LIỆU & THÔNG SỐ
# ==========================================

# 1. Dữ liệu lịch sử (X là Tốc độ km/h, y là Quãng đường phanh mét)
X = np.array([20, 40, 60, 80, 100], dtype=float)
y = np.array([4, 8, 12, 16, 20], dtype=float)
N = len(X) # Tổng số điểm dữ liệu (N = 5)

# 2. Khởi tạo "Bộ não" trắng tinh (w và b ban đầu bằng 0)
w = 0.0  
b = 0.0  

# 3. Cài đặt thông số cho thuật toán Gradient Descent
learning_rate = 0.0001  # Độ dài bước chân của "người mù" (chọn số rất nhỏ để không bước hụt)
epochs = 1000           # Số vòng lặp huấn luyện (cho người mù bước 1000 bước)

print("BẮT ĐẦU HUẤN LUYỆN...\n")

# ==========================================
# PHẦN 2: VÒNG LẶP HUẤN LUYỆN (TRAINING LOOP)
# ==========================================

for i in range(epochs):
    # Bước 1: DỰ ĐOÁN (Predictor)
    # AI dùng w và b hiện tại để đoán quãng đường phanh
    y_hat = w * X + b
    
    # Bước 2: ĐO LƯỜNG SAI SỐ (Loss Function - MSE)
    # Tính thử xem đang sai lệch bao nhiêu (chỉ để in ra màn hình cho người xem)
    mse_loss = (1/N) * np.sum((y - y_hat)**2)
    
    # Bước 3: ĐO ĐỘ DỐC (Gradients)
    # Tính đạo hàm để tìm hướng lăn xuống đáy thung lũng sai số
    dw = -(2/N) * np.sum(X * (y - y_hat))  # Đạo hàm của w
    db = -(2/N) * np.sum(y - y_hat)        # Đạo hàm của b
    
    # Bước 4: CẬP NHẬT TRỌNG SỐ (Update Weights)
    # Vặn vô lăng, chỉnh lại w và b một chút theo hướng giảm sai số
    w = w - learning_rate * dw
    b = b - learning_rate * db
    
    # In báo cáo tiến độ mỗi 200 vòng lặp
    if (i == 0) or ((i + 1) % 200 == 0):
        print(f"Vòng {i+1}: w = {w:.4f}, b = {b:.4f} | Sai số MSE = {mse_loss:.4f}")

# ==========================================
# PHẦN 3: KẾT QUẢ CUỐI CÙNG
# ==========================================
print("\n[HUẤN LUYỆN HOÀN TẤT]")
print(f"Máy tính đã chốt được phương trình: Y = {w:.4f} * X + {b:.4f}")