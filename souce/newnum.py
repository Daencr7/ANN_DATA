import os
import re

# ======= Cấu hình =======
folder = "./data/3"  # đường dẫn tới thư mục ảnh của bạn

# ======= Lấy danh sách ảnh PNG =======
files = [f for f in os.listdir(folder) if f.lower().endswith(".png")]

# Sắp xếp tự nhiên theo số trong tên file (vd: 1, 2, 10 thay vì 1, 10, 2)
def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.findall(r'\d+|\D+', s)]

files.sort(key=natural_key)

if len(files) != 50:
    print(f"⚠️ Cảnh báo: Có {len(files)} ảnh trong thư mục (không phải 50)")

# ======= Đổi tên an toàn bằng tên tạm trước =======
# tránh việc đụng tên khi rename trực tiếp
for f in files:
    src = os.path.join(folder, f)
    tmp = os.path.join(folder, f"tmp_{f}")
    os.rename(src, tmp)

# ======= Đổi tên chính thức 1.png → 50.png =======
tmp_files = sorted([f for f in os.listdir(folder) if f.startswith("tmp_")], key=natural_key)

for i, f in enumerate(tmp_files, start=101):
    src = os.path.join(folder, f)
    dst = os.path.join(folder, f"{i}.png")
    os.rename(src, dst)

print("✅ Hoàn tất! 50 ảnh đã được đánh số lại từ 1.png đến 50.png")
