import os, warnings, re
warnings.filterwarnings("ignore")
import trafilatura

PAGES = {
    "00-homepage": "https://www.cheltenhamhouseremovals.co.uk/",
    "01-about-us": "https://www.cheltenhamhouseremovals.co.uk/about-us-reliable-removals-moving-house/",
    "02-services": "https://www.cheltenhamhouseremovals.co.uk/our-services-packing-luton-van-removal-services-gloucestershire-removals/",
    "03-price-list": "https://www.cheltenhamhouseremovals.co.uk/price-list-cheapest-prices-free-quotes-personal-assessment-hourly-rates/",
    "04-get-a-quote": "https://www.cheltenhamhouseremovals.co.uk/get-a-quote-free-quotes-personal-assessments/",
    "05-contact": "https://www.cheltenhamhouseremovals.co.uk/contact-us-house-removals-contact/",
    "06-areas-we-cover": "https://www.cheltenhamhouseremovals.co.uk/areas-we-cover/",
    "07-testimonials": "https://www.cheltenhamhouseremovals.co.uk/testimonials-removals-reviews/",
    "08-moving-tips": "https://www.cheltenhamhouseremovals.co.uk/moving-tips/",
    "09-cleaning": "https://www.cheltenhamhouseremovals.co.uk/final-clean-up-and-carpet-cleaning/",
    "10-slide-move-assured": "https://www.cheltenhamhouseremovals.co.uk/slide/proud-members-of-move-assured/",
    "11-slide-diy-sos": "https://www.cheltenhamhouseremovals.co.uk/slide/as-seen-on-diy-sos/",
    "12-slide-express-delivery": "https://www.cheltenhamhouseremovals.co.uk/slide/fast-single-item-express-delivery-2/",
    "13-slide-price-promise": "https://www.cheltenhamhouseremovals.co.uk/slide/price-promise/",
}

os.makedirs("content", exist_ok=True)
summary = []
for name, url in PAGES.items():
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        summary.append(f"FAILED  {name}  {url}")
        continue
    text = trafilatura.extract(downloaded, include_comments=False, include_tables=True,
                               include_links=True, favor_recall=True)
    if not text:
        summary.append(f"EMPTY   {name}  {url}")
        continue
    with open(f"content/{name}.md", "w") as f:
        f.write(f"<!-- Source: {url} -->\n\n{text}\n")
    wc = len(text.split())
    summary.append(f"OK      {name}  ({wc} words)")

print("\n".join(summary))
