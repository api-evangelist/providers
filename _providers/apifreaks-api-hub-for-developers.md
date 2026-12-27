---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 104
apis:
- description: Official first-party Model Context Protocol server (Apache-2.0) exposing 59 read-only tools across 13 categories — IP intelligence, WHOIS, DNS, SSL, domain, weather, currency, commodity, ZIP code, scr
  name: APIFreaks MCP Server
  slug: apifreaks-mcp-server
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Commodity APIs API from APIFreaks - API Hub for Developers — 5 operation(s) for commodity apis.
  name: APIFreaks - API Hub for Developers Commodity APIs API
  phrasing_intents:
  - id: getCommodityFluctuation
    intent: Get price changes for commodities over a date range
    question: How much has gold's price changed between two dates?
  - id: getLatestCommodityPrices
    intent: Get live commodity prices
    question: What is the current price of Brent crude oil?
  - id: getCommoditySymbols
    intent: List supported commodity symbols
    question: Which commodity symbols are supported?
  - id: getCommodityTimeSeries
    intent: Get daily OHLC data for commodities
    question: Can I get day-by-day open, high, low and close data for commodities?
  - id: getHistoricalCommodityPrices
    intent: Get OHLC prices for commodities on a date
    question: What were the open, high, low and close prices for gold on a given day?
  phrasing_ops: 5
  slug: apifreaks-api-hub-for-developers-commodity-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Currency APIs API from APIFreaks - API Hub for Developers — 10 operation(s) for currency apis.
  name: APIFreaks - API Hub for Developers Currency APIs API
  phrasing_intents:
  - id: convertLatest
    intent: Convert an amount using latest rates
    question: How do I convert dollars to euros with the current exchange rate?
  - id: getFluctuation
    intent: Get exchange rate fluctuations between dates
    question: How much has the euro changed against the dollar between two dates?
  - id: getHistoricalDataLimits
    intent: Get the earliest date historical data is available
    question: When does historical exchange rate data start for each currency?
  - id: getLatestExchangeRates
    intent: Get the latest exchange rates for a base
    question: What are the current exchange rates against the US dollar?
  - id: getSupportedCurrencies
    intent: List all supported currencies
    question: Which currencies does the currency service support?
  - id: getCurrencySymbols
    intent: List currency codes and their full names
    question: What is the full name of each currency code?
  - id: getTimeSeries
    intent: Get day-by-day exchange rates for a range
    question: How did the exchange rate move day by day over a custom date range?
  - id: convertByIp
    intent: Convert currency to a visitor's local currency
    question: How do I convert a price into the currency of a website visitor's location?
  phrasing_ops: 10
  slug: apifreaks-api-hub-for-developers-currency-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The DNS APIs API from APIFreaks - API Hub for Developers — 3 operation(s) for dns apis.
  name: APIFreaks - API Hub for Developers DNS APIs API
  phrasing_intents:
  - id: bulkDnsLookup
    intent: Look up DNS records for many hostnames at once
    question: Can I fetch A, MX and TXT records for a batch of hostnames in one request?
  - id: dnsLookup
    intent: Look up live DNS records for a hostname
    question: What A, MX and TXT records does a hostname currently have?
  - id: dnsHistoryLookup
    intent: Get historical DNS records for a hostname
    question: What has a hostname's DNS records looked like over time?
  - id: reverseDnsLookup
    intent: Reverse DNS lookup by IP or hostname
    question: Which hostnames point to a given IP address?
  phrasing_ops: 4
  slug: apifreaks-api-hub-for-developers-dns-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Domain APIs API from APIFreaks - API Hub for Developers — 3 operation(s) for domain apis.
  name: APIFreaks - API Hub for Developers Domain APIs API
  phrasing_intents:
  - id: checkBulkDomainAvailability
    intent: Check availability of many domains at once
    question: Can I check whether a whole list of domains is available in one request?
  - id: checkDomainAvailability
    intent: Check if a domain is available
    question: Is the domain I want still available for registration?
  - id: suggestDomainAvailability
    intent: Check availability and get related domain suggestions
    question: Can I get suggestions for similar domains when checking availability?
  - id: lookupSubdomains
    intent: Find subdomains related to a domain
    question: Which subdomains exist under a given domain?
  phrasing_ops: 4
  slug: apifreaks-api-hub-for-developers-domain-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Email Validation APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for email validation apis.
  name: APIFreaks - API Hub for Developers Email Validation APIs API
  phrasing_intents:
  - id: bulkCheckEmail
    intent: Validate a batch of email addresses
    question: Can I check ten email addresses for validity in one request?
  - id: checkEmail
    intent: Validate a single email address
    question: How do I check whether one email address is valid?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-email-validation-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Financial APIs API from APIFreaks - API Hub for Developers — 7 operation(s) for financial apis.
  name: APIFreaks - API Hub for Developers Financial APIs API
  phrasing_intents:
  - id: bulkVatRatesByCountry
    intent: Look up VAT rates for many countries
    question: Can I fetch VAT rates for a whole list of countries in one request?
  - id: getVatRatesByCountry
    intent: Get VAT rates for a country
    question: What is the VAT rate in Pakistan?
  - id: getSupportedCountries
    intent: List countries supported for VAT, IBAN and SWIFT
    question: Which countries does the VAT, IBAN and SWIFT API support?
  - id: validateIban
    intent: Validate an IBAN
    question: Is this IBAN structurally valid and checksum correct?
  - id: findSwiftCode
    intent: Find SWIFT codes by country, bank and city
    question: What SWIFT codes does a bank have in a given city?
  - id: lookupSwiftCode
    intent: Look up details of a SWIFT code
    question: What does a particular SWIFT code point to?
  - id: validateVatNumber
    intent: Validate an EU or UK VAT number
    question: Is this EU VAT number registered?
  - id: getVatRatesByIp
    intent: Get VAT rate from an IP address
    question: What VAT rate applies to a customer's IP address?
  phrasing_ops: 8
  slug: apifreaks-api-hub-for-developers-financial-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Flags APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for flags apis.
  name: APIFreaks - API Hub for Developers Flags APIs API
  phrasing_intents:
  - id: getFlag
    intent: Get a country or organization flag image
    question: How do I get the flag of a country as a PNG?
  - id: getSupportedFlags
    intent: List all supported flags
    question: Which country and organization flags does the flag service support?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-flags-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The General APIs API from APIFreaks - API Hub for Developers — 1 operation(s) for general apis.
  name: APIFreaks - API Hub for Developers General APIs API
  phrasing_intents:
  - id: getCreditsUsage
    intent: Get API credit balances
    question: How many API credits does my organization have left?
  phrasing_ops: 1
  slug: apifreaks-api-hub-for-developers-general-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Geocoder APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for geocoder apis.
  name: APIFreaks - API Hub for Developers Geocoder APIs API
  phrasing_intents:
  - id: forwardGeocode
    intent: Find coordinates for an address or place name
    question: How do I get latitude and longitude for a place like Wembley Stadium?
  - id: reverseGeocode
    intent: Get an address for a latitude and longitude
    question: How do I turn a latitude and longitude into a street address?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-geocoder-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The GeoDB APIs API from APIFreaks - API Hub for Developers — 8 operation(s) for geodb apis.
  name: APIFreaks - API Hub for Developers GeoDB APIs API
  phrasing_intents:
  - id: getAdminUnitDetails
    intent: Get detailed info for one admin unit
    question: What is the capital and area of a specific district in a country?
  - id: getAdminLevels
    intent: List administrative level types for a country
    question: What administrative levels exist in a given country, like state or province?
  - id: getAdminUnits
    intent: List a country's administrative units
    question: Which states, provinces and districts make up a country?
  - id: getCities
    intent: List cities in a country or region
    question: What cities are in a particular country?
  - id: getCountryDetails
    intent: Get full metadata for one country
    question: What are the capital, currency and phone code of a country?
  - id: getCountries
    intent: List countries in a region or subregion
    question: Which countries are in a given region like Europe or Asia?
  - id: getRegions
    intent: List geographical regions
    question: What geographical regions does the service support?
  - id: getSubregionsByRegion
    intent: List subregions within a region
    question: What subregions are in a particular region?
  phrasing_ops: 8
  slug: apifreaks-api-hub-for-developers-geodb-apis-api
- baseURL: https://api.apifreaks.com/v2.0
  baseurl_source: contract
  description: The IP Geolocation APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for ip geolocation apis.
  name: APIFreaks - API Hub for Developers IP Geolocation APIs API
  phrasing_intents:
  - id: bulkIpLookup
    intent: Look up geolocation for many IPs
    question: Can I geolocate a batch of IP addresses in one request?
  - id: ipLookup
    intent: Look up geolocation for one IP
    question: Where is a given IP address located?
  - id: bulkIpSecurityLookup
    intent: Get threat intelligence for many IPs at once
    question: How do I get VPN, Tor, proxy and spam scores for thousands of IPs in one request?
  - id: ipSecurityLookup
    intent: Check one IP for threat intelligence
    question: Is this IP address a known attacker or a Tor exit node?
  phrasing_ops: 4
  slug: apifreaks-api-hub-for-developers-ip-geolocation-apis-api
- baseURL: https://api.apifreaks.com/v2.0
  baseurl_source: contract
  description: The Other APIs API from APIFreaks - API Hub for Developers — 1 operation(s) for other apis.
  name: APIFreaks - API Hub for Developers Other APIs API
  phrasing_intents:
  - id: getAstronomyData
    intent: Get sunrise, sunset and moon phase for a location
    question: What time does the sun rise and set in Paris today?
  phrasing_ops: 1
  slug: apifreaks-api-hub-for-developers-other-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The PDF Operations APIs API from APIFreaks - API Hub for Developers — 7 operation(s) for pdf operations apis.
  name: APIFreaks - API Hub for Developers PDF Operations APIs API
  phrasing_intents:
  - id: deletePdfPage
    intent: Delete pages from a PDF
    question: How do I remove specific pages from a PDF?
  - id: linearizePdf
    intent: Linearize a PDF for faster web viewing
    question: How do I restructure a PDF so it loads page by page in a browser?
  - id: mergePdf
    intent: Merge several PDFs into one
    question: How do I combine multiple PDF files into a single PDF?
  - id: compressPdf
    intent: Compress a PDF to reduce its size
    question: How do I shrink a PDF's file size?
  - id: extractPdfPages
    intent: Extract pages from a PDF
    question: How do I pull specific pages out of a PDF?
  - id: rotatePdfPages
    intent: Rotate pages in a PDF
    question: How do I rotate pages in a PDF by 90 degrees?
  - id: splitPdf
    intent: Split a PDF into smaller files
    question: How do I split a PDF at certain page numbers?
  phrasing_ops: 7
  slug: apifreaks-api-hub-for-developers-pdf-operations-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The PDF Security APIs API from APIFreaks - API Hub for Developers — 4 operation(s) for pdf security apis.
  name: APIFreaks - API Hub for Developers PDF Security APIs API
  phrasing_intents:
  - id: decryptPdf
    intent: Remove all encryption from a PDF
    question: How do I strip the password and all protection from a PDF so anyone can open it?
  - id: encryptPdf
    intent: Password-protect a PDF
    question: How do I require a password to open a PDF?
  - id: restrictPdf
    intent: Restrict printing, copying or editing on a PDF
    question: How do I stop people from printing or copying a PDF?
  - id: unrestrictPdf
    intent: Remove permission restrictions but keep encryption
    question: My PDF is encrypted, how can I remove the printing and copying restrictions but keep the password?
  phrasing_ops: 4
  slug: apifreaks-api-hub-for-developers-pdf-security-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The PDF To Image APIs API from APIFreaks - API Hub for Developers — 5 operation(s) for pdf to image apis.
  name: APIFreaks - API Hub for Developers PDF To Image APIs API
  phrasing_intents:
  - id: pdfToImage
    intent: Convert a PDF to PNG images
    question: How do I turn a PDF into PNG images?
  - id: postPdfJpg
    intent: Convert a PDF to JPG images
    question: How do I convert a PDF into JPG images?
  - id: postPdfTif
    intent: Convert a PDF to TIFF images
    question: How do I convert a PDF into TIFF images?
  - id: postPdfBmp
    intent: Convert a PDF to BMP images
    question: How do I convert a PDF into BMP images?
  - id: postPdfGif
    intent: Convert a PDF to GIF images
    question: How do I convert a PDF into animated GIF images?
  phrasing_ops: 5
  slug: apifreaks-api-hub-for-developers-pdf-to-image-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The PDF Upload and Download APIs API from APIFreaks - API Hub for Developers — 3 operation(s) for pdf upload and download apis.
  name: APIFreaks - API Hub for Developers PDF Upload and Download APIs API
  phrasing_intents:
  - id: downloadResource
    intent: Download a stored PDF or ZIP
    question: How do I download a PDF file I uploaded earlier?
  - id: uploadResourceBinary
    intent: Upload a PDF in binary format
    question: How do I upload a PDF file to the server as raw bytes?
  - id: uploadResource
    intent: Upload multiple PDFs and get file IDs
    question: Can I upload several PDFs in one request and get file IDs back?
  phrasing_ops: 3
  slug: apifreaks-api-hub-for-developers-pdf-upload-and-download-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Phone Validation APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for phone validation apis.
  name: APIFreaks - API Hub for Developers Phone Validation APIs API
  phrasing_intents:
  - id: bulkValidatePhoneNumbers
    intent: Validate up to 100 phone numbers at once
    question: How do I check whether a batch of phone numbers is valid in one request?
  - id: validatePhoneNumber
    intent: Validate a single phone number
    question: How do I find out which carrier a phone number belongs to?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-phone-validation-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Scraping APIs API from APIFreaks - API Hub for Developers — 1 operation(s) for scraping apis.
  name: APIFreaks - API Hub for Developers Scraping APIs API
  phrasing_intents:
  - id: performScraping
    intent: Scrape a JavaScript-rendered page
    question: How do I scrape a dynamic page that loads content with JavaScript?
  phrasing_ops: 1
  slug: apifreaks-api-hub-for-developers-scraping-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Screenshot APIs API from APIFreaks - API Hub for Developers — 1 operation(s) for screenshot apis.
  name: APIFreaks - API Hub for Developers Screenshot APIs API
  phrasing_intents:
  - id: bulkScreenshot
    intent: Capture screenshots of many websites at once
    question: Can I capture screenshots of dozens of websites in one request?
  - id: websiteScreenshot
    intent: Capture a screenshot of a single website
    question: How do I capture a full-page screenshot of a website with Apifreaks?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-screenshot-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The SSL APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for ssl apis.
  name: APIFreaks - API Hub for Developers SSL APIs API
  phrasing_intents:
  - id: sslCertificateChainLookup
    intent: Get the full SSL certificate chain for a domain
    question: How do I see every certificate in the chain from a domain's root CA down to its own certificate?
  - id: sslCertificateLookup
    intent: Get the live SSL certificate details for a domain
    question: What is the expiry date and issuer of a domain's current SSL certificate?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-ssl-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Task Status and File Info APIs API from APIFreaks - API Hub for Developers — 4 operation(s) for task status and file info apis.
  name: APIFreaks - API Hub for Developers Task Status and File Info APIs API
  phrasing_intents:
  - id: deleteFile
    intent: Delete a PDF file
    question: How do I delete a PDF file by its file ID?
  - id: getFileStatus
    intent: Check a PDF file's status
    question: Has my PDF file been deleted yet?
  - id: getFiles
    intent: List a user's PDF files
    question: Which PDF files have I uploaded or generated?
  - id: getTaskStatus
    intent: Check a PDF processing task's status
    question: Has my PDF processing task finished?
  phrasing_ops: 4
  slug: apifreaks-api-hub-for-developers-task-status-and-file-info-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Timezone APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for timezone apis.
  name: APIFreaks - API Hub for Developers Timezone APIs API
  phrasing_intents:
  - id: convertTimezone
    intent: Convert a time between timezones
    question: How do I convert a time from one timezone to another?
  - id: getTimezone
    intent: Get the current time and timezone for a location
    question: What time is it right now in a given city?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-timezone-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The User Agent APIs API from APIFreaks - API Hub for Developers — 1 operation(s) for user agent apis.
  name: APIFreaks - API Hub for Developers User Agent APIs API
  phrasing_intents:
  - id: bulkParseUserAgent
    intent: Parse many User-Agent strings at once
    question: Can I parse up to 50,000 user agent strings in one request?
  - id: parseUserAgent
    intent: Parse one User-Agent string
    question: How do I tell which browser and OS a single User-Agent string came from?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-user-agent-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The Weather APIs API from APIFreaks - API Hub for Developers — 7 operation(s) for weather apis.
  name: APIFreaks - API Hub for Developers Weather APIs API
  phrasing_intents:
  - id: getAirQuality
    intent: Monitor air quality and forecast AQI
    question: How clean is the air in a city right now and how bad will it get over the next few days?
  - id: bulkLiveWeather
    intent: Get current weather for many locations at once
    question: Can I fetch the current weather for up to 50 cities in one request?
  - id: getLiveWeather
    intent: Get current weather for a location
    question: What is the current temperature and wind conditions in a city right now?
  - id: getFloodForecast
    intent: Get river flood risk and discharge forecasts
    question: What is the forecasted river discharge for a location over the next 16 days?
  - id: getHistoricalData
    intent: Get weather for a past date
    question: What were the daily high and low temperatures for a city on a specific past date?
  - id: getMarineWeather
    intent: Get marine weather forecasts
    question: What are the wave height and sea surface temperature forecasts for a coastal area?
  - id: getTimeSeriesData
    intent: Get historical weather across a date range
    question: Can I pull daily historical weather for a city over a 90-day period?
  - id: getWeatherForecast
    intent: Get weather forecasts up to 16 days ahead
    question: What will the weather be like in a city over the next 16 days?
  phrasing_ops: 8
  slug: apifreaks-api-hub-for-developers-weather-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The WHOIS APIs API from APIFreaks - API Hub for Developers — 5 operation(s) for whois apis.
  name: APIFreaks - API Hub for Developers WHOIS APIs API
  phrasing_intents:
  - id: asnLookup
    intent: Look up WHOIS for an autonomous system
    question: Who owns an AS number and what IP ranges does it cover?
  - id: bulkWhoisLookup
    intent: Bulk lookup WHOIS for domains
    question: Can I pull registration records for many domains in one request?
  - id: lookupDomainWhois
    intent: Look up WHOIS for a domain
    question: Who is the registrant of a domain and when does it expire?
  - id: whoisHistoryLookup
    intent: Get a domain's historical WHOIS timeline
    question: How has a domain's ownership changed over time?
  - id: reverseWhoisLookup
    intent: Find domains by owner, email or company
    question: Which domains are registered to a particular person or company?
  - id: lookupIpWhois
    intent: Look up WHOIS for an IP address
    question: Who owns an IP address and what organization is it registered to?
  phrasing_ops: 6
  slug: apifreaks-api-hub-for-developers-whois-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The ZIP Code APIs API from APIFreaks - API Hub for Developers — 6 operation(s) for zip code apis.
  name: APIFreaks - API Hub for Developers ZIP Code APIs API
  phrasing_intents:
  - id: bulkLookupZipCodes
    intent: Look up many ZIP codes at once
    question: Can I resolve up to 100 postal codes in a single request?
  - id: lookupZipCode
    intent: Look up a ZIP code
    question: What cities and states match a given ZIP code?
  - id: getZipcodeDistanceMatch
    intent: Find ZIP code pairs within a distance
    question: Which pairs of ZIP codes are within a given distance of each other?
  - id: getZipcodeDistance
    intent: Calculate distance from a ZIP code to others
    question: How far is a base ZIP code from a list of other postal codes?
  - id: searchZipByCity
    intent: Find ZIP codes for a city
    question: What ZIP codes belong to a particular city in a country?
  - id: searchZipByRegion
    intent: Find ZIP codes in a region
    question: Which ZIP codes are in a given state or province?
  - id: searchZipByRadius
    intent: Find ZIP codes within a radius
    question: Which ZIP codes are within a radius of a center point?
  phrasing_ops: 7
  slug: apifreaks-api-hub-for-developers-zip-code-apis-api
- baseURL: https://api.apifreaks.com/v1.0/
  baseurl_source: declared
  description: The PDF Template APIs API from APIFreaks - API Hub for Developers — 2 operation(s) for rendering a PDF from a template designed in the browser Template Builder. Unlike every other PDF surface these re
  name: APIFreaks - API Hub for Developers PDF Template APIs API
  phrasing_intents:
  - id: generatePdfsFromCsv
    intent: Generate many PDFs from a CSV
    question: How do I generate one PDF for each row of a CSV?
  - id: generatePdfFromTemplate
    intent: Generate one PDF from a template
    question: How do I render a single PDF from a template with my own JSON data?
  phrasing_ops: 2
  slug: apifreaks-api-hub-for-developers-pdf-template-apis-api
artifact_total: 68
asyncapis:
- description: ''
  name: Apifreaks Api Hub For Developers Pdf Webhooks
  slug: apifreaks-api-hub-for-developers-pdf-webhooks
collections:
- collection_type: open
  name: Apifreaks Api Hub For Developers Commodity APIs API
  slug: open-apifreaks-api-hub-for-developers-commodity-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Currency APIs API
  slug: open-apifreaks-api-hub-for-developers-currency-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers DNS APIs API
  slug: open-apifreaks-api-hub-for-developers-dns-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Domain APIs API
  slug: open-apifreaks-api-hub-for-developers-domain-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Email Validation APIs API
  slug: open-apifreaks-api-hub-for-developers-email-validation-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Financial APIs API
  slug: open-apifreaks-api-hub-for-developers-financial-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Flags APIs API
  slug: open-apifreaks-api-hub-for-developers-flags-apis-api
- collection_type: open
  name: Credits Usage General APIs API
  slug: open-apifreaks-api-hub-for-developers-general-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Geocoder APIs API
  slug: open-apifreaks-api-hub-for-developers-geocoder-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers GeoDB APIs API
  slug: open-apifreaks-api-hub-for-developers-geodb-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers IP Geolocation APIs API
  slug: open-apifreaks-api-hub-for-developers-ip-geolocation-apis-api
- collection_type: open
  name: Astronomy API - Location Based Astronomy Data Other APIs API
  slug: open-apifreaks-api-hub-for-developers-other-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers PDF Operations APIs API
  slug: open-apifreaks-api-hub-for-developers-pdf-operations-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers PDF Security APIs API
  slug: open-apifreaks-api-hub-for-developers-pdf-security-apis-api
- collection_type: open
  name: Convert PDF to JPG, PNG, TIFF, BMP & GIF PDF To Image APIs API
  slug: open-apifreaks-api-hub-for-developers-pdf-to-image-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers PDF Upload and Download APIs API
  slug: open-apifreaks-api-hub-for-developers-pdf-upload-and-download-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Phone Validation APIs API
  slug: open-apifreaks-api-hub-for-developers-phone-validation-apis-api
- collection_type: open
  name: Web Scraper API - JavaScript Rendering, Proxy Rotation & CAPTCHA Solving Scraping APIs API
  slug: open-apifreaks-api-hub-for-developers-scraping-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Screenshot APIs API
  slug: open-apifreaks-api-hub-for-developers-screenshot-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers SSL APIs API
  slug: open-apifreaks-api-hub-for-developers-ssl-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Task Status and File Info APIs API
  slug: open-apifreaks-api-hub-for-developers-task-status-and-file-info-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Timezone APIs API
  slug: open-apifreaks-api-hub-for-developers-timezone-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers User Agent APIs API
  slug: open-apifreaks-api-hub-for-developers-user-agent-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers Weather APIs API
  slug: open-apifreaks-api-hub-for-developers-weather-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers WHOIS APIs API
  slug: open-apifreaks-api-hub-for-developers-whois-apis-api
- collection_type: open
  name: Apifreaks Api Hub For Developers ZIP Code APIs API
  slug: open-apifreaks-api-hub-for-developers-zip-code-apis-api
common:
- group: company
  title: ''
  type: Website
  url: https://apifreaks.com
- group: other
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/capabilities/apifreaks-api-hub-for-developers-capability-edges.yml
  title: APIFreaks - API Hub for Developers Business Capability Map
  type: CapabilityMap
  url: capabilities/apifreaks-api-hub-for-developers-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/api-freaks/apifreaks-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/api-freaks/apifreaks-mcp/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/api-freaks/apifreaks-mcp/blob/main/LICENSE
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apifreaks.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://apifreaks.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apifreaks.com/api/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://apifreaks.com/docs
- group: operate
  title: ''
  type: Support
  url: https://apifreaks.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-freaks
- group: company
  title: ''
  type: Blog
  url: https://apifreaks.com/resources/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://apifreaks.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apifreaks.com/signup
- group: start
  title: ''
  type: Login
  url: https://apifreaks.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apifreaks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apifreaks.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apifreaks.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apifreaks.com/announcements
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apifreaks-official/apifreaks/overview
- group: commercial
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/plans/apifreaks-api-hub-for-developers-plans.yml
  title: ''
  type: Plans
  url: plans/apifreaks-api-hub-for-developers-plans.yml
- group: operate
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/rate-limits/apifreaks-api-hub-for-developers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apifreaks-api-hub-for-developers-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/llms/apifreaks-api-hub-for-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apifreaks-api-hub-for-developers-llms.txt
- group: build
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/packages/apifreaks-api-hub-for-developers-packages.yml
  title: ''
  type: Packages
  url: packages/apifreaks-api-hub-for-developers-packages.yml
- group: build
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/packages/apifreaks-api-hub-for-developers-packages.yml
  title: ''
  type: SDKs
  url: packages/apifreaks-api-hub-for-developers-packages.yml
- group: agent
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/mcp/apifreaks-api-hub-for-developers-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apifreaks-api-hub-for-developers-mcp.yml
- group: build
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/mcp/apifreaks-api-hub-for-developers-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apifreaks-api-hub-for-developers-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/data-model/apifreaks-api-hub-for-developers-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apifreaks-api-hub-for-developers-data-model.yml
- group: agent
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/authentication/apifreaks-api-hub-for-developers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apifreaks-api-hub-for-developers-authentication.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/conventions/apifreaks-api-hub-for-developers-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apifreaks-api-hub-for-developers-conventions.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/errors/apifreaks-api-hub-for-developers-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apifreaks-api-hub-for-developers-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/lifecycle/apifreaks-api-hub-for-developers-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apifreaks-api-hub-for-developers-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apifreaks.com/announcements
- group: operate
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/changelog/apifreaks-api-hub-for-developers-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apifreaks-api-hub-for-developers-changelog.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/conformance/apifreaks-api-hub-for-developers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apifreaks-api-hub-for-developers-conformance.yml
- group: start
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/sandbox/apifreaks-api-hub-for-developers-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apifreaks-api-hub-for-developers-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/asyncapi/apifreaks-api-hub-for-developers-pdf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apifreaks-api-hub-for-developers-pdf-webhooks.yml
- group: other
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/overlays/apifreaks-api-hub-for-developers-auth-errors-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apifreaks-api-hub-for-developers-auth-errors-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/security/apifreaks-api-hub-for-developers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apifreaks-api-hub-for-developers-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/terms/apifreaks-api-hub-for-developers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apifreaks-api-hub-for-developers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/privacy/apifreaks-api-hub-for-developers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apifreaks-api-hub-for-developers-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/deprecation/apifreaks-api-hub-for-developers-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/apifreaks-api-hub-for-developers-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/eligibility/apifreaks-api-hub-for-developers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apifreaks-api-hub-for-developers-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/ai-preferences/apifreaks-api-hub-for-developers-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apifreaks-api-hub-for-developers-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apifreaks-api-hub-for-developers/data-license/apifreaks-api-hub-for-developers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apifreaks-api-hub-for-developers-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/api-freaks/af-agent-skills
created: '2026-07-29'
description: APIFreaks is a first-party REST API hub built by JFreaks Software Solutions (Lahore, Pakistan) that ships more than 100 production endpoints behind a single API key and a single shared credit pool. The catalog spans IP geolocation and threat intelligence, WHOIS (live, historical, reverse, ASN), DNS (live, history, reverse), SSL certificate inspection, domain availability and subdomain discovery, forward and reverse geocoding, email and phone validation, VAT/IBAN/SWIFT financial validation, web scraping, website screenshots, an asynchronous PDF processing pipeline, browser-designed PDF template rendering, currency and commodity market data, ZIP code and GeoDB reference data, weather (current, forecast, historical, marine, air quality, flood), timezones, user-agent parsing and astronomy. Credits are charged only on successful 2xx responses and refunded on errors, new accounts get 10,000 free credits with no card, and the whole surface is published as 104 OpenAPI 3.1 specifications,
  68 markdown reference twins served at text/markdown for agents, and an official Apache-2.0 MCP server exposing 109 tools across 19 opt-in modules.
finops:
- has_sources: true
  method: derived
  name: APIFreaks - API Hub for Developers Finops
  primary_unit: 600k api credits / month
  service_category: ''
  slug: apifreaks-api-hub-for-developers-finops
  template: false
image: https://apifreaks.com/img/opengraph-image.jpg
layout: provider
mcp_servers:
- description: APIFreaks publishes an official, first-party, Apache-2.0 MCP server. It is a LOCAL stdio server distributed on npm as @apifreaks/mcp and launched with `npx -y @apifreaks/mcp`; there is no hosted or re
  name: APIFreaks - API Hub for Developers MCP Server
  slug: io-github-api-freaks-apifreaks-mcp
modified: '2026-09-04'
name: APIFreaks - API Hub for Developers
nav: Providers
network: true
overview: 'APIFreaks - API Hub for Developers publishes 104 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Commodity APIs API, Currency APIs API, DNS APIs API, and 25 more. Tagged areas include IP Intelligence, Geolocation, WHOIS, Domain Intelligence, and DNS.


  The APIFreaks - API Hub for Developers catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  APIFreaks - API Hub for Developers'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: APIFreaks - API Hub for Developers Plans
  plan_count: 6
  slug: apifreaks-api-hub-for-developers-plans
- name: APIFreaks - API Hub for Developers Price Estimates
  plan_count: 0
  slug: apifreaks-api-hub-for-developers-price-estimates
random_paper: 11
rate_limits:
- limit_count: 2
  name: APIFreaks - API Hub for Developers Rate Limits
  slug: apifreaks-api-hub-for-developers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: APIFreaks - API Hub for Developers API Rules
  rule_count: 73
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 17
  slug: apifreaks-api-hub-for-developers-rules
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: base
      contribution: -1.83
      facet: open_source
      score: 47.6
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.41
  coverage:
    artifact_dirs: 44
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 62.9
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 47.6
  previous_composite: 63.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 3.7
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apifreaks-api-hub-for-developers/apifreaks-api-hub-for-developers-2026-08-17T080405.png
security:
- kind: authentication
  name: APIFreaks - API Hub for Developers Authentication
  slug: apifreaks-api-hub-for-developers-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: APIFreaks - API Hub for Developers Domain Security
  slug: apifreaks-api-hub-for-developers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Run an asynchronous PDF job and collect the result
  slug: apifreaks-api-hub-for-developers-async-pdf-pipeline
  url: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/apifreaks-api-hub-for-developers-async-pdf-pipeline.md
- name: Validate a list of emails and phone numbers
  slug: apifreaks-api-hub-for-developers-contact-data-validation
  url: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/apifreaks-api-hub-for-developers-contact-data-validation.md
- name: Run domain due diligence — WHOIS, DNS, SSL and subdomains
  slug: apifreaks-api-hub-for-developers-domain-due-diligence
  url: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/apifreaks-api-hub-for-developers-domain-due-diligence.md
- name: Enrich an IP address with location and threat signal
  slug: apifreaks-api-hub-for-developers-ip-enrichment
  url: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/apifreaks-api-hub-for-developers-ip-enrichment.md
- name: Render a PDF from an APIFreaks template
  slug: apifreaks-api-hub-for-developers-pdf-template-render
  url: https://artifacts.apis.io/apifreaks-api-hub-for-developers/skills/apifreaks-api-hub-for-developers-pdf-template-render.md
slug: apifreaks-api-hub-for-developers
tags:
- IP Intelligence
- Geolocation
- WHOIS
- Domain Intelligence
- DNS
- Geocoding
- Email Verification
- Phone Validation
- SSL
- Web Scraping
- Screenshots
- PDF Processing
- Currency
- Foreign Exchange
- Commodities
- financial validation
- ZIP Codes
- Weather
- Timezone
- GeoDB
- User-Agent Parsing
- Astronomy
- Developer Tools
- MCP
- OCR
website: https://apifreaks.com
---
