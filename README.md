# 🕵️‍♂️ Thief Detector: Motion Detection Security System [![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/95karthik4/Thief-Detector-)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![OpenCV](https://img.shields.io/badge/Library-OpenCV-green) ![Computer Vision](https://img.shields.io/badge/Field-Computer%20Vision-red)

### 🚨 The Project
This provides a simple yet effective home security solution using nothing but a standard webcam and Python. 

The **Thief Detector** monitors a static scene. When an "unwanted visitor" enters the frame, the algorithm detects the motion, tracks the intruder with a bounding box, labels the environment as **"UNSAFE,"** and automatically records the footage for evidence.

---

### 📸 Demo
*<img width="1352" height="878" alt="Screenshot 2025-11-30 at 2 58 23 PM" src="https://github.com/user-attachments/assets/201e027f-e8ea-497f-a850-c27af1125ca3" />
*



---

### ⚙️ How It Works (The Computer Vision Pipeline)
This project utilizes **Background Subtraction** techniques to isolate moving objects from a static background.

1.  **Reference Frame:** On startup, the system captures the first frame (the empty room) as the "baseline."
2.  **Preprocessing:** Incoming frames are converted to Grayscale and smoothed using a **Gaussian Blur** to reduce noise and lighting variations.
3.  **Frame Differencing:** The system calculates the absolute difference (`cv2.absdiff`) between the current frame and the reference frame.
4.  **Thresholding & Dilation:** A threshold is applied to turn the difference into a binary mask (Black = Background, White = Motion). We dilate the image to fill in gaps.
5.  **Contour Detection:** Using `cv2.findContours`, we identify shapes in the white (motion) areas. If the area is large enough (ignoring bugs or dust), it is flagged as an intruder.

---

### 🚀 Key Features
* **Real-Time Monitoring:** Processes video feed instantly with low latency.
* **Visual Alerts:** Draws a RED bounding box around the intruder and displays an "UNSAFE" warning on screen.
* **Noise Filtering:** Uses Gaussian Blurring and Contour Area filtering to prevent false alarms from small movements.
* **Auto-Recording:** Automatically saves the video feed to an `.mp4` file for review.

---

### 💻 Usage

1.  **Install OpenCV:**
    ```bash
    pip install opencv-python
    ```
2.  **Run the script:**
    ```bash
    python thief_detector.py
    ```
3.  **Operation:**
    * Ensure the camera is pointed at a static scene when you start the script.
    * Walk into the frame to test the detection.
    * Press **ESC** to stop the program and save the video.

---

### 👨‍💻 About the Author
**Karthik Kunnamkumarath**
*Aerospace Engineer | Project Management Professional (PMP) | AI Solutions Developer*

I combine engineering precision with data science to solve complex problems.
* 📍 Toronto, ON
* 💼 [LinkedIn Profile](https://linkedin.com/in/4karthik95)
* 📧 Aero13027@gmail.com
