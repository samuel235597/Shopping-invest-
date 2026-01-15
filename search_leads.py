import sys
import requests
from bs4 import BeautifulSoup
import csv
import re

def get_page_content(url):
    """Fetches the content of a given URL."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

def extract_contact_info(soup):
    """Extracts contact information from a BeautifulSoup object."""
    contacts = {
        'whatsapp': None,
        'social_media': []
    }

    # Find WhatsApp links
    whatsapp_link = soup.find('a', href=re.compile(r'wa\.me|api\.whatsapp\.com'))
    if whatsapp_link:
        contacts['whatsapp'] = whatsapp_link['href']

    # Find social media links
    social_links = soup.find_all('a', href=re.compile(r'facebook\.com|instagram\.com|t\.me'))
    for link in social_links:
        contacts['social_media'].append(link['href'])

    return contacts

def classify_lead(contacts):
    """Classifies a lead based on the contact information found."""
    if contacts['whatsapp']:
        return 'A'
    elif contacts['social_media']:
        return 'B'
    else:
        return 'C'

def scrape_url(url):
    """Scrapes a single URL and returns a BeautifulSoup object."""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36'
    }
    page_content = get_page_content(url)
    if page_content:
        return BeautifulSoup(page_content, 'html.parser')
    return None

def get_processed_urls(filepath='leads_template.csv'):
    """Reads the CSV file and returns a set of already processed URLs."""
    processed_urls = set()
    try:
        with open(filepath, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile)
            header = next(reader, None)
            if not header:
                return processed_urls

            try:
                url_index = header.index("Plataforma")
            except ValueError:
                return processed_urls

            for row in reader:
                if len(row) > url_index:
                    processed_urls.add(row[url_index])
    except FileNotFoundError:
        pass
    return processed_urls

def get_title(soup):
    """Extracts the title from a BeautifulSoup object."""
    if soup.title and soup.title.string:
        return soup.title.string.strip()
    return "No Title Found"

import argparse

def main():
    """Main function to run the lead scraper."""
    parser = argparse.ArgumentParser(description="Scrape a list of URLs from a file for contact information.")
    parser.add_argument("filepath", help="The path to a text file containing a list of URLs to scrape.")
    args = parser.parse_args()

    processed_urls = get_processed_urls()

    try:
        with open(args.filepath, 'r') as f:
            urls_to_process = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: The file '{args.filepath}' was not found.")
        return

    with open('leads_template.csv', 'a', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["Nome", "Idade aproximada", "Localidade", "Plataforma", "Contatos disponíveis", "Observações", "Classificação"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        if csvfile.tell() == 0:
            writer.writeheader()

        for url in urls_to_process:
            if url in processed_urls:
                print(f"URL {url} has already been processed. Skipping.")
                continue

            print(f"Scraping {url}...")
            soup = scrape_url(url)
            if not soup:
                print(f"Failed to retrieve the page for {url}.")
                continue

            contacts = extract_contact_info(soup)
            classification = classify_lead(contacts)
            contact_info_str = f"WhatsApp: {contacts['whatsapp'] if contacts['whatsapp'] else 'N/A'}, Social Media: {', '.join(contacts['social_media'])}"

            writer.writerow({
                "Nome": get_title(soup),
                "Idade aproximada": "60+",
                "Localidade": "N/A",
                "Plataforma": url,
                "Contatos disponíveis": contact_info_str,
                "Observações": "",
                "Classificação": classification
            })
            print(f"-> Lead from {url} has been added to 'leads_template.csv'.")

    print("\nBatch scraping complete.")

if __name__ == "__main__":
    main()
