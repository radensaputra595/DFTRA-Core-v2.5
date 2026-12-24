import subprocess
import time
import requests
from requests.auth import HTTPBasicAuth

HOME = "/data/data/com.termux/files/home"
DAEMON = HOME + "/dftra/dftrad"
DATADIR = HOME + "/.dftracore"

subprocess.Popen([
    DAEMON,
    "-daemon",
    f"-datadir={DATADIR}"
])

print("Starting DFTRA...")

time.sleep(5)

session = requests.Session()
session.auth = HTTPBasicAuth(
    "dftraandroid",
    "GantiDenganPasswordAcak"
)

url = "http://127.0.0.1:9556"

for i in range(10):
    try:
        r = session.post(url, json={
            "jsonrpc": "1.0",
            "id": "test",
            "method": "getblockchaininfo",
            "params": []
        }, timeout=5)

        data = r.json()

        if data.get("result"):
            print("RPC ACTIVE!")
            print("Blocks:", data["result"]["blocks"])
            break

        print("RPC response:", data)
    except Exception as e:
        print(f"Waiting RPC... {e}")

    time.sleep(2)
else:
    print("RPC FAILED")
