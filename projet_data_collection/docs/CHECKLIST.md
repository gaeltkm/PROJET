# Ce qui reste a faire

**Deja fait :** collecte des 2 sources, nettoyage, bases SQL, scraping no-code,
formulaire Kobo deploye et branche dans l'application, application testee avec les vraies
donnees (51 087 annonces).

---

## 1. Le formulaire Google Forms (5 min)

- [ ] Ouvre <https://script.google.com> -> **New project**
- [ ] Colle tout le contenu de `forms/google_form_apps_script.gs`, sauvegarde
- [ ] Choisis la fonction **createEvaluationForm** -> **Run** -> autorise
- [ ] Copie le lien **PUBLIC** affiche dans le journal d'execution
- [ ] Colle-le dans `app.py` ligne 23 : `GOOGLE_FORM_URL = 'https://forms.gle/...'`

## 2. GitHub (5 min)

```bash
cd projet-data-collection
git init
git add .
git commit -m "Projet final Data Collection"
git branch -M main
git remote add origin https://github.com/gaeltkm/projet-data-collection.git
git push -u origin main
```

- [ ] Le depot doit etre **public**
- [ ] Verifie que `dakar_auto_clean.csv`, `dakar_auto.db`, `Gaaraas.db` et
      `gaaraas_clean.csv` sont bien pousses (le dashboard en a besoin)

## 3. Deployer (5 min)

- [ ] <https://share.streamlit.io> -> **Sign in with GitHub** -> **New app**
- [ ] **Deploy a public app from a repo**
- [ ] Repository `gaeltkm/projet-data-collection` · Branch `main` · Main file `app.py`
- [ ] **Deploy** et attends 2 a 4 min (il installe chromium via `packages.txt`)
- [ ] Teste les 5 options en ligne
- [ ] Colle l'URL en haut du `README.md`, commit, push

## 4. Video (30 min)

- [ ] Suis `docs/VIDEO_SCRIPT.md` et `docs/VIDEO_NOTES_TITLE.md`
- [ ] Depose-la sur Drive ou YouTube **en non repertorie**
- [ ] Verifie le partage en navigation privee

## 5. Depot final

- [ ] Lien de l'application deployee
- [ ] Lien du depot GitHub
- [ ] Lien de la video
- [ ] Formulaire de rendu :
      https://docs.google.com/forms/d/e/1FAIpQLSd4STAPEh_3hPm95D_SDd7Mzd-gcFI-8cfy1sT9YfljyZpsTA/viewform
