
# 🐶 OLX Dogs Scraper 

##  Overview  
This project is a Python web scraper for **OLX.uz** that collects ads about dogs for sale.
From the website of https://www.olx.uz/zhivotnye/sobaki/?currency=UZS  

The script extracts key details such as:  
- **Title**  
- **Price**  
- **Payment**
- **Address**
- **Post Time**  
- **Breed**

The final result is stored in a **pandas DataFrame**, which can be saved as CSV or used for further analysis.


##  Features  
- Scrapes multiple dog breeds dynamically using breed IDs.  
- Handles pagination to get ads from all available pages.  
- Maps breed IDs to breed names.  
- Cleans and organizes the data into a structured format.  


##  Technologies Used  
- **Python 3**  
- [requests](https://docs.python-requests.org/) – for HTTP requests  
- [BeautifulSoup (bs4)](https://www.crummy.com/software/BeautifulSoup/) – for parsing HTML  
- [pandas](https://pandas.pydata.org/) – for storing and processing data  
- [re](https://docs.python.org/3/library/re.html) – for regex extraction  



## Code Review

### Fetching the page safely
```
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')
```

### Regex block extraction
```
pattern = re.compile(r"(Акита.*?)(?:Щенков и взрослых собак|На OLX|Если ваш ребенок)", re.DOTALL)
match = pattern.search(full_text)
```

### Cleaning and splitting into breeds
```
cleaned = re.sub(r"Чаще всего.*?:", "", breed_block)
breed_list = [breed.strip() for breed in re.split(r",|\s–\s|\n", cleaned) if breed.strip()]
```

### Validating that last_digits_list and breed_list have equal lengths, then maps each breed ID to its breed name in a dictionary.
```
if len(last_digits_list) == len(breed_list):
    breed_map = dict(zip(last_digits_list, breed_list))
    
    print("Breed ID to Name mapping:")
    for breed_id, name in breed_map.items():
        print(f"{breed_id}: {name}")
else:
    print(" Mismatch in lengths: Check breed_list and last_digits_list")
```

### Generating a complete list of paginated URLs for each dog breed by first checking how many pages exist for a breed and then appending all page links into the urls list.
```
paginator = soup.select_one('.css-4mw0p4')
last_page = int(paginator.select('a')[-2].text) if paginator and len(paginator.select('a')) >= 2 else 1

for i in range(1, last_page + 1):
    urls.append(url_pattern.format(pg_number=i, type_num=type_num))
```

### Turning HTML listings with particular classnames into structured rows of text with Title, Price, Payment, Address, Post Time and Breed.
```
for row in soup.select('.css-j0t2x2 .css-1g5933j'):
    columns = row.select('.css-hzlye5, .css-blr5zl, .css-odp1qd')
    values = [col.get_text(strip=True) for col in columns]

    if values:
        values.append(breed_name)
        data.append(values)

if data:
    df = pd.DataFrame(data, columns=['Title', 'Price', 'city_district_rus', 'Breed'])
    dfs.append(df)

```

## Results

![Alt text](image.png)

## Usage

```
pip install requests beautifulsoup4 pandas
```
```
python main.py
```

## Limitations & Future Improvements

- Website structure (CSS classes) may change and break the scraper.
- Some listings have missing details (price/location).
- Risk of blocking if too many requests are sent; delays or proxies can help.
- Dataset is static — scheduling automatic refreshes would improve it.
- Currently focused on dog breeds; could be extended to other categories.

## Scraping Date: 
September 13, 2025
