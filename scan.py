import sys
import requests
if len(sys.argv) <=1:
    print("Uso: python scan.py <url>")
    sys.exit()
url = sys.argv[1]
peticion = requests.get(url, timeout=10)
estado_codigo = peticion.status_code
cabeceras = peticion.headers
print(f"Estado: {estado_codigo}")
for nombre, valor in cabeceras.items():
    print(f"{nombre}: {valor}")

if "Strict-Transport-Security" in cabeceras:
    print(" [OK] Strict-Transport-Security esta presente")
else:
    print("[ERROR] Strict-Transport-Security no se encuentra")