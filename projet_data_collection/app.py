# MY BEST DATA APP
# Final exam project - Data Collection
# N'TCHA TAKOUASSEMA Gael Josaphat

# import packages
import os
import time
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import streamlit.components.v1 as components
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


# ----------------------------- configuration -----------------------------

# put here the links of your two forms
KOBO_FORM_URL = 'https://ee.kobotoolbox.org/x/nBdw1B33'
GOOGLE_FORM_URL = 'https://docs.google.com/forms/d/e/1FAIpQLSdSMJgm8zi0LhET2TIIf-jPjCgrpk9MkwiOex4u-RqVZmZmDw/viewform'

VERSION = 'v5 - 11/12/2026 21:30'
AUTHOR = "N'TCHA TAKOUASSEMA Gael Josaphat"
GITHUB_URL = 'https://github.com/gaeltkm/projet-data-collection'

# one entry by source : the database, the table inside it, and the csv file
SOURCES = {
    'Dakar-Auto': {
        'db': 'dakar_auto.db',
        'table': 'dakar_auto_clean',
        'csv': 'dakar_auto_clean.csv',
        'url': 'https://dakar-auto.com/senegal/voitures-4',
        'card': 'div.listing-card',
        'max_pages': 2780,
    },
    'Gaaraas': {
        'db': 'Gaaraas.db',
        'table': 'Gaaraas_clean',
        'csv': 'gaaraas_clean.csv',
        'url': 'https://www.gaaraas.com/fr/users/dakar-auto',
        'card': 'a.common-ad-card',
        'max_pages': 100,
    },
}
BLUE = '#257de0'

# the folder where app.py is : the data files are looked for there, so the application
# works even if streamlit is launched from another folder
FOLDER = os.path.dirname(os.path.abspath(__file__))


def path_of(name):
  return os.path.join(FOLDER, name)


st.set_page_config(page_title='MY BEST DATA APP', page_icon='🚗', layout='wide')

# a little of css for the title
st.markdown("""
<style>
.header {
  background: linear-gradient(135deg, #0f3b66 0%, #257de0 100%);
  padding: 30px; border-radius: 15px; margin-bottom: 25px;
}
.header h1 { color: white; margin: 0; font-size: 42px; }
.header p { color: #dbe9fb; margin-top: 8px; }
section[data-testid="stSidebar"] { background-color: #eef4fc; }
</style>
""", unsafe_allow_html=True)


# ----------------------------- the browser -------------------------------

def get_driver():
  """Open Chrome without showing it (headless)."""
  options = Options()
  options.add_argument('--headless=new')
  options.add_argument('--no-sandbox')
  options.add_argument('--disable-dev-shm-usage')
  options.add_argument('--window-size=1920,1080')
  # on Streamlit Cloud chromium is installed with the file packages.txt
  if os.path.exists('/usr/bin/chromium') and os.path.exists('/usr/bin/chromedriver'):
    options.binary_location = '/usr/bin/chromium'
    return webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=options)
  return webdriver.Chrome(options=options)


# ----------------------------- scraping ----------------------------------

def scrape_dakar_auto(first_page, last_page):
  """Scrape the announces of dakar-auto.com, from first_page to last_page."""
  driver = get_driver()
  df = pd.DataFrame()
  bar = st.progress(0, text='scraping in progress...')

  total_pages = last_page - first_page + 1
  for index_page in range(first_page, last_page + 1):
    # url
    url = f'https://dakar-auto.com/senegal/voitures-4?&page={index_page}'
    # launch(open) the page
    driver.get(url)
    # get the containers
    containers = driver.find_elements(By.CSS_SELECTOR, 'div.listing-card')
    # get the data from all the containers
    data = []
    for container in containers:
      try:
        # get the title
        title = container.find_element(
            By.CSS_SELECTOR, 'h2.listing-card__header__title a'
        ).text.split()

        # Year
        year = title[-1] if title else ''

        # Here, we have some brands with two words in Dakar-Auto
        two_words = [
            'Land Rover',
            'Range Rover',
            'Mercedes Benz',
            'Alfa Romeo',
            'Aston Martin',
        ]

        # Brand and Model
        if len(title) >= 2 and ' '.join(title[:2]) in two_words:
          brand = ' '.join(title[:2])
          model = ' '.join(title[2:-1]) if len(title) > 3 else ''
        elif len(title) >= 1:
          brand = title[0]
          model = ' '.join(title[1:-1]) if len(title) > 2 else ''
        else:
          brand = ''
          model = ''

        # get the category
        category = container.find_element(By.CSS_SELECTOR, 'h4.listing-card__header__category').text.split()
        # Condition
        condition = category[-1]
        # Vehicle category
        vehicle_category = ' '.join(category[:-1])

        # get the price
        price = container.find_element(By.CSS_SELECTOR, 'h3.listing-card__header__price').text.replace(' ', '').replace(' ', '').replace('FCFA', '').replace('F', '').strip()

        # get the image link
        img_link = container.find_element(By.CSS_SELECTOR, 'div.listing-card__aside img').get_attribute('src')

        # get the details, line by line
        details = container.find_element(By.CSS_SELECTOR, 'div.listing-card__details').text.split('\n')
        # Location
        location = details[0]
        # Mileage, Transmission and Fuel type : we look at the content of each line
        mileage = ''
        transmission = ''
        fuel_type = ''
        for item in details:
          if 'km' in item:
            mileage = item.replace('km', '').replace(' ', '').replace(' ', '').strip()
          if item in ['Automatique', 'Manuelle']:
            transmission = item
          if item in ['Essence', 'Diesel', 'Hybride', 'Electrique']:
            fuel_type = item
        # Owner : the line that starts with 'Par'
        owner = ''
        for line in container.text.split('\n'):
          if line.startswith('Par '):
            owner = line.replace('Par ', '')

        dic = {
            'Brand': brand,
            'Model': model,
            'Year': year,
            'Condition': condition,
            'Price': price,
            'Mileage': mileage,
            'Transmission': transmission,
            'Fuel Type': fuel_type,
            'Owner': owner,
            'Image Url': img_link,
            'Vehicle Category': vehicle_category,
            'Location': location
        }
        data.append(dic)
      except:
        pass

    DF = pd.DataFrame(data)
    df = pd.concat([df, DF], axis=0).reset_index(drop=True)
    done = index_page - first_page + 1
    bar.progress(done / total_pages,
                 text=f'page {index_page} ({done}/{total_pages}) - {len(df)} announces')
    time.sleep(1)

  driver.quit()
  bar.empty()
  return df


def scrape_gaaraas(first_page, last_page):
  """Scrape the announces of gaaraas.com, from first_page to last_page."""
  driver = get_driver()
  df = pd.DataFrame()
  bar = st.progress(0, text='scraping in progress...')

  total_pages = last_page - first_page + 1
  for index_page in range(first_page, last_page + 1):
    # url
    url = f'https://www.gaaraas.com/fr/users/dakar-auto?page={index_page}'
    # launch(open) the page
    driver.get(url)
    # get the containers
    containers = driver.find_elements(By.CSS_SELECTOR, 'a.common-ad-card')
    # if the page is empty we stop
    if len(containers) == 0:
      break
    # get the data from all the containers
    data = []
    for container in containers:
      try:
        # get the title (Year, Brand, Model: e.g. "2010 Mazda 6")
        title = container.find_element(By.CSS_SELECTOR, 'h4').text.split()
        # Year
        year = title[0] if len(title) > 0 else ''
        # Here too, some brands have two words
        two_words = [
            'Land Rover',
            'Range Rover',
            'Mercedes Benz',
            'Alfa Romeo',
            'Aston Martin',
        ]
        #Brand and Model
        if ' '.join(title[1:3]) in two_words:
          brand = ' '.join(title[1:3])
          model = ' '.join(title[3:])
        else:
          brand = title[1] if len(title) > 1 else ''
          model = ' '.join(title[2:])
        # get the region of sale
        region = container.find_element(By.CSS_SELECTOR, 'div.location').text.strip()
        # get the price
        price = container.find_element(By.CSS_SELECTOR, 'span.price').text.replace(' ', '').replace(' ', '').replace('CFA', '').strip()
        # get the mileage
        mileage = container.find_element(By.CSS_SELECTOR, 'div.ad-vehicle-mileage div.value').text.replace('KM', '').replace(' ', '').replace(' ', '').strip()
        # get the gearbox type
        gearbox = container.find_element(By.CSS_SELECTOR, 'div.transmission span').text.strip()

        dic = {
            'Brand': brand,
            'Model': model,
            'Year': year,
            'Price': price,
            'Mileage': mileage,
            'Gearbox Type': gearbox,
            'Region of Sale': region
        }
        data.append(dic)
      except:
        pass

    DF = pd.DataFrame(data)
    df = pd.concat([df, DF], axis=0).reset_index(drop=True)
    done = index_page - first_page + 1
    bar.progress(done / total_pages,
                 text=f'page {index_page} ({done}/{total_pages}) - {len(df)} announces')
    time.sleep(1)

  driver.quit()
  bar.empty()
  return df


# ----------------------------- cleaning ----------------------------------

def clean_data(df):
  """Same cleaning as in the notebook : types, brands, duplicates, wrong values."""
  if len(df) == 0:
    return df

  # the empty strings are not counted as missing values
  df = df.replace('', pd.NA)

  # Delete duplicated values
  df = df.drop_duplicates().reset_index(drop=True)

  # Same brand written in different ways
  df['Brand'] = df['Brand'].replace({
      'Bmw': 'BMW',
      'Mercedes': 'Mercedes-Benz',
      'Mercedes‒Benz': 'Mercedes-Benz',
      'Land': 'Land Rover',
      'Range': 'Land Rover',
    'Range Rover': 'Land Rover',
      'Rover': 'Land Rover',
      'Vw': 'Volkswagen'
  })

  # Convert the columns in the good type
  df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
  df['Price'] = pd.to_numeric(df['Price'], errors='coerce')
  df['Mileage'] = pd.to_numeric(df['Mileage'], errors='coerce')

  # the wrong values become missing values
  df.loc[(df['Price'] < 100000) | (df['Price'] > 500000000), 'Price'] = pd.NA
  df.loc[df['Mileage'] > 1500000, 'Mileage'] = pd.NA
  df.loc[(df['Year'] < 1950) | (df['Year'] > 2027), 'Year'] = pd.NA

  return df


# ----------------------------- database ----------------------------------

def save_to_database(df, source):
  """Save a dataframe in the SQLite database of this source."""
  info = SOURCES[source]
  conn = sqlite3.connect(path_of(info['db']))
  df.to_sql(info['table'], conn, if_exists='replace', index=False)
  conn.close()


@st.cache_data(show_spinner='Loading the data...')
def load_data(source):
  """The data comes from the database, or from the csv file if the base is missing."""
  info = SOURCES[source]
  if os.path.exists(path_of(info['db'])):
    conn = sqlite3.connect(path_of(info['db']))
    try:
      df = pd.read_sql_query(f"SELECT * FROM {info['table']}", conn)
      conn.close()
      return df
    except:
      conn.close()
  if os.path.exists(path_of(info['csv'])):
    return pd.read_csv(path_of(info['csv']))
  return pd.DataFrame()


# ----------------------------- the pages ---------------------------------

def page_scraping(source, first_page, last_page):
  st.subheader('Scrape data using Selenium - ' + source)
  st.write(f'The application opens the website in a browser, reads the announces of the '
           f'pages {first_page} to {last_page}, cleans them and saves them in the SQL database.')
  st.caption('The data already in the application were collected with the notebook, on the '
             'whole website (2780 pages for Dakar-Auto). A scraping launched here replaces '
             'the table of this source.')

  csv_file = SOURCES[source]['csv']

  with st.expander('Test the browser (open this if the scraping does not work)'):
    st.write('This test opens the browser and counts the announces on the page 1, '
             'step by step, so we can see where it stops.')
    if st.button('Run the test'):
      card = SOURCES[source]['card']
      driver = None
      try:
        st.write('1. Starting the browser...')
        driver = get_driver()
        st.success('The browser starts. Version : '
                   + str(driver.capabilities.get('browserVersion', 'unknown')))
        st.write('2. Opening the website...')
        driver.get(SOURCES[source]['url'])
        time.sleep(3)
        st.success('Page opened : ' + driver.title)
        st.write('3. Looking for the announces...')
        found = len(driver.find_elements(By.CSS_SELECTOR, card))
        if found > 0:
          st.success(f'{found} announces found with the selector {card}. Everything works.')
        else:
          st.warning('The page opens but no announce is found. The website may have changed '
                     'its html, or the page needs more time to load.')
      except Exception as e:
        st.error('It stops here : ' + type(e).__name__)
        st.code(str(e)[:1500])
      finally:
        if driver is not None:
          try:
            driver.quit()
          except:
            pass

  if st.button('Scrape now', type='primary'):
    try:
      if source == 'Dakar-Auto':
        df = scrape_dakar_auto(first_page, last_page)
      else:
        df = scrape_gaaraas(first_page, last_page)
    except Exception as e:
      st.error('The scraping did not work : ' + type(e).__name__)
      st.code(str(e)[:1500])
      st.info('Most frequent causes : Google Chrome is not installed on the machine, or the '
              'version of Chrome and the version of chromedriver do not match. '
              'On Streamlit Cloud, the file packages.txt must contain chromium and chromium-driver.')
      return

    if len(df) == 0:
      st.warning('No announce found.')
      return

    raw = df.copy()
    df = clean_data(df)

    # the announces already collected must not be lost : the new ones are added to
    # them and the duplicates are removed
    before = load_data(source)
    if len(before) > 0:
      total = pd.concat([before, df], axis=0).drop_duplicates().reset_index(drop=True)
    else:
      total = df
    added = len(total) - len(before)

    save_to_database(total, source)
    total.to_csv(path_of(csv_file), index=False)
    load_data.clear()

    st.success(f'{len(raw)} announces scraped, {len(df)} after the cleaning, '
               f'{added} new ones added to the database (total : {len(total)}).')

    tab1, tab2 = st.tabs(['Cleaned data', 'Raw data'])
    with tab1:
      st.dataframe(df.head(200))
      st.download_button('Download the cleaned data (csv)',
                         df.to_csv(index=False).encode('utf-8-sig'),
                         csv_file, 'text/csv')
    with tab2:
      st.dataframe(raw.head(200))
      st.download_button('Download the raw data (csv)',
                         raw.to_csv(index=False).encode('utf-8-sig'),
                         'raw_' + csv_file, 'text/csv')
  else:
    df = load_data(source)
    if len(df) > 0:
      st.info(f'{len(df)} announces are already saved for this source.')
      st.dataframe(df.head(50))



def page_download():
  st.subheader('Download scraped data')
  st.write('These files were collected with the no-code tool **Web Scraper** (Chrome extension), '
           'in the folder `data_webscraper/`. They are given **exactly as exported, without any '
           'cleaning**, as asked in the project.')

  folder = path_of('data_webscraper')
  if not os.path.exists(folder):
    os.makedirs(folder)

  files = [f for f in sorted(os.listdir(folder)) if f.endswith(('.csv', '.xlsx'))]
  if len(files) == 0:
    st.warning('No file found in the folder `data_webscraper/`.')
    st.caption('Folder looked at : ' + folder)
    return

  for name in files:
    full = os.path.join(folder, name)
    octets = os.path.getsize(full)
    size = f'{octets / (1024 * 1024):.1f} MB' if octets > 1024 * 1024 else f'{octets / 1024:.0f} KB'
    st.write('### ' + name)
    st.caption(size)

    # only the first lines are read : these files have tens of thousands of rows
    try:
      preview = pd.read_csv(full, nrows=100)
      st.write(f'{preview.shape[1]} columns : ' + ', '.join(preview.columns.astype(str)))
      st.dataframe(preview)
      st.caption('Preview of the first 100 rows. The button downloads the complete file.')
    except Exception as e:
      st.warning('The preview is not available : ' + str(e))

    # the original file is sent as it is, byte by byte : nothing is re-encoded,
    # so the user downloads exactly what the no-code tool exported
    with open(full, 'rb') as f:
      st.download_button('Download ' + name, f.read(), name, 'text/csv', key=name)

    st.write('---')


def page_dashboard(source):
  st.subheader('Dashboard of the data - ' + source)
  df = load_data(source)

  if len(df) == 0:
    info = SOURCES[source]
    st.warning('No data found for this source.')
    st.write('The application looked for these two files, in the folder where `app.py` is:')
    st.write(f"- `{info['db']}` : " + ('FOUND' if os.path.exists(path_of(info['db'])) else '**NOT FOUND**'))
    st.write(f"- `{info['csv']}` : " + ('FOUND' if os.path.exists(path_of(info['csv'])) else '**NOT FOUND**'))
    present = sorted(f for f in os.listdir(FOLDER) if f.endswith(('.db', '.csv')))
    st.caption('Folder of app.py: ' + FOLDER)
    st.caption('Data files present here: ' + (', '.join(present) if present else 'none'))
    st.caption('The names are case sensitive on the server: Gaaraas.db is not gaaraas.db.')
    return

  # a filter on the brand
  brands = sorted(df['Brand'].dropna().unique().tolist())
  chosen = st.multiselect('Choose one or several brands (empty = all the brands)', brands)
  if len(chosen) > 0:
    df = df[df['Brand'].isin(chosen)]

  # the key numbers
  col1, col2, col3, col4 = st.columns(4)
  col1.metric('Announces', len(df))
  col2.metric('Brands', df['Brand'].nunique())
  col3.metric('Median price', f"{df['Price'].median()/1000000:.1f} M FCFA" if df['Price'].notna().any() else '-')
  col4.metric('Median mileage', f"{df['Mileage'].median():,.0f} km".replace(',', ' ') if df['Mileage'].notna().any() else '-')

  st.write('---')
  col1, col2 = st.columns(2)

  # the ten brands the most present
  with col1:
    top_brands = df['Brand'].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(top_brands.index, top_brands.values, color=BLUE)
    ax.set_title('Ten brands the most present')
    ax.set_ylabel('Number of announces')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    st.pyplot(fig)

  # distribution of the prices
  # a few announces have a price of several hundred millions, which makes the chart
  # unreadable, so the 1% most expensive are cut off from this chart only
  with col2:
    prices = df['Price'].dropna() / 1000000
    limit = prices.quantile(0.99)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(prices[prices <= limit], bins=30, color=BLUE)
    ax.set_title('Distribution of the prices (99% of the announces)')
    ax.set_xlabel('Price in millions of FCFA')
    ax.set_ylabel('Number of announces')
    plt.tight_layout()
    st.pyplot(fig)

  col1, col2 = st.columns(2)

  # median price by year
  with col1:
    by_year = df.dropna(subset=['Year', 'Price']).groupby('Year')['Price'].median()
    by_year = by_year[(by_year.index >= 1995) & (by_year.index <= 2027)]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(by_year.index, by_year.values / 1000000, color=BLUE, marker='o')
    ax.set_title('Median price by year of the vehicle')
    ax.set_xlabel('Year')
    ax.set_ylabel('Price in millions of FCFA')
    plt.tight_layout()
    st.pyplot(fig)

  # price and mileage
  with col2:
    data_plot = df.dropna(subset=['Price', 'Mileage'])
    data_plot = data_plot[(data_plot['Mileage'] < 600000)
                          & (data_plot['Price'] <= data_plot['Price'].quantile(0.99))]
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(data_plot['Mileage'], data_plot['Price'] / 1000000, alpha=0.5, color=BLUE)
    ax.set_title('Price and mileage')
    ax.set_xlabel('Mileage in km')
    ax.set_ylabel('Price in millions of FCFA')
    plt.tight_layout()
    st.pyplot(fig)

  # the last chart depends on the source
  col1, col2 = st.columns(2)
  with col1:
    column = 'Condition' if 'Condition' in df.columns else 'Gearbox Type'
    counts = df[column].value_counts().head(6)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(counts.index, counts.values, color=BLUE)
    ax.set_title('Announces by ' + column.lower())
    ax.set_ylabel('Number of announces')
    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    st.pyplot(fig)

  with col2:
    column = 'Vehicle Category' if 'Vehicle Category' in df.columns else 'Region of Sale'
    counts = df[column].value_counts().head(6)
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(counts.index, counts.values, color=BLUE)
    ax.set_title('Announces by ' + column.lower())
    ax.set_ylabel('Number of announces')
    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    st.pyplot(fig)

  st.write('---')
  st.write('**The data of the dashboard**')
  st.caption(f'{len(df)} announces selected - the table shows the first 300 of them, '
             'the button downloads all of them.')
  st.dataframe(df.head(300))
  st.download_button('Download these data (csv)',
                     df.to_csv(index=False).encode('utf-8-sig'),
                     'dashboard_data.csv', 'text/csv')


def page_database():
  st.subheader('SQL database')
  st.write('The cleaned data are saved in SQLite: one database by source, with one table '
           'inside. The application reads its data directly in these bases.')

  # number of lines in each base
  rows = []
  for name, info in SOURCES.items():
    if os.path.exists(path_of(info['db'])):
      conn = sqlite3.connect(path_of(info['db']))
      n = pd.read_sql_query(f"SELECT COUNT(*) AS n FROM {info['table']}", conn)['n'][0]
      conn.close()
      rows.append({'Source': name, 'Database': info['db'], 'Table': info['table'], 'Lines': n})
    else:
      rows.append({'Source': name, 'Database': info['db'], 'Table': info['table'], 'Lines': 0})
  st.dataframe(pd.DataFrame(rows))

  # choose the base to explore
  source = st.selectbox('See a database', list(SOURCES))
  info = SOURCES[source]
  if not os.path.exists(path_of(info['db'])):
    st.warning('This database does not exist yet. Scrape some data first.')
    return

  conn = sqlite3.connect(path_of(info['db']))
  table = info['table']

  st.write(f'**The first 200 lines of `{table}`**')
  st.dataframe(pd.read_sql_query(f'SELECT * FROM {table} LIMIT 200', conn))

  st.write('**Average price by brand**')
  st.dataframe(pd.read_sql_query(f"""
      SELECT Brand,
             COUNT(*) AS announces,
             ROUND(AVG(Price)) AS average_price,
             ROUND(AVG(Mileage)) AS average_mileage
      FROM {table}
      WHERE Price IS NOT NULL
      GROUP BY Brand
      ORDER BY announces DESC
      LIMIT 10
  """, conn))

  st.write('**The ten cheapest cars of 2018 and after**')
  st.dataframe(pd.read_sql_query(f"""
      SELECT Brand, Model, Year, Price, Mileage
      FROM {table}
      WHERE Year >= 2018 AND Price IS NOT NULL
      ORDER BY Price ASC
      LIMIT 10
  """, conn))

  conn.close()



def page_forms():
  st.subheader('Evaluate the App')
  st.write('Two versions of the same evaluation form : one on Kobo and one on Google Forms. '
           'It takes 5 to 10 minutes.')

  col1, col2 = st.columns(2)
  with col1:
    st.write('**Kobo version**')
    if 'REPLACE_ME' in KOBO_FORM_URL:
      st.warning('Put your Kobo link in app.py (KOBO_FORM_URL).')
    else:
      st.link_button('Open the Kobo form', KOBO_FORM_URL, type='primary')
  with col2:
    st.write('**Google Forms version**')
    if 'REPLACE_ME' in GOOGLE_FORM_URL:
      st.warning('Put your Google Forms link in app.py (GOOGLE_FORM_URL).')
    else:
      st.link_button('Open the Google form', GOOGLE_FORM_URL, type='primary')

  # the form directly in the page
  if 'REPLACE_ME' not in KOBO_FORM_URL or 'REPLACE_ME' not in GOOGLE_FORM_URL:
    choice = st.radio('Fill the form here', ['Kobo', 'Google Forms'], horizontal=True)
    url = KOBO_FORM_URL if choice == 'Kobo' else GOOGLE_FORM_URL
    if 'REPLACE_ME' not in url:
      components.iframe(url, height=800, scrolling=True)


# ----------------------------- the application ---------------------------

# the title
st.markdown("""
<div class="header">
  <h1>MY BEST DATA APP</h1>
  <p>Web scraping of car announces in Senegal : dakar-auto.com and gaaraas.com</p>
</div>
""", unsafe_allow_html=True)

# the sidebar
st.sidebar.title('User Input Features')
source = st.sidebar.selectbox('Data source', ['Dakar-Auto', 'Gaaraas'])
max_pages = SOURCES[source]['max_pages']
st.sidebar.write('Pages indexes')
col_a, col_b = st.sidebar.columns(2)
first_page = col_a.number_input('First page', min_value=1, max_value=max_pages, value=1, step=1)
last_page = col_b.number_input('Last page', min_value=1, max_value=max_pages, value=5, step=1)
if last_page < first_page:
  st.sidebar.error('The last page must be bigger than the first one.')
  last_page = first_page
st.sidebar.caption(f'{last_page - first_page + 1} page(s) to scrape. '
                   f'This source has {max_pages} pages.')
option = st.sidebar.selectbox('Options', [
    'Scrape data using Selenium',
    'Download scraped data',
    'Dashboard of the data',
    'Database (SQL)',
    'Evaluate the App'
])

st.sidebar.write('---')
st.sidebar.markdown(f"""
**Python libraries**
selenium, pandas, streamlit, matplotlib, sqlite3

**Data sources**
[Dakar-Auto](https://dakar-auto.com/senegal/voitures-4) -
[Gaaraas](https://www.gaaraas.com/fr/users/dakar-auto)

**Author**
{AUTHOR} - [GitHub]({GITHUB_URL})

`{VERSION}`
""")

# the pages
if option == 'Scrape data using Selenium':
  page_scraping(source, int(first_page), int(last_page))
elif option == 'Download scraped data':
  page_download()
elif option == 'Dashboard of the data':
  page_dashboard(source)
elif option == 'Database (SQL)':
  page_database()
else:
  page_forms()
