# Cote des cartes Pokémon

Site statique qui donne le prix du marché de chaque carte Pokémon (22 349 cartes en français) :
cote Cardmarket en euros et prix TCGPlayer en dollars, avec recherche, filtres et classements
(les plus chères, en hausse, en baisse, dernières sorties).

- `index.html` : le site (aucune étape de build).
- `cards.json` : instantané des prix, généré depuis l'API publique [TCGdex](https://tcgdex.dev).
- `scripts/` : scripts Python pour régénérer `cards.json`
  (`fetch.py` télécharge chaque carte, `sets.py` les extensions, `build.py` produit le JSON).

Les prix sont une indication, pas une offre d'achat ou de vente.
