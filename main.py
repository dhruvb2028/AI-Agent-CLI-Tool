import os
import time
import requests
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
import argparse

# Optional: Try to import rich for better console output, fallback to print
try:
    from rich.console import Console
    from rich.progress import Progress, SpinnerColumn, TextColumn
    from rich.panel import Panel
    console = Console()
    HAS_RICH = True
except ImportError:
    HAS_RICH = False

def print_agent_msg(agent_name, message, style="cyan"):
    if HAS_RICH:
        console.print(f"[{style}][bold][{agent_name}][/bold] {message}[/{style}]")
    else:
        print(f"[{agent_name}] {message}")

def download_file(url, folder_path, session):
    try:
        response = session.get(url, stream=True, timeout=10)
        response.raise_for_status()
        
        # Get filename from URL
        filename = os.path.basename(urlparse(url).path)
        if not filename:
            filename = "index.html"
            
        filepath = os.path.join(folder_path, filename)
        
        # Save file
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        return filename
    except Exception as e:
        return None

def delay(seconds):
    time.sleep(seconds)

def clone_website(url):
    print_agent_msg("Orchestrator Agent", "Initializing cloning process...", "magenta")
    delay(1.5)
    
    # Setup directories
    domain = urlparse(url).netloc
    if not domain:
        print_agent_msg("Orchestrator Agent", "Invalid URL. Please include http:// or https://", "red")
        return
        
    base_dir = os.path.join(os.getcwd(), "clones", domain)
    folders = {
        "css": os.path.join(base_dir, "css"),
        "js": os.path.join(base_dir, "js"),
        "images": os.path.join(base_dir, "images")
    }
    
    for folder in folders.values():
        os.makedirs(folder, exist_ok=True)
        
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    })

    # --- HTML AGENT ---
    print_agent_msg("HTML Agent", "Analyzing DOM structure and fetching layout...", "cyan")
    delay(2.0)
    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()
        html_content = response.text
        print_agent_msg("HTML Agent", "DOM structure successfully extracted.", "green")
    except Exception as e:
        print_agent_msg("HTML Agent", f"Failed to fetch website: {e}", "red")
        return

    soup = BeautifulSoup(html_content, 'html.parser')

    # --- CSS AGENT ---
    print_agent_msg("CSS Agent", "Identifying and downloading stylesheets...", "cyan")
    delay(2.0)
    css_links = soup.find_all('link', rel='stylesheet')
    downloaded_css = 0
    for i, link in enumerate(css_links):
        href = link.get('href')
        if href:
            css_url = urljoin(url, href)
            # Generate a clean filename if needed
            filename = f"style_{i}.css"
            filepath = os.path.join(folders["css"], filename)
            
            try:
                r = session.get(css_url, timeout=10)
                if r.status_code == 200:
                    with open(filepath, 'wb') as f:
                        f.write(r.content)
                    # Update HTML
                    link['href'] = f"css/{filename}"
                    downloaded_css += 1
            except Exception:
                pass
    print_agent_msg("CSS Agent", f"Downloaded {downloaded_css} stylesheets.", "green")

    # --- JS AGENT ---
    print_agent_msg("JS Agent", "Analyzing and downloading scripts...", "cyan")
    delay(2.0)
    js_scripts = soup.find_all('script', src=True)
    downloaded_js = 0
    for i, script in enumerate(js_scripts):
        src = script.get('src')
        if src:
            js_url = urljoin(url, src)
            filename = f"script_{i}.js"
            filepath = os.path.join(folders["js"], filename)
            
            try:
                r = session.get(js_url, timeout=10)
                if r.status_code == 200:
                    with open(filepath, 'wb') as f:
                        f.write(r.content)
                    # Update HTML
                    script['src'] = f"js/{filename}"
                    downloaded_js += 1
            except Exception:
                pass
    print_agent_msg("JS Agent", f"Downloaded {downloaded_js} scripts.", "green")

    # --- ASSET AGENT ---
    print_agent_msg("Asset Agent", "Harvesting images and media assets...", "cyan")
    delay(1.5)
    images = soup.find_all('img', src=True)
    downloaded_img = 0
    for i, img in enumerate(images):
        src = img.get('src')
        if src:
            # Skip data URIs
            if src.startswith('data:'):
                continue
                
            img_url = urljoin(url, src)
            ext = os.path.splitext(urlparse(img_url).path)[1]
            if not ext:
                ext = ".jpg"
            filename = f"image_{i}{ext}"
            filepath = os.path.join(folders["images"], filename)
            
            try:
                r = session.get(img_url, timeout=10)
                if r.status_code == 200:
                    with open(filepath, 'wb') as f:
                        f.write(r.content)
                    # Update HTML
                    img['src'] = f"images/{filename}"
                    downloaded_img += 1
            except Exception:
                pass
    print_agent_msg("Asset Agent", f"Downloaded {downloaded_img} images.", "green")

    # --- ORCHESTRATOR AGENT FINAL STAGE ---
    print_agent_msg("Orchestrator Agent", "Assembling final clone and rewriting relative paths...", "magenta")
    delay(1.5)
    
    final_html_path = os.path.join(base_dir, "index.html")
    with open(final_html_path, 'w', encoding='utf-8') as f:
        f.write(str(soup))
        
    if HAS_RICH:
        console.print(Panel(f"Website cloned successfully!\nPath: {base_dir}", title="Success", style="bold green"))
    else:
        print(f"\n[Orchestrator Agent] Website cloned successfully! Path: {base_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI Website Cloning Agent CLI")
    parser.add_argument("url", nargs="?", help="URL of the website to clone")
    args = parser.parse_args()

    if HAS_RICH:
        console.print(Panel.fit("[bold magenta]=== AI Website Cloning Orchestrator ===[/bold magenta]"))
    else:
        print("=== AI Website Cloning Orchestrator ===\n")

    url = args.url
    if not url:
        try:
            url = input("Enter the website URL to clone (e.g., https://example.com): ")
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            exit()
            
    if url.strip():
        if not url.startswith("http"):
            url = "https://" + url.strip()
        clone_website(url.strip())
    else:
        print("URL cannot be empty.")
