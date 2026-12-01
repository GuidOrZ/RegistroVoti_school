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

#Test
