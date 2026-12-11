# MY BEST DATA APP — Data Collection final project

Scraping of car announces in Senegal on two websites, cleaning of the data, storage in a SQL
database and deployment of a Streamlit application.

**Author :** N'TCHA TAKOUASSEMA Gael Josaphat
**Application :** _put here the link of your deployed app_
**Video :** _put here the link of your video_

---

## The two data sources

| # | Source | Pages | Variables |
|---|--------|-------|-----------|
| 1 | [dakar-auto.com](https://dakar-auto.com/senegal/voitures-4) | 1 to 2780 | Brand, Model, Year, Condition, Price, Mileage, Transmission, Fuel Type, Owner, Image Url, Vehicle Category (+ Location) |
| 2 | [gaaraas.com](https://www.gaaraas.com/fr/users/dakar-auto) | 1 to 100 | Brand, Model, Year, Price, Mileage, Gearbox Type, Region of Sale |

The scraping of the code part is done **only with Selenium** (no BeautifulSoup), as asked in
the project. The no-code part is done with the Chrome extension **Web Scraper**.

---

## The application

| Option of the menu | What it does |
|---|---|
| Scrape data using Selenium | Opens the website, reads the announces of several pages, cleans them and saves them in the database |
| Download scraped data | Gives the raw files collected with the no-code tool, without any cleaning |
| Dashboard of the data | Key numbers and six charts on the cleaned data |
| Database (SQL) | The tables of the database and some SQL queries |
| Evaluate the App | The two evaluation forms (Kobo and Google Forms) |

---

## The files

```
projet-data-collection/
├── app.py                        the Streamlit application
├── requirements.txt              the python libraries
├── packages.txt                  chromium for Streamlit Cloud
├── dakar_auto_clean.csv          51 087 cleaned announces (source 1)
├── gaaraas_clean.csv             237 cleaned announces (source 2)
├── dakar_auto.db                 SQLite - table dakar_auto_clean
├── Gaaraas.db                    SQLite - table Gaaraas_clean
├── notebooks/
│   └── PROJET_FINAL_DATA_COLLECTION_GAEL_JOSAPHAT.ipynb
├── data_webscraper/              raw files of the no-code tool (no cleaning)
│   ├── Dakar-Auto_Raw.csv        55 587 announces
│   └── Gaaraas_Raw.csv           244 announces
├── webscraper/                   the sitemaps to import in the Web Scraper extension
├── forms/                        the two evaluation forms
└── docs/                         the video script and the checklist
```

## The numbers of the collect

| Source | Pages | Raw announces | After cleaning |
|---|---|---|---|
| Dakar-Auto | 1 to 2780 (all the website) | 55 588 | 51 087 |
| Gaaraas | 1 to 13 | 242 | 237 |

## To run it on my computer

```bash
git clone https://github.com/gaeltkm/projet-data-collection.git
cd projet-data-collection
pip install -r requirements.txt
streamlit run app.py
```

Google Chrome must be installed on the computer.

## To deploy it

1. Push the project on GitHub (public repository).
2. Go on [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Repository `gaeltkm/projet-data-collection`, branch `main`, file `app.py` → **Deploy**.

The file `packages.txt` installs chromium on the server, so the scraping also works online.

---

## The problem I had with the details of the announces

In my first version I took the information of a card by its position in the text :

```python
details = container.find_element(By.CSS_SELECTOR, 'div.listing-card__details').text.split()
mileage = ' '.join(details[3:5])   # ok on the page 1
owner = details[0]                 # ok on the page 1
```

It works on the first page but not after. A car in `Almadies, Dakar` and a car in `Mermoz`
do not give the same number of words, so all the positions move : I had `139987 150` in the
Mileage column (139987 is the reference of the announce) and `Mermoz`, which is a
neighbourhood, in the Owner column. Nothing stops, so the error goes until the dashboard.

Now I read the lines of the details one by one and I look at what each line contains :

```python
for item in details:
  if 'km' in item:
    mileage = item.replace('km', '').replace(' ', '').strip()
  if item in ['Automatique', 'Manuelle']:
    transmission = item
  if item in ['Essence', 'Diesel', 'Hybride', 'Electrique']:
    fuel_type = item
```

Like this the position of the lines does not matter : if one information is missing on a card,
only this one stays empty and the others are still correct.
