# Air Writing App ✍️✨

## Description
The **Air Writing App** is a computer vision-based tool that allows users to write in the air using their index finger. The app detects finger movements using a webcam and converts them into text or drawings on a digital canvas — making it an innovative way of input without touching any surface.

## Features
- ✍️ Real-time finger tracking and drawing
- 🧠 Intelligent detection using Mediapipe
- 🖥️ Simple and clean interface using Streamlit
- 💾 Save your air-written output as image

## How It Works
- Uses OpenCV and Mediapipe to detect hand landmarks
- Tracks index finger tip to draw on screen
- Clears screen with gestures like showing both palms or using a button

## Technologies Used
- 🐍 Python
- 🎥 OpenCV
- 🖐️ Mediapipe
- 🌐 Streamlit (for app interface)
- ✏️ NumPy

## How to Run
1. Clone or download the project
2. Install required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run airwriting_app.py
   ```

## Files Included
- `airwriting_app.py` – Main application script
- `utils/` – Contains helper functions for drawing and gesture control
- `requirements.txt` – Python dependencies
- `README.md` – Project documentation
- `demo/` – Screen recording and example outputs

## Demo
Screen recording of live writing included inside `demo/` folder.

## Author
Created by **Abhishek**  
Submitted as part of academic final project 🎓  
Inspired by contactless input technology for accessibility and innovation.
