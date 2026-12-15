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
print("****************")
cabeceras_seguridad = ["Strict-Transport-Security", "Content-Security-Policy", "X-Frame-Options"]
for cabecera in cabeceras_seguridad:
    if cabecera in cabeceras:
        print(f"[OK] {cabecera} esta presente")
    else:
        print(f" [FALTA] {cabecera} no esta presente")