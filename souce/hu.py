# import cv2
# import numpy as np
# import os
# import pandas as pd
# import math

# # ====== Cấu hình ======
# input_dir = "./data/binary_0_1"        # thư mục chứa 1.png ... 250.png (ảnh nhị phân: vật thể=255, nền=0)
# output_csv = "./data/hu_moments_250.csv"

# rows = []

# def hu_log_transform(hu7):
#     # Theo thông lệ: hu' = -sign(h)*log10(|h|)
#     out = []
#     for h in hu7:
#         h = float(h)
#         if h == 0.0:
#             out.append(0.0)  # hoặc dùng một epsilon rất nhỏ
#         else:
#             out.append(-math.copysign(math.log10(abs(h)), h))
#     return out

# for i in range(1, 251):
#     path = os.path.join(input_dir, f"{i}.png")
#     img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
#     if img is None:
#         print(f"⚠️ Không đọc được {path}, bỏ qua.")
#         continue

#     # Ảnh nhị phân: vật thể (255) → 1, nền (0) → 0
#     # Nếu ảnh chưa đúng nhị phân hẳn, có thể threshold lại:
#     _, bin_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

#     # moments & Hu
#     M = cv2.moments(bin_img, binaryImage=True)
#     hu = cv2.HuMoments(M).flatten()               # 7 giá trị
#     hu_log = hu_log_transform(hu)                 # log-Hu ổn định hơn

#     # label: mỗi 50 ảnh 1 nhãn (0..4)
#     label = (i - 1) // 50

#     rows.append({
#         "filename": f"{i}.png",
#         "label": label,
#         "hu1": hu_log[0],
#         "hu2": hu_log[1],
#         "hu3": hu_log[2],
#         "hu4": hu_log[3],
#         "hu5": hu_log[4],
#         "hu6": hu_log[5],
#         "hu7": hu_log[6],
#         # Nếu muốn lưu cả raw (không log), bỏ comment 7 dòng dưới:
#         # "hu1_raw": hu[0], "hu2_raw": hu[1], "hu3_raw": hu[2],
#         # "hu4_raw": hu[3], "hu5_raw": hu[4], "hu6_raw": hu[5], "hu7_raw": hu[6],
#     })

# # ====== Lưu CSV ======
# df = pd.DataFrame(rows, columns=["filename","label","hu1","hu2","hu3","hu4","hu5","hu6","hu7"])
# df.to_csv(output_csv, index=False, encoding="utf-8")
# print(f"✅ Đã ghi {output_csv} với {len(df)} dòng.")


import cv2
import numpy as np
import pandas as pd
import math
import os

# ====== Cấu hình ======
input_dir = "./data/binary_0_1"        # Thư mục chứa 250 ảnh nhị phân
output_csv = "./data/hu_moments_250log.csv"
EPS = 1e-10

def hu_log_with_sign(hu7):
    """
    Lấy log10(|Hu| + 1e-10) và giữ nguyên dấu.
    Công thức: -sign(Hu) * log10(abs(Hu) + eps)
    """
    hu_log = []
    for h in hu7:
        h = float(h)
        val = -math.copysign(math.log10(abs(h) + EPS), h)
        hu_log.append(val)
    return hu_log

rows = []

# ====== Tính Hu moments cho từng ảnh ======
for i in range(1, 251):
    path = os.path.join(input_dir, f"{i}.png")
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"⚠️ Không đọc được ảnh {i}.png, bỏ qua.")
        continue

    # Đảm bảo ảnh nhị phân (vật thể=255, nền=0)
    _, bin_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    # Tính moments & Hu moments


    M = cv2.moments(bin_img, binaryImage=True)
    hu = cv2.HuMoments(M).flatten()

    # Lấy log theo công thức yêu cầu
    hu_log = hu_log_with_sign(hu)

    # Gán label (mỗi 50 ảnh một nhãn)
    label = (i - 1) // 50

    rows.append({
        "filename": f"{i}.png",
        "label": label,
        "hu1": hu_log[0],
        "hu2": hu_log[1],
        "hu3": hu_log[2],
        "hu4": hu_log[3],
        "hu5": hu_log[4],
        "hu6": hu_log[5],
        "hu7": hu_log[6],
    })

# ====== Xuất CSV ======
df = pd.DataFrame(rows)
df.to_csv(output_csv, index=False, encoding="utf-8")
print(f"✅ Đã tính Hu Moments (log giữ dấu) và lưu vào {output_csv}")


# import pandas as pd
# import numpy as np

# ====== Cấu hình ======
input_csv = "./data/hu_moments_250log.csv"
output_csv = "./data/hu_moments_250_normalized.csv"

# ====== Đọc dữ liệu ======
df = pd.read_csv(input_csv)

# ====== Chọn các cột cần chuẩn hóa ======
hu_cols = ["hu1","hu2","hu3","hu4","hu5","hu6","hu7"]

# ====== Chuẩn hóa Min–Max về [0,1] ======
df_norm = df.copy()
for col in hu_cols:
    min_val = df[col].min()
    max_val = df[col].max()
    if max_val == min_val:
        # tránh chia cho 0 (mọi giá trị đều giống nhau)
        df_norm[col] = 0.0
    else:
        df_norm[col] = (df[col] - min_val) / (max_val - min_val)

# ====== Ghi file CSV mới ======
df_norm.to_csv(output_csv, index=False, encoding="utf-8")
print(f"✅ Đã chuẩn hóa Hu Moments về [0,1] và lưu vào {output_csv}")


