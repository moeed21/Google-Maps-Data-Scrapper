# MapLeads

Search Google Maps for businesses by niche and location, export them to a CSV, and have an AI chatbot draft a personalized cold email for each lead.

## What it does

- Takes a niche and a location, for example "dentists" in "Manchester"
- Uses Selenium to collect business details from Google Maps
- Exports the results to a structured CSV file
- Uses an AI-powered chatbot to write a personalized cold email for each lead

<!-- List the exact business details you collect here, for example name, phone and website -->

## Tech stack

| Area | Technologies |
| --- | --- |
| Language | Python, |
| Browser automation and scraping | Selenium |
| Data handling and CSV export | Pandas |
| Frontend | HTML, CSS, JavaScript (React) |
| AI | Chatbot for generating cold emails |

## Getting started

```bash
git clone https://github.com/YOUR-USERNAME/mapleads.git
cd mapleads
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python YOUR-ENTRY-FILE.py
```

Selenium needs a supported web browser installed on your machine.

<!-- Add any API keys or environment variables the email chatbot needs here -->

## Responsible use

Scraping Google Maps may go against Google's terms of service, and cold emailing is regulated in many countries. Check the rules that apply to you before using this tool, and only contact people you are allowed to contact.

## Built by

[Abdul Moeed](https://www.linkedin.com/in/abdul-moeed21)
