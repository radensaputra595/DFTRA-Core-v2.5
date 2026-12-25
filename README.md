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
DFTRA Core v2.5 — Android

Distribusi binary DFTRA Core untuk perangkat Android ARM64 melalui Termux.

DFTRA merupakan proyek cryptocurrency dengan sistem blockchain dan mining yang dikembangkan untuk memungkinkan partisipasi pengguna dalam jaringan.

Repository Contents

File| Description
"dftrad"| DFTRA daemon untuk Android ARM64
"dftra-cli"| DFTRA command-line RPC client
"libc++_shared.so"| Android C++ runtime library
"start_dftra.py"| Python startup dan RPC monitoring script

System Requirements

- Android ARM64 (AArch64)
- Termux
- Python 3
- Internet connection
- Instalasi node DFTRA dan direktori data yang sesuai

Installation

Update Termux:

pkg update && pkg upgrade

Install dependencies:

pkg install python
pip install requests

Clone repository:

cd ~
git clone https://github.com/radensaputra595/DFTRA-Core-v2.5.git

Enter directory:

cd ~/DFTRA-Core-v2.5

Set executable permissions:

chmod +x dftrad dftra-cli start_dftra.py

Binary Version

Binary Android ARM64 menggunakan:

- Architecture: AArch64
- Android API: 24
- NDK: r26d
- DFTRA Core: v0.21.4.0-beae01d-dirty

Check daemon:

LD_LIBRARY_PATH="$PWD" ./dftrad --version

Check CLI:

LD_LIBRARY_PATH="$PWD" ./dftra-cli --version

Running DFTRA

The current startup script uses the following paths:

Daemon:

~/dftra/dftrad

Blockchain data:

~/.dftracore

The repository binaries are distributed separately from the existing daemon installation used by the startup script.

Start:

python start_dftra.py

The script attempts to connect to the local RPC endpoint:

127.0.0.1:9556

Successful RPC response:

RPC ACTIVE!
Blocks: ...

Network and RPC

Configured DFTRA ports:

Service| Port
P2P| 9555
RPC| 9556

The RPC configuration must match the running daemon.

Example configuration:

server=1
rpcuser=dftraandroid
rpcpassword=YOUR_STRONG_PASSWORD
rpcport=9556
rpcbind=127.0.0.1
rpcallowip=127.0.0.1
port=9555

Never publish real RPC credentials.

Do not expose the RPC interface directly to the public internet.

Historical Testing Results

The following tests were recorded during DFTRA development.

Android Binary

- Daemon binary successfully executed.
- RPC client binary successfully executed.
- Version information successfully displayed.
- Android ARM64 binary dependencies were resolved using the bundled C++ runtime.

Blockchain

Historical testing confirmed:

- Genesis block recognition.
- Blockchain RPC communication.
- Wallet creation.
- Block hash retrieval.
- Network activation status.

Genesis block verification:

./dftra-cli getblockhash 0

Previously returned:

4dcdd001b5e6011551919e94cd312bbeaba4f6e4e75ab1e0fe66403ee50534b5

Historical network status included:

networkactive: true
connections: 0

The zero peer connections refer to an earlier testing session and do not establish the current network status.

Wallet

The developer reports successful historical testing of:

- Transaction sending.
- Transaction receiving.
- Wallet operations.
- Block checking.

These are development test results, not a guarantee of current network availability.

Troubleshooting

RPC FAILED

Check:

- Whether the daemon is running.
- Whether RPC server is enabled.
- Whether RPC port is configured as 9556.
- Whether RPC username and password match.

Shared library issue

Run binaries with:

LD_LIBRARY_PATH="$PWD"

Example:

LD_LIBRARY_PATH="$PWD" ./dftrad --version

Daemon not found

Check whether the daemon exists at:

~/dftra/dftrad

The current "start_dftra.py" script uses this existing installation path.

Development Status

DFTRA Android ARM64 distribution has been tested in the developer's Termux environment.

Binary execution, RPC functionality, wallet operations, and historical blockchain tests have been recorded.

Clean installation testing on other Android devices is still needed.

---

DFTRA Core — Android Distribution

Repository: https://github.com/radensaputra595/DFTRA-Core-v2.5



📱 Persyaratan bahasa Indonesia 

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
