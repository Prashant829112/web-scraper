# 🏨 Hotel Listings Web Scraper (Python)

A Python-based web scraping tool that extracts hotel information such as name, price, rating, review score, and links from Booking.com search result pages.  
The scraper uses **Requests**, **BeautifulSoup**, and **LXML** to parse HTML data and save structured results into a CSV file.

---

## 🚀 Features

- Fetches hotel details from Booking.com search results  
- Extracts:
  - Hotel Name  
  - Location  
  - Price  
  - Rating  
  - Review Summary  
  - Review Score  
  - Direct Hotel Link  
- Custom **User-Agent headers** to mimic browser behavior  
- HTML parsing using **BeautifulSoup (bs4)** with **LXML parser**  
- Saves structured data to a **CSV file**  
- Supports user input for any valid Booking.com search URL  
- Simple, reusable scraping function `scrape_fn(url, file_name)`  

---

## 🛠️ Technologies Used

- **Python**
- **Requests**
- **BeautifulSoup (bs4)**
- **LXML**
- **CSV module**
- **Time & Random (for optional delay handling)**

---


