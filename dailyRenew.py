import sys
from datetime import datetime, timezone

import fireWhale

# Recarga diaria por omisión, para las cuentas que no tienen el campo "recarga_diaria" en su
# documento de Firestore (power/<cuenta>). Ese campo se fija desde el admin de splashmix
# (pestaña "Tokens de HF", botón "Editar cuotas") y manda sobre estas listas.
SERVIDORES_NORMALES = {'irina', 'desarrolloia', 'buzzword'}  # 210 segundos
SERVIDORES_PRO = {'moibe', 'servidoria', 'sun', 'sosa'}  # 1500 segundos

# Un día tiene 86,400 segundos: una recarga mayor no tiene sentido y se ignora.
RECARGA_MAXIMA = 86400


def recarga_por_omision(cuenta):
    return 1500 if cuenta in SERVIDORES_PRO else 210


def recarga_fijada(cuenta):
    """La recarga diaria fijada en el admin, o None si la cuenta no tiene una válida."""
    try:
        valor = fireWhale.obtenDato("power", cuenta, "recarga_diaria")
    except Exception:
        # Sin documento o sin poder leerlo: se usa la recarga de la lista.
        return None
    # bool es un int en Python: True no cuenta como recarga.
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return None
    # valor != valor solo es cierto para NaN.
    if valor != valor or valor < 0 or valor > RECARGA_MAXIMA:
        return None
    return int(valor)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Falta el nombre de la cuenta: python dailyRenew.py <cuenta>")
    parametro = sys.argv[1]

    fijada = recarga_fijada(parametro)
    segundos = fijada if fijada is not None else recarga_por_omision(parametro)

    fireWhale.editaDato("power", parametro, "segundos", segundos)
    origen = "del admin" if fijada is not None else "de la lista"

    # La hora de esta recarga, para que el admin de splashmix la muestre como "última recarga"
    # (y avise si una cuenta lleva más de un día sin recargarse). Va después y aparte: si
    # anotarla falla, el contador ya quedó recargado.
    nota = ""
    try:
        fireWhale.editaDato("power", parametro, "ultima_recarga", datetime.now(timezone.utc))
    except Exception as error:
        nota = f" Sin anotar la hora: {type(error).__name__}."

    print(f"Servidor {parametro} actualizado a {segundos} s (recarga {origen}).{nota}")
