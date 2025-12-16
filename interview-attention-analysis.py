import cv2
import mediapipe as mp

def attention_score(head, eyes, face):
    score = 0
    if head == "forward":
        score += 40
    if eyes == "on_screen":
        score += 40
    if face == "neutral_or_positive":
        score += 20
    return score


mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh ()

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)
    
    
    if result.multi_face_landmarks:
        for face in result.multi_face_landmarks:
            nose = face.landmark[1]
            if nose.z < -0.02:
             head = "forward"
        else:
            head = "away"

        eyes = "on_screen"
        face_state = "neutral_or_positive"

        score = attention_score(head, eyes, face_state)

        cv2.putText(frame, f"Attention: {score}",
                    (20,80), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255,255,0), 2)

