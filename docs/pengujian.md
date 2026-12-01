# Pengujian Latensi

Latensi dihitung dari selisih waktu pesan dikirim publisher dan diterima subscriber. Durasi 20 menit, satu sampel tiap 2 menit.

Data: [../data/latensi.csv](../data/latensi.csv). Hitung ulang: `python tools/analyze_latency.py`

| Metrik | Nilai |
|---|---|
| Jumlah sampel | 10 |
| Rata-rata | 515,45 ms |
| Median | 483,21 ms |
| Minimum | 81,43 ms |
| Maksimum | 980,01 ms |
| Di bawah 200 ms | 2 sampel |
| 200 - 600 ms | 5 sampel |
| Di atas 800 ms | 3 sampel |

> Ringkasan ini dihitung ulang dari 10 data mentah. Sebagian angka ringkasan di laporan KP berbeda (rata-rata 515,25 ms; 3 sampel di bawah 200 ms; 2 sampel di atas 800 ms).

## Keterbatasan
- Hanya 10 sampel, sehingga belum mewakili semua kondisi.
- Penyebab variasi latensi belum diisolasi.
- Jika publisher dan subscriber berjalan di mesin berbeda, selisih jam memengaruhi hasil.

## Usulan lanjutan (belum diuji)
- Perbanyak sampel dan catat kondisi jaringan serta beban CPU.
- Pastikan jam tersinkron, atau ukur waktu pergi-pulang (round trip).
- Bandingkan QoS 0, 1, dan 2. QoS lebih tinggi menambah jaminan pengiriman, bukan otomatis menurunkan latensi.
