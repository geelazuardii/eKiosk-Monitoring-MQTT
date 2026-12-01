"""Simulator E-Kiosk: mengirim data PALSU lewat MQTT."""
import argparse, json, random, time
import paho.mqtt.client as mqtt

p = argparse.ArgumentParser()
p.add_argument("--id", default="kiosk-01")
p.add_argument("--host", default="localhost")
p.add_argument("--port", type=int, default=1883)
p.add_argument("--interval", type=float, default=3)
a = p.parse_args()

base = f"demo/ekiosk/{a.id}"
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
# Last Will: broker mengirim "offline" jika koneksi putus tidak wajar
client.will_set(f"{base}/status", "offline", qos=1, retain=True)
client.connect(a.host, a.port)
client.loop_start()
client.publish(f"{base}/status", "online", qos=1, retain=True)
start = time.time()
try:
    while True:
        data = {
            "cpu_percent": random.randint(5, 80),
            "ram_percent": random.randint(30, 75),
            "uptime_s": int(time.time() - start),
        }
        client.publish(f"{base}/telemetry", json.dumps(data), qos=1)
        print(a.id, data)
        time.sleep(a.interval)
except KeyboardInterrupt:
    client.publish(f"{base}/status", "offline", qos=1, retain=True).wait_for_publish(2)
    client.disconnect()
    client.loop_stop()
