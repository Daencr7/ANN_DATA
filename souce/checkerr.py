import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ====== Đọc dữ liệu ======
df = pd.read_csv("./data/hu_moments_250_normalized.csv")

# Lấy 2 đặc trưng đầu + label + tên file
X = df["hu1"].to_numpy()
Y = df["hu2"].to_numpy()
labels = df["label"].to_numpy()
filenames = df["filename"].to_numpy()

# ====== Vẽ scatter, mỗi class 1 màu ======
fig, ax = plt.subplots(figsize=(7, 5))

classes = np.unique(labels)
for cls in classes:
    idx = labels == cls
    ax.scatter(
        X[idx], Y[idx],
        label=f"Class {cls}",
        alpha=0.85
    )

ax.set_title("Scatter hu1 vs hu2 (normalized) — click để xem tên ảnh")
ax.set_xlabel("hu1 (normalized)")
ax.set_ylabel("hu2 (normalized)")
ax.grid(True)
ax.legend(title="Class")

# ====== Hàm xử lý click chuột ======
# ngưỡng khoảng cách để chấp nhận chọn điểm (tùy bạn chỉnh nhỏ/lớn)
TOL = 0.01   # vì hu đã ở [0,1]

annot = ax.annotate(
    "",
    xy=(0, 0),
    xytext=(10, 10),
    textcoords="offset points",
    bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.7),
    arrowprops=dict(arrowstyle="->")
)
annot.set_visible(False)

def on_click(event):
    if event.inaxes != ax:
        return

    # tọa độ click trong hệ trục dữ liệu
    x_click, y_click = event.xdata, event.ydata

    # Tính khoảng cách từ điểm click đến mọi điểm dữ liệu
    dists = np.hypot(X - x_click, Y - y_click)
    idx_min = np.argmin(dists)

    if dists[idx_min] < TOL:
        fname = filenames[idx_min]
        cls = labels[idx_min]
        x_pt, y_pt = X[idx_min], Y[idx_min]

        print(f"Bạn vừa click gần điểm: file = {fname}, class = {cls}, (hu1={x_pt:.4f}, hu2={y_pt:.4f})")

        # Cập nhật annotation trên hình
        annot.xy = (x_pt, y_pt)
        annot.set_text(f"{fname}\nclass {cls}")
        annot.set_visible(True)
        fig.canvas.draw_idle()
    else:
        # Click quá xa điểm nào -> ẩn annotation
        annot.set_visible(False)
        fig.canvas.draw_idle()

# Gắn event
fig.canvas.mpl_connect("button_press_event", on_click)

plt.tight_layout()
plt.show()
print("Hoàn tất hiển thị scatter plot với chức năng click xem tên ảnh.")