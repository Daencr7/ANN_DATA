from rembg import remove
from PIL import Image
import numpy as np
import os

input_folder = "./data_white"         # thư mục chứa 50 ảnh RGB
output_folder = "./data_white"    # thư mục lưu kết quả
os.makedirs(output_folder, exist_ok=True)

# Ngưỡng alpha để loại bỏ viền mềm
alpha_threshold = 200  # có thể điều chỉnh nếu cần viền sắc hơn hoặc mềm hơn

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".png", ".jpeg")):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + ".png")
        
        # Mở ảnh
        img = Image.open(input_path)
        
        # Xóa nền
        img_no_bg = remove(img)
        
        # Chuyển sang numpy array RGBA
        img_arr = np.array(img_no_bg)
        
        # Tạo mask alpha “cứng” để loại bỏ viền mềm
        mask = (img_arr[:, :, 3] > alpha_threshold).astype(np.uint8) * 255
        
        # Áp mask: object giữ màu gốc, nền trắng
        result_arr = np.zeros_like(img_arr)
        for c in range(3):  # RGB
            result_arr[:, :, c] = img_arr[:, :, c] * (mask / 255) + 255 * (1 - mask / 255)
        result_arr[:, :, 3] = 255  # alpha = 255
        
        # Lưu ảnh PNG
        Image.fromarray(result_arr).save(output_path)

print("Hoàn tất xử lý 50 ảnh: xóa nền + loại bỏ halo + nền trắng!")