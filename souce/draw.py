import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D   # cần import để dùng projection='3d'

# ĐƯỜNG DẪN CSV ĐÃ CHUẨN HÓA VỀ [0,1]
csv_path ="./data/hu_moments_250_normalized.csv"   # đổi nếu bạn lưu tên/đường dẫn khác
df = pd.read_csv(csv_path)

# Kiểm tra cột
assert {"hu1","hu2","label"}.issubset(df.columns), "Thiếu cột hu1/hu2/label trong CSV"

# Vẽ scatter: hu1 vs hu2 cho từng class
plt.figure(figsize=(7,5))
for cls, sub in df.groupby("label"):
    plt.scatter(sub["hu1"], sub["hu2"], label=f"Class {cls}", alpha=0.85)

plt.title("Scatter hu1 vs hu2 (normalized) by class")
plt.xlabel("hu1 (normalized)")
plt.ylabel("hu2 (normalized)")
plt.grid(True)
plt.legend(title="Class")

# Lưu hình
plt.savefig("hu_scatter_hu1_hu2.png", bbox_inches="tight")
plt.close()
print("Đã lưu: hu_scatter_hu1_hu2.png")




# Đọc dữ liệu đã chuẩn hóa về [0,1]
df = pd.read_csv("./data/hu_moments_250_normalized.csv")

# Kiểm tra cột
assert {"hu1","hu2","hu3","label"}.issubset(df.columns), "Thiếu cột hu1/hu2/hu3/label trong CSV"

# Tạo figure 3D
fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

# Vẽ từng class với màu khác nhau
for cls, sub in df.groupby("label"):
    ax.scatter(
        sub["hu1"],
        sub["hu2"],
        sub["hu3"],
        label=f"Class {cls}",
        alpha=0.85
    )

ax.set_title("3D Scatter Hu moments (hu1, hu2, hu3) theo class")
ax.set_xlabel("hu1 (normalized)")
ax.set_ylabel("hu2 (normalized)")
ax.set_zlabel("hu3 (normalized)")
ax.legend(title="Class")
plt.tight_layout()

# Lưu hình (hoặc plt.show() nếu môi trường hỗ trợ)
plt.savefig("hu_scatter_3d_hu1_hu2_hu3.png", bbox_inches="tight")
# plt.show()
print("Đã lưu: hu_scatter_3d_hu1_hu2_hu3.png")
