import cv2
import mediapipe as mp


def attention_score(head, eyes, face):
    score = 0
    if head == "forward":
        score += 40
    if eyes == "on_screen":
        score += 40
    if face == "present":
        score += 20
    return score



mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera açılamadı")
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

 
    head = "away"
    eyes = "away"
    face_state = "absent"

    if result.multi_face_landmarks:
        face_state = "present"

        for face in result.multi_face_landmarks:
            nose = face.landmark[1]

         
            if nose.z < -0.02:
                head = "forward"

            
            if abs(nose.x - 0.5) < 0.08:
                eyes = "on_screen"

    score = attention_score(head, eyes, face_state)

  
    cv2.putText(frame, f"Head: {head}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, f"Eyes: {eyes}", (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, f"Attention: {score}", (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    cv2.imshow("Attention Tracker", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
