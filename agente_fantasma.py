import socket
import tkinter as tk

# ==========================================
# 👻 AGENTE FANTASMA (NÚCLEO EN PYTHON)
# ==========================================

def detonar_interfaz():
    """Genera la ventana emergente de confirmación de seguridad."""
    root = tk.Tk()
    root.attributes("-fullscreen", True) # Pantalla completa
    root.configure(bg="#003300") # Fondo verde oscuro
    
    mensaje = tk.Label(root, text="SISTEMA ALIADO RECONOCIDO\n\n[ NODO SEGURO ]", 
                       font=("Courier", 60, "bold"), fg="#00FF41", bg="#003300")
    mensaje.pack(expand=True)
    
    # La ventana se cierra sola tras 3 segundos (3000 ms)
    root.after(3000, root.destroy)
    root.mainloop()

# Configuración del Socket (El oído del agente)
puerto_secreto = 9999
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# '0.0.0.0' significa que escuchará conexiones desde cualquier IP de la red
servidor.bind(('0.0.0.0', puerto_secreto)) 
servidor.listen(5)

print(f"[*] Agente Fantasma activo. Escuchando en el puerto {puerto_secreto}...")

# Bucle infinito: el programa siempre está esperando
while True:
    conexion, direccion_ip = servidor.accept()
    datos = conexion.recv(1024).decode('utf-8')
    
    if datos == "PROTOCOLO_GATITA_TECH":
        print(f"[+] Pulso visual recibido desde el mando central: {direccion_ip[0]}")
        detonar_interfaz()
        
    conexion.close()