# Pennsylvania Attorneys Scraper API

Scrape Pennsylvania Attorneys with a JSON API. This repo has working Python examples for DataGuru's Pennsylvania Attorneys scraper API: Pennsylvania Attorneys.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.001 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Pennsylvania Attorneys APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Pennsylvania Attorneys](#pennsylvania-attorneys) | Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county, ZIP or status. Returns admission date, registration status, employer, address, phone, disciplinary district and whether public discipline exists. Refreshed weekly from the Disciplinary Board's attorney register. | $0.001 | [https://dataguru.cc/apis/pennsylvania-attorneys/](https://dataguru.cc/apis/pennsylvania-attorneys/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api.git
cd pennsylvania-attorneys-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py pennsylvania-attorneys
```

## Examples

Every example covers all 1 Pennsylvania Attorneys API. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O pennsylvania-attorneys.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Pennsylvania Attorneys

Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county, ZIP or status. Returns admission date, registration status, employer, address, phone, disciplinary district and whether public discipline exists. Refreshed weekly from the Disciplinary Board's attorney register.

- Endpoint: `GET https://api.dataguru.cc/api/v1/pennsylvania/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/pennsylvania-attorneys/
- Documentation: https://dataguru.cc/documentation/pennsylvania-attorneys/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `admission_year` | integer | no | Year admitted in Pennsylvania, e.g. 2015. |
| `bar_number` | string | no | Pennsylvania attorney ID, e.g. 77706. |
| `city` | string | no | City of the address on file, e.g. Philadelphia. |
| `county` | string | no | County of the address on file, e.g. Allegheny. |
| `firm` | string | no | Part of the employer or firm name, e.g. Dechert. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, employer, city and county. |
| `state` | string | no | Two-letter state of the address on file, e.g. PA or NJ. |
| `status` | string | no | Registration status, e.g. Active, Inactive, Retired, Administrative Suspension. |
| `zip` | string | no | ZIP code or its beginning, e.g. 191. |

**Response fields:** See the schema below.

```bash
curl "https://api.dataguru.cc/api/v1/pennsylvania/attorneys?city=Philadelphia&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "results": [
    {
      "name": {
        "suffix": "Jr.",
        "full_name": "John Edward Shields, Jr.",
        "last_name": "Shields",
        "first_name": "John",
        "middle_name": "Edward"
      },
      "source": {
        "url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney",
        "name": "The Disciplinary Board of the Supreme Court of Pennsylvania"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": null,
        "phone": "+1 555-0100",
        "mobile": null,
        "address": {
          "zip": "06492",
          "city": "Wallingford",
          "full": "The Law Office of John E. Shields, Jr. Esq. LLC, 36 POMEROY AVE, Wallingford, CT 06492",
          "state": "CT",
          "county": "Out of State",
          "country": "United States",
          "country_code": "US",
          "organization": "The Law Office of John E. Shields, Jr. Esq. LLC",
          "street_lines": [
            "36 POMEROY AVE"
          ]
        },
        "website": null,
        "other_phone": "+1 555-0100"
      },
      "license": {
        "status": "Active",
        "is_active": true,
        "admission_date": "1985-11-22",
        "admission_year": 1985
      },
      "bar_number": "45393",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney/attorney-detail/45393",
      "jurisdiction": "PA",
      "disciplinary_district": "Out of State",
      "has_public_discipline": false,
      "professional_liability_insurance": "I do not maintain professional liability insurance pursuant to the provisions of Rule of Professional Conduct 1.4(c), but I do have private clients and/or potential exposure to malpractice actions. I am aware of my obligation to notify clients under Rule of Professional Conduct 1.4(c)."
    },
    {
      "name": {
        "suffix": "III",
        "full_name": "Allan Jacob Aigeldinger, III",
        "last_name": "Aigeldinger",
        "first_name": "Allan",
        "middle_name": "Jacob"
      },
      "source": {
        "url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney",
        "name": "The Disciplinary Board of the Supreme Court of Pennsylvania"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": null,
        "phone": "+1 555-0100",
        "mobile": null,
        "address": {
          "zip": "19103-3149",
          "city": "Philadelphia",
          "full": "Law Offices of Craig A. Altman, PC, 19 S 21ST STREET, Philadelphia, PA 19103-3149",
          "state": "PA",
          "county": "Philadelphia",
          "country": "United States",
          "country_code": "US",
          "organization": "Law Offices of Craig A. Altman, PC",
          "street_lines": [
            "19 S 21ST STREET"
          ]
        },
        "website": null,
        "other_phone": null
      },
      "license": {
        "status": "Active",
        "is_active": true,
        "admission_date": "1994-11-21",
        "admission_year": 1994
      },
      "bar_number": "72739",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney/attorney-detail/72739",
      "jurisdiction": "PA",
      "disciplinary_district": "District 1",
      "has_public_discipline": false,
      "professional_liability_insurance": "I maintain, either individually or through my firm, professional liability insurance of at least $100,000 per occurrence and $300,000 in the aggregate per year as set forth in Rule of Professional Conduct 1.4(c)."
    }
  ],
  "count": 135326,
  "page": 1,
  "page_size": 2,
  "total_pages": 67663,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Pennsylvania Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
