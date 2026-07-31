/*
=====================================================================
FICHIER : ProductCarousel.jsx
=====================================================================
RELATION : appelle GET /api/recommendations/{userId} (recommendations.py)
ou GET /api/products (products.py, pour une liste generale/tendances).

Props : { title: string, products: Array<{product_id, category_name}>, isColdStart?: boolean }

1. Titre de section (si isColdStart, affiche "Nos tendances" plutot que
   "Recommande pour vous" -- voir la logique is_cold_start qui remonte
   depuis ml/recommendation/serve.py jusqu'ici)
2. Rangee horizontale scrollable (overflow-x-auto, flex, gap)
3. Chaque carte cliquable -> navigate(`/product/${productId}`)
4. Placeholder visuel si pas d'image (pas de stockage S3 dans cette
   version simplifiee du projet)
*/

// Ecris ton code ici.
