import cv2
import numpy as np
import os

# ====== Cấu hình ======
input_dir  = "./data/full"   # thư mục chứa 1.png ... 250.png
output_dir = "./data/binary_0_1"             # thư mục xuất ảnh nhị phân
os.makedirs(output_dir, exist_ok=True)

def rgb_white_bg_to_binary(img_bgr, thr=250):
    """
    Chuyển ảnh RGB nền trắng -> binary:
    - Vật thể (không trắng) = 255 (tương đương 1)
    - Nền trắng = 0
    """
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    mask = cv2.threshold(gray, thr, 255, cv2.THRESH_BINARY_INV)[1]

    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=1)

    return mask  # uint8 {0,255}

# ====== Xử lý 1..250 ======
for i in range(1, 251):
    in_path = os.path.join(input_dir, f"{i}.png")
    img = cv2.imread(in_path)
    if img is None:
        print(f"⚠️ Không đọc được: {in_path} (bỏ qua)")
        continue

    bin_img = rgb_white_bg_to_binary(img, thr=250)

    # Lưu PNG nhị phân (0 = nền, 255 = vật thể ~ 1)
    out_path = os.path.join(output_dir, f"{i}.png")
    cv2.imwrite(out_path, bin_img)
    print(f"✅ Saved: {out_path}")

print("🎯 Hoàn tất chuyển 250 ảnh sang nhị phân.")
