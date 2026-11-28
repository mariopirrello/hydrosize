import math

def area_pistone(D):
    """Area lato fondo del cilindro [m²].

    D: diametro dell'alesaggio [m]
    """
    return math.pi * D**2 / 4

def area_anulare(D,d):
    """Area lato stelo [m^2].

    d: diametro stelo [m]
    """
    if d >= D:
        raise ValueError("Il diametro dello stelo non può essere più grande di quello del pistone")
    return area_pistone(D)-(math.pi*d**2/4)

def forza_uscita(p_fondo, p_stelo, D, d):
    """Forza in fase di uscita stelo [N]"""
    return p_fondo*area_pistone(D)-p_stelo*area_anulare(D,d)

def forza_rientro(p_fondo, p_stelo, D,d):
    """Forza in fase di rientro stelo [N]"""

    return p_stelo*area_anulare(D,d)-p_fondo*area_pistone(D)

def velocita(Q,A):
    """Calcolo velocità stelo"""

    return Q/A

