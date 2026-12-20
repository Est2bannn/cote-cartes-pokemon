# Cartadex, la cote de tes cartes Pokémon

Application web (site statique) qui donne le prix du marché de chaque carte Pokémon (plus de 37 000 cartes : français, anglais pour les extensions jamais sorties en français, japonais dans `cards_ja.json`, puis chinois, indonésien et thaï dans `cards_more.json`, chargés après les autres) :
cote Cardmarket en euros et prix TCGPlayer en dollars, avec recherche, filtres et classements
(les plus chères, en hausse, en baisse, dernières sorties).

On peut aussi scanner une carte en photo (lecture du nom et du numéro avec Tesseract.js, directement dans le navigateur),
l'ajouter à sa Cartadex, un classeur dont on tourne les pages (toutes les cartes de chaque extension, grisées tant qu'on ne les a pas ; enregistré dans le navigateur) et trouver où l'acheter
(Cardmarket, TCGPlayer, eBay, Vinted, Leboncoin).

- `index.html` : le site (aucune étape de build).
- `cards.json` : instantané des prix, généré depuis l'API publique [TCGdex](https://tcgdex.dev).
- `cv/` : OpenCV.js 4.10 (licence Apache 2.0), utilisé pour repérer la carte sur la photo et la redresser avant la lecture.
- `ocr/` : Tesseract.js 5.1.1, son moteur WebAssembly et le modèle français (licence Apache 2.0).
- `scripts/` : scripts Python pour régénérer `cards.json`
  (`fetch.py` télécharge chaque carte, `sets.py` les extensions, `build.py` produit le JSON).

Les prix sont une indication, pas une offre d'achat ou de vente.
