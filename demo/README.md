# Demo 

## Dokumentasi Video Demo
https://github.com/geelazuardii/eKiosk-Monitoring-MQTT/issues/1#issue-6720143959

## Kebutuhan
- Python 3.9 atau lebih baru
- Broker [Eclipse Mosquitto](https://mosquitto.org/download/) yang berjalan di komputer sendiri (port 1883)

## Menjalankan
Dari folder `demo/`:

```bash
pip install -r requirements.txt
```

Terminal 1, jalankan broker (lewati jika sudah berjalan sebagai service):
```bash
mosquitto -v
```
Terminal 2:
```bash
python monitor.py
```
Terminal 3:
```bash
python publisher.py --id kiosk-01
```

Tekan Ctrl+C pada publisher untuk melihat status `offline`.

## Batasan
Tampilan berupa terminal. Tanpa autentikasi dan TLS, hanya untuk komputer lokal.
