def media(voti):
    if not voti:
        raise ValueError("La lista dei voti è vuota.")
    return round(sum(voti) / len(voti), 2)


def voto_valido(v):
    return (
        isinstance(v, (int, float))
        and not isinstance(v, bool)
        and 1 <= v <= 10
    )


def esito(voti):
    if not voti:
        raise ValueError("La lista dei voti è vuota.")

    if media(voti) >= 6:
        return "Promosso"

    return "Insufficiente"


def voto_massimo(voti):
    if not voti:
        raise ValueError("La lista dei voti è vuota.")
    return max(voti)


def voto_minimo(voti):
    if not voti:
        raise ValueError("La lista dei voti è vuota.")
    return min(voti)
