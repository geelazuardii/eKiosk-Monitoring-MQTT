# Sistem Pemantauan Perangkat E-Kiosk Berbasis GUI dan MQTT

Studi kasus Kerja Praktik di PT INKA Multi Solusi, Madiun (13 Januari - 6 Juni 2025).

> **English summary:** Internship case study of a desktop monitoring system for e-Kiosk devices (VB.NET WinForms, MQTT, MySQL), built by a two-person team. This repository holds documentation and a separate Python demo with dummy data. It does **not** contain the company's source code or data.

## Latar belakang
E-Kiosk dipakai untuk mencatat aktivitas kerja di area produksi. Gangguan jaringan dan penggunaan di luar fungsi dapat membuat data pekerjaan tidak terekam optimal, sementara tim TI membutuhkan pemantauan perangkat dari pusat.

## Solusi
- Aplikasi di E-Kiosk (publisher) mengirim status, penggunaan sumber daya, dan log aktivitas jendela.
- Aplikasi admin (subscriber) menampilkan status online/offline dan detail perangkat.
- Admin dapat mengelola daftar perangkat (tambah, cari, ubah, hapus), maksimal 20 perangkat.
- Data perangkat dan pesan disimpan di MySQL.

```mermaid
flowchart LR
    K["E-Kiosk<br/>(publisher)"] -->|MQTT| B(("Broker MQTT"))
    B -->|MQTT| A["Aplikasi Admin<br/>(subscriber)"]
    A <--> D[("MySQL")]
```

## Teknologi (proyek asli)
| Bagian | Teknologi |
|---|---|
| GUI desktop | VB.NET, Windows Forms, .NET Framework 4.5.2, Visual Studio 2017 |
| Komunikasi | MQTT, library M2Mqtt 4.3.0 |
| Database | MySQL |
| Pendukung | FontAwesome.Sharp, System.Management, OpenHardwareMonitor |

## Tim dan peran saya
Proyek tim 2 orang: **Muhammad Galan Lazuardi Saka** dan **Arlingga Reksa Candra Yudistira**.

Yang saya kerjakan: [docs/peran-dan-pembelajaran.md](docs/peran-dan-pembelajaran.md)

## Hasil uji latensi
Uji 20 menit, 10 sampel (satu tiap 2 menit): rata-rata **515,45 ms**, median **483,21 ms**, rentang **81,43 - 980,01 ms**. Latensi belum konsisten. Detail dan keterbatasan: [docs/pengujian.md](docs/pengujian.md)

## Dokumentasi
- [Arsitektur dan alur kerja](docs/arsitektur.md)
- [Pengujian](docs/pengujian.md)
- [Peran dan pembelajaran](docs/peran-dan-pembelajaran.md)
- [Menjalankan demo](demo/README.md)

## Tentang folder `demo/`
Demo Python ini **dibuat terpisah setelah Kerja Praktik, dengan bantuan AI**, untuk menggambarkan konsep publish-subscribe. Ini bukan kode asli proyek. Topik, format pesan, database (SQLite), QoS, dan Last Will pada demo juga berbeda dari proyek asli.

## Kerahasiaan
Kode sumber asli, konfigurasi jaringan, tangkapan layar internal, dan data perusahaan tidak disertakan.
