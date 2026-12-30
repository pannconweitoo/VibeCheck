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

cabeceras_seguridad = {

    "Strict-Transport-Security": "Habilita la cabecera Strict-Transport-Security: max-age=31536000",
      "Content-Security-Policy":"Configura la cabecera Content-Security-Policy: default-src 'self' (ajustada a tus dominios de confianza) para bloquear la ejecución de scripts no autorizados y prevenir ataques XSS."
      , "X-Frame-Options":"Habilita X-Frame-Options: DENY en tu servidor web para impedir que tu página sea cargada en iframes externos y prevenir ataques de Clickjacking."
      }

for cabecera, consejo in cabeceras_seguridad.items():
    if cabecera in cabeceras:
        print(f"[OK] {cabecera} Esta presente")
    else:
        print(f"\n[FALTA] {cabecera} No esta presente.\n[CONSEJO]: {consejo}")

cookies = peticion.cookies

for cookie in cookies:
    if cookie.secure:
        print(f"\n[OK] {cookie.name}: Tiene secure")
    else:
        print(f"\n[FALTA] {cookie.name}: No tiene secure\n[CONSEJO] Agrega Secure al crear la cookie, para que solo viaje por HTTPS y nadie pueda verla en una conexión sin cifrar")
    if cookie.has_nonstandard_attr("HttpOnly"):
        print(f"\n[OK] {cookie.name}: Tiene HttpOnly")
    else:
        print(f"\n[FALTA] {cookie.name}: No tiene HttpOnly\n[CONSEJO] Agrega HttpOnly al crear la cookie, para que un script inyectado no pueda leerla y robar la sesión.")
    if cookie.has_nonstandard_attr("SameSite"):
        print(f"\n[OK] {cookie.name}: Tiene SameSite")
    else:
        print(f"\n[FALTA] {cookie.name}: No tiene SameSite\n[CONSEJO] Agrega SameSite=Lax al crear la cookie, para que otros sitios no puedan usarla en tu nombre")
