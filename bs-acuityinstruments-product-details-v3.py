import csv
import json
import re
import requests
from bs4 import BeautifulSoup

def slugify(text):
    """
    Convert text to a slug: lowercase, replace non-alphanumeric with hyphens.
    """
    return re.sub(r'[\W_]+', '-', text.strip().lower()).strip('-')

def scrape_product(url):
    """
    Scrape the product page at `url` and return a list of row dicts.
    """
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'html.parser')
    rows = []

    # 1) Title & handle
    h1 = soup.select_one('h1.h2')
    title = h1.get_text(strip=True) if h1 else 'not found'
    handle = slugify(title) if title != 'not found' else 'not-found'

    # 2) Price & compare-at
    price_el   = soup.select_one('#ProductPrice-product')
    compare_el = soup.select_one('#ComparePrice-product')
    price      = price_el.get_text(strip=True)   if price_el   else 'not found'
    compare_at = compare_el.get_text(strip=True) if compare_el else 'not found'

    # 3) Short description (inner HTML)
    desc_div = soup.select_one('div.product-description.rte[itemprop="description"]')
    short_desc = desc_div.decode_contents().strip() if desc_div else 'not found'

    # 4) Tabs (each tab name → inner HTML)
    tab_heads = [li.get_text(strip=True) for li in soup.select('ul.tabs.product-tabs-title li.tab-link')]
    tab_data = {}
    for idx, name in enumerate(tab_heads):
        key = f"{name}tab"
        pane = soup.select_one(f'div.tab-content.tab-content-{idx}')
        tab_data[key] = pane.decode_contents().strip() if pane else 'not found'

    # 5) Option labels (e.g. Color|Size)
    labels = [lbl.get_text(strip=True) for lbl in soup.select('div.selector-wrapper.js label')]
    options = '|'.join(labels) if labels else 'not found'

    # 6) JSON blob for variants & images
    data = {}
    js = soup.find('script', id='ProductJson-product')
    if js and js.string:
        try:
            data = json.loads(js.string)
        except json.JSONDecodeError:
            pass

    variants = data.get('variants', [])
    images   = data.get('images', [])

    # 7) Variant rows (with title, sku, barcode, etc.)
    if variants:
        for var in variants:
            sku = var.get('sku', '')
            barcode = var.get('barcode', '')
            row = {
                'url': url,
                'handle': handle,
                'title': title,
                'variant_title': var.get('title', 'not found'),
                'price': price,
                'compare_at_price': compare_at,
                'options': options,
                'short_description': short_desc,
                **tab_data,
                'sku': var.get('sku', 'not found'),
                'variant_price': var.get('price', 'not found'),
                'variant_compare_at_price': var.get('compare_at_price', 'not found'),
                'inventory_quantity': var.get('inventory_quantity', 'not found'),
                'barcode': var.get('barcode', 'not found'),
            }
            feat = var.get('featured_image') or var.get('featured_media', {}).get('preview_image', {})
            row['variant_image'] = feat.get('src', 'not found') if feat else 'not found'
            rows.append(row)
    else:
        # no variants—emit a single “base” row
        row = {
            'url': url,
            'handle': handle,
            'title': title,
            'variant_title': 'not found',
            'price': price,
            'compare_at_price': compare_at,
            'options': options,
            'short_description': short_desc,
            **tab_data,
            'sku': 'not found',
            'variant_price': 'not found',
            'variant_compare_at_price': 'not found',
            'inventory_quantity': 'not found',
            'barcode': 'not found',
            'variant_image': 'not found',
        }
        rows.append(row)

    # 8) Image rows
    for img in images:
        full = img if img.startswith('http') else 'https:' + img
        rows.append({
            'url': url,
            'handle': handle,
            'image_url': full
        })

    return rows

def main():
    input_csv  = 'input.csv'
    output_csv = 'output.csv'
    all_rows   = []

    # Read URLs
    with open(input_csv, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        urls = [r['Link'] for r in reader]

    # Scrape each URL with progress
    for idx, url in enumerate(urls, start=1):
        print(f"Processing row {idx}: {url}")
        try:
            all_rows.extend(scrape_product(url))
        except Exception as e:
            print(f"  ❌ Error on row {idx}: {e}")

    # Dump to CSV, quoting every field
    if all_rows:
        fieldnames = sorted({k for row in all_rows for k in row.keys()})
        with open(output_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f,
                                    fieldnames=fieldnames,
                                    quoting=csv.QUOTE_ALL)
            writer.writeheader()
            writer.writerows(all_rows)

    print("Scraping complete.")

if __name__ == '__main__':
    main()
