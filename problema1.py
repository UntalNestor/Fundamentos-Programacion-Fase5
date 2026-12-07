sesiones = [
    [101, 240, 12], [102, 45, 5],
    [103, 120, 6], [104, 200, 2],
    [105, 180, 8], [106, 60, 3],
    [107, 181, 9], [108, 250, 8]
]

def clasificar_compromiso(duracion, clics):
    """Devuelve el nivel de compromiso."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def mostrar_informe(sesiones):
    """Recorre la matriz y muestra cada resultado."""
    print("ID CLIENTE | COMPROMISO")
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        compromiso = clasificar_compromiso(duracion, clics)
        print(id_cliente, "|", compromiso)

mostrar_informe(sesiones)
