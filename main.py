import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

urls=[
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8496',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8495',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1976',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1975',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1977',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1978',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8490',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=4209',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=4211',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2004',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1979',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1980',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1981',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1982',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2526',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=4212',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1983',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8492',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1984',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1985',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1986',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1989',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1990',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1991',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1992',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1993',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1994',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1995',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1996',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1997',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1999',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2000',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1988',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=4210',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2001',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8499',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2030',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2002',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8498',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2003',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1987',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2005',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2006',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2007',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2008',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2009',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2010',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2528',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2011',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2012',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2013',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2527',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2014',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2015',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2016',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2017',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=1998',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2018',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8497',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2019',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2020',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2021',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2022',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2023',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8494',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2024',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2025',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2026',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2027',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2028',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2029',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=8493',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2525',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2031',
    'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D=2032'
]

last_digits_list = [re.search(r'(\d{4})$', url).group(1) for url in urls]

url = "https://www.olx.uz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

# Getting all text from page
full_text = soup.get_text(separator=' ', strip=True)
pattern = re.compile(r"(Акита.*?)(?:Щенков и взрослых собак|На OLX|Если ваш ребенок)", re.DOTALL)

match = pattern.search(full_text)

print('-'*40)



# Splitting by common delimiters and replacing 'Чаще всего к продаже предлагают такие породы щенков и взрослых собак:' before splitting
if match:
    breed_block = match.group(1)
   
    cleaned = re.sub(r"Чаще всего.*?:", "", breed_block)
    
    breed_list = [breed.strip() for breed in re.split(r",|\s–\s|\n", cleaned) if breed.strip()]
    
    print("EXTRACTED BREEDS:")
    for breed in breed_list:
        print(breed)
else:
    print("BREED LIST BLOCK NOT FOUND IN THE TEXT")
    
print('-'*40)   



# Validating that last_digits_list and breed_list have equal lengths, then maps each breed ID to its breed name in a dictionary.
if len(last_digits_list) == len(breed_list):
    breed_map = dict(zip(last_digits_list, breed_list))
    
    print("Breed ID to Name mapping:")
    for breed_id, name in breed_map.items():
        print(f"{breed_id}: {name}")
else:
    print(" Mismatch in lengths: Check breed_list and last_digits_list")
    



# Pagination    
urls = [] 

for type_num in last_digits_list:
    url_base = f'https://www.olx.uz/oz/zhivotnye/sobaki/?currency=UZS&search%5Border%5D=created_at:desc&search%5Bfilter_enum_dog_breed%5D%5B0%5D={type_num}'
    
    response = requests.get(url_base)
    soup = BeautifulSoup(response.content, "html.parser")
    
    paginator = soup.select_one('.css-4mw0p4')
    last_page = int(paginator.select('a')[-2].text) if paginator and len(paginator.select('a')) >= 2 else 1

    
    url_pattern = 'https://www.olx.uz/zhivotnye/sobaki/?currency=UZS&page={pg_number}&search%5Bfilter_enum_dog_breed%5D%5B0%5D={type_num}&search%5Border%5D=created_at%3Adesc'
    
    for i in range(1, last_page + 1):
        urls.append(url_pattern.format(pg_number=i, type_num=type_num))
        



# Turning HTML listings with particular classnames into structured rows of text
breed_map = dict(zip(last_digits_list, breed_list))
dfs = []

for url in urls:
    match = re.search(r'search%5Bfilter_enum_dog_breed%5D%5B0%5D=(\d+)', url)
    breed_code = match.group(1) if match else None
    breed_name = breed_map.get(breed_code, "Unknown")

    response = requests.get(url)
    soup = BeautifulSoup(response.content, "html.parser")
    data = []

    for row in soup.select('.css-j0t2x2 .css-1g5933j'):
        columns = row.select('.css-hzlye5, .css-blr5zl, .css-odp1qd')
        values = [col.get_text(strip=True) for col in columns]
    
        if values:
            values.append(breed_name)
            data.append(values)

    if data:
        df = pd.DataFrame(data, columns=['Title', 'Price', 'city_district_rus', 'Breed'])
        dfs.append(df)


# Final Cleaning
cleaned_dfs = []

for df in dfs:
    df_cleaned = df.copy()

    # Extract numeric price and handle missing
    price_extracted = (
        df_cleaned['Price']
        .str.extract(r'([\d\s.,]+)')[0]  # Only take the first group from extract
        .replace({'\s': '', ',': '.'}, regex=True)
    )

    # Convert to float with coercion of bad values to NaN
    df_cleaned['Price (сум)'] = pd.to_numeric(price_extracted, errors='coerce')

    # Extract optional payment label (e.g. "Договорная")
    df_cleaned['Payment'] = df_cleaned['Price'].str.extract(r'сум\s*(\w+)?')[0]

    # Split address and post time
    split_address = df_cleaned['city_district_rus'].str.split(' - ', expand=True)
    df_cleaned['Address'] = split_address[0]
    df_cleaned['Post Time'] = split_address[1] if split_address.shape[1] > 1 else None

    # Final cleaned structure
    df_cleaned = df_cleaned[['Title', 'Price (сум)', 'Payment', 'Address', 'Post Time', 'Breed']]
    cleaned_dfs.append(df_cleaned)


final_df = pd.concat(cleaned_dfs, ignore_index=True)
final_df.to_csv('Dogs.csv', index=False, encoding='utf-8-sig')


