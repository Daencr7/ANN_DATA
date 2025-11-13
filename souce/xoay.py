import cv2
import numpy as np
import os

# ======= Cấu hình =======
input_dir = "./data_white"   # thư mục chứa 50 ảnh gốc
output_dir = "rotated_leaf"      # thư mục lưu 200 ảnh mới
angles = [7, -7, 15, -15]        # góc xoay quanh centroid

# ======= Tạo thư mục xuất ảnh =======
os.makedirs(output_dir, exist_ok=True)

# ======= Biến đếm để đặt tên ảnh =======
output_index = 51

# ======= Duyệt qua 50 ảnh gốc =======
for i in range(21, 31):  # 21..30
    input_path = os.path.join(input_dir, f"{i}.png")
    img = cv2.imread(input_path)

    if img is None:
        print(f"⚠️  Không thể đọc ảnh: {input_path}, bỏ qua.")
        continue

    h, w = img.shape[:2]

    # --- Tìm centroid của vật thể ---
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = cv2.threshold(gray, 250, 255, cv2.THRESH_BINARY_INV)[1]
    M = cv2.moments(mask)
    if M["m00"] == 0:
        print(f"⚠️  Không tìm thấy vật thể trong {i}.png (ảnh toàn trắng)")
        continue
        
    cx = int(M["m10"] / M["m00"])
    cy = int(M["m01"] / M["m00"])

    # --- Xoay ảnh theo các góc ---
    for angle in angles:
        M_rot = cv2.getRotationMatrix2D((cx, cy), angle, 1.0)
        rotated = cv2.warpAffine(img, M_rot, (w, h), borderValue=(255, 255, 255))

        # Lưu ảnh mới với số thứ tự tăng dần
        output_path = os.path.join(output_dir, f"{output_index}.png")
        cv2.imwrite(output_path, rotated)
        print(f"✅ Đã tạo {output_index}.png (từ {i}.png, góc {angle:+d}°)")
        output_index += 1

print("🎯 Hoàn tất: Đã tạo 200 ảnh mới trong thư mục rotated_leaf/")
