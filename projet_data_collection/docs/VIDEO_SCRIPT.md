# Script de la vidéo — 10 minutes (8 min code + 2 min démo)

> Partage d'écran (Google Meet, Loom ou OBS). Notebook dans un onglet, application dans un
> autre. Parle lentement : le prof note la **compréhension**, pas la vitesse.

---

## PARTIE 1 — LE CODE (8 minutes)

### 0:00 – 0:40 · Introduction
> « Bonjour, je suis N'TCHA TAKOUASSEMA Gael Josaphat. Mon projet collecte des annonces de
> voitures au Sénégal sur deux sites : Dakar-Auto et Gaaraas. Pour chaque source j'ai fait un
> scraping codé avec Selenium, un scraping no-code avec Web Scraper, un nettoyage des données,
> une base SQL, et une application Streamlit déployée. »

### 0:40 – 1:20 · Installation et lancement du navigateur
Cellules 1 à 4.
> « J'installe `google-colab-selenium`, qui donne un Chrome prêt à l'emploi dans Colab.
> J'importe pandas, sqlite3, matplotlib, et `By` de Selenium. **Je n'importe pas
> BeautifulSoup** : l'énoncé demande Selenium uniquement. Ensuite `gs.Chrome()` lance le
> navigateur. »

### 1:20 – 2:10 · Repérage sur la page
> « J'ouvre la page 1 avec `driver.get(url)`, puis je récupère les conteneurs avec
> `find_elements` et le sélecteur `div.listing-card` : j'en ai 20, donc 20 annonces par page.
> Avant d'écrire la boucle, j'affiche le texte du premier conteneur pour voir ce que le site
> contient vraiment : le titre, la catégorie, le prix, la localisation, la référence, le
> kilométrage, la boîte de vitesse, le carburant, et le vendeur à la fin. »

### 2:10 – 3:50 · ⭐ Le point fort : le problème des details

> Pour la partie titre (Brand / Model / Year), les points à dire en anglais simple sont
> dans `docs/VIDEO_NOTES_TITLE.md` — garde-le ouvert sur un second écran.
**C'est le moment le plus important.** Lis la cellule markdown « Important : how to read the details ».

> « Au début je récupérais les informations par leur position : `details[0]` pour le
> propriétaire et `details[3:5]` pour le kilométrage. Ça marchait sur la page 1, mais pas
> après. Pourquoi ? Parce qu'une voiture à *Almadies, Dakar* et une voiture à *Mermoz* ne
> donnent pas le même nombre de mots. Du coup toutes les positions se décalent : je me
> retrouvais avec `139987 150` dans la colonne Mileage — et 139987, c'est en fait la référence
> de l'annonce — et avec `Mermoz`, qui est un quartier, dans la colonne Owner.
> Le programme ne plante pas, donc l'erreur passe inaperçue et se retrouve dans le dashboard.
>
> Ma solution : je ne prends plus rien par position. Je coupe les details ligne par ligne avec
> `split('\n')` et je regarde le **contenu** de chaque ligne : la ligne qui contient `km`,
> c'est le kilométrage ; la ligne égale à `Automatique` ou `Manuelle`, c'est la transmission ;
> la ligne qui commence par `Par`, c'est le vendeur. Comme ça la position n'a plus
> d'importance : si une information manque sur une annonce, seule celle-là reste vide et les
> autres restent justes. »

Montre les trois petites boucles `for item in details:` à l'écran.

### 3:50 – 4:40 · La boucle sur toutes les annonces
> « Je mets tout ça dans une boucle sur les conteneurs, avec un `try / except` : si une
> annonce est mal formée, elle est ignorée et la boucle continue. Chaque annonce devient un
> dictionnaire `dic`, que j'ajoute à la liste `data`, et à la fin `pd.DataFrame(data)` me donne
> le tableau. »

### 4:40 – 5:30 · Le scraping sur plusieurs pages
> « Pour plusieurs pages, j'ajoute une boucle sur `index_page` qui construit l'URL avec la
> f-string, et je colle les tableaux avec `pd.concat`. J'ajoute un `time.sleep(1)` pour ne pas
> surcharger le site. `n_pages` est la seule chose à changer : 30 pour la démo, et le site en a
> 2780 au total. »

### 5:30 – 6:30 · Le nettoyage
> « Le scraping renvoie du texte, donc je nettoie. D'abord je remplace les chaînes vides par
> `pd.NA`, sinon `isna()` ne les compte pas. Ensuite `duplicated()` et `drop_duplicates()` pour
> les doublons. Puis je regarde les valeurs uniques : je vois que la même marque est écrite de
> plusieurs façons — `Bmw` et `BMW`, `Mercedes` et `Mercedes‒Benz` avec un tiret spécial, et
> `Land Rover` coupé en `Land` — donc je les uniformise avec un `replace` et un dictionnaire.
> Je convertis l'année, le prix et le kilométrage en nombres avec `pd.to_numeric`. Et enfin je
> mets en valeur manquante ce qui est impossible : un prix en dessous de 100 000 FCFA ou une
> année supérieure à 2027, c'est une erreur du vendeur — mais je garde la ligne, parce que la
> marque et le modèle restent utilisables. »

### 6:30 – 7:10 · La deuxième source
> « Pour Gaaraas c'est la même démarche, seuls les sélecteurs changent : `a.common-ad-card`
> pour les conteneurs, et le titre en `h4` écrit dans l'autre sens — l'année d'abord. J'ai
> ajouté une petite sécurité : certaines annonces n'ont pas d'année ni de marque dans le titre,
> donc je vérifie la longueur de `title` avant de prendre `title[1]`. La boucle va jusqu'à 100
> pages comme demandé, et s'arrête toute seule quand les pages deviennent vides. »

### 7:10 – 8:00 · La base SQL et les graphiques
> « Je me connecte à SQLite avec `sqlite3.connect`, et `to_sql` crée une table par source dans
> le fichier `vehicles.db`. Je vérifie avec `read_sql_query` : la liste des tables, le nombre
> de lignes, puis deux requêtes — le prix moyen par marque, et les voitures récentes les moins
> chères. C'est cette base que l'application utilise. Et avant ça, quatre graphiques
> matplotlib : les marques les plus présentes, la distribution des prix, le prix médian par
> année, et le prix en fonction du kilométrage. »

---

## PARTIE 2 — LA DÉMO (2 minutes)

### 8:00 – 8:30 · Scraping depuis l'app
> « Dans la barre latérale : la source, le nombre de pages, et le menu des options. Je lance un
> scraping sur 2 pages. » → clique **Scrape now**, montre la barre de progression, puis les
> deux onglets : données nettoyées et données brutes.

### 8:30 – 9:00 · Données no-code + dashboard
> « Deuxième option : les fichiers du Web Scraper, donnés **sans nettoyage** comme demandé,
> avec un bouton de téléchargement. » → puis **Dashboard** : « le filtre par marque, les quatre
> chiffres clés, et les six graphiques. »

### 9:00 – 9:30 · Base SQL
> « Troisième option : la base de données. Le nombre de lignes par table, l'aperçu de la table,
> et les deux requêtes SQL exécutées directement dans l'application. »

### 9:30 – 10:00 · Formulaires + conclusion
> « Dernière option : les deux formulaires d'évaluation, Kobo et Google Forms, accessibles
> depuis l'application et affichés directement dans la page. Les six sections, la logique
> conditionnelle et le calcul du niveau de satisfaction sont reproduits sur les deux
> plateformes. Merci de votre attention. »

---

## Checklist d'enregistrement
- [ ] Zoom du navigateur à 110–125 % (le code doit être lisible)
- [ ] Onglets inutiles fermés, notifications coupées
- [ ] L'application déployée est **déjà ouverte et chargée** avant de lancer l'enregistrement
- [ ] Un scraping a déjà été fait → le dashboard n'est pas vide pendant la démo
- [ ] Micro testé, 30 secondes d'essai écoutées
- [ ] Durée finale entre 9 min 30 et 10 min
