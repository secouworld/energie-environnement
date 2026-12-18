# Suivi local de relevés électriques

Cet outil libre compare les index cumulés d'un **seul compteur**, en kWh, sans connexion ni envoi de données. Il ne lit pas le compteur automatiquement, ne calcule pas de prix ni d'empreinte carbone et ne fournit pas de diagnostic.

## Utilisation

1. Installer Python 3 si nécessaire. Depuis la racine du dépôt, essayer `python scripts/suivi_electricite.py examples/releves-exemple.csv` (ou `python3` selon le système).
2. Créer un fichier CSV personnel **en dehors du dépôt public**, encodé en UTF-8 et avec l'en-tête exact `date,index_kwh`. Ajouter au moins deux lignes de relevés successifs : une date `AAAA-MM-JJ` et un index cumulé positif ou nul, séparés par une virgule. L'index accepte jusqu'à 12 chiffres avant le point décimal et 6 après; la notation exponentielle n'est pas acceptée.
3. Lancer `python scripts/suivi_electricite.py "chemin-vers-mes-releves.csv"`. Chaque ligne produite indique le début, la fin, le nombre de jours et la différence entre les deux index.
4. Vérifier les valeurs et unités sur la source des relevés. Si le compteur a été remplacé, remis à zéro ou utilise plusieurs index, séparer les séries : l'outil refuse les index décroissants et ne combine pas différents compteurs ou tarifs.

L'exemple est fictif. Les données restent dans le fichier choisi et l'affichage local; l'outil ne les sauvegarde ni ne les partage. Les relevés personnels peuvent être sensibles : ne pas les ajouter à Git ni publier leur emplacement ou leur contenu.

## Ressources

- [France Rénov' : conseils sur l'eau chaude](https://france-renov.gouv.fr/bons-gestes-energetiques/eau-chaude) et [autres gestes énergétiques](https://france-renov.gouv.fr/bons-gestes-energetiques), consultés le 18 décembre 2026. Leurs contenus restent la propriété et sous les conditions de leur éditeur.
- [France Rénov' : trouver un conseiller](https://france-renov.gouv.fr/preparer-projet/trouver-conseiller) : information et conseil annoncés comme gratuits. Des travaux ou prestations peuvent avoir un coût.

L'outil ne remplace ni les données de facturation ni l'avis d'un professionnel.
