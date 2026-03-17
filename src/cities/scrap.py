import requests
#from bs4 import BeautifulSoup
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
response = requests.get('https://de.wikipedia.org/wiki/Liste_der_St%C3%A4dte_in_%C3%96sterreich', headers=headers)
response.raise_for_status() # check if the request was successful
#print(response.status_code)
print(response.text) 