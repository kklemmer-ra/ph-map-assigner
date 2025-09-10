import requests
from bs4 import BeautifulSoup
import time
from typing import Tuple

def scrape_company_info(url: str) -> Tuple[str, str]:
    """
    Scrape company title and description from URL.
    
    Returns:
        Tuple of (title, description)
    """
    try:
        # Add delay to be respectful to servers
        time.sleep(0.5)
        
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        r = requests.get(url, timeout=15, headers=headers)
        r.raise_for_status()  # Raise an exception for bad status codes
        
        soup = BeautifulSoup(r.text, "html.parser")
        
        # Extract title
        title = ""
        if soup.title and soup.title.string:
            title = soup.title.string.strip()
        
        # Extract description with multiple fallbacks
        desc = ""
        
        # 1. Meta description
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc and meta_desc.get("content"):
            desc = meta_desc["content"].strip()
        
        # 2. OG description (often better)
        if not desc:
            og_desc = soup.find("meta", property="og:description")
            if og_desc and og_desc.get("content"):
                desc = og_desc["content"].strip()
        
        # 3. Twitter description
        if not desc:
            twitter_desc = soup.find("meta", attrs={"name": "twitter:description"})
            if twitter_desc and twitter_desc.get("content"):
                desc = twitter_desc["content"].strip()
        
        # 4. First substantial paragraph
        if not desc:
            # Look for common content containers first
            content_selectors = [
                ".description", ".about", ".summary", ".content", 
                ".lead", ".intro", ".hero-text", "main p", "article p"
            ]
            
            for selector in content_selectors:
                elements = soup.select(selector)
                for elem in elements:
                    text = elem.get_text(strip=True)
                    if len(text.split()) > 10:  # Substantial text
                        desc = text
                        break
                if desc:
                    break
            
            # Fallback to any paragraph
            if not desc:
                paragraphs = soup.find_all("p")
                for p in paragraphs:
                    text = p.get_text(strip=True)
                    if len(text.split()) > 10 and len(text) < 500:  # Not too long
                        desc = text
                        break
        
        # Clean up description
        if desc and len(desc) > 500:
            desc = desc[:500] + "..."
        
        return title, desc
        
    except requests.exceptions.Timeout:
        print(f"Timeout scraping {url}")
        return "", ""
    except requests.exceptions.RequestException as e:
        print(f"Request error scraping {url}: {e}")
        return "", ""
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return "", ""