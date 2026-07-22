import subprocess
import re
import socket
import threading
from queue import Empty
import time
import concurrent.futures
import argparse
import logging
from typing import List, Tuple, Optional

# ==========================================
#  SISTEMA CENTRAL XJ-9 (JENNY) - TERMINAL DE RED
#  UNIDAD TÁCTICA: TACHIKOMAS
# ==========================================

# Puertos estratégicos a auditar por los Tachikomas
PUERTOS_OBJETIVO = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 3306, 3389, 8080, 9999]

logger = logging.getLogger("xj9")


def mostrar_banner_legal():
    """Muestra el disclaimer ético antes de iniciar el sistema."""
    print("==================================================")
    print(" ⚠️ ADVERTENCIA LEGAL Y ÉTICA")
    print("==================================================")
    print(" Este software (Sistema XJ-9) ha sido diseñado")
    print(" EXCLUSIVAMENTE para auditorías educativas y")
    print(" administración de redes propias o autorizadas.")
    print(" El uso no autorizado contra infraestructuras")
    print(" ajenas está estrictamente prohibido.")
    print("==================================================\n")
    # Una pausa dramática de 2 segundos para obligar a leerlo
    time.sleep(2)


def obtener_nombre(ip: str) -> str:
    """Consulta DNS inversa para extraer el nombre de la entidad."""
    try:
        nombre, _, _ = socket.gethostbyaddr(ip)
        return nombre
    except socket.herror:
        return "Fantasma (Sin Identificación)"


def parse_arp() -> List[Tuple[str, Optional[str]]]:
    """Parsea la salida de `arp -a` y devuelve una lista de (ip, mac).

    Funciona en formatos comunes de Windows y Unix (intenta ser tolerante).
    """
    try:
        resultado = subprocess.run(["arp", "-a"], capture_output=True, text=True, check=False)
        texto = resultado.stdout
    except Exception:
        logger.exception("Error ejecutando arp -a")
        return []

    dispositivos = []
    # Buscar líneas que contengan IP y MAC
    for linea in texto.splitlines():
        # Buscamos IP
        match_ip = re.search(r"(\d+\.\d+\.\d+\.\d+)", linea)
        if not match_ip:
            continue
        ip = match_ip.group(1)

        # Buscar MAC (pares hex separados por - o :)
        match_mac = re.search(r"([0-9A-Fa-f]{2}(?:[:-][0-9A-Fa-f]{2}){2,5})", linea)
        mac = match_mac.group(1) if match_mac else None
        dispositivos.append((ip, mac))

    return dispositivos


def scan_port(ip: str, port: int, timeout: float = 0.5) -> Optional[int]:
    """Intenta conectar al puerto; devuelve el puerto si está abierto, None si no."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            resultado = s.connect_ex((ip, port))
            if resultado == 0:
                return port
    except Exception:
        logger.debug(f"Error al escanear {ip}:{port}", exc_info=True)
    return None


def inyectar_ping_visual(ip_destino: str) -> None:
    """Conecta con el Agente Fantasma en el puerto 9999 para detonar la alerta."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.settimeout(2)
            cliente.connect((ip_destino, 9999))
            cliente.send(b"PROTOCOLO_GATITA_TECH")
        print(f"\n[+] XJ-9: Ping visual inyectado con éxito en {ip_destino}. Pantalla activada.")
    except Exception:
        print(f"\n[!] XJ-9 Error: El objetivo en {ip_destino} no tiene el puerto 9999 abierto o carece del Agente.")


def lanzar_analisis_profundo(ip_objetivo: str, max_workers: int = 11, timeout: float = 0.5) -> List[int]:
    """Lanza un escaneo de puertos concurrente y devuelve la lista de puertos abiertos.

    - Crea su propio pool (no usa variables globales).
    - Usa `concurrent.futures` para manejo claro de hilos.
    """
    print(f"\n[*] Desplegando unidad Tachikoma sobre nodo: {ip_objetivo}... (workers={max_workers})")
    puertos_abiertos: List[int] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futuros = {executor.submit(scan_port, ip_objetivo, p, timeout): p for p in PUERTOS_OBJETIVO}
        for futuro in concurrent.futures.as_completed(futuros):
            puerto = futuros[futuro]
            try:
                res = futuro.result()
                if res is not None:
                    print(f"    [!] Tachikoma reporta: PUERTO {res} ABIERTO")
                    puertos_abiertos.append(res)
            except Exception:
                logger.exception(f"Excepción en worker al escanear {ip_objetivo}:{puerto}")

    if not puertos_abiertos:
        print("    [✓] Nodo blindado. Los Tachikomas no detectan vulnerabilidades superficiales.")
    else:
        print(f"    [⚠️] Reporte final: {len(puertos_abiertos)} puerto(s) expuesto(s): {sorted(puertos_abiertos)}")

    return puertos_abiertos


def terminal_interactiva_xj9() -> None:
    """Bucle principal de la interfaz interactiva con visualización de MACs."""
    print("==================================================")
    print("  SISTEMA XJ-9 ONLINE - INICIANDO RECONOCIMIENTO")
    print("==================================================")

    dispositivos = parse_arp()
    ips_unicas = {}
    for ip, mac in dispositivos:
        if ip.endswith('.255') or ip.endswith('.1'):
            continue
        ips_unicas[ip] = mac

    lista_dispositivos: List[Tuple[str, Optional[str], str]] = []
    for idx, (ip, mac) in enumerate(ips_unicas.items()):
        nombre = obtener_nombre(ip)
        lista_dispositivos.append((ip, mac, nombre))
        print(f" [{idx}] IP: {ip} | MAC: {mac or 'Desconocida'} | Entidad: {nombre}")

    if not lista_dispositivos:
        print("[!] No se detectaron dispositivos mediante ARP. Asegúrate de estar en la red correcta.")
        return

    print("==================================================")

    while True:
        print("\nOpciones de Comando XJ-9:")
        print(" [E] Auditar Puertos (Escuadrón Tachikoma)")
        print(" [P] Inyectar Ping Visual (Requiere Agente Activo)")
        print(" [Q] Desconectar Sistema")

        accion = input("\n[>] Selecciona una directiva: ").upper()

        if accion == 'Q':
            print("[*] XJ-9 entrando en modo hibernación. Fin de la transmisión.")
            break

        if accion not in ['E', 'P']:
            print("[!] Directiva no reconocida.")
            continue

        seleccion_ip = input("[>] Introduce el número [Índice] del objetivo: ")
        try:
            seleccion_int = int(seleccion_ip)
            ip_objetivo = lista_dispositivos[seleccion_int][0]

            if accion == 'E':
                lanzar_analisis_profundo(ip_objetivo)
            elif accion == 'P':
                inyectar_ping_visual(ip_objetivo)

        except (ValueError, IndexError):
            print("\n[!] Error: Coordenadas inválidas. Operación abortada.")


def main() -> None:
    # Mostrar el banner legal antes de realizar cualquier acción
    mostrar_banner_legal()

    parser = argparse.ArgumentParser(description="XJ-9: Terminal de red - Escaneo local")
    parser.add_argument("-t", "--target", help="IP objetivo para escaneo no interactivo")
    parser.add_argument("-w", "--workers", type=int, default=11, help="Número de hilos/Workers")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

    if args.target:
        lanzar_analisis_profundo(args.target, max_workers=args.workers)
    else:
        terminal_interactiva_xj9()


if __name__ == "__main__":
    main()
