import time
import random
from pylsl import StreamInfo, StreamOutlet

# Crear metadatos del stream (nombre, tipo, número de canales, frecuencia, tipo de datos)
info = StreamInfo('TobiiSim', 'Gaze', 3, 10, 'float32', 'tobii_sim_001')

# Crear el objeto para emitir datos
outlet = StreamOutlet(info)

print("🔵 Enviando datos simulados de Tobii Pro 2 a LSL...")

while True:
    gaze_x = random.random()
    gaze_y = random.random()
    pupil = round(random.uniform(2.0, 5.0), 2)
    outlet.push_sample([gaze_x, gaze_y, pupil])
    print(f"Gaze X: {gaze_x:.3f}, Gaze Y: {gaze_y:.3f}, Pupil: {pupil:.2f}")
    time.sleep(0.1)  # 10 Hz (10 muestras por segundo)
