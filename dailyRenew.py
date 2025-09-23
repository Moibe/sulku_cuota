import sys 
import fireWhale

if len(sys.argv) > 1:    
    parametro = sys.argv[1]

if parametro == 'irina' or parametro == 'desarrolloia' or parametro == 'servidoria':
    segundos = 210
else: 
    segundos = 1500

fireWhale.editaDato("power", parametro, "segundos", segundos)
print(f"Servidor {parametro} actualizado.")