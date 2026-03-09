# Rate Limiting Cloud Security

Rate Limiting Cloud Security adalah proyek demonstrasi yang berfokus pada mekanisme pertahanan aplikasi terhadap serangan berbasis volume, seperti Brute Force dan DoS (Denial of Service). Proyek ini mensimulasikan bagaimana pembatasan jumlah permintaan (rate limiting) dapat menjaga stabilitas infrastruktur cloud dan keamanan akses data.

## 🛡️ Fitur Keamanan

- **Threshold Monitoring:** Menentukan batas maksimal permintaan yang diizinkan dalam rentang waktu tertentu.
- **Request Blocking:** Secara otomatis memblokir atau menangguhkan akses dari alamat IP atau pengguna yang melampaui batas kuota.
- **Log Keamanan:** Mencatat aktivitas mencurigakan untuk keperluan audit dan analisis keamanan lebih lanjut.
- **Optimasi Resource:** Membantu mencegah kelebihan beban pada server (resource exhaustion) akibat lalu lintas data yang tidak wajar.

## 🛠️ Teknologi & Konsep

- **Bahasa Pemrograman:** Visual Basic .NET (VB.NET) / C# (atau sesuaikan dengan bahasa utama proyek Anda)
- **Konsep Keamanan Cloud:**
  - **Rate Limiting:** Mengontrol laju lalu lintas jaringan.
  - **API Security:** Melindungi endpoint dari eksploitasi berulang.
  - **DDoS Mitigation:** Langkah awal dalam memitigasi serangan banjir permintaan.

## 🧠 Cara Kerja

Aplikasi ini bekerja dengan logika pemantauan interval:
1. Setiap permintaan yang masuk dicatat beserta stempel waktu (*timestamp*).
2. Jika jumlah permintaan dalam periode $T$ melebihi jumlah $N$, sistem akan mengaktifkan protokol perlindungan.
3. Akses akan ditolak sementara hingga periode waktu penalti berakhir.

## 🚀 Cara Menjalankan

1. **Clone Repositori:**
   ```bash
   git clone [https://github.com/asboyy/Rate-Limiting-Cloud-Security.git](https://github.com/asboyy/Rate-Limiting-Cloud-Security.git)
