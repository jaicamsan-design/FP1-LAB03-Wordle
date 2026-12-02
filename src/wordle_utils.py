from datetime import datetime


def es_palabra_valida(cadena: str) -> bool:
    '''
    Comprueba si la cadena es una palabra válida:
    - Tiene 5 letras
    - Solo contiene letras a-z o A-Z

    Parámetros:
        cadena: la cadena a comprobar
    Devuelve:
        True si la cadena es una palabra válida, False en otro caso
    '''
    if len(cadena) != 5:    # Si no tiene 5 letras
        return False

    for i in cadena:
        if not i.isalpha():     # Si algún carácter no es una letra
            return False
        
    return True

def calcula_minutos_y_segundos(inicio: datetime, fin: datetime) -> tuple:
    """ 
    Recibe dos datetime y devuelve la diferencia en minutos y segundos.

    Parámetros:
        inicio: datetime de inicio
        fin: datetime de fin
    Devuelve:
        Una tupla (minutos, segundos) con la diferencia entre los dos datetime
    """
    diferencia = fin - inicio
    segundos = diferencia.seconds
    minutos = segundos // 60
    segundos_restantes = segundos % 60
    return minutos, segundos_restantes

def quitar_letra(cadena:str, caracter:str) -> str:
    '''
    Recibe una cadena y un carácter, y devuelve la cadena recibida
    eliminando el carácter indicado

    Parámetros:
        cadena: str recibida
        caracter: str (letra que va a ser eliminada)
    Devuelve:
        Una cadena de texto igual a la recibida de inicio con el 
        carácter que se indica eliminado
    '''
    resultado = ""
    eliminado = 0

    for i in cadena:
        if i == caracter and eliminado != 1:
            eliminado += 1

        else:
            resultado += i

    return resultado

def marcar_verdes(palabra_secreta: str, intento: str) -> tuple:
    '''
    Marca verde las letras que se encuentran en la posición correcta

    Parámetros:
        palabra_secreta: cadena que contiene la solución
        intento: cadena que ha introducido el jugador
    Devuelve dos cadenas(una tupla):
        -Cadena de letras correctas en verde
        -Cadena de letras restantes que no han sido marcadas como verde
    '''
    verdes = ""
    restantes = ""

    for a, b in zip(palabra_secreta, intento):
        if a == b:
            verdes += "V"

        else:
            verdes += "_"
            restantes += a

    return verdes, restantes

def marcar_amarillos(intento:str, verdes: str, restantes:str) -> str:
    '''
    Devuelve una cadena de colores para saber si esa letra está
    en su lugar original (verde) o se encuentra en la palabra,
    pero no está situada correctamente (amarillo)

    Parámetros:
        intento: cadena que ha probado el jugador
        verdes: cadena de 5 caracteres formada por V y _
        restantes: letras que no han sido marcadas como verde,
        serán marcadas de amarillo si aparecen en la palabra
        original
    Devuelve:
        Una cadena de 5 caracteres formada por V, A Y _
    '''
    colores = ""

    for a, b in zip(intento, verdes):
        if b == "V":
            colores += "V"

        else:
            if a in restantes:
                colores += "A"
                restantes = restantes.replace(a, "", 1)

            else:
                colores += "_"

    return colores

def obtener_pistas(palabra_secreta: str, intento: str) -> str:
    """
    Devuelve la cadena de pistas para un intento dado.
    Parámetros:
        palabra_secreta: la palabra secreta
        intento: la palabra del intento
    Devuelve:
        Una cadena de 5 caracteres con 'V', 'A' y '_'
    """
    cadena_verdes = marcar_verdes(palabra_secreta, intento)
    dato1, dato2 = cadena_verdes
    resultado = marcar_amarillos(intento, dato1, dato2)
    return resultado  # Elimina esta línea cuando la implementes


