#!/usr/bin/env python3
"""Controlli meccanici sul libro giornale, non una soluzione contabile."""

import argparse
import csv
import re
import sys
from pathlib import Path

PIANO = Path(__file__).with_name("piano-dei-conti.md")
HEADER = ["scrittura", "conto", "dare", "avere"]
CONTO = re.compile(r"^\|\s*([0-9]{2}\.[0-9]{2})\s*\|\s*[^|]+\|")
NUMERO = re.compile(r"(?:[0-9]{1,15}|[0-9]{1,3}(?:\.[0-9]{3}){1,4})(?:,[0-9]{1,2})?")


def centesimi(cella):
    if not cella:
        return 0
    if not NUMERO.fullmatch(cella):
        raise ValueError(f"importo non valido: {cella!r} (esempio: 1.250,50)")
    euro, _, decimali = cella.replace(".", "").partition(",")
    return int(euro) * 100 + int(decimali.ljust(2, "0"))


def euro(centesimi):
    intero, decimali = divmod(centesimi, 100)
    return f"{intero:,}".replace(",", ".") + f",{decimali:02d}"


def controlla(file_csv, codici):
    lettore = csv.reader(file_csv, delimiter=";", strict=True)
    if next(lettore, None) != HEADER:
        raise ValueError("intestazione richiesta: scrittura;conto;dare;avere")

    errori, saldi = [], {}
    ultimo = 0
    for riga in lettore:
        numero_riga = lettore.line_num
        if not riga:
            continue
        if len(riga) != 4:
            errori.append(f"Riga {numero_riga}: servono quattro colonne.")
            continue

        scrittura, conto, dare, avere = (campo.strip() for campo in riga)
        if not re.fullmatch(r"[1-9][0-9]{0,8}", scrittura):
            errori.append(f"Riga {numero_riga}: numero di scrittura non valido.")
            continue
        n = int(scrittura)
        if n < ultimo:
            errori.append(f"Riga {numero_riga}: numerazione non in ordine.")
        ultimo = n
        if conto not in codici:
            errori.append(f"Riga {numero_riga}: conto {conto!r} non presente nel piano.")
        try:
            d, a = centesimi(dare), centesimi(avere)
            if bool(dare) == bool(avere) or not (d or a):
                raise ValueError("compila una sola colonna con un importo positivo")
        except ValueError as exc:
            errori.append(f"Riga {numero_riga}: {exc}.")
            continue
        td, ta = saldi.get(n, (0, 0))
        saldi[n] = (td + d, ta + a)

    if not saldi and not errori:
        errori.append("Non c'è nessuna scrittura da controllare.")
    for n, (d, a) in saldi.items():
        if d != a:
            errori.append(f"Scrittura {n}: Dare {euro(d)} €, Avere {euro(a)} € "
                          f"(differenza {euro(abs(d - a))} €).")
    return errori, len(saldi)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("giornale", type=Path, help="file CSV separato da punto e virgola")
    args = parser.parse_args()
    try:
        righe_piano = PIANO.read_text(encoding="utf-8").splitlines()
        codici = {m.group(1) for m in map(CONTO.match, righe_piano) if m}
        if not codici:
            raise ValueError("nessun codice trovato nel piano dei conti")
        with args.giornale.open(encoding="utf-8-sig", newline="") as file_csv:
            errori, numero = controlla(file_csv, codici)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Impossibile controllare il giornale: {exc}", file=sys.stderr)
        return 2
    if errori:
        print("\n".join(errori), file=sys.stderr)
        return 1
    esito = "1 scrittura quadrata" if numero == 1 else f"{numero} scritture quadrate"
    print(f"OK: {esito}; tutti i codici conto sono nel piano.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
