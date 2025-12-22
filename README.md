# Interview Attention Analysis
This repository presents a baseline heuristic approach for real-time attention estimation.

Real-time attention and engagement analysis using computer vision techniques.

This project demonstrates how facial orientation and basic behavioral cues can be fused into a single **attention score** during interview or meeting scenarios.

> **Field:** Computer Vision / Image Processing
> **Technologies:** Python, OpenCV, MediaPipe

---

## Project Motivation

During online interviews or professional meetings, candidates often lack objective feedback about whether the other party is attentive or engaged.
This project addresses that problem by:

* Detecting face orientation in real time
* Estimating attention using multiple visual cues
* Producing a numerical **attention score** instead of a binary decision

The project is intentionally designed to be **modular and extensible**, suitable for academic portfolios and internship applications.

---

## Core Concept

The system follows a layered computer vision architecture:

```
Camera Input
   ↓
Face Detection & Landmark Extraction
   ↓
Feature Interpretation (Head / Eyes / Face State)
   ↓
Decision Fusion (Attention Score)
   ↓
Visualization
```

This separation between detection and decision logic reflects real-world CV system design practices.

---

## Features

* Real-time webcam processing
* Face landmark detection using MediaPipe Face Mesh
* Head orientation estimation (camera-facing vs away)
* Rule-based attention scoring system
* Visual feedback with live attention score
* Head orientation estimation using facial landmark geometry
* Proxy-based eye attention estimation (beginner level heuristic)

---

## Attention Scoring Logic

def attention_score(head, eyes, face):
    score = 0
    if head == "forward":
        score += 40
    if eyes == "on_screen":
        score += 40
    if face == "present":
        score += 20
    return score


### Notes

* The scoring weights are **heuristic** and chosen for demonstration purposes
* Eye state is inferred indirectly using head orientation as a proxy rather than explicit gaze estimation.
* Facial expression analysis is not performed; face presence is used as a minimal engagement indicator.
* The architecture allows easy replacement with real detectors

---



## Usage

Run the main script:

```bash
python main.py
```

Press **ESC** to exit the application.

---

## Requirements

```
opencv-python
mediapipe
numpy
```

---

## Important Notes

* Camera access must not be used by other applications (Zoom, Teams, Chrome, etc.)
* Threshold values (e.g., head pose estimation) are **experimentally determined** and may vary depending on camera setup
* Heuristic rules are used to maintain explainability and real-time performance without requiring labeled data.
---

## Future Improvements

* Eye Aspect Ratio (EAR) based eye tracking
* Facial expression classification
* Temporal averaging of attention score
* Interview analytics dashboard
* Dataset-based validation

---

## Academic & Professional Relevance

This project demonstrates:

* Practical use of computer vision libraries
* Real-time video processing
* Decision-level feature fusion
* Clean and extensible software architecture

It is suitable for:

* Computer Vision portfolios
* Internship / job applications
* Academic demonstrations

---

## License

This project is licensed under the MIT License.

---

## Author

**Zehra Eda Kıratlı**
Electrical & Electronics Engineering
Focus areas: Computer Vision, Image Processing, Applied AI

