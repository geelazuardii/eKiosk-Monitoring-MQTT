# Arsitektur dan Alur Kerja (Proyek Asli, Disederhanakan)

## Alur
1. Perangkat E-Kiosk terhubung ke jaringan lokal.
2. Alamat IP perangkat didaftarkan di aplikasi admin.
3. E-Kiosk terhubung ke broker dan mengirim pesan.
4. Aplikasi admin melakukan subscribe ke topik tiap perangkat.
5. Dashboard menampilkan status (hijau: online, merah: offline).
6. Klik perangkat online untuk melihat detailnya.

```mermaid
sequenceDiagram
    participant K as E-Kiosk
    participant B as Broker MQTT
    participant A as Admin
    participant D as Database
    A->>D: Ambil daftar perangkat
    A->>B: Subscribe topik perangkat
    K->>B: Publish status dan aktivitas
    B->>A: Teruskan pesan
    A->>A: Perbarui indikator dan detail
```

## Modul aplikasi
| Modul | Fungsi |
|---|---|
| Form List | Daftar perangkat dan indikator status |
| Form Database | Pendaftaran dan pengelolaan perangkat |
| Form detail | CPU, suhu CPU, RAM, drive, uptime, log jendela |
| Form E-Kiosk | Mengumpulkan data perangkat dan mengirimnya |
| Modul MQTT | Koneksi, publish/subscribe, pemrosesan pesan |
| Modul koneksi | Koneksi ke MySQL |

## Data yang disimpan (gambaran umum)
- **Perangkat:** identitas dan penempatan perangkat.
- **Pesan:** asal, topik, isi, dan waktu pesan.
