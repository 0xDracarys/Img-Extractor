import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

print("~ Image Extractor ~")
print("Find every <img> on a page, then choose what to keep.\n")

url = input("Page URL: ").strip()

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
images = [urljoin(url, img["src"]) for img in soup.find_all("img") if img.get("src")]

if not images:
    print("\nNo images found on that page. Try another URL.")
    raise SystemExit

print(f"\nFound {len(images)} image(s):")
for i, img_url in enumerate(images, 1):
    print(f"  {i}. {img_url}")

download_all = input("\nDownload all of them? [y/n]: ").strip().lower()
saved = skipped = 0

for i, img_url in enumerate(images, 1):
    if download_all != "y":
        choice = input(f"  [{i}/{len(images)}] Download {img_url}? [y/n]: ").strip().lower()
        if choice != "y":
            skipped += 1
            continue
    img_response = requests.get(img_url)
    with open(f"image-{i}.jpg", "wb") as f:
        f.write(img_response.content)
    saved += 1
    print(f"  saved image-{i}.jpg")

print(f"\nDone - {saved} saved, {skipped} skipped.")
