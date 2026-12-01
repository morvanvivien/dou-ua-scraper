# How to Scrape DOU.ua: Ukrainian IT Job Postings with Salary in USD, Remote and Abroad Tags, Category and English Level (DOU.ua API)

> **Run it now, no code: [dou-ua-jobs-scraper on the Apify Store](https://apify.com/bibian/dou-ua-jobs-scraper)** &nbsp;|&nbsp; $0.0012 per job posting ($1.20 per 1,000) &nbsp;|&nbsp; no login, no proxy to set up

DOU.ua Scraper: Ukraine IT Jobs with Salaries. DOU.ua scraper: Ukraine IT job postings with company, city, remote tag, salary and currency when published, date and full text, as clean JSON, CSV or Excel. [DOU](https://jobs.dou.ua) is the job board of Ukraine's biggest IT community: developers, QA, data, DevOps, design, product, project management, and the marketing, sales, HR, finance and legal roles that IT companies hire for (about 5,000 live adverts on 29 Nov 2026). No login, no cookies to paste: the pre-filled run returns 5 postings with their full text in about 8 seconds, and 50 postings take about a minute.

Searches this page answers: DOU.ua scraper, jobs.dou.ua API, Ukrainian IT job postings dataset, IT jobs in Kyiv and Lviv, Ukrainian developer salaries in USD, remote IT jobs Ukraine, Python jobs Ukraine, how to scrape DOU.ua, monitor new Ukrainian IT jobs daily.

## What you get from the DOU.ua scraper

- **What you get.** Ukrainian IT job postings: title, company, cities, remote and abroad tags, the salary range with its currency when the advert shows one, publication date, the site's category, the English level the text asks for, and with descriptions the full text.
- **Speed.** With descriptions the Actor opens one page per posting, at most one per second: 5 postings took 8 seconds and 10 postings 13 seconds in the tests below, so 50 postings take about a minute. Without descriptions the site hands over 20 postings in its page and 40 per call after that: 10 postings took 4 seconds.
- **Try it.** Click **Try for free**: the form is pre-filled with the page `jobs.dou.ua/vacancies/?category=Python` and 50 postings.
- **Filters.** Category, city, experience bracket, remote, jobs abroad, keywords (title and company, or the whole text), adverts with a salary only. Or paste a DOU search URL.
- **Keep it fresh.** Schedule it daily with **Only new results**: each run returns only the postings earlier runs did not deliver.

Export the dataset as JSON, CSV or Excel, or read it through the Apify API. A real sample (five postings from a live run on 1 December 2026, long texts shortened to 300 characters, no personal data) is in [`sample-output.json`](sample-output.json).

## Output fields

One record per posting. The unified job fields (the same names as our other job scrapers, following schema.org `JobPosting`) come first; the DOU fields come after them.

| Field | Content |
|---|---|
| `id`, `sourceId`, `source` | `dou:<advert number>`, the advert number, `jobs.dou.ua`. |
| `url`, `title` | The advert page on DOU and its title as published. |
| `companyName`, `confidentialCompany`, `companyUrl` | The company as DOU shows it, `true` when none is shown, the company page on DOU. |
| `locationLabel`, `city`, `region`, `postalCode`, `country` | The places line exactly as DOU writes it (`Київ, Львів, Варшава (Польща), віддалено`), the first named city, `null`, `null`, and the country code (`UA`, or the country a city carries in brackets, `PL` for `Варшава (Польща)`). |
| `remote` | `remote` (the line says "віддалено" and names no city), `hybrid` (a city and "віддалено": the employer offers the office and remote work), `onsite` (cities only) or `unknown`. |
| `employmentType` | `unknown`: DOU has no contract-type field and the Actor does not guess. |
| `salaryMin`, `salaryMax`, `salaryCurrency`, `salaryPeriod` | The salary as DOU shows it, in numbers: `від $3500` gives 3500 and `null`, `до $2000` gives `null` and 2000, `$2500–3000` gives 2500 and 3000. `salaryCurrency` is the ISO code (`USD` on every salary seen). `salaryPeriod` is always `null`: the page does not say per month or per year, and the Actor does not guess. |
| `datePosted`, `validThrough` | The date on the advert as `YYYY-MM-DD`; `null` (DOU publishes no expiry). |
| `experienceLevel`, `industry`, `skills` | The experience bracket you filtered on (`3 to 5 years`), otherwise `null`; `null`; an empty list (DOU lists no skills). |
| `scrapedAt` | When the row was read. |
| `description` | The advert as plain text, personal contact data removed. Only with **Include full descriptions**. |
| `salaryText` | The salary exactly as DOU shows it (`$2500–3000`), `null` without one. |
| `category` | DOU's own category (`Python`, `QA`, `Marketing`...), read from the advert page; `null` without descriptions. |
| `cities` | Every city named on the places line. |
| `abroad` | `true` when the employer tagged the advert "за кордоном" (abroad). |
| `countryAssumed` | `true` when the places line names no city or country (`віддалено`, `за кордоном`) and `country` is `UA` by default. |
| `englishLevel` | The English level the text states next to the word English (`B2`, `B2+`, `Upper-Intermediate`, `Advanced`), `null` when it states none. Read from the full text, or from the short teaser without descriptions. About 4 adverts in 10 state one. |
| `snippet` | The short teaser DOU shows in the list. |
| `searchUrl` | The pasted URL that found the posting, `null` for the fields. |

Real rows from a run on 1 Dec 2026 (the pre-filled Python search):

| Job | Company | Places | Work | Salary (as shown) | Posted | Category | English |
|---|---|---|---|---|---|---|---|
| Data Engineer \| Python, Snowflake, Prefect, Azure | NDA Recruitment | Київ | onsite | $3300–3500 | 2026-11-30 | Analyst | not stated |
| Senior Python AI Engineer | EPAM | 11 cities of Ukraine, віддалено | hybrid | not shown | 2026-11-20 | Python | B2 |
| Full-stack Python Developer (Django + HTMX) | Міністерство оборони України | Київ | onsite | not shown | 2026-10-23 | Python | not stated |

One record, abridged:

```json
{
  "id": "dou:381407",
  "url": "https://jobs.dou.ua/companies/nda-recruitment/vacancies/381407/",
  "title": "Data Engineer | Python, Snowflake, Prefect, Azure",
  "companyName": "NDA Recruitment",
  "confidentialCompany": false,
  "companyUrl": "https://jobs.dou.ua/companies/nda-recruitment/",
  "locationLabel": "Київ",
  "city": "Київ",
  "region": null,
  "postalCode": null,
  "country": "UA",
  "remote": "onsite",
  "employmentType": "unknown",
  "salaryMin": 3300,
  "salaryMax": 3500,
  "salaryCurrency": "USD",
  "salaryPeriod": null,
  "datePosted": "2026-11-30",
  "validThrough": null,
  "experienceLevel": null,
  "industry": null,
  "skills": [],
  "source": "jobs.dou.ua",
  "sourceId": "381407",
  "scrapedAt": "2026-12-01T06:33:39.213Z",
  "salaryText": "$3300–3500",
  "category": "Analyst",
  "cities": ["Київ"],
  "abroad": false,
  "countryAssumed": false,
  "englishLevel": null,
  "snippet": "Шукаємо Data Engineer до технологічної компанії, яка працює у сферах Embedded Systems та RF-інженерії й створює електрон ...",
  "searchUrl": "https://jobs.dou.ua/vacancies/?category=Python",
  "description": "Шукаємо Data Engineer до технологічної компанії, яка працює у сферах Embedded Systems та RF-інженерії й створює електронні рішення для оборонної галуз ..."
}
```

How the fields are filled. Most of them are fields of the site; nothing is guessed.

- **Salary.** A salary is only filled when DOU shows one, with the text it showed: `salaryText`. About one advert in five shows one, almost always in US dollars. `від $3500` ("from") fills `salaryMin` only, `до $2600` ("up to") fills `salaryMax` only, `$1800–3600` fills both. Nothing is converted, and there is no period and no contract type: DOU does not say per month or per year.
- **Remote.** It follows DOU's tags: "віддалено" next to a city means the employer offers both the office and remote work, which the Actor reports as `hybrid`. "віддалено" with no city is `remote`. Read `locationLabel` when you need the exact line.
- **Country.** `UA` is the country of the board. A city followed by a country in brackets (`Варшава (Польща)`) gives that country, but only when it is the first place on the line; the whole line stays in `locationLabel` and `cities`. `countryAssumed` is `true` when the line names no place (`віддалено`, `за кордоном`) and `UA` is a default.
- **Category.** The advert's own category, read from its page. A search by the category `Python` can also return adverts the site files under another category: two of the five sample rows read `Analyst` and `Embedded`.
- **Date.** With descriptions the page gives the full date; without, the list gives no year, and the Actor completes it with the most recent matching date that is not in the future.

## Use cases

- **Watch the Ukrainian IT market**: which companies, roles and cities are hiring, day after day, with the salary when the advert shows one.
- **Benchmark pay**: about one advert in five shows a salary, almost always in US dollars, as numbers (`salaryMin`, `salaryMax`, `salaryCurrency`) next to the text DOU shows (`salaryText`). Use **Only adverts with a salary** to read nothing else.
- **Feed a job alert or an aggregator**: a stable `id`, the publication date (`datePosted`), the DOU page (`url`) and the company page (`companyUrl`) on every row.
- **Find remote and relocation roles**: `remote` is filled on every row from the employer's own tags, and `abroad` marks the adverts DOU files under "за кордоном" (abroad).
- **Paste a search URL**: copy a page such as `jobs.dou.ua/vacancies/?city=Lviv&exp=3-5` into **Search URLs** and get exactly that list.

## Input

| Field | What it does |
|---|---|
| `searchUrls` | Pages of `jobs.dou.ua/vacancies/` with their filters: `?category=Python`, `?city=Київ`, `?exp=3-5`, `?remote`, `?relocation`, `?search=django&descr=1`, in any combination. Company pages and single adverts are not searches and are refused. Tracking parameters (`from`, `utm_*`) are ignored; an unknown parameter is reported in the log and ignored. |
| `keywords` | A title, a skill, a company, a city or a country (`django`, `relocation`). DOU searches the title and the company. |
| `searchInDescriptions` | Looks for the keywords in the whole text of the adverts. Only used when `keywords` is filled in. |
| `category` | One of the site's 59 categories (`Python`, `Java`, `QA`, `DevOps`, `Design`, `Marketing`, `HR`...), or `any`. |
| `city` | A city in Ukrainian or English (`Київ` or `Kyiv`, `Львів` or `Lviv`, `Харків`, `Дніпро`, `Одеса`...). One city per search. |
| `experience` | The site's own brackets: `0-1`, `1-3`, `3-5`, `5plus` (or `any`). Kept in the output as `experienceLevel`. |
| `remoteOnly` | Adverts the employer tags "віддалено" (remote). |
| `abroadOnly` | Adverts the employer tags "за кордоном" (abroad). |
| `salaryOnly` | Keeps the adverts that show a salary; the Actor reads more list pages to find them. |
| `maxItems` | The run stops once this many postings are saved (default 50, over all searches together). The whole board is about 5,000 adverts. |
| `onlyNew` | For scheduled runs: skips what an earlier run of the same search already delivered. |
| `includeDescriptions` | Opens each advert (one request per second) to add the full text, the exact date, the category and the English level. Off, no advert is opened and the run is much faster. |

The fields make a search of their own when you fill them in; they do not narrow a pasted URL. Leave everything empty to read the whole board.

Ready-to-copy inputs. The searches below were run on the Apify cloud on 1 December 2026 with `maxItems` at 5 or 10 and nothing else changed. Each costs the start fee of $0.0025 (one start event, 1 GB) plus $0.0012 per posting at the free-plan price.

The search the Store form is pre-filled with, cut to 5 postings: the Python category, with the full text on. It ran in 8 seconds. The 5 rows came from 3 employers (EPAM posts three of them); 3 are `hybrid` and 2 `onsite`; one shows a salary; two state an English level (`B2`, `B2+`). Cost of the 5 postings: $0.0085.

```json
{
  "searchUrls": [
    "https://jobs.dou.ua/vacancies/?category=Python"
  ],
  "maxItems": 5,
  "includeDescriptions": true
}
```

Remote adverts that show a salary, without the full text: a fast listing. All 10 test rows state a salary in US dollars, from 9 employers; 8 are `remote` and 2 `hybrid`, 2 are tagged abroad, and 4 give only one bound (`від $3500`, `до $2600`). With descriptions off, `category` and `description` stay empty. It ran in 4 seconds. Cost of the 10 postings: $0.0145.

```json
{
  "remoteOnly": true,
  "salaryOnly": true,
  "includeDescriptions": false,
  "maxItems": 10
}
```

Adverts in Lviv asking for 3 to 5 years of experience, with the full text. The 10 test rows came from 7 employers; every one lists Lviv among its places and carries `experienceLevel: "3 to 5 years"`; 7 are `hybrid`, 3 show a salary and 4 state an English level. It took 13 seconds. Cost of the 10 postings: $0.0145.

```json
{
  "city": "Lviv",
  "experience": "3-5",
  "maxItems": 10
}
```

For a daily watch (not run as such in the tests above, because "only new" keeps a memory in your account): the Python adverts, delivered and billed once.

```json
{
  "category": "Python",
  "onlyNew": true,
  "includeDescriptions": false,
  "maxItems": 500
}
```

## Three ways to use it

### 1. Apify console, no code

1. Open [the Actor page](https://apify.com/bibian/dou-ua-jobs-scraper) and click **Try for free** (a free Apify account is enough). The form is already filled with a working search.
2. Change the category, the city, the filters or paste a jobs.dou.ua search address, then click **Start**.
3. When the run finishes, open the **Output** tab, then **Export** as CSV, Excel or JSON.
4. For a daily alert, open **Schedules**, create a daily schedule for the Actor with **Only new results** ticked, and optionally add an integration that sends new results to Slack, e-mail or Google Sheets.

### 2. Apify API with JavaScript

```bash
npm install apify-client
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
node examples/run.js
```

```js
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
```

The complete file is [`examples/run.js`](examples/run.js) (ES module, Node 18 or later).

### 3. Apify API with Python

```bash
pip install apify-client
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
python examples/run.py
```

```python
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
```

The complete file is [`examples/run.py`](examples/run.py). Never put your token in the code: read it from the `APIFY_TOKEN` environment variable as above. On Windows, the file switches the console output to UTF-8, because the postings hold characters its default code page cannot print.

## Pricing

Pay per result: **$0.0012 per job posting** ($1.20 per 1,000 postings), plus a start fee of $0.0025 per GB of run memory, with no monthly subscription. These are the free-plan prices; paid Apify plans get lower ones (down to $0.00096 per posting, $0.96 per 1,000, on the highest tiers). A run that saves 100 postings costs about $0.12 plus the start fee. The Actor's default memory is 4 GB, which counts four start events ($0.01) when you start it from the console without changing it; the API examples above ask for 1 GB, one start event, because the test runs of the inputs above peaked at 76 MB. For an export of several thousand postings in one run, raise `memory`. Apify's free plan includes monthly credits, enough to try it. Prices are those the Apify API returned when this guide was written (1 December 2026); the [Store page](https://apify.com/bibian/dou-ua-jobs-scraper) is the reference.

## Limits and honest notes

- **How many adverts.** The whole board is about 5,000 adverts. Without descriptions that is about 130 requests, a couple of minutes. With descriptions each advert is one more request at one per second, so the whole board takes about an hour and a half: use **Maximum results**, a category or a city.
- **Not every advert shows a salary.** About one in five does (1 of the 5 Python rows, 3 of the 10 Lviv rows, and by construction all the rows of the salary search). The salary is never per month or per year in the data: DOU does not say, so `salaryPeriod` stays `null`.
- **IT companies hire more than developers.** DOU lists the adverts of IT companies, all roles included: marketing, HR, legal and finance roles show up (see the Lviv test rows). Use **Category** (`Python`, `QA`, `DevOps`...) to keep the technical ones.
- **No English-level filter.** Search the descriptions for a word (for example `B2`) and read the `englishLevel` column.
- **Order.** DOU puts its promoted adverts first, then the newest. The list is not strictly in date order, so a run with a date-based stop would be unsafe: **Only new results** therefore needs a long run (60 in a row) of adverts you already have before it stops reading.
- **Contact data.** The removal works on phone numbers, e-mail addresses, profile links (Telegram, LinkedIn, WhatsApp...), `@handles` and sentences that name a recruiter after words such as "Рекрутер:", "Contact:", "Пишіть". A name written in a sentence with no contact word around it cannot be told from any other name and stays. Companies are named.
- **Reading speed.** DOU's robots.txt sets no crawl delay; the Actor keeps to one request per second at most and waits out a 429 answer.
- **Blocks.** DOU is behind a protection that refuses some datacenter addresses. The Actor starts with a plain request and moves to a proxy only when the site challenges it, so you pay for a proxy only when it is needed.
- The dataset contains job postings only. No candidate or recruiter personal data is collected.
- This is an unofficial tool, not affiliated with DOU.ua. Check the rules that apply to your use of the data, for example data protection law.

## FAQ

**Does it need a login or a DOU account?** No. It reads the public pages only.

**Is the salary per month?** DOU does not say. The advert shows `$2500–3000` and nothing more, so `salaryPeriod` is `null` and `salaryText` keeps the text as shown. Some employers write "per month" in their description; the Actor does not read it into the number.

**Why are there marketing and HR adverts?** DOU lists the adverts of IT companies, all roles included. Use **Category** to keep the technical ones.

**Can I search by English level?** DOU has no English-level filter. Search the descriptions for a word (for example `B2`) and read the `englishLevel` column.

**The date has no year in the list. Is it right?** Without descriptions the Actor completes it with the most recent matching date that is not in the future. With descriptions the page gives the year.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML table or RSS, from the dataset page or through the API.

**Is it legal to scrape?** The Actor collects publicly visible adverts and keeps to one request per second at most. How you use the data is your responsibility: check the site's terms and the laws that apply to you, for example the GDPR.

**Need another site, a missing field or a new filter?** Open an issue in the Issues tab of the Actor on Apify and say what you need, with an example URL if you have one.

## Related Actors

- [eJobs.ro Scraper · Romania Jobs & Salaries](https://apify.com/bibian/ejobs-jobs-scraper): one of Romania's largest job boards.
- [Profession.hu Scraper · Hungary Jobs & Salaries](https://apify.com/bibian/profession-hu-scraper): Hungarian job postings.
- [Moj Posao Scraper · Croatia Jobs & Salaries](https://apify.com/bibian/mojposao-jobs-scraper): Croatian job postings.

## Feedback

Need another board, filter or field? Open an issue in the Issues tab of the Actor on Apify and say what you need: requests are read, and the most asked ones are built next.

The code in `examples/` is released under the MIT license (see [LICENSE](LICENSE)). The data belongs to its original publishers.
