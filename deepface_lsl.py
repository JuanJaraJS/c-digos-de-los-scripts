from deepface import DeepFace
import cv2
from pylsl import StreamInfo, StreamOutlet
import time
import csv

# --- Crear un stream LSL ---
info = StreamInfo('EmocionesFaciales', 'Emotion', 1, 0, 'string', 'deepface123')
outlet = StreamOutlet(info)

# --- Abrir la cámara ---
cap = cv2.VideoCapture(0)

# Abrir CSV antes del bucle
csv_file = open('emociones.csv', 'w', newline='')
csv_writer = csv.writer(csv_file)
csv_writer.writerow(['timestamp', 'dominante', 'todas_emociones'])

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Analizar emociones
    result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
    dominante = result[0]['dominant_emotion']  # Primer rostro detectado
    emotions = result[0]['emotion']  # Diccionario con todas las emociones

    # Guardar en CSV
    csv_writer.writerow([time.time(), dominante, emotions])

    # Enviar emoción dominante a LSL
    outlet.push_sample([dominante])

    # Mostrar en ventana
    cv2.putText(frame, f"Emocion: {dominante}", (30,50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow('DeepFace + LSL', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cerrar CSV y cámara
csv_file.close()
cap.release()
cv2.destroyAllWindows()

