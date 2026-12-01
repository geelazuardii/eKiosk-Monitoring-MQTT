"""Monitor admin: menerima pesan MQTT dan menyimpannya ke SQLite."""
import argparse, sqlite3
from datetime import datetime
import paho.mqtt.client as mqtt

p = argparse.ArgumentParser()
p.add_argument("--host", default="localhost")
p.add_argument("--port", type=int, default=1883)
p.add_argument("--db", default="monitor.db")
a = p.parse_args()

db = sqlite3.connect(a.db, check_same_thread=False)
db.execute("""CREATE TABLE IF NOT EXISTS pesan(
    id INTEGER PRIMARY KEY AUTOINCREMENT, waktu TEXT, perangkat TEXT,
    jenis TEXT, isi TEXT)""")

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code.is_failure:
        print("Gagal terhubung:", reason_code)
        return
    client.subscribe("demo/ekiosk/+/+", qos=1)
    print("Monitor aktif. Ctrl+C untuk berhenti.")

def on_message(client, userdata, msg):
    _, _, perangkat, jenis = msg.topic.split("/")
    isi = msg.payload.decode("utf-8", errors="replace")
    waktu = datetime.now().isoformat(timespec="seconds")
    with db:
        db.execute("INSERT INTO pesan(waktu, perangkat, jenis, isi) VALUES (?,?,?,?)",
                   (waktu, perangkat, jenis, isi))
    print(waktu, perangkat, jenis, isi)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect, client.on_message = on_connect, on_message
client.connect(a.host, a.port)
try:
    client.loop_forever()
except KeyboardInterrupt:
    client.disconnect()
finally:
    db.close()
