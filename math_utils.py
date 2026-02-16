def es_par(n: int) -> bool:

    """
    Devuelve True si 'n' es un numero par; en caso contrario, False.
    Un entero es par cuando el residuo de dividirlo entre 2 es 0
    """

    return (n % 2) == 0

def es_multiplo_de(n: int, m: int) -> bool:

    """
    Devuelve True si 'n' es multiplo de 'm'; en caso contrario, False.
    Un entero es multiplo de otro cuando el residuo de dividirlo por este es 0.
    """

    if m == 0:
        return False
    return n % m == 0