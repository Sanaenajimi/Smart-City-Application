# Smart City — Air Quality Platform

Projet personnel de démonstration d'une interface de surveillance de la qualité de l'air urbain. Il ne s'agit pas d'un service de santé publique ni d'une plateforme de prévisions validée.

## Fonctions

- Dashboard React avec filtres, graphiques et alertes de démonstration.
- Carte Leaflet : scénarios synthétiques par zone (pollution, météo, trafic).
- Comparaison de scénarios de projection heuristiques à 6/12/24 heures, sans confiance mesurée ni modèle entraîné exécuté.
- Collecte facultative AQICN et OpenWeather via Flask et SQLite. L'interface identifie les données collectées et les simulations. Les sous-indices AQICN ne constituent pas des concentrations en µg/m³.
- Connexion avec profils publics de démonstration uniquement. Pas de protection de données privées ou de contrôle d'accès de production.

## Installation locale

Cloner le dépôt puis ouvrir deux terminaux.

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows : .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Ouvrir http://localhost:5173. Le serveur local est http://localhost:10000.
Le mot de passe de démonstration est `demo` pour les comptes suivants :
`marie.env@smartcity.demo`, `paul.elu@smartcity.demo`, `citoyen@smartcity.demo`.

## Collecte et déploiement

Sans clé API ou sans collecte activée, l'application fonctionne en simulation. Pour collecter des données, renseigner `AQICN_TOKEN`, `OPENWEATHER_KEY` et activer `ENABLE_AUTO_COLLECTE=true` dans le fichier backend .env. Ne jamais versionner les clés. Les clés précédemment publiées doivent être révoquées et remplacées auprès des fournisseurs. Générer également un nouveau `JWT_SECRET`, configuré uniquement dans l'environnement du serveur.

Définir `CORS_ORIGIN` à l'origine exacte du frontend et `VITE_API_BASE_URL` à l'URL du backend lors du build frontend. Configurer `DATABASE_PATH` sur un volume persistant si nécessaire : par défaut /tmp/smartcity.db est éphémère. Le périmètre actuel est une démonstration publique, sans secrets ni données privées à héberger.

## Limites et évaluation

Le pipeline de collecte, l'API REST et l'UI sont séparés. Les cartes, projections, comparaisons par zone et KPI analytiques restent illustratifs. Le graphique de concentration globale peut utiliser les mesures OpenWeather; aucune extrapolation par zone ne doit être interprétée comme réelle. Le pickle archivé n'est pas chargé ni évalué par cette application. Aucune performance de Random Forest, XGBoost, SHAP, latence ou taux de confiance n'est revendiquée sans protocole d'évaluation reproductible.

Prochaine étape ML : constituer des observations horodatées et géolocalisées, établir un baseline de persistance, appliquer un découpage chronologique, comparer des modèles sur un jeu de test indépendant (MAE/RMSE), puis documenter les limites. Aucun résultat n'est présumé.

Technologies : Python, Flask, SQLite, JavaScript/React, Vite, Tailwind, Recharts, Leaflet.
