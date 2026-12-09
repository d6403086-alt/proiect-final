"""Calculator de medii pentru note universitare."""


def media(note):
    """Media aritmetică a unei liste de note (1-10), rotunjită la 2 zecimale."""
    if not note:
        raise ValueError("Lista de note este goală")
    for n in note:
        if not 1 <= n <= 10:
            raise ValueError(f"Notă invalidă: {n}")
    return round(sum(note) / len(note), 2)


def este_promovat(note, prag=5):
    """Studentul este promovat dacă toate notele sunt cel puțin egale cu pragul."""
    return all(n >= prag for n in note)


if __name__ == "__main__":
    note = [9, 8, 10, 7]
    print("Media:", media(note))
    print("Promovat:", este_promovat(note))
