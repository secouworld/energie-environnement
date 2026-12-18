#!/usr/bin/env python3
"""Calcule les écarts entre relevés successifs d'un seul compteur."""

import argparse
import csv
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


def lire_releves(chemin):
    releves = []
    with chemin.open(encoding="utf-8-sig", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        if lecteur.fieldnames != ["date", "index_kwh"]:
            raise ValueError("en-tête attendu : date,index_kwh")
        for ligne in lecteur:
            numero = lecteur.line_num
            if None in ligne or not ligne["date"] or not ligne["index_kwh"]:
                raise ValueError(f"ligne {numero} : deux valeurs sont nécessaires")
            try:
                jour = date.fromisoformat(ligne["date"])
                if jour.isoformat() != ligne["date"]:
                    raise ValueError("format de date incorrect")
                if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,6})?", ligne["index_kwh"]):
                    raise ValueError("format d'index incorrect")
                index = Decimal(ligne["index_kwh"])
            except (ValueError, InvalidOperation) as erreur:
                raise ValueError(f"ligne {numero} : date ou index invalide") from erreur
            if releves and jour <= releves[-1][0]:
                raise ValueError(f"ligne {numero} : les dates doivent être strictement croissantes")
            if releves and index < releves[-1][1]:
                raise ValueError(f"ligne {numero} : index en baisse; vérifiez le compteur ou la saisie")
            releves.append((jour, index))
    if len(releves) < 2:
        raise ValueError("au moins deux relevés sont nécessaires")
    return releves


def main():
    parser = argparse.ArgumentParser(
        description="Comparer des relevés successifs d'un compteur électrique, hors ligne."
    )
    parser.add_argument("fichier", type=Path, help="fichier CSV date,index_kwh")
    args = parser.parse_args()
    try:
        releves = lire_releves(args.fichier)
    except (OSError, UnicodeError, csv.Error, ValueError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1
    print("Début       Fin         Jours  Consommation (kWh)")
    for (debut, index_initial), (fin, index_final) in zip(releves, releves[1:]):
        print(f"{debut}  {fin}  {(fin - debut).days:>5}  {index_final - index_initial}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
