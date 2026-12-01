"""Minimal example: run the dou-ua-jobs-scraper Actor (jobs.dou.ua, Ukraine IT jobs) and print five job postings.

Usage: APIFY_TOKEN=... python run.py   (pip install apify-client)
"""
import os
import sys

from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

# Job titles can hold characters the Windows console code page cannot print: write UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

client = ApifyClient(token)

# maxItems is kept at 5 so this test stays quick and cheap: raise it for a real export.
run_input = {
    "searchUrls": [
        "https://jobs.dou.ua/vacancies/?category=Python"
    ],
    "maxItems": 5,
    "includeDescriptions": True
}

# 1024 MB is enough for this Actor and keeps the start fee low (one start event per GB).
run = client.actor("bibian/dou-ua-jobs-scraper").call(run_input=run_input, memory_mbytes=1024)
if run is None:
    sys.exit("The run did not start.")

count = 0
for job in client.dataset(run.default_dataset_id).iterate_items(clean=True):
    count += 1
    # DOU does not say whether a salary is per month or per year: salaryText keeps the text as the site shows it.
    pay = job.get("salaryText") or "salary not stated"
    print(f"{job['title']} | {job.get('companyName') or 'confidential'} | {job.get('city') or job.get('locationLabel') or 'no city'} | {job.get('remote')} | {pay} | {job.get('datePosted') or 'no date'}")
print(f"{count} job postings")
