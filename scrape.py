# pip install requests
# pip install beautifulsoup4
# pip install lxml

import requests 
from bs4 import BeautifulSoup         
import lxml
import csv
import time
import random

base_url="https://www.booking.com/searchresults.html?aid=397645&label=bin859jc-10CAEoggI46AdIM1gDaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4Ap7ivckGwAIB0gIkOWJjNWVjMjktOTRhOS00NWQ3LWI5ZTMtMTA2ZWQ4MTg4NGZi2AIB4AIB&dest_id=-2102835&dest_type=city&group_adults=null&req_adults=null&no_rooms=null&group_children=null&req_children=null"

def scrape_fn(url,file_name):
    # user-agent is an identity card of a browser
    # whenever a request is sent to any website, it checks whether it is coming from a valid browser 
    # here we are faking our identity as a browser req, if not written, some websites might consider us as a bot and deny req + block us
    header = {'User-Agent' : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

    res=requests.get(url,headers=header)

    if res.status_code==200:
        print("Connected")

        html_content=res.text
        # print(html_content)

        # BeautifulSoup is a class in library bs4, converts html text into python understandable tree format
        # lxml is a parser helps understand
        soup=BeautifulSoup(html_content,'lxml')
        # print(soup.prettify())

        # main containers
        hotel_divs = soup.find_all('div', role="listitem")
        # print(hotel_divs)
        
        with open(f'{file_name}.csv', 'w', encoding='utf-8') as file_csv:
            writer = csv.writer(file_csv)
            
            # adding header
            writer.writerow(['hotel_name', 'locality', 'price', 'rating', 'score', 'review', 'link'])
        
            for hotel in hotel_divs:
                hotel_name = hotel.find('div', class_="f6431b446c a15b38c233").text.strip()
                hotel_name if hotel_name else "NA"
                
                location = hotel.find('span', class_="aee5343fdb def9bc142a").text.strip()
                location if location else "NA"
                
                # price
                price = hotel.find('span', class_="f6431b446c fbfd7c1165 e84eb96b1f").text.replace('₹ ', '')
                if price:
                    price
                else:
                    "NA"
                
                rating = hotel.find('div', class_="a3b8729ab1 e6208ee469 cb2cbb3ccb").text
                rating if rating else "NA"
            
            
                score = hotel.find('div', class_="a3b8729ab1 d86cee9b25").text.strip().split(' ')[-1]
                score if score else "NA"
                
                review = hotel.find('div', class_="abf093bdfe f45d8e4c32 d935416c47").text.strip()
                review if review else 'NA'
                
                
                # getting link
                link = hotel.find('a', href=True).get('href')
                link if link else 'NA'
                

                # saving the file into csv
                writer.writerow([hotel_name, location, price, rating, score, review, link])
    
            
            # print(hotel_name)
            # print(location)
            # print(price)
            # print(rating)
            # print(score)
            # print(review)
            # print(link)
            # print('')
        print("Web Scrapped done")
    
    else:
        print(f"Connection failed! {res.status_code}")


# whenever a .py file is created, python automatically creates a built-in variable __name__ also called dunder(double underscore var)
# whenever a .py file runs, python sets a string '__main__' in the __name__ var
# this is done so that .py file doesn't run automatically when imported
if __name__=='__main__':
    url=input("Enter URL : ")
    file_name=input("Enter file name : ")
    scrape_fn(url,file_name)