import sys 
import fireWhale

# Configuración de cuotas por tipo de servidor
SERVIDORES_NORMALES = {'irina', 'desarrolloia', 'buzzword'}  # 210 segundos
SERVIDORES_PRO = {'moibe', 'servidoria', 'sun', 'sosa'}  # 1500 segundos

if len(sys.argv) > 1:    
    parametro = sys.argv[1]

# Determinar cuota según el tipo de servidor
segundos = 1500 if parametro in SERVIDORES_PRO else 210

fireWhale.editaDato("power", parametro, "segundos", segundos)
print(f"Servidor {parametro} actualizado.")