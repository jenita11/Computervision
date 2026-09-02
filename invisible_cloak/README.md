# Invisible Cloak using OpenCV 🧙‍♂️

An interactive Computer Vision application written in Python using OpenCV that recreates the Harry Potter Invisible Cloak effect using color detection and image segmentation.

## 🛠️ How It Works
1. **Background Capture:** Saves a static image of the background without the user.
2. **Color Detection:** Converts incoming frames to HSV space and masks red regions.
3. **Morphological Filtering:** Cleans noisy pixels and sharpens cloak edges.
4. **Frame Replacement:** Blends the static background into the masked red region in real time.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Webcam

### Installation
```bash
git clone [https://github.com/YOUR_USERNAME/invisible-cloak.git](https://github.com/YOUR_USERNAME/invisible-cloak.git)
cd invisible-cloak
pip install -r requirements.txt