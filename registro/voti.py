def esito(voti):
    if not voti:
        raise ValueError("La lista dei voti è vuota.")

    media_voti = sum(voti) / len(voti)

    if media_voti >= 6:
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
