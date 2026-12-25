# DFTRA-Core-v2.5
dftra adalah koin kriptografi yg memiliki sistem mining yg dapat di dapat kan oleh siapa saja
khusus untuk android 


gunakan perintah ini untuk memasang 

cd ~
git clone https://github.com/radensaputra595/DFTRA-Core-v2.5.git

syarat lebih lengkap menjalankan nya 

DFTRA Core – Android (Termux)

Paket distribusi DFTRA Core untuk perangkat Android ARM64 menggunakan Termux.

📦 Isi Repository

File| Fungsi
"dftrad"| Daemon DFTRA
"dftra-cli"| Klien RPC DFTRA
"libc++_shared.so"| Library pendukung Android
"start_dftra.py"| Script untuk menjalankan DFTRA

📱 Persyaratan

- Android ARM64.
- Termux.
- Python 3.
- Koneksi internet.
- Instalasi node DFTRA yang sesuai.

⚙️ Instalasi

Perbarui Termux:

pkg update && pkg upgrade

Pasang Python:

pkg install python
pip install requests

Masuk ke folder repository:

cd ~/DFTRA-Core-v2.5

Berikan izin eksekusi:

chmod +x dftrad dftra-cli start_dftra.py

🚀 Menjalankan DFTRA

Script startup menggunakan lokasi daemon:

~/dftra/dftrad

Direktori data blockchain:

~/.dftracore

Jalankan:

python start_dftra.py

Script akan mencoba menghubungkan RPC lokal pada:

127.0.0.1:9556

Jika berhasil, akan muncul:

RPC ACTIVE!
Blocks: ...

🔍 Memeriksa Versi

Periksa daemon:

LD_LIBRARY_PATH="$PWD" ./dftrad --version

Periksa RPC client:

LD_LIBRARY_PATH="$PWD" ./dftra-cli --version

🔐 Keamanan RPC

Pastikan konfigurasi RPC sesuai dengan daemon DFTRA.

- Gunakan username dan password yang kuat.
- Jangan membagikan password RPC.
- Jangan mengunggah konfigurasi yang berisi kredensial ke repository publik.
- Hindari membuka RPC ke internet publik.

🛠️ Troubleshooting

RPC FAILED

Periksa apakah daemon berjalan dan konfigurasi RPC menggunakan port 9556 serta kredensial yang benar.

Library tidak ditemukan

Jalankan binary menggunakan:

LD_LIBRARY_PATH="$PWD"

Daemon tidak ditemukan

Pastikan file "dftrad" tersedia pada lokasi yang digunakan oleh script startup.

📌 Status Pengembangan

Binary Android ARM64 telah berhasil diuji untuk pemeriksaan versi.

Fungsi blockchain seperti pengiriman transaksi, penerimaan transaksi, dan pemeriksaan blok telah diuji pada instalasi pengembang.

Pengujian instalasi bersih pada perangkat Android lain masih diperlukan.

---

DFTRA Core — Android Distribution
