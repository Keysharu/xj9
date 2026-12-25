# 🐾 Gatita Tech SEC - Sistema XJ-9 & Agente Fantasma

![Python Badge](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![PowerShell Badge](https://img.shields.io/badge/PowerShell-Automation-blueviolet?style=for-the-badge&logo=powershell)
![Security Badge](https://img.shields.io/badge/Cybersecurity-Network_Scanner-red?style=for-the-badge)

Una suite de herramientas de administración y auditoría de redes locales inspirada en la arquitectura de comandos C2 (Command and Control) y la estética cyberpunk. Desarrollado como proyecto fundacional para **El taller de la gatita tech**.

## 📖 Descripción del Proyecto

El sistema está diseñado para mapear topologías de red local, resolver identidades de dispositivos (DNS), auditar puertos abiertos de forma concurrente mediante hilos (Threads), y enviar pulsos de verificación visual a equipos de la infraestructura aliada. 

El proyecto consta de tres módulos principales:
1. **Radar XJ-9 (`radar_xj9.py`):** Terminal de mando central. Escanea la red, lista los nodos y permite interactuar con ellos enviando un escuadrón de hilos (*Tachikomas*) para auditar servicios expuestos.
2. **Agente Fantasma (`agente_fantasma.py`):** Un listener TCP pasivo diseñado para desplegarse en los nodos de la red. Al recibir la clave criptográfica correcta, detona una GUI a pantalla completa confirmando el estado de seguridad del nodo.
3. **Protocolo de Despliegue (`deploy_xj9.ps1`):** Script de infraestructura para la distribución automatizada en entornos corporativos.

## ⚙️ Arquitectura Técnica (Python)

*   **Network Mapping:** Extracción de caché ARP pasiva.
*   **Reverse DNS:** Resolución de hostnames locales mediante `socket.gethostbyaddr`.
*   **Multithreading:** Escaneo de puertos ultra-rápido implementando `threading` y colas de trabajo (`queue`).
*   **Socket Programming:** Comunicación cliente-servidor nativa sobre TCP/IPv4.
*   **GUI:** Interfaz de detonación gráfica construida con `tkinter`.

## 🚀 Uso e Instalación (Entornos Domésticos/Locales)

### Requisitos previos
No requiere librerías externas. Solo necesitas tener [Python 3](https://www.python.org/) instalado en tus equipos.

### Despliegue del Agente (Equipos Aliados)
Ejecuta el listener en los equipos que desees controlar dentro de tu red:
```bash

---

## 📚 Related Security Guides / Guías Relacionadas del Taller

**[ES]** Artículos técnicos de ciberseguridad defensiva y laboratorio doméstico por **Raquel D. Torres (El taller de la gatita tech)**.  
**[EN]** Defensive cybersecurity and homelab technical guides by **Raquel D. Torres (El taller de la gatita tech)**.

- **[Guía Netrunner: Cómo Montar tu Propio Laboratorio de Ciberseguridad Doméstico](https://eltallerdelagatatech.blogspot.com/2026/09/guia-netrunner-como-montar-tu-propio.html)**
- **[Kali Linux Quirúrgico en Docker: Despliegue Táctico con Red Host y Cero Bloatware](https://eltallerdelagatatech.blogspot.com/2026/09/kali-linux-quirurgico-en-docker.html)**
- **[Inyecciones de Contexto Indirectas: Cuando el Wired se Vuelve Loco y tu IA se Niega a Cooperar](https://eltallerdelagatatech.blogspot.com/2026/10/inyecciones-de-contexto-indirectas.html)**
- **[Portada del Taller / Workshop Blog — Bytes & Zarpas](https://eltallerdelagatatech.blogspot.com/)**

*Autora: Raquel D. Torres (El taller de la gatita tech) · Author: Raquel D. Torres (El taller de la gatita tech)*
python agente_fantasma.py
