import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from pylsl import resolve_streams, StreamInlet

# Resolver el stream LSL por nombre
streams = resolve_streams()  # primero obtenemos todos
streams = [s for s in streams if s.name() == 'TobiiSim']  # filtramos por nombre

if not streams:
    raise RuntimeError("No se encontró el stream 'TobiiSim'. Asegúrate de ejecutar el simulador primero.")

inlet = StreamInlet(streams[0])

# Lista para guardar datos
x_data, y_data, pupil_data = [], [], []

# Configuración del gráfico
fig, ax = plt.subplots()
scat = ax.scatter([], [], s=100)  # s = tamaño del punto

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_xlabel('Gaze X')
ax.set_ylabel('Gaze Y')
ax.set_title('Simulación Tobii Pro 2')

def update(frame):
    sample, _ = inlet.pull_sample(timeout=0.0)
    if sample:
        gaze_x, gaze_y, pupil = sample
        x_data.append(gaze_x)
        y_data.append(gaze_y)
        pupil_data.append(pupil)
        
        scat.set_offsets([[gaze_x, gaze_y]])
        scat.set_sizes([pupil*30])  # tamaño proporcional a pupila
    
    return scat,

ani = FuncAnimation(fig, update, interval=50)
plt.show()


