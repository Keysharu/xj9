# ==========================================
# 🚀 PROTOCOLO DE DESPLIEGUE CORPORATIVO XJ-9
# ==========================================

# 1. Definimos las rutas
$RutaServidor = "\\ServidorCentral\Deploy\agente_fantasma.exe"
$RutaLocal = "C:\ProgramData\GatitaTech\agente_fantasma.exe"
$RutaCarpeta = "C:\ProgramData\GatitaTech"

# 2. Verificamos si la carpeta de destino existe en el PC del empleado; si no, la creamos
if (-Not (Test-Path -Path $RutaCarpeta)) {
    New-Item -ItemType Directory -Path $RutaCarpeta -Force | Out-Null
}

# 3. Verificamos si el agente ya está instalado para no saturar la red copiándolo cada vez
if (-Not (Test-Path -Path $RutaLocal)) {
    Write-Host "[*] Instalando Agente Fantasma en el nodo local..."
    Copy-Item -Path $RutaServidor -Destination $RutaLocal -Force
}

# 4. Modificamos el Registro de Windows para que el agente arranque siempre que se encienda el PC
$ClaveRegistro = "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
$NombreValor = "AgenteDefensaGatitaTech"

# Registramos el ejecutable para que el sistema operativo lo inicie automáticamente (Persistencia legítima)
Set-ItemProperty -Path $ClaveRegistro -Name $NombreValor -Value $RutaLocal

# 5. Ejecutamos el agente inmediatamente para la sesión actual
Start-Process -FilePath $RutaLocal -WindowStyle Hidden