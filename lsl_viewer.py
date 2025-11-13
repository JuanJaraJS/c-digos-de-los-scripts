from pylsl import StreamInlet, resolve_streams, local_clock
import time

print("Buscando streams LSL...")
streams = resolve_streams()  # 👈 función correcta (plural)

# Filtrar solo los streams de tipo 'Emotion'
streams = [s for s in streams if s.type() == 'Emotion']

if not streams:
    print("❌ No se encontraron streams LSL de tipo 'Emotion'.")
    exit()

inlet = StreamInlet(streams[0])
print(f"✅ Conectado al stream: {streams[0].name()}")

try:
    while True:
        sample, timestamp = inlet.pull_sample(timeout=2.0)  # timeout de 2 segundos
        if sample is not None:
            print(f"{timestamp:.3f} - Emocion: {sample[0]}")
        else:
            print("⚠️ No se reciben datos... esperando stream...")
        time.sleep(0.2)

except KeyboardInterrupt:
    print("\n🛑 Stream detenido por el usuario.")




