---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: gadgethumans-com Agentic Access
  operation_count: 122
  slug: gadgethumans-com-agentic-access
  summary_line: 122 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Air Quality API from gadgethumans-com — 1 operation(s) for air quality.
  name: gadgethumans-com Air Quality API
  phrasing_intents:
  - id: getAirQuality
    intent: Check live air quality for a city
    question: What is the current AQI and pollutant levels in a city?
  phrasing_ops: 1
  slug: gadgethumans-com-air-quality-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Analyze Url API from gadgethumans-com — 1 operation(s) for analyze url.
  name: gadgethumans-com Analyze Url API
  phrasing_intents:
  - id: getAnalyzeUrl
    intent: Analyze a URL for metadata, text and links
    question: Can I get a page's metadata, headings and links without paying for a full read?
  phrasing_ops: 1
  slug: gadgethumans-com-analyze-url-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Betting Odds API from gadgethumans-com — 1 operation(s) for betting odds.
  name: gadgethumans-com Betting Odds API
  phrasing_intents:
  - id: getBettingOdds
    intent: Get market-implied odds for an event
    question: What are the implied odds for a match or political event?
  phrasing_ops: 1
  slug: gadgethumans-com-betting-odds-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Compare API from gadgethumans-com — 1 operation(s) for compare.
  name: gadgethumans-com Compare API
  phrasing_intents:
  - id: getCompare
    intent: Compare items side by side on supplied facts
    question: How do I compare two products side by side on the facts I provide?
  phrasing_ops: 1
  slug: gadgethumans-com-compare-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Contacts API from gadgethumans-com — 1 operation(s) for contacts.
  name: gadgethumans-com Contacts API
  phrasing_intents:
  - id: getContacts
    intent: Extract emails, phones and social handles from text
    question: How do I pull email addresses and phone numbers out of a long text?
  phrasing_ops: 1
  slug: gadgethumans-com-contacts-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Content Generation API from gadgethumans-com — 1 operation(s) for content generation.
  name: gadgethumans-com Content Generation API
  phrasing_intents:
  - id: generateLoremIpsum
    intent: Generate placeholder text for designs
    question: How do I fill a mockup with placeholder text?
  phrasing_ops: 1
  slug: gadgethumans-com-content-generation-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Crawl API from gadgethumans-com — 1 operation(s) for crawl.
  name: gadgethumans-com Crawl API
  phrasing_intents:
  - id: getCrawl
    intent: Crawl a site's links and extract text
    question: How do I extract readable text from a website by following its links?
  phrasing_ops: 1
  slug: gadgethumans-com-crawl-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Credits API from gadgethumans-com — 4 operation(s) for credits.
  name: gadgethumans-com Credits API
  phrasing_intents:
  - id: getCreditsBuyMicro
    intent: Buy 100 prepaid credits
    question: How do I buy 100 prepaid credits for $1?
  - id: getCreditsBuyStarter
    intent: Buy a starter pack of credits
    question: How do I buy 500 credits for $5?
  - id: getCreditsBuyPro
    intent: Buy a pro pack of credits
    question: How do I buy 2,750 credits for $25?
  - id: getCreditsBuyDesk
    intent: Buy a desk pack of credits
    question: How do I buy 12,000 credits for $100?
  phrasing_ops: 4
  slug: gadgethumans-com-credits-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Crypto API from gadgethumans-com — 1 operation(s) for crypto.
  name: gadgethumans-com Crypto API
  phrasing_intents:
  - id: getCrypto
    intent: Get live crypto prices
    question: What is the current price and 24-hour change for Bitcoin?
  phrasing_ops: 1
  slug: gadgethumans-com-crypto-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Cso Ireland API from gadgethumans-com — 1 operation(s) for cso ireland.
  name: gadgethumans-com Cso Ireland API
  phrasing_intents:
  - id: getCsoIreland
    intent: Get latest Irish official statistics
    question: What is the latest inflation rate from the Central Statistics Office?
  phrasing_ops: 1
  slug: gadgethumans-com-cso-ireland-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Cso Statistics API from gadgethumans-com — 1 operation(s) for cso statistics.
  name: gadgethumans-com Cso Statistics API
  phrasing_intents:
  - id: getCsoStatistics
    intent: Get latest Irish official statistics for a table
    question: What are the latest values for an Irish CSO table?
  phrasing_ops: 1
  slug: gadgethumans-com-cso-statistics-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: UUID and content generation APIs
  name: gadgethumans-com Data Generation API
  phrasing_intents:
  - id: generateUuid
    intent: Generate random UUID v4 identifiers
    question: Can I generate a batch of random UUIDs in one call?
  phrasing_ops: 1
  slug: gadgethumans-com-data-generation-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: Base64, JSON, color, and timestamp conversion APIs
  name: gadgethumans-com Data Transformation API
  phrasing_intents:
  - id: encodeBase64
    intent: Encode or decode text as Base64
    question: How do I turn plain text into Base64 for a URL?
  phrasing_ops: 1
  slug: gadgethumans-com-data-transformation-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Date/Time API from gadgethumans-com — 1 operation(s) for date/time.
  name: gadgethumans-com Date/Time API
  phrasing_intents:
  - id: convertTimestamp
    intent: Convert a timestamp between formats
    question: How do I turn a Unix timestamp into an ISO date?
  phrasing_ops: 1
  slug: gadgethumans-com-date-time-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: Color and image-related APIs
  name: gadgethumans-com Design API
  phrasing_intents:
  - id: convertColor
    intent: Convert colors between hex and RGB
    question: 'How do I turn a hex color like #FF0000 into RGB for CSS?'
  phrasing_ops: 1
  slug: gadgethumans-com-design-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: JSON processing and developer utility APIs
  name: gadgethumans-com Development Tools API
  phrasing_intents:
  - id: processJson
    intent: Format, validate or minify JSON
    question: How do I pretty-print a JSON string with indentation?
  phrasing_ops: 1
  slug: gadgethumans-com-development-tools-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Distance API from gadgethumans-com — 1 operation(s) for distance.
  name: gadgethumans-com Distance API
  phrasing_intents:
  - id: getDistance
    intent: Calculate the distance between two places
    question: How far is it from one place to another?
  phrasing_ops: 1
  slug: gadgethumans-com-distance-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Dns API from gadgethumans-com — 1 operation(s) for dns.
  name: gadgethumans-com Dns API
  phrasing_intents:
  - id: getDns
    intent: Look up DNS records for a domain
    question: How do I check the A, MX or TXT records for a domain?
  phrasing_ops: 1
  slug: gadgethumans-com-dns-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: Email verification APIs
  name: gadgethumans-com Email API
  phrasing_intents:
  - id: verifyEmail
    intent: Check if an email is valid and deliverable
    question: Is this email address valid and can it actually receive mail?
  phrasing_ops: 1
  slug: gadgethumans-com-email-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Email Verify API from gadgethumans-com — 1 operation(s) for email verify.
  name: gadgethumans-com Email Verify API
  phrasing_intents:
  - id: getEmailVerify
    intent: Check an email address for deliverability
    question: Is this email address valid and likely to receive mail?
  phrasing_ops: 1
  slug: gadgethumans-com-email-verify-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Eu Vat API from gadgethumans-com — 1 operation(s) for eu vat.
  name: gadgethumans-com Eu Vat API
  phrasing_intents:
  - id: getEuVat
    intent: Check an EU VAT number
    question: Is this EU VAT number valid?
  phrasing_ops: 1
  slug: gadgethumans-com-eu-vat-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Forecast API from gadgethumans-com — 1 operation(s) for forecast.
  name: gadgethumans-com Forecast API
  phrasing_intents:
  - id: getForecast
    intent: Get a multi-day forecast for a city
    question: What will the weather be like in Paris over the next week?
  phrasing_ops: 1
  slug: gadgethumans-com-forecast-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Fx API from gadgethumans-com — 1 operation(s) for fx.
  name: gadgethumans-com Fx API
  phrasing_intents:
  - id: getFx
    intent: Get the live exchange rate between two currencies
    question: What is the live exchange rate from EUR to USD?
  phrasing_ops: 1
  slug: gadgethumans-com-fx-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Geocode API from gadgethumans-com — 1 operation(s) for geocode.
  name: gadgethumans-com Geocode API
  phrasing_intents:
  - id: getGeocode
    intent: Geocode an address to coordinates
    question: How do I turn an address into latitude and longitude?
  phrasing_ops: 1
  slug: gadgethumans-com-geocode-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Holidays API from gadgethumans-com — 1 operation(s) for holidays.
  name: gadgethumans-com Holidays API
  phrasing_intents:
  - id: getHolidays
    intent: List public holidays for a country
    question: Which public holidays fall in Ireland this year?
  phrasing_ops: 1
  slug: gadgethumans-com-holidays-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Honeypot API from gadgethumans-com — 1 operation(s) for honeypot.
  name: gadgethumans-com Honeypot API
  phrasing_intents:
  - id: getHoneypot
    intent: Check a Base token for honeypot behaviour
    question: Is this Base token a honeypot?
  phrasing_ops: 1
  slug: gadgethumans-com-honeypot-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ie Rail API from gadgethumans-com — 1 operation(s) for ie rail.
  name: gadgethumans-com Ie Rail API
  phrasing_intents:
  - id: getIeRail
    intent: Get live Irish Rail departures for a station
    question: What is the next train leaving Dublin Connolly?
  phrasing_ops: 1
  slug: gadgethumans-com-ie-rail-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ie Stats API from gadgethumans-com — 1 operation(s) for ie stats.
  name: gadgethumans-com Ie Stats API
  phrasing_intents:
  - id: getIeStats
    intent: Get latest Irish official statistics
    question: How do I get the latest unemployment or house price figures from the Central Statistics Office?
  phrasing_ops: 1
  slug: gadgethumans-com-ie-stats-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ie Weather API from gadgethumans-com — 1 operation(s) for ie weather.
  name: gadgethumans-com Ie Weather API
  phrasing_intents:
  - id: getIeWeather
    intent: Get live weather for an Irish station
    question: What is the current temperature and wind at Shannon Airport?
  phrasing_ops: 1
  slug: gadgethumans-com-ie-weather-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Image Generation API from gadgethumans-com — 1 operation(s) for image generation.
  name: gadgethumans-com Image Generation API
  phrasing_intents:
  - id: generateQrCode
    intent: Generate a QR code from text
    question: How do I turn a URL into a scannable QR code?
  phrasing_ops: 1
  slug: gadgethumans-com-image-generation-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ireland Population API from gadgethumans-com — 1 operation(s) for ireland population.
  name: gadgethumans-com Ireland Population API
  phrasing_intents:
  - id: getIrelandPopulation
    intent: Get Ireland's population and demographics
    question: What is Ireland's population and how has it changed over time?
  phrasing_ops: 1
  slug: gadgethumans-com-ireland-population-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ireland Rail API from gadgethumans-com — 1 operation(s) for ireland rail.
  name: gadgethumans-com Ireland Rail API
  phrasing_intents:
  - id: getIrelandRail
    intent: Get live Irish Rail departures and arrivals
    question: What is leaving and arriving at a Dublin station right now?
  phrasing_ops: 1
  slug: gadgethumans-com-ireland-rail-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ireland Statistics API from gadgethumans-com — 1 operation(s) for ireland statistics.
  name: gadgethumans-com Ireland Statistics API
  phrasing_intents:
  - id: getIrelandStatistics
    intent: Get Irish inflation, jobs and house prices
    question: What is the latest CPI and unemployment in Ireland?
  phrasing_ops: 1
  slug: gadgethumans-com-ireland-statistics-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Ireland Weather API from gadgethumans-com — 1 operation(s) for ireland weather.
  name: gadgethumans-com Ireland Weather API
  phrasing_intents:
  - id: getIrelandWeather
    intent: Get live weather for an Irish station
    question: What is the current temperature and wind at Shannon?
  phrasing_ops: 1
  slug: gadgethumans-com-ireland-weather-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Irish Rail API from gadgethumans-com — 1 operation(s) for irish rail.
  name: gadgethumans-com Irish Rail API
  phrasing_intents:
  - id: getIrishRail
    intent: Get live Irish Rail departures and delays
    question: What is the next train out of Dublin Connolly right now?
  phrasing_ops: 1
  slug: gadgethumans-com-irish-rail-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Irish Statistics API from gadgethumans-com — 1 operation(s) for irish statistics.
  name: gadgethumans-com Irish Statistics API
  phrasing_intents:
  - id: getIrishStatistics
    intent: Get latest Irish official statistics
    question: What are the latest values for an Irish CSO table?
  phrasing_ops: 1
  slug: gadgethumans-com-irish-statistics-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Irish Weather API from gadgethumans-com — 1 operation(s) for irish weather.
  name: gadgethumans-com Irish Weather API
  phrasing_intents:
  - id: getIrishWeather
    intent: Get live weather for an Irish station
    question: What is the current temperature and wind at a Met Eireann weather station?
  phrasing_ops: 1
  slug: gadgethumans-com-irish-weather-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Json API from gadgethumans-com — 1 operation(s) for json.
  name: gadgethumans-com JSON API
  phrasing_intents:
  - id: getJson
    intent: Validate, format or minify JSON
    question: How do I validate a JSON document and get line numbers for errors?
  phrasing_ops: 1
  slug: gadgethumans-com-json-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Memory API from gadgethumans-com — 1 operation(s) for memory.
  name: gadgethumans-com Memory API
  phrasing_intents:
  - id: getMemory
    intent: Read or write a paying wallet's memory key
    question: How do I store a key-value pair in my paying wallet's memory?
  phrasing_ops: 1
  slug: gadgethumans-com-memory-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Met Eireann API from gadgethumans-com — 1 operation(s) for met eireann.
  name: gadgethumans-com Met Eireann API
  phrasing_intents:
  - id: getMetEireann
    intent: Get live weather observations for an Irish station
    question: What is the current temperature and wind at Dublin Airport?
  phrasing_ops: 1
  slug: gadgethumans-com-met-eireann-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Metadata API from gadgethumans-com — 1 operation(s) for metadata.
  name: gadgethumans-com Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get a page's title and social card metadata
    question: What title and description does a link preview show for a given URL?
  phrasing_ops: 1
  slug: gadgethumans-com-metadata-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: Health check and monitoring APIs
  name: gadgethumans-com Monitoring API
  phrasing_intents:
  - id: healthCheck
    intent: Check the health of all API Hub endpoints
    question: Are all the API Hub endpoints up and responding?
  phrasing_ops: 1
  slug: gadgethumans-com-monitoring-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: IP geolocation APIs
  name: gadgethumans-com Network API
  phrasing_intents:
  - id: geolocateIp
    intent: Geolocate an IP address
    question: What city, country and ISP is an IP address located in?
  phrasing_ops: 1
  slug: gadgethumans-com-network-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Og API from gadgethumans-com — 1 operation(s) for og.
  name: gadgethumans-com Og API
  phrasing_intents:
  - id: getOg
    intent: Preview a link's OpenGraph and Twitter card tags
    question: How do I get OpenGraph and Twitter card tags for a link?
  phrasing_ops: 1
  slug: gadgethumans-com-og-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Polymarket Odds API from gadgethumans-com — 1 operation(s) for polymarket odds.
  name: gadgethumans-com Polymarket Odds API
  phrasing_intents:
  - id: getPolymarketOdds
    intent: Get live Polymarket odds and implied probability
    question: What are the live odds and implied probability for a Fed rate decision?
  phrasing_ops: 1
  slug: gadgethumans-com-polymarket-odds-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Prediction Market API from gadgethumans-com — 1 operation(s) for prediction market.
  name: gadgethumans-com Prediction Market API
  phrasing_intents:
  - id: getPredictionMarket
    intent: Get prediction-market odds for an event
    question: What are the live odds on a specific event in the prediction market?
  phrasing_ops: 1
  slug: gadgethumans-com-prediction-market-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Prediction Odds API from gadgethumans-com — 1 operation(s) for prediction odds.
  name: gadgethumans-com Prediction Odds API
  phrasing_intents:
  - id: getPredictionOdds
    intent: Get prediction-market odds for an event
    question: What are the live prediction-market odds for the Fed rate decision?
  phrasing_ops: 1
  slug: gadgethumans-com-prediction-odds-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Prediction Scan API from gadgethumans-com — 1 operation(s) for prediction scan.
  name: gadgethumans-com Prediction Scan API
  phrasing_intents:
  - id: getPredictionScan
    intent: Browse the prediction-market board
    question: Which prediction markets are moving fastest right now?
  phrasing_ops: 1
  slug: gadgethumans-com-prediction-scan-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Qr API from gadgethumans-com — 1 operation(s) for qr.
  name: gadgethumans-com Qr API
  phrasing_intents:
  - id: getQr
    intent: Generate a QR code image
    question: How do I turn a URL into a scannable QR code?
  phrasing_ops: 1
  slug: gadgethumans-com-qr-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Read API from gadgethumans-com — 1 operation(s) for read.
  name: gadgethumans-com Read API
  phrasing_intents:
  - id: getRead
    intent: Read a web page or PDF as markdown
    question: How do I turn a web page into clean markdown for an LLM?
  phrasing_ops: 1
  slug: gadgethumans-com-read-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Research API from gadgethumans-com — 1 operation(s) for research.
  name: gadgethumans-com Research API
  phrasing_intents:
  - id: getResearch
    intent: Research a topic across sources
    question: How do I get a cited summary of a topic from multiple sources?
  phrasing_ops: 1
  slug: gadgethumans-com-research-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Reverse Geocode API from gadgethumans-com — 1 operation(s) for reverse geocode.
  name: gadgethumans-com Reverse Geocode API
  phrasing_intents:
  - id: getReverseGeocode
    intent: Convert coordinates into an address
    question: How do I get the address and city for a latitude and longitude?
  phrasing_ops: 1
  slug: gadgethumans-com-reverse-geocode-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Rewrite API from gadgethumans-com — 1 operation(s) for rewrite.
  name: gadgethumans-com Rewrite API
  phrasing_intents:
  - id: getRewrite
    intent: Rewrite text while keeping its meaning
    question: How do I rephrase a sentence so it sounds more professional but keeps the same meaning?
  phrasing_ops: 1
  slug: gadgethumans-com-rewrite-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Rss API from gadgethumans-com — 1 operation(s) for rss.
  name: gadgethumans-com Rss API
  phrasing_intents:
  - id: getRss
    intent: Parse an RSS, Atom or JSON feed
    question: How do I turn an RSS feed into clean structured entries?
  phrasing_ops: 1
  slug: gadgethumans-com-rss-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Rug Check API from gadgethumans-com — 1 operation(s) for rug check.
  name: gadgethumans-com Rug Check API
  phrasing_intents:
  - id: getRugCheck
    intent: Check a Base token for rug risks
    question: Is this Base token contract able to mint more supply?
  phrasing_ops: 1
  slug: gadgethumans-com-rug-check-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Scrape API from gadgethumans-com — 1 operation(s) for scrape.
  name: gadgethumans-com Scrape API
  phrasing_intents:
  - id: getScrape
    intent: Scrape a public page into readable text
    question: How do I turn a public article page into clean text?
  phrasing_ops: 1
  slug: gadgethumans-com-scrape-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Search API from gadgethumans-com — 1 operation(s) for search.
  name: gadgethumans-com Search API
  phrasing_intents:
  - id: getSearch
    intent: Search the live web for current facts and prices
    question: How do I find the latest price of a gadget on the web?
  phrasing_ops: 1
  slug: gadgethumans-com-search-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: Password and hashing security APIs
  name: gadgethumans-com Security API
  phrasing_intents:
  - id: generatePassword
    intent: Generate secure passwords
    question: How do I generate a strong random password?
  - id: hashText
    intent: Generate a cryptographic hash of text
    question: How do I hash a password or text string?
  phrasing_ops: 2
  slug: gadgethumans-com-security-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Swish API from gadgethumans-com — 1 operation(s) for swish.
  name: gadgethumans-com Swish API
  phrasing_intents:
  - id: postSwishV1ChatCompletions
    intent: Run a chat completion over Swish
    question: How do I send a chat completion through Swish?
  phrasing_ops: 1
  slug: gadgethumans-com-swish-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Token Safety API from gadgethumans-com — 1 operation(s) for token safety.
  name: gadgethumans-com Token Safety API
  phrasing_intents:
  - id: getTokenSafety
    intent: Score a Base token for safety and taxes
    question: Is this Base token a honeypot or does it have high taxes?
  phrasing_ops: 1
  slug: gadgethumans-com-token-safety-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Token Verdict API from gadgethumans-com — 1 operation(s) for token verdict.
  name: gadgethumans-com Token Verdict API
  phrasing_intents:
  - id: getTokenVerdict
    intent: Score a Base token's risk before trading
    question: Is this Base token a honeypot or a scam?
  phrasing_ops: 1
  slug: gadgethumans-com-token-verdict-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Uuid API from gadgethumans-com — 1 operation(s) for uuid.
  name: gadgethumans-com Uuid API
  phrasing_intents:
  - id: getUuid
    intent: Generate random UUID v4 identifiers
    question: Can I get a batch of fresh random UUIDs in one call?
  phrasing_ops: 1
  slug: gadgethumans-com-uuid-api
- baseURL: https://api.gadgethumans.com
  baseurl_source: declared
  description: The Weather API from gadgethumans-com — 1 operation(s) for weather.
  name: gadgethumans-com Weather API
  phrasing_intents:
  - id: getWeather
    intent: Get current weather and forecast for a city
    question: What is the current temperature and wind in Paris?
  phrasing_ops: 1
  slug: gadgethumans-com-weather-api
artifact_total: 72
common:
- group: other
  href: https://artifacts.apis.io/gadgethumans-com/capabilities/gadgethumans-com-capability-edges.yml
  title: gadgethumans-com Business Capability Map
  type: CapabilityMap
  url: capabilities/gadgethumans-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gadgethumans-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gadgethumans-com/agentic-access/gadgethumans-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gadgethumans-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gadgethumans-com/rate-limits/gadgethumans-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gadgethumans-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gadgethumans-com/plans/gadgethumans-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gadgethumans-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gadgethumans-com/rules/gadgethumans-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gadgethumans-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gadgethumans-com/vocabulary/gadgethumans-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gadgethumans-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/security/gadgethumans-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gadgethumans-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gadgethumans-com/errors/gadgethumans-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gadgethumans-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gadgethumans-com/conformance/gadgethumans-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gadgethumans-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gadgethumans-com/llms/gadgethumans-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gadgethumans-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gadgethumans-com/a2a/gadgethumans-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gadgethumans-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gadgethumans-com/mcp/gadgethumans-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gadgethumans-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/well-known/gadgethumans-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gadgethumans-com-security.txt
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/well-known/gadgethumans-com-gadgethumans-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gadgethumans-com-gadgethumans-security.txt
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/well-known/gadgethumans-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gadgethumans-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/gadgethumans-com/well-known/gadgethumans-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gadgethumans-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gadgethumans-com/hosts/gadgethumans-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gadgethumans-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gadgethumans-com/vendors/gadgethumans-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gadgethumans-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/gadgethumans-com/packages/gadgethumans-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gadgethumans-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gadgethumans-com/packages/gadgethumans-com-packages.yml
  title: ''
  type: Packages
  url: packages/gadgethumans-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/security/gadgethumans-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gadgethumans-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gadgethumans-com/security/gadgethumans-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gadgethumans-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gadgethumans.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.gadgethumans.com/api-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gadgethumans.com/api-hub/
- group: docs
  title: ''
  type: APIReference
  url: https://api.gadgethumans.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gadgethumans.com/api-hub/
- group: operate
  title: ''
  type: Support
  url: https://www.gadgethumans.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.gadgethumans.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gadgethumans.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.gadgethumans.com/account/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gadgethumans.com/privacy/
- group: other
  href: https://artifacts.apis.io/gadgethumans-com/privacy/gadgethumans-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gadgethumans-com-privacy-policy.yml
created: '2026-10-30'
description: GadgetHumans provides a suite of free developer APIs for QR codes, passwords, UUIDs, hashing, Base64 encoding/decoding, lorem ipsum generation, JSON prettify, color conversion, and more. Targeted at remote workers and developers, these APIs are hosted at api.gadgethumans.com with simple pricing and comprehensive documentation.
finops:
- has_sources: true
  method: derived
  name: gadgethumans-com Finops
  primary_unit: subscription
  service_category: ''
  slug: gadgethumans-com-finops
  template: false
image: https://www.gadgethumans.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.gadgethumans.com.
  name: gadgethumans-com MCP Server
  slug: gadgethumans-com-mcp-yml
modified: '2026-10-30'
name: gadgethumans-com
nav: Providers
network: true
overview: 'gadgethumans-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Air Quality API, Analyze Url API, Betting Odds API, and 60 more. Tagged areas include AI Tools, Remote Work, Developer APIs, Utilities, and OpenAPI.


  The gadgethumans-com catalog on APIs.io includes 1 Spectral governance ruleset.


  gadgethumans-com''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: gadgethumans-com Plans Pricing
  plan_count: 3
  slug: gadgethumans-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: gadgethumans-com Rate Limits
  slug: gadgethumans-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: gadgethumans-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: gadgethumans-com-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.2
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 53.4
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gadgethumans-com/gadgethumans-com-2026-11-03T132446.png
security:
- kind: authentication
  name: gadgethumans-com Authentication
  slug: gadgethumans-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: gadgethumans-com Domain Security
  slug: gadgethumans-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: gadgethumans-com Vulnerability Disclosure
  slug: gadgethumans-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gadgethumans-com
tags:
- AI Tools
- Remote Work
- Developer APIs
- Utilities
- OpenAPI
website: https://www.gadgethumans.com/
---
