import cv2
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog

# -------------------------------
# Select Image
# -------------------------------
Tk().withdraw()  # Hide the Tkinter window

image_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[
        ("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif"),
        ("All Files", "*.*")
    ]
)

if not image_path:
    raise SystemExit("No image selected.")

# Load image in color
img = cv2.imread(image_path)

if img is None:
    raise FileNotFoundError("Could not load the selected image.")

# Convert BGR (OpenCV) to RGB (Matplotlib)
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# -------------------------------
# User Input
# -------------------------------
try:
    k = float(input("Enter sharpening strength (Recommended: 1.5): "))
except:
    k = 1.5

# -------------------------------
# Gaussian Blur
# -------------------------------
blurred = cv2.GaussianBlur(img_rgb, (25, 25), 0)

# -------------------------------
# Create High Frequency Mask
# -------------------------------
img_float = img_rgb.astype(np.float32)
blur_float = blurred.astype(np.float32)

mask = img_float - blur_float

mask_display = np.clip(np.abs(mask), 0, 255).astype(np.uint8)

# -------------------------------
# Sharpen Image
# -------------------------------
sharpened = img_float + k * mask
sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)

# -------------------------------
# Save Result
# -------------------------------
output_name = "sharpened_output.png"

cv2.imwrite(
    output_name,
    cv2.cvtColor(sharpened, cv2.COLOR_RGB2BGR)
)

print(f"\nImage saved as '{output_name}'")

# -------------------------------
# Display Results
# -------------------------------
titles = [
    "Original Image",
    "Gaussian Blur",
    "High Frequency Mask",
    "Sharpened Image"
]

images = [
    img_rgb,
    blurred,
    mask_display,
    sharpened
]

plt.figure(figsize=(12, 10))

for i in range(4):
    plt.subplot(2, 2, i + 1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()