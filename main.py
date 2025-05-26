import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl(url):
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Raise an exception for HTTP errors
    except requests.RequestException as e:
        print(f"Error crawling {url}: {e}")
        return set()

    soup = BeautifulSoup(response.content, 'html.parser')
    links = soup.find_all('a')

    urls = set()
    for link in links:
        href = link.get('href')
        if href and href.startswith('http'):
            urls.add(href)
        elif href and not href.startswith('    
            urls.add(urljoin(url, href))

    return urls

def main():
    seed_url = '#'):
            urls.add(urljoin(url, href))

    return urls

def main():
    seed_url = 'https://www.example.com'
    crawled_urls = set()
    urls_to_crawl = [seed_url]

    while urls_to_crawl:
        url = urls_to_crawl.pop(0)
        if url not in crawled_urls:
            crawled_urls.add(url)
            new_urls = crawl(url)
            for new_url in new_urls:
                if new_url not in crawled_urls and new_url not in urls_to_crawl:
                    urls_to_crawl.append(new_url)
            print(f'Crawled {url}')

if __name__ == '__main__':
    main()
