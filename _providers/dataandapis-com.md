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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Data and APIs Agentic Access
  operation_count: 578
  slug: dataandapis-com-agentic-access
  summary_line: 578 operations · 12 acting
api_count: 134
apis:
- baseURL: https://api-air-quality.dataandapis.com
  baseurl_source: declared
  description: Latest air-quality readings — PM2.5, PM10, ozone, NO2, SO2, CO and more — from the nearest government and research-grade monitoring station to any coordinates, with a computed US EPA AQI (value, categ
  name: Air Quality API
  slug: air-quality
- baseURL: https://api-aircraft.dataandapis.com
  baseurl_source: declared
  description: 'Aircraft type catalog built from official aviation data: 7,200+ ICAO Doc 8643 type designators (every aircraft type provided with air traffic service) — designator, manufacturer, model, description co'
  name: Aircraft API
  slug: aircraft
- baseURL: https://api-airports.dataandapis.com
  baseurl_source: declared
  description: Look up airports worldwide by IATA or ICAO code, search by name, city, country, or type, and find airports near any coordinate (sorted by distance). 85,000+ airports, heliports, seaplane bases and air
  name: Airports API
  slug: airports
- baseURL: https://api-animals.dataandapis.com
  baseurl_source: declared
  description: Detailed reference data for 2,800+ animal species — full taxonomy (kingdom, phylum, class, order, family, genus, scientific name), diet, activity pattern, lifespan, weight, top speed, IUCN conservatio
  name: Animals API
  slug: animals
- baseURL: https://api-astronomy.dataandapis.com
  baseurl_source: declared
  description: 'Sun and moon, computed for any point on Earth and any date: sunrise, sunset, solar noon, day length, civil/nautical/astronomical twilight, the golden-hour window photographers plan around, live solar '
  name: Astronomy API
  slug: astronomy
- baseURL: https://api-baby-names.dataandapis.com
  baseurl_source: declared
  description: Popularity, gender split, and year-by-year trends for baby names, backed by the full US Social Security Administration dataset (every name × year × gender since 1880). Look up a name, get the top name
  name: Baby Names API
  slug: baby-names
- baseURL: https://api-cars.dataandapis.com
  baseurl_source: declared
  description: US vehicle catalog and fuel-economy specs for 50,000+ vehicles, model years 1984 through the upcoming one — make, model, year, EPA size class, drive, transmission, engine details (cylinders, displacem
  name: Cars API
  slug: cars
- baseURL: https://api-cats.dataandapis.com
  baseurl_source: declared
  description: 'Detailed reference data for 67 cat breeds — origin, temperament, life span, weight ranges (kg and lb), and 1–5 behavioural and care trait scores (affection, energy, grooming, vocalisation, child- and '
  name: Cats API
  slug: cats
- baseURL: https://api-climate-normals.dataandapis.com
  baseurl_source: declared
  description: 'What the weather is NORMALLY like, anywhere in the US: NOAA''''s official 30-year climate normals (1991-2020) for 15,616 weather stations, 187,392 monthly records. For any coordinate, the climate endpoi'
  name: Climate Normals API
  slug: climate-normals
- baseURL: https://api-companies.dataandapis.com
  baseurl_source: declared
  description: 'Company enrichment by domain: hand the API a domain, a URL or an email address and get back the company behind it — name with aliases and former names, short description, industries, headquarters coun'
  name: Company Enrichment API
  slug: companies
- baseURL: https://continents-countries-and-cities.dataandapis.com
  baseurl_source: declared
  description: 'Continents, countries and cities — rebuilt on GeoNames, the world''''s reference geographical database: 235,640 cities and towns (every place with population 500+), 252 countries and all 7 continents, s'
  name: Continents, Countries And Cities API
  slug: continents-countries-and-cities
- baseURL: https://api-country-flags.dataandapis.com
  baseurl_source: declared
  description: 'Flags and identity data for every country: ISO 3166-1 codes (alpha-2, alpha-3, numeric), localized country name, the flag emoji, and an SVG flag image URL. Filter by region and localize names with a s'
  name: Country Flags API
  slug: country-flags
- baseURL: https://api-country-indicators.dataandapis.com
  baseurl_source: declared
  description: 'The world in numbers: 230,449 annual values for 24 headline development indicators across all 217 countries, from World Bank Open Data (CC-BY 4.0) back to 1960 and current through the latest releases.'
  name: Country Indicators API
  slug: country-indicators
- baseURL: https://api-demographics.dataandapis.com
  baseurl_source: declared
  description: 'Rich US demographics for every place your users ask about, from the Census Bureau''s American Community Survey 5-year estimates (2020-2024, the latest vintage): 70,312 geographies — every ZIP code (33,'
  name: Demographics API
  slug: demographics
- baseURL: https://api-dictionary.dataandapis.com
  baseurl_source: declared
  description: English definitions with usage examples for about 155,000 words, grouped by part of speech and ordered by how common each sense is, from Princeton WordNet 3.1. One call per word, self-hosted, no third
  name: Dictionary API
  slug: dictionary
- baseURL: https://api-dogs.dataandapis.com
  baseurl_source: declared
  description: Detailed reference data for 296 AKC-recognized dog breeds — breed group, origin, nicknames, year recognized, height, weight and life-expectancy ranges, size class, 14 behavioural and care trait scores
  name: Dogs API
  slug: dogs
- baseURL: https://api-ev-chargers.dataandapis.com
  baseurl_source: declared
  description: 'EV charging-station directory for 105,000+ stations across the US and Canada, built from the official US DOE/NREL Alternative Fuels Data Center (public domain): station name, status, public/private ac'
  name: EV Chargers API
  slug: ev-chargers
- baseURL: https://api-earthquakes.dataandapis.com
  baseurl_source: declared
  description: Every recorded earthquake worldwide of magnitude 4.5 or greater since 1900 — over 312,000 events from the USGS ComCat catalog, refreshed daily. Each event carries precise time, coordinates, depth, mag
  name: Earthquakes API
  slug: earthquakes
- baseURL: https://api-emission-factors.dataandapis.com
  baseurl_source: declared
  description: 'Authoritative greenhouse-gas emission factors with the provenance a reporting team actually needs to cite: 13,000+ factors covering Scope 1, 2 and 3, drawn from four editions (2023-2026) of the UK DEF'
  name: Emission Factors API
  slug: emission-factors
- baseURL: https://api-federal-register.dataandapis.com
  baseurl_source: declared
  description: 'The US government''s daily journal, queryable. Search every Federal Register document — final rules, proposed rules, notices and presidential documents — by keyword, type, agency and date (''artificial '
  name: Federal Register API
  slug: federal-register
- baseURL: https://api-geocoding.dataandapis.com
  baseurl_source: declared
  description: 'City and place-level forward and reverse geocoding for 235,640 populated places worldwide, self-hosted from GeoNames and refreshed daily: turn a place name into coordinates (population-ranked, with ex'
  name: Geocoding API
  slug: geocoding
- baseURL: https://api-hospitals.dataandapis.com
  baseurl_source: declared
  description: 'US hospital directory for 5,400+ Medicare-certified hospitals, built from official CMS Hospital Compare data enriched with geographic and infrastructure attributes: name, full address, county, phone, '
  name: Hospitals API
  slug: hospitals
- baseURL: https://api-hurricanes.dataandapis.com
  baseurl_source: declared
  description: 'Every tropical cyclone NOAA has ever tracked: the official HURDAT2 best-track record — 3,266 storms with 87,631 six-hourly track points covering the Atlantic since 1851 and the NE/Central Pacific sinc'
  name: Hurricanes API
  slug: hurricanes
- baseURL: https://api-ip-intelligence.dataandapis.com
  baseurl_source: declared
  description: 'Fraud and abuse signals for any IPv4 or IPv6 address, from a self-hosted dataset of 1.37 million ranges: geolocated country, the AS number and organisation announcing the prefix, whether the address s'
  name: IP Intelligence API
  slug: ip-intelligence
- baseURL: https://api-buoys.dataandapis.com
  baseurl_source: declared
  description: Live ocean conditions from NOAA's buoy network. A directory of 1,938 NDBC stations — moored buoys, coastal weather stations and wave sensors worldwide — with nearest-station lookup by coordinates, plu
  name: Marine Buoys API
  slug: buoys
- baseURL: https://api-motorcycles.dataandapis.com
  baseurl_source: declared
  description: Motorcycle catalog and specifications for 42,500+ models from 607 brands, model years 1894 through the current one — brand, model, year, category (sport, cruiser, scooter, enduro...), engine details (
  name: Motorcycles API
  slug: motorcycles
- baseURL: https://api-nonprofits.dataandapis.com
  baseurl_source: declared
  description: 'Verify any US nonprofit in one call: whether an EIN belongs to a real, IRS-recognized tax-exempt organization, and whether donations to it are deductible — with the basis for the answer stated (listed'
  name: Nonprofits API
  slug: nonprofits
- baseURL: https://api-population.dataandapis.com
  baseurl_source: declared
  description: 'World demographics from 1950 to 2100, from the UN''s own projections. The complete World Population Prospects 2024 (Medium variant, CC BY 3.0 IGO): 237 countries plus world, continental and regional ag'
  name: Population API
  slug: population
- baseURL: https://api-power-plants.dataandapis.com
  baseurl_source: declared
  description: 'The world''s power infrastructure, queryable. WRI''s Global Power Plant Database (CC BY 4.0): 34,936 plants across 167 countries — from the Three Gorges Dam (22,500 MW, the planet''s largest) to 10,665 s'
  name: Power Plants API
  slug: power-plants
- baseURL: https://api-product-recalls.dataandapis.com
  baseurl_source: declared
  description: 'Every US consumer product recall since 1973, from the Consumer Product Safety Commission and refreshed daily: 9,990 recalls covering toys, furniture, appliances, electronics, bikes and everything else'
  name: Product Recalls API
  slug: product-recalls
- baseURL: https://quotes.dataandapis.com
  baseurl_source: declared
  description: A collection of quotes across themes such as motivation, inspiration, love, wisdom and humour, each with its author. Pull a random quote or fetch one by id for apps, social posts and educational tools
  name: Quotes API
  slug: quotes
- baseURL: https://api-rivers.dataandapis.com
  baseurl_source: declared
  description: Live river conditions from every active USGS stream gauge. A searchable directory of 11,605 active US streamgages (all 50 states, DC and Puerto Rico) with nearest-gauge lookup by coordinates — and liv
  name: River Conditions API
  slug: rivers
- baseURL: https://api-space-launches.dataandapis.com
  baseurl_source: declared
  description: 'Every orbital launch in history, plus the live schedule. History comes from GCAT — Jonathan McDowell''s authoritative General Catalog (CC BY 4.0): all 7,391 orbital and deep-space launch attempts since'
  name: Space Launches API
  slug: space-launches
- baseURL: https://api-thesaurus.dataandapis.com
  baseurl_source: declared
  description: Synonyms and antonyms for English words, grouped by part of speech and ranked by how common each sense is, from Princeton WordNet 3.1. Ask for synonyms, antonyms or both in one call. Self-hosted, no t
  name: Thesaurus API
  slug: thesaurus
- baseURL: https://api-tides.dataandapis.com
  baseurl_source: declared
  description: Tide predictions for the entire US coastline, straight from NOAA. A searchable directory of all 3,499 NOAA CO-OPS tide prediction stations (1,256 harmonic reference stations + subordinates) across eve
  name: Tides API
  slug: tides
- baseURL: https://api-trending.dataandapis.com
  baseurl_source: declared
  description: 'What the world is reading, right now. The most-viewed Wikipedia articles for any day and any language edition — the closest thing that exists to a public interest-graph — served clean: internal pages '
  name: Trending API
  slug: trending
- baseURL: https://api-us-lawyers.dataandapis.com
  baseurl_source: declared
  description: Look up US attorneys by jurisdiction through one normalized API. Every state bar publishes its directory with a different search form, so each state is an adapter that declares its own search criteria
  name: US Lawyers API
  slug: us-lawyers
- baseURL: https://vin-decoder.dataandapis.com
  baseurl_source: declared
  description: 'Decode any 17-character VIN with NHTSA vPIC, the US government''s vehicle identification reference: make, manufacturer, model, model year, trim and series, body class and doors, engine (cylinders, disp'
  name: VIN Decoder API
  slug: vin-decoder
- baseURL: https://api-weather.dataandapis.com
  baseurl_source: declared
  description: Current conditions, hourly forecasts up to 48 hours and daily summaries up to 9 days for any coordinates worldwide — temperature, humidity, wind, pressure, cloud cover, precipitation and condition cod
  name: Weather API
  slug: weather
- baseURL: https://api-postal-code.dataandapis.com
  baseurl_source: declared
  description: Look up postal/ZIP codes for ~100 countries — place name, state/province, county, and geographic coordinates. Search forward by code, or reverse by place name. Backed by the GeoNames postal dataset (~
  name: Zip & Postal Code API
  slug: zip-postal-code
- baseURL: https://api-barcode-lookup.dataandapis.com
  baseurl_source: declared
  description: 'Scan a barcode, know the product: ~4.3 million products from the Open Facts family of community databases (Open Food Facts plus its beauty, general-product and pet-food siblings), self-hosted and answ'
  name: Barcode Lookup API
  slug: barcode-lookup
- baseURL: https://api-colors.dataandapis.com
  baseurl_source: declared
  description: 'Everything a product does with color, in one API. 31,919 human-curated color names (the MIT color-names project, with its quality flag — nearest-name defaults to the 4,962 curated best names so #ff573'
  name: Colors API
  slug: colors
- baseURL: https://api-dns-whois.dataandapis.com
  baseurl_source: declared
  description: 'Resolve DNS records (A, AAAA, MX, TXT, NS, CNAME, SOA, SRV, CAA, PTR) and fetch domain registration data — registrar, status, nameservers, DNSSEC, and key dates. DNS is served over DNS-over-HTTPS and '
  name: DNS & WHOIS Lookup API
  slug: dns-whois-lookup
- baseURL: https://api-disposable-email.dataandapis.com
  baseurl_source: declared
  description: Detect disposable and temporary email providers. Checks an email address or bare domain against a regularly refreshed blocklist of 12,000+ disposable domains, including subdomain matches — ideal for s
  name: Disposable Email Checker API
  slug: disposable-email-checker
- baseURL: https://api-email-validation.dataandapis.com
  baseurl_source: declared
  description: 'Validate an email address end to end: syntax check, live MX-record lookup, disposable-provider detection, and "did you mean" typo suggestions for popular mail domains — everything you need to qualify '
  name: Email Validation API
  slug: email-validation
- baseURL: https://api-emoji.dataandapis.com
  baseurl_source: declared
  description: Every emoji in Unicode, fully described and searchable. All 3,944 fully-qualified emoji from the official Unicode Emoji 17.0 data (the same file that defines what your keyboard shows), each with its n
  name: Emoji API
  slug: emoji
- baseURL: https://api-language-detection.dataandapis.com
  baseurl_source: declared
  description: Detect the language of any text from about 180 candidates, with ranked alternatives, confidence scores, readable language names and a reliability flag for short inputs. Pure computation on the platfor
  name: Language Detection API
  slug: language-detection
- baseURL: https://api-logos.dataandapis.com
  baseurl_source: declared
  description: 'Company logos from any domain, in one call: give it github.com and get back every icon the site publishes — SVG favicons, apple-touch icons, web-app manifest icons, the classic favicon.ico and the Ope'
  name: Logos API
  slug: logos
- baseURL: https://lorem-ipsum.dataandapis.com
  baseurl_source: declared
  description: 'Generate placeholder text on demand: words, sentences or paragraphs of classic Lorem Ipsum in the quantity you ask for, ready for layouts, mockups, templates and test data.'
  name: Lorem Ipsum API
  slug: lorem-ipsum
- baseURL: https://api-name-intelligence.dataandapis.com
  baseurl_source: declared
  description: 'Turn a first name into structured intelligence: gender with a real probability, all-time popularity, active years, peak year and per-decade history — built from 146 years of official US Social Securit'
  name: Name Intelligence API
  slug: name-intelligence
- baseURL: https://password-generator.dataandapis.com
  baseurl_source: declared
  description: Generate strong random passwords with the length and character classes you choose, such as upper and lower case, digits and symbols, using cryptographic randomness. Nothing is stored or logged.
  name: Password Generator API
  slug: password-generator
- baseURL: https://api-phone-validation.dataandapis.com
  baseurl_source: declared
  description: 'Validate and parse phone numbers for every country: validity, country, line type (mobile, fixed line, VoIP), and E.164, international, and national formats. Accepts international input or national for'
  name: Phone Number Validation API
  slug: phone-validation
- baseURL: https://api-random-user.dataandapis.com
  baseurl_source: declared
  description: Generate realistic, fully coherent fake users for demos, mockups, load tests and seeded test fixtures — never real people. Ten nationalities (US, CA, GB, AU, DE, FR, ES, NL, IE, NZ), each internally c
  name: Random User API
  slug: random-user
- baseURL: https://api-spell-check.dataandapis.com
  baseurl_source: declared
  description: 'Check English spelling and get ranked "did you mean" suggestions. Validity comes from a curated 132,000-word dictionary (SCOWL: US and UK spellings, contractions, common proper names and abbreviations'
  name: Spell Check API
  slug: spell-check
- baseURL: https://api-tech-stack.dataandapis.com
  baseurl_source: declared
  description: 'Detect what any website is built with, in one call: CMS, e-commerce platform, analytics and tag managers, payment providers, JavaScript frameworks and meta-frameworks, server-side language and framewo'
  name: Tech Stack API
  slug: tech-stack
- baseURL: https://api-url-metadata.dataandapis.com
  baseurl_source: declared
  description: 'Fetch any public web page and extract its metadata: title, description, canonical URL, favicon, Open Graph tags, and Twitter Card tags — everything needed to render rich link previews.'
  name: URL Metadata API
  slug: url-metadata
- baseURL: https://unit-converter.dataandapis.com
  baseurl_source: declared
  description: Convert between units of length, mass, volume, temperature, area, speed, energy, pressure, time and data in one call, with the list of supported units per category. Exact conversion factors, pure comp
  name: Unit Converter API
  slug: unit-converter
- baseURL: https://api-user-agent.dataandapis.com
  baseurl_source: declared
  description: Parse any User-Agent string into structured details — browser, rendering engine, operating system, device (vendor/model/type), and CPU architecture. Pass a string explicitly or let it read the caller'
  name: User Agent Parser API
  slug: user-agent-parser
- baseURL: https://anime.dataandapis.com
  baseurl_source: declared
  description: 'Catalogue of more than 22,000 anime titles: TV series, movies, OVAs, ONAs, specials and music videos, from early shorts to series announced for coming seasons. Each title carries its English, romanise'
  name: Anime API
  slug: anime
- baseURL: https://api-artworks.dataandapis.com
  baseurl_source: declared
  description: A world-class museum collection as an API. All 132,739 artworks from the Art Institute of Chicago's open-access dataset (CC0) — Monet's Water Lilies, American Gothic, Nighthawks, Van Gogh's The Bedroo
  name: Artworks API
  slug: artworks
- baseURL: https://api-day-in-history.dataandapis.com
  baseurl_source: declared
  description: Historical events, notable births and deaths, holidays and Wikipedia's editor-selected highlights for any day of the year, live from Wikipedia's "On this day" feed (CC BY-SA 4.0) with 24-hour caching.
  name: Day In History API
  slug: day-in-history
- baseURL: https://api-horoscope.dataandapis.com
  baseurl_source: declared
  description: Daily horoscopes for all 12 zodiac signs (today, tomorrow, or yesterday) with mood, lucky number, lucky color, and compatibility — plus factual sign metadata and a date-to-sign lookup. Readings are ge
  name: Horoscope & Zodiac API
  slug: horoscope-zodiac
- baseURL: https://api-jokes.dataandapis.com
  baseurl_source: declared
  description: '252 original, clean jokes — single-liners and two-part setup/punchline — across 12 categories: dad, pun, programming, general, animal, food, science, work, school, music, sports and space. Pull random'
  name: Jokes API
  slug: jokes
- baseURL: https://api-lottery.dataandapis.com
  baseurl_source: declared
  description: 'Structured lottery data: browse lottery providers (game format, draw schedule, number ranges, currency, country) and their historical draw results — winning main and bonus numbers, jackpot amounts, ro'
  name: Lottery API
  slug: lottery
- baseURL: https://manga-manhua-manhwa.dataandapis.com
  baseurl_source: declared
  description: Catalogue of more than 48,000 manga, manhwa and manhua titles, plus one-shots, from Japan, Korea and China. Each title carries its English, romanised and native-script names, a synopsis, format, publi
  name: Manga, Manhua And Manhwa API
  slug: manga-manhua-manhwa
- baseURL: https://api-movies.dataandapis.com
  baseurl_source: declared
  description: 'Movies and TV metadata you can actually license: 232,658 titles — 182,525 films and 50,133 TV series, every one with an English Wikipedia article — from Wikidata, which is CC0 public domain (no TMDB t'
  name: Movies & TV API
  slug: movies
- baseURL: https://api-notable-people.dataandapis.com
  baseurl_source: declared
  description: 'Every notable person in history, structured and queryable: 1.93 million humans with an English Wikipedia article and a known birth date, from Wikidata (CC0). Each person carries name, one-line descrip'
  name: Notable People API
  slug: notable-people
- baseURL: https://novel.dataandapis.com
  baseurl_source: declared
  description: 'Catalogue of about 14,000 light novels and web novels: mostly Japanese light novels, plus Chinese and Korean web novels. Each title carries its English, romanised and native-script names, status and p'
  name: Novels API
  slug: novel
- baseURL: https://api-books.dataandapis.com
  baseurl_source: declared
  description: The world's free library, searchable. The complete Project Gutenberg catalog — 78,037 public-domain ebooks in 56 languages — with full-text search over titles, authors AND Library of Congress subjects
  name: Public Domain Books API
  slug: books
- baseURL: https://api-riddles.dataandapis.com
  baseurl_source: declared
  description: 176 curated riddles with answers across 8 categories — classic, logic, wordplay, math, animals, nature, objects and food — each tagged easy, medium or hard. Pull random riddles (up to 20 at once), ful
  name: Riddles API
  slug: riddles
- baseURL: https://api-trivia.dataandapis.com
  baseurl_source: declared
  description: Multiple-choice and true/false trivia questions across ~24 categories and three difficulty levels. Pull random questions, filter by category/difficulty/type, or page through the full set. Powered by t
  name: Trivia API
  slug: trivia
- baseURL: https://api-video-games.dataandapis.com
  baseurl_source: declared
  description: 'Video game metadata you can build a product on without a licensing bill: 31,336 games — every one with an English Wikipedia article — from Wikidata, CC0 public domain. Each game carries release year, '
  name: Video Games API
  slug: video-games
- baseURL: https://api-bin-lookup.dataandapis.com
  baseurl_source: declared
  description: Detect a card's scheme (Visa, Mastercard, Amex, Discover, Diners, JCB, UnionPay, Maestro) from its BIN/IIN, and validate a full card number with the Luhn checksum and per-scheme length rules. Computed
  name: BIN & Card Validator API
  slug: bin-card-validator
- baseURL: https://api-banks.dataandapis.com
  baseurl_source: declared
  description: 'The complete US banking system, from the FDIC and refreshed daily: all 27,835 FDIC-insured institutions past and present (about 4,200 active), 78,075 branch locations with coordinates, and every one o'
  name: Banks API
  slug: banks
- baseURL: https://api-company-financials.dataandapis.com
  baseurl_source: declared
  description: 'Annual financial statements for every US SEC filer (~10,400 tickers), straight from their XBRL 10-K / 20-F / 40-F filings: 15 key metrics — revenue, cost of revenue, gross profit, operating income, ne'
  name: Company Financials API
  slug: company-financials
- baseURL: https://api-crypto.dataandapis.com
  baseurl_source: declared
  description: 'Live cryptocurrency prices from Coinbase: spot prices for 400+ crypto assets in 170+ fiat currencies (or in other cryptos), dated daily spot lookups, batch pricing of up to 50 symbols, crypto↔fiat and'
  name: Crypto Price API
  slug: crypto-prices
- baseURL: https://api-currency.dataandapis.com
  baseurl_source: declared
  description: Daily exchange rates for 30 currencies with any base currency, an amount converter with inverse rates, dated lookups for any day in the last 90 days (weekends resolve to the previous business day) and
  name: Currency Exchange Rates API
  slug: currency-rates
- baseURL: https://api-iban-swift.dataandapis.com
  baseurl_source: declared
  description: Validate International Bank Account Numbers (IBAN) with the ISO 7064 mod-97 checksum and per-country length rules, and validate SWIFT/BIC codes — breaking each down into bank, country, location, and b
  name: IBAN & SWIFT/BIC Validator API
  slug: iban-swift-validator
- baseURL: https://api-inflation.dataandapis.com
  baseurl_source: declared
  description: 'US inflation, answered the way people actually ask: what is $100 from 1990 worth today? ($246.32.) Built on the official BLS Consumer Price Index — 405,747 monthly and annual values across 726 US-aver'
  name: Inflation API
  slug: inflation
- baseURL: https://api-mortgage-calculator.dataandapis.com
  baseurl_source: declared
  description: 'Calculate fixed-rate loan and mortgage payments: monthly payment, total cost, and total interest — with an optional full month-by-month amortization schedule. Supports down payments and any term in ye'
  name: Mortgage & Loan Calculator API
  slug: mortgage-loan-calculator
- baseURL: https://api-sales-tax.dataandapis.com
  baseurl_source: declared
  description: VAT and GST standard and reduced rates for 52 countries, US state base sales-tax rates for all 50 states plus DC, and a calculator that splits any amount into net, tax and gross (tax-inclusive or excl
  name: Sales Tax & VAT API
  slug: sales-tax-vat
- baseURL: https://api-sanctions.dataandapis.com
  baseurl_source: declared
  description: Screen any name — person, company, vessel or aircraft — against the five major official sanctions lists and a politically-exposed-persons register, with fuzzy matching built for how listed names actua
  name: Sanctions Screening API
  slug: sanctions
- baseURL: https://api-stock-tickers.dataandapis.com
  baseurl_source: declared
  description: 'The complete directory of US-listed securities, refreshed nightly: 13,155 active symbols across Nasdaq (all three tiers), NYSE, NYSE American, NYSE Arca, Cboe BZX and IEX — 5,656 ETFs included — from '
  name: Stock Tickers API
  slug: stock-tickers
- baseURL: https://api-trading-calendar.dataandapis.com
  baseurl_source: declared
  description: 'Is the market open? The US equity trading calendar (NYSE/Nasdaq) computed from the published rules for any year from 1998 through 2200: the ten market holidays with correct observance (including the s'
  name: Trading Calendar API
  slug: trading-calendar
- baseURL: https://api-vat.dataandapis.com
  baseurl_source: declared
  description: Validate EU VAT numbers against the official registry. Every check goes to VIES — the European Commission's VAT Information Exchange System, the same source national tax authorities use — and comes ba
  name: VAT Validation API
  slug: vat
- baseURL: https://api-australia-business-register.dataandapis.com
  baseurl_source: declared
  description: Look up any Australian Business Number (ABN) or company number (ACN), and search 9 million active Australian businesses by name. Send an ABN and get whether it is active or cancelled and since when, t
  name: Australia Business Register API
  slug: australia-business-register
- baseURL: https://api-business-patterns.dataandapis.com
  baseurl_source: declared
  description: 'The business density of every place in America, straight from the US Census Bureau: establishments, employment, annual payroll and employer-size distributions from County Business Patterns and ZIP Cod'
  name: Business Patterns API
  slug: business-patterns
- baseURL: https://api-canada-federal-corporations.dataandapis.com
  baseurl_source: declared
  description: Look up any federal corporation of Canada by its corporation number or its business number (BN), and search 1.58 million corporations on the register kept by Corporations Canada, 698,000 of them activ
  name: Canada Federal Corporations API
  slug: canada-federal-corporations
- baseURL: https://api-federal-contracts.dataandapis.com
  baseurl_source: declared
  description: 'The US federal contracting market, self-hosted and queryable: 86,517 active contract opportunities from SAM.gov (the government''s official point of entry, refreshed daily) joined with 48,279 major con'
  name: Federal Contracts API
  slug: federal-contracts
- baseURL: https://api-grants.dataandapis.com
  baseurl_source: declared
  description: Every US federal funding opportunity, searchable. The complete Grants.gov database — 83,367 opportunities from 49 grant-making agencies going back to 2003, including all currently posted opportunities
  name: Federal Grants API
  slug: grants
- baseURL: https://api-ireland-companies.dataandapis.com
  baseurl_source: declared
  description: Look up any Irish company by its CRO number, and search 830,000 companies on the register of Ireland's Companies Registration Office, 322,000 of them active. Each record gives the name, the status (ac
  name: Ireland Companies API
  slug: ireland-companies
- baseURL: https://api-mexico-business-directory.dataandapis.com
  baseurl_source: declared
  description: 'Search 6.1 million business establishments in Mexico from the official INEGI directory (DENUE), and find the ones around any point. Each record gives the trade name, the legal name where the owner is '
  name: Mexico Business Directory API
  slug: mexico-business-directory
- baseURL: https://api-occupations.dataandapis.com
  baseurl_source: declared
  description: 'The US occupational taxonomy as an API, built on the Department of Labor''s O*NET 30.0 database (CC BY 4.0). All 1,016 SOC-aligned occupations with descriptions, and — the killer feature for HR tech — '
  name: Occupations API
  slug: occupations
- baseURL: https://api-salary-benchmarks.dataandapis.com
  baseurl_source: declared
  description: US salary benchmarks by occupation and location from the Bureau of Labor Statistics' May 2025 Occupational Employment and Wage Statistics survey — the wage data every HR platform, job board and compen
  name: Salary Benchmarks API
  slug: salary-benchmarks
- baseURL: https://api-tariff-codes.dataandapis.com
  baseurl_source: declared
  description: The complete US Harmonized Tariff Schedule, searchable. All 35,819 lines of the official USITC schedule across 98 chapters — headings, subheadings and 19,949 ten-digit statistical lines — each with it
  name: Tariff Codes API
  slug: tariff-codes
- baseURL: https://api-us-business-registry.dataandapis.com
  baseurl_source: declared
  description: 'Look up and search 11.7 million businesses registered with five US states: New York, Colorado, Pennsylvania, Connecticut and Oregon. Check that a company is on the state register and in good standing '
  name: US Business Registry API
  slug: us-business-registry
- baseURL: https://api-us-professional-licenses.dataandapis.com
  baseurl_source: declared
  description: 'Check a professional license and search 6.7 million licenses, certificates, registrations and permits issued by four US states: Washington (health care), Colorado, Connecticut and Delaware, the states'
  name: US Professional Licenses API
  slug: us-professional-licenses
- baseURL: https://api-aircraft-registrations.dataandapis.com
  baseurl_source: declared
  description: 'The complete US civil aircraft registry, straight from the FAA and refreshed daily: 316,483 registered aircraft with tail number, serial number, owner name and address, make, model, year, seats, horse'
  name: Aircraft Registrations API
  slug: aircraft-registrations
- baseURL: https://api-airlines.dataandapis.com
  baseurl_source: declared
  description: 'Every airline with a story, in one reference layer: 4,650 carriers past and present from Wikidata (CC0), 2,669 with IATA codes — the crosswalk travel tech actually needs. Resolve DL to Delta Air Lines'
  name: Airlines API
  slug: airlines
- baseURL: https://api-airport-status.dataandapis.com
  baseurl_source: declared
  description: 'Live US airport delays, straight from FAA air traffic control. Real-time National Airspace System status parsed into clean JSON: airport closures (with start and reopen times), ground stops (departure'
  name: Airport Status API
  slug: airport-status
- baseURL: https://api-fuel-stations.dataandapis.com
  baseurl_source: declared
  description: 'Every non-electric alternative-fuel station in the US and Canada, from the official DOE/NREL Alternative Fuels Data Center: 14,070 stations across seven fuels — E85 ethanol (5,098), propane/LPG (3,691'
  name: Fuel Stations API
  slug: fuel-stations
- baseURL: https://api-seaports.dataandapis.com
  baseurl_source: declared
  description: 'Every seaport on Earth, from the mariner''s reference. The NGA World Port Index (Pub 150, public domain): 3,805 ports in 195 countries, each with UN/LOCODE, coordinates, harbor size and type, shelter q'
  name: Seaports API
  slug: seaports
- baseURL: https://api-traffic-fatalities.dataandapis.com
  baseurl_source: declared
  description: 'The complete census of fatal motor-vehicle crashes on US public roads, from NHTSA''''s Fatality Analysis Reporting System: 289,625 crashes and 314,452 fatalities across 2016-2023, 99.6% with precise coo'
  name: Traffic Fatalities API
  slug: traffic-fatalities
- baseURL: https://api-vehicle-recalls.dataandapis.com
  baseurl_source: declared
  description: 'Every US vehicle recall since 1967 and 2.24 million owner complaints, straight from NHTSA and self-hosted: 30,271 recall campaigns with defect, consequence and remedy summaries, units affected, comple'
  name: Vehicle Recalls API
  slug: vehicle-recalls
- baseURL: https://api-barcode.dataandapis.com
  baseurl_source: declared
  description: Generate barcodes in all the common symbologies — Code 128, EAN-13, EAN-8, UPC-A/E, Code 39, ITF-14, ISBN, Data Matrix, PDF417 and more — as SVG, with control over scale, height, and the human-readabl
  name: Barcode Generator API
  slug: barcode-generator
- baseURL: https://html-render.dataandapis.com
  baseurl_source: declared
  description: Convert HTML into a PDF, PNG, JPEG or WebP with one POST, rendered by headless Chromium so CSS, web fonts and JavaScript work as in a browser.
  name: HTML Render
  slug: html-render
- baseURL: https://api-profanity-filter.dataandapis.com
  baseurl_source: declared
  description: Detect and censor profanity in user-generated text, in English and Spanish. 550+ curated words across three severity tiers — mild (hell, crap), strong (ordinary profanity and sexual vulgarity) and slu
  name: Profanity Filter API
  slug: profanity-filter
- baseURL: https://api-qrcode.dataandapis.com
  baseurl_source: declared
  description: Turn any text or URL into a scannable QR code as PNG, SVG or a base64 data URL, with control over size, margin, error-correction level and colours. Generated in the worker on every call, nothing store
  name: QR Code Generator API
  slug: qr-code-generator
- baseURL: https://api-random-image.dataandapis.com
  baseurl_source: declared
  description: Generate placeholder images as SVG — solid or gradient backgrounds, a centered label, and automatic contrast text. Pick exact colors and size, or use the random-color mode. Returns an SVG that drops s
  name: Random Image & Placeholder API
  slug: random-image
- baseURL: https://api-timezone.dataandapis.com
  baseurl_source: declared
  description: Get the current local time, UTC offset, and daylight-saving status for any of the 400+ IANA timezones. Look up time by timezone name, or list every supported zone — backed by the canonical IANA timezo
  name: Timezone & World Time API
  slug: timezone-world-time
- baseURL: https://api-image-to-text.dataandapis.com
  baseurl_source: declared
  description: Describe an image, answer a question about it or read the prominent text in it with a vision-language model running on the platform. Send an image URL or POST the bytes, JPEG, PNG or WebP up to 2.5 MB
  name: Image to Text API
  slug: image-to-text
- baseURL: https://api-object-detection.dataandapis.com
  baseurl_source: declared
  description: Detect the objects in an image and get labels, confidence scores and bounding boxes, with a minimum-confidence filter. Send an image URL or POST the bytes, JPEG, PNG or WebP up to 2.5 MB. The model ru
  name: Object Detection API
  slug: object-detection
- baseURL: https://api-sentiment.dataandapis.com
  baseurl_source: declared
  description: 'Classify any text as positive or negative with a confidence score, using a DistilBERT model that runs on the platform. Send a short string with GET or a longer body with POST. No third-party keys and '
  name: Sentiment Analysis API
  slug: sentiment-analysis
- baseURL: https://api-embeddings.dataandapis.com
  baseurl_source: declared
  description: Turn text into 768-dimensional vectors for semantic search, clustering, deduplication and retrieval-augmented generation, with a BGE model that runs on the platform. Embed one string or a batch per ca
  name: Text Embeddings API
  slug: text-embeddings
- baseURL: https://api-cocktails.dataandapis.com
  baseurl_source: declared
  description: A curated library of 46 classic cocktails and mocktails with ingredients, measures, glassware, garnish, and instructions. Search by name, filter by category, alcoholic/non-alcoholic, or ingredient, pu
  name: Cocktails API
  slug: cocktails
- baseURL: https://food-nutrition-information.dataandapis.com
  baseurl_source: declared
  description: 'Search foods by name and get nutrition facts per serving: calories, macronutrients and key micronutrients, for fresh produce and packaged products.'
  name: Food Nutrition Information API
  slug: food-nutrition-information
- baseURL: https://pokemon-unite.dataandapis.com
  baseurl_source: declared
  description: 'Pokémon Unite reference data: every playable Pokémon with its role, stats, abilities and battle items, by name or as a full list.'
  name: Pokemon Unite Pokemons API
  slug: pokemon-unite
- baseURL: https://api-recipes.dataandapis.com
  baseurl_source: declared
  description: '115 curated home-cook recipes across 21 cuisines — Italian, Mexican, Indian, Japanese, Korean, Thai, French, Middle Eastern, Spanish, British and more — each with ingredients and quantities, original '
  name: Recipes API
  slug: recipes
- baseURL: https://api-calories.dataandapis.com
  baseurl_source: declared
  description: Estimate calories burned for 1,111 activities — the complete 2024 Adult Compendium of Physical Activities (running, cycling, swimming, gym, 156 sports, dancing, occupations, home and garden tasks, and
  name: Calories Burned API
  slug: calories-burned
- baseURL: https://api-drugs.dataandapis.com
  baseurl_source: declared
  description: 'The FDA''s drug universe, self-hosted and joined: 135,164 products from the National Drug Code Directory plus 17,898 recall and enforcement reports, so a single product lookup tells you what a drug is '
  name: Drugs API
  slug: drugs
- baseURL: https://api-food-recalls.dataandapis.com
  baseurl_source: declared
  description: Every FDA food recall since 2004, searchable and synced nightly. All 29,316 food and dietary-supplement enforcement reports from openFDA — 12,867 of them Class I (serious risk of harm), 7,492 involvin
  name: Food Recalls API
  slug: food-recalls
- baseURL: https://api-healthcare-providers.dataandapis.com
  baseurl_source: declared
  description: 'The complete US healthcare provider registry, self-hosted and queryable: 9.37 million active NPIs from the official CMS NPPES dissemination — 7.4M individual practitioners and 2M organizations — with '
  name: Healthcare Providers API
  slug: healthcare-providers
- baseURL: https://api-attractions.dataandapis.com
  baseurl_source: declared
  description: 'Tourist attractions worldwide with licensing you can build on: 63,938 places across 13 curated categories — museums, castles, palaces, monuments, cathedrals, zoos, aquariums, amusement parks, botanica'
  name: Attractions API
  slug: attractions
- baseURL: https://api-travel-advisories.dataandapis.com
  baseurl_source: declared
  description: 'The US State Department''s official travel advisory for every destination on Earth, refreshed daily: 213 countries and regions with their current 1-4 threat level — Level 1 Exercise Normal Precautions '
  name: Travel Advisories API
  slug: travel-advisories
- baseURL: https://api-watches.dataandapis.com
  baseurl_source: declared
  description: 'The engine room of horology, structured and queryable: 1,257 watch movements (calibers) across 320 brands, from the Rolex 3235 and Omega 8800 to vintage A. Schild and obscure quartz modules. Every cal'
  name: Watches API
  slug: watches
- baseURL: https://api-elements.dataandapis.com
  baseurl_source: declared
  description: 'The periodic table as an API, from NIST data via PubChem (public domain). All 118 elements with the properties that matter: atomic mass, electron configuration, electronegativity (Pauling), van der Wa'
  name: Chemical Elements API
  slug: elements
- baseURL: https://api-universities.dataandapis.com
  baseurl_source: declared
  description: 'Every US college and university with the numbers families and edtech products actually need — straight from the Department of Education''s College Scorecard (June 2026 release): 6,273 institutions with'
  name: Universities API
  slug: universities
- baseURL: https://ssl-checker-api.dataandapis.com
  baseurl_source: declared
  description: 'Check the TLS certificate of any hostname in one call: whether it is valid and trusted, who issued it, which names it covers, and when it expires, with the days remaining.'
  name: SSL Checker Api
  slug: ssl-checker-api
- baseURL: https://api-wildfires.dataandapis.com
  baseurl_source: declared
  description: Every active US wildfire, live from interagency fire command. The WFIGS current-incidents feed — the National Interagency Fire Center's authoritative operational picture — parsed into clean JSON and e
  name: Wildfires API
  slug: wildfires
- baseURL: https://public-holidays.dataandapis.com
  baseurl_source: declared
  description: Public holidays for 204 countries and territories, served from our own database — 23,786 holidays covering 2020 through 2028, sourced from the MIT-licensed Nager.Date project. Each holiday carries its
  name: Public Holidays API
  slug: public-holidays
- baseURL: https://hearthstone.dataandapis.com
  baseurl_source: declared
  description: 'Hearthstone card database from Blizzard''s own card data, refreshed twice daily: search cards by name, class, set, type, rarity, cost and mechanics, or fetch a card by slug with its full text and stats'
  name: Hearthstone API
  slug: hearthstone
- baseURL: https://api-bible.dataandapis.com
  baseurl_source: declared
  description: Look up any verse in 27 Bible translations across 12 languages, browse books and chapters, and read each version's metadata. Includes the King James Version, World English Bible, Reina-Valera 1909, Lo
  name: Bible Multi-Translation API
  slug: bible-multi-translation
- baseURL: https://cellphone-and-tablet.dataandapis.com
  baseurl_source: declared
  description: 'Specifications for smartphones, tablets and smartwatches by brand: launch status, platform, network, display, body, memory, cameras, battery, sound, connectivity, sensors and colours. Browse brands, t'
  name: Mobile Devices API
  slug: mobile-devices
- baseURL: https://api-translation.dataandapis.com
  baseurl_source: declared
  description: 'Translate text between about 100 languages with the M2M100 model running on the platform. Send a short string with GET or a longer body with POST, and let the API detect the source language or set it '
  name: Translation API
  slug: translation
artifact_total: 147
common:
- group: agent
  href: https://artifacts.apis.io/dataandapis-com/well-known/dataandapis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dataandapis-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dataandapis-com/agentic-access/dataandapis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dataandapis-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dataandapis-com/rate-limits/dataandapis-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dataandapis-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dataandapis-com/plans/dataandapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataandapis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/rules/dataandapis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dataandapis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/vocabulary/dataandapis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataandapis-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dataandapis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dataandapis-com/changelog/dataandapis-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dataandapis-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/conventions/dataandapis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dataandapis-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/lifecycle/dataandapis-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dataandapis-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/errors/dataandapis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dataandapis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dataandapis-com/conformance/dataandapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataandapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataandapis-com/llms/dataandapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataandapis-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dataandapis-com/mcp/dataandapis-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dataandapis-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dataandapis-com/mcp/dataandapis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dataandapis-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/dataandapis-com/hosts/dataandapis-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dataandapis-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/dataandapis-com/integrations/dataandapis-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dataandapis-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dataandapis-com/vendors/dataandapis-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dataandapis-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/dataandapis-com/packages/dataandapis-com-packages.yml
  title: ''
  type: Packages
  url: packages/dataandapis-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://dataandapis.com/sdk
- group: auth
  href: https://artifacts.apis.io/dataandapis-com/authentication/dataandapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataandapis-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://dataandapis.com
- group: auth
  href: https://artifacts.apis.io/dataandapis-com/security/dataandapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataandapis-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dataandapis.com/apis
- group: docs
  title: ''
  type: APIReference
  url: https://dataandapis.com/apis
- group: start
  title: JavaScript and TypeScript quick start
  type: GettingStarted
  url: https://dataandapis.com/sdk
- group: start
  title: Python quick start
  type: GettingStarted
  url: https://dataandapis.com/sdk/python
- group: start
  title: ''
  type: SignUp
  url: https://dataandapis.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://dataandapis.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://dataandapis.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://dataandapis.com/blog
- group: operate
  title: ''
  type: Support
  url: https://dataandapis.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Data-And-Apis
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/hefestotechnologies-1910191/data-and-apis/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dataandapis.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dataandapis.com/privacy-notice
- group: build
  title: n8n community node
  type: Integrations
  url: https://dataandapis.com/integrations/n8n
- group: other
  title: ''
  type: APIsJSON
  url: https://dataandapis.com/.well-known/apis.json
created: '2026-12-25'
description: 'Data and APIs is a catalog of REST APIs over public and official datasets, reached with one API key and paid for from one monthly token allowance. Much of it repackages named public sources: OFAC, UN, EU and UK sanctions lists, FAA, FDA, NHTSA and CPSC records, SAM.gov contracts, NOAA and USGS observations, Census and BLS statistics, CMS provider data, GeoNames and Wikidata. The rest are utilities such as converters, validators, code generators and text and image models that run on the platform, along with some curated reference collections. Each API has its own host, a documentation page and an OpenAPI 3.1 document. A remote MCP server, npm and Python clients and an n8n node cover the same catalog.'
image: https://dataandapis.com/images/logo-mark.png
layout: provider
mcp_servers:
- description: Remote MCP server at dataandapis.com over streamable HTTP requiring an API key; 3 tools listed.
  name: Data and APIs MCP server
  slug: dataandapis
modified: '2026-12-25'
name: Data and APIs
nav: Providers
network: true
overview: 'Data and APIs publishes 134 API contracts indexed on the [APIs.io](https://apis.io/) network, including Air Quality API, Aircraft API, Airports API, and 131 more. Tagged areas include Data, Public Data, Open Data, Government Data, and Sanctions Screening.


  The Data and APIs catalog on APIs.io includes 1 Spectral governance ruleset.


  Data and APIs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 31 more developer resources.'
plans:
- name: Data and APIs Plans Pricing
  plan_count: 4
  slug: dataandapis-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Data and APIs Rate Limits
  slug: dataandapis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Data and APIs API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 9
  slug: dataandapis-com-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.3
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.2
    developer_ergonomics: 59.9
    discoverability: 86.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.0
      total: 134
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Data and APIs Authentication
  slug: dataandapis-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Data and APIs Domain Security
  slug: dataandapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: assess-an-ip-address
  slug: dataandapis-com-assess-an-ip-address
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-assess-an-ip-address.md
- name: check-public-holidays
  slug: dataandapis-com-check-public-holidays
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-check-public-holidays.md
- name: convert-currency-at-ecb-rates
  slug: dataandapis-com-convert-currency-at-ecb-rates
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-convert-currency-at-ecb-rates.md
- name: look-up-a-product-barcode
  slug: dataandapis-com-look-up-a-product-barcode
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-look-up-a-product-barcode.md
- name: screen-a-name-against-sanctions
  slug: dataandapis-com-screen-a-name-against-sanctions
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-screen-a-name-against-sanctions.md
- name: validate-an-eu-vat-number
  slug: dataandapis-com-validate-an-eu-vat-number
  url: https://artifacts.apis.io/dataandapis-com/skills/dataandapis-com-validate-an-eu-vat-number.md
slug: dataandapis-com
tags:
- Data
- Public Data
- Open Data
- Government Data
- Sanctions Screening
- Geography
- Finance
- Health
- Transportation
- Validation
- MCP
- Company
website: https://dataandapis.com
---
