# Image Sharpening using OpenCV

This project demonstrates image sharpening using the **Unsharp Masking** technique implemented in Python with OpenCV.

## Features

- Select any image using a file picker
- Adjustable sharpening strength
- Gaussian blur
- High-frequency mask generation
- Sharpened image generation
- Automatically saves the output image
- Displays all processing stages

## Technologies

- Python
- OpenCV
- NumPy
- Matplotlib
- Tkinter

## How to Run

```bash
pip install -r requirements.txt
python image_sharpening.py
```

## Algorithm

1. Load an image.
2. Apply Gaussian Blur.
3. Compute the high-frequency mask.
4. Add the scaled mask back to the original image.
5. Save and display the result.