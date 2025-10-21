"""
Eye Tracking Modul mit MediaPipe und OpenCV
Erkennt die Augenposition und gibt normalisierte Koordinaten zurück
"""

import cv2
import mediapipe as mp
import numpy as np


class EyeTracker:
    def __init__(self):
        """Initialisiert den Eye Tracker mit MediaPipe Face Mesh"""
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.drawing_spec = self.mp_drawing.DrawingSpec(thickness=1, circle_radius=1)

        # Iris-Landmarks (linkes und rechtes Auge)
        self.LEFT_IRIS = [474, 475, 476, 477]
        self.RIGHT_IRIS = [469, 470, 471, 472]

        # Kamera initialisieren
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        self.current_position = (0.5, 0.5)  # Standardposition (Mitte)

    def get_iris_position(self, landmarks, iris_indices, frame_width, frame_height):
        """Berechnet die durchschnittliche Position der Iris"""
        iris_x = []
        iris_y = []

        for idx in iris_indices:
            landmark = landmarks[idx]
            x = landmark.x * frame_width
            y = landmark.y * frame_height
            iris_x.append(x)
            iris_y.append(y)

        center_x = np.mean(iris_x)
        center_y = np.mean(iris_y)

        return center_x, center_y

    def update(self):
        """Liest Frame von der Kamera und aktualisiert die Augenposition"""
        success, frame = self.cap.read()
        if not success:
            return None, self.current_position

        # Frame horizontal spiegeln für natürlichere Ansicht
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Face Mesh verarbeiten
        results = self.face_mesh.process(rgb_frame)

        if results.multi_face_landmarks:
            face_landmarks = results.multi_face_landmarks[0]

            h, w, _ = frame.shape

            # Linke und rechte Iris-Position ermitteln
            left_iris_x, left_iris_y = self.get_iris_position(
                face_landmarks.landmark, self.LEFT_IRIS, w, h
            )
            right_iris_x, right_iris_y = self.get_iris_position(
                face_landmarks.landmark, self.RIGHT_IRIS, w, h
            )

            # Durchschnitt beider Augen
            avg_x = (left_iris_x + right_iris_x) / 2
            avg_y = (left_iris_y + right_iris_y) / 2

            # Normalisieren auf 0-1 Bereich
            normalized_x = avg_x / w
            normalized_y = avg_y / h

            self.current_position = (normalized_x, normalized_y)

            # Visualisierung: Zeichne Iris-Punkte
            cv2.circle(frame, (int(left_iris_x), int(left_iris_y)), 3, (0, 255, 0), -1)
            cv2.circle(frame, (int(right_iris_x), int(right_iris_y)), 3, (0, 255, 0), -1)
            cv2.circle(frame, (int(avg_x), int(avg_y)), 5, (255, 0, 0), -1)

            # Position als Text anzeigen
            cv2.putText(frame, f"X: {normalized_x:.2f}, Y: {normalized_y:.2f}",
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        # Anleitung anzeigen
        cv2.putText(frame, "Drücke 'Q' zum Beenden",
                   (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        return frame, self.current_position

    def release(self):
        """Gibt Ressourcen frei"""
        self.cap.release()
        cv2.destroyAllWindows()
