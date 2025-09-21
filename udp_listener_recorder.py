import socket
import pandas as pd
from datetime import datetime
import re

# ----------------- CONFIG -----------------
UDP_IP = "192.168.122.1"  # escuchar en la interfaz específica
UDP_PORT = 5005
MAX_ROWS_BEFORE_SAVE = 50  # cantidad de datos antes de guardar un archivo Excel

# Nombre base del archivo
FILE_BASE_NAME = "sensor_data"

# ----------------- SETUP UDP -----------------
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
print(f"Listening for UDP packets on {UDP_IP}:{UDP_PORT}...")

# ----------------- DATA STORAGE -----------------
columns = ['Timestamp', 'CO_ppm', 'Temperature_C', 'Humidity_%', 'PM1_ug_m3', 'PM2_5_ug_m3', 'PM10_ug_m3']
data_buffer = []

# ----------------- LOOP -----------------
while True:
    data, addr = sock.recvfrom(1024)  # recibe datos UDP
    text = data.decode('utf-8', errors='ignore')
    print(f"From {addr}: {text}")

    # ----------------- PARSE WITH REGEX -----------------
    # Busca todos los pares "Etiqueta: valor"
    try:
        matches = re.findall(r'([A-Za-z0-9\.]+):\s*([-+]?[0-9]*\.?[0-9]+)', text)
        data_dict = {k: float(v) for k, v in matches}

        # Extraer valores, asignar NaN si no se encuentra
        co = data_dict.get('CO', float('nan'))
        temp = data_dict.get('Temp', float('nan'))
        hum = data_dict.get('Humidity', float('nan'))
        pm1 = data_dict.get('PM1.0', float('nan'))
        pm2_5 = data_dict.get('PM2.5', float('nan'))
        pm10 = data_dict.get('PM10', float('nan'))

    except Exception as e:
        print("Error parsing data:", e)
        continue

    # Timestamp local
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # Guardar en buffer
    data_buffer.append([timestamp, co, temp, hum, pm1, pm2_5, pm10])

    # Si llegamos a MAX_ROWS_BEFORE_SAVE, guardar Excel
    if len(data_buffer) >= MAX_ROWS_BEFORE_SAVE:
        df = pd.DataFrame(data_buffer, columns=columns)
        filename = f"{FILE_BASE_NAME}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        df.to_excel(filename, index=False)
        print(f"Saved {len(data_buffer)} rows to {filename}")
        data_buffer = []  # vaciar buffer
