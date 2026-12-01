// Minimal example: run the dou-ua-jobs-scraper Actor (jobs.dou.ua, Ukraine IT jobs) and print five job postings.
// Usage: APIFY_TOKEN=... node run.js   (Node 18 or later, npm install apify-client)
import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const client = new ApifyClient({ token });

// maxItems is kept at 5 so this test stays quick and cheap: raise it for a real export.
const input = {
    searchUrls: [
        'https://jobs.dou.ua/vacancies/?category=Python'
    ],
    maxItems: 5,
    includeDescriptions: true
};

// 1024 MB is enough for this Actor and keeps the start fee low (one start event per GB).
const run = await client.actor('bibian/dou-ua-jobs-scraper').call(input, { memory: 1024 });
const { items } = await client.dataset(run.defaultDatasetId).listItems({ clean: true });

console.log(`${items.length} job postings`);
for (const job of items) {
    // DOU does not say whether a salary is per month or per year: salaryText keeps the text as the site shows it.
    const pay = job.salaryText ?? 'salary not stated';
    console.log(`${job.title} | ${job.companyName ?? 'confidential'} | ${job.city ?? job.locationLabel ?? 'no city'} | ${job.remote} | ${pay} | ${job.datePosted ?? 'no date'}`);
}
