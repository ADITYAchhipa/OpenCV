import requests
from bs4 import BeautifulSoup

url = 'https://leetcode.com/problemset/all/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
# Parse the HTML content to get the data you need
