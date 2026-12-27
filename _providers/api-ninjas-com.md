---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: api-ninjas-com Agentic Access
  operation_count: 284
  slug: api-ninjas-com-agentic-access
  summary_line: 284 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Advice API provides random pieces of life advice to help guide and inspire. There are over 5000 pieces of advice to choose from!
  name: api-ninjas-com Advice API
  phrasing_intents:
  - id: getAdvice
    intent: Get a random piece of advice
    question: Can I get a random life advice quote?
  phrasing_ops: 1
  slug: api-ninjas-com-advice-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The AI API from api-ninjas-com — 5 operation(s) for ai.
  name: api-ninjas-com AI API
  phrasing_intents:
  - id: encodeText
    intent: Encode text into a vector embedding
    question: How do I turn a sentence into a vector for semantic search?
  - id: detectFaces
    intent: Detect faces in an image
    question: Can I find where faces are in a photo?
  - id: extractTextFromImage
    intent: Extract text from an image
    question: How do I read text that's inside a picture?
  - id: detectObjects
    intent: Detect objects in an image
    question: Which objects can be detected in a picture?
  - id: analyzeSentiment
    intent: Analyze the sentiment of text
    question: Is a piece of text positive, negative or neutral?
  phrasing_ops: 5
  slug: api-ninjas-com-ai-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Air Quality API provides the latest air quality information for any city or geographic location in the world. It provides not only the holistic Air Quality Index (AQI) but also concentrations for '
  name: api-ninjas-com Air Quality API
  phrasing_intents:
  - id: getAirQuality
    intent: Get air quality for a city or coordinates
    question: What is the air quality index and pollutant levels in a city?
  phrasing_ops: 1
  slug: api-ninjas-com-air-quality-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Aircraft API provides technical specs on over 900 airplane models, from propeller planes to jumbo jets, and decodes ICAO and IATA aircraft type codes for over 2,600 aircraft types.
  name: api-ninjas-com Aircraft API
  phrasing_intents:
  - id: getAircraft
    intent: Look up aircraft specs by model or ICAO
    question: What are the specs of a Boeing 737?
  phrasing_ops: 1
  slug: api-ninjas-com-aircraft-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Airlines API provides general and detailed fleet information for over 1,000 airlines from small, regional service providers to publicly-traded international carriers.
  name: api-ninjas-com Airlines API
  phrasing_intents:
  - id: getAirlines
    intent: Look up airline fleet information
    question: What fleet size and aircraft does a given airline operate?
  phrasing_ops: 1
  slug: api-ninjas-com-airlines-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Airports API provides vital information on over 85,000 airports, heliports, seaplane bases, and small airfields worldwide. Includes endpoints for IATA/ICAO code conversion, great-circle distance b
  name: api-ninjas-com Airports API
  phrasing_intents:
  - id: getAirports
    intent: Find airports by code, city or country
    question: Which airports serve a given city or country?
  - id: getAirportsList
    intent: List airport codes and names
    question: Can I get a simple list of airport codes and names?
  - id: convertAirportCode
    intent: Convert between IATA and ICAO codes
    question: How do I convert an IATA code to its ICAO code?
  - id: airportDistance
    intent: Calculate distance and flight time between airports
    question: How far apart are two airports and how long does a flight take?
  - id: airportSuggest
    intent: Autocomplete airport search
    question: What airport names match a partial search?
  - id: closestAirport
    intent: Find airports near a coordinate
    question: Which airports are nearest to a given latitude and longitude?
  phrasing_ops: 6
  slug: api-ninjas-com-airports-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: NFL and college football (FBS and FCS) schedules by week, live and final scores by quarter, standings, college rankings, teams and rosters. league defaults to nfl; use league=ncaaf for college footbal
  name: api-ninjas-com American Football API
  phrasing_intents:
  - id: getAmericanFootballGames
    intent: Get American football schedules and scores
    question: What are today's NFL and college football scores?
  - id: getAmericanFootballStandings
    intent: Get league standings
    question: Where does my team rank in the NFL standings?
  - id: getAmericanFootballTeams
    intent: List American football teams
    question: Which teams play in the AFC East division?
  - id: getAmericanFootballPlayers
    intent: Get rosters and player profiles
    question: Who is on the current roster of a team?
  phrasing_ops: 4
  slug: api-ninjas-com-american-football-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Analytics API provides detailed usage analytics and API call history for your account. Track your API consumption, monitor usage patterns, and analyze which APIs you're calling most frequently. Ca
  name: api-ninjas-com Analytics API
  phrasing_intents:
  - id: getAnalytics
    intent: Get my own API usage analytics
    question: Which of my own API calls use the most quota?
  phrasing_ops: 1
  slug: api-ninjas-com-analytics-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Animals API provides interesting scientific facts on thousands of different animal species.
  name: api-ninjas-com Animals API
  phrasing_intents:
  - id: getAnimals
    intent: Look up facts about an animal species
    question: What does a panda eat and how big is it?
  phrasing_ops: 1
  slug: api-ninjas-com-animals-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Baby Names API provides tens of thousands of unique and popular baby names for boys, girls, and gender-neutral names.
  name: api-ninjas-com Baby Names API
  phrasing_intents:
  - id: getBabyNames
    intent: Get baby names
    question: What are the most popular baby names for boys?
  phrasing_ops: 1
  slug: api-ninjas-com-baby-names-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Balance Sheet API returns balance sheet data for any public company listed in the United States, including total assets, current and long-term liabilities, stockholders equity, cash and equivalent
  name: api-ninjas-com Balance Sheet API
  phrasing_intents:
  - id: getBalanceSheet
    intent: Get a company's balance sheet
    question: What does a company's balance sheet look like for a given year?
  - id: getBalanceSheetAvailability
    intent: Check which periods have balance sheet data
    question: Which fiscal years and quarters have balance sheet data for a company?
  phrasing_ops: 2
  slug: api-ninjas-com-balance-sheet-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Bank Holidays API returns each country''s national banking calendar: the days banks are closed for business, in 240+ countries and territories, mostly from 1980 to 2050. It includes bank-only closu'
  name: api-ninjas-com Bank Holidays API
  phrasing_intents:
  - id: getBankHolidays
    intent: List a country's bank holidays for a year
    question: Which bank holidays are observed in the UK this year?
  - id: isBankHoliday
    intent: Check whether a date is a bank holiday
    question: Is Christmas Day a bank holiday in the United Kingdom?
  phrasing_ops: 2
  slug: api-ninjas-com-bank-holidays-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Barcode API generates custom barcodes for any text. It supports multiple barcode types, custom dimensions, and several image formats.
  name: api-ninjas-com Barcode API
  phrasing_intents:
  - id: generateBarcode
    intent: Generate a barcode image
    question: How do I turn a product code into a scannable barcode image?
  phrasing_ops: 1
  slug: api-ninjas-com-barcode-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: MLB schedules, live and final line scores by inning with hits and errors, standings by division, teams and rosters. league defaults to mlb. The free plan covers the current season and masks scores, pe
  name: api-ninjas-com Baseball API
  phrasing_intents:
  - id: getBaseballGames
    intent: Get baseball schedules and scores
    question: What are today's baseball games and scores?
  - id: getBaseballStandings
    intent: Get baseball league standings
    question: Where does my favorite baseball team rank in the league table this season?
  - id: getBaseballTeams
    intent: List baseball teams
    question: Which teams play in a given division?
  - id: getBaseballPlayers
    intent: Get baseball player rosters and profiles
    question: Who is on a team's current roster?
  phrasing_ops: 4
  slug: api-ninjas-com-baseball-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: NBA, WNBA and Division I men's and women's college basketball schedules, live and final scores, standings, college polls, teams and rosters. The free plan covers the current season and masks scores, p
  name: api-ninjas-com Basketball API
  phrasing_intents:
  - id: getBasketballGames
    intent: Get basketball schedules and scores
    question: What were the NBA scores today?
  - id: getBasketballStandings
    intent: Get league standings
    question: Where does my team rank in the NBA standings?
  - id: getBasketballTeams
    intent: List basketball teams
    question: Which teams play in the WNBA?
  - id: getBasketballPlayers
    intent: Get rosters and player profiles
    question: Who is on a team's current roster?
  phrasing_ops: 4
  slug: api-ninjas-com-basketball-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Bible API returns any verse, passage, chapter or book of the Bible as JSON in over 35 public domain translations in 20 languages, a random verse and the verse of the day, keyword, phrase, Strong's
  name: api-ninjas-com Bible API
  phrasing_intents:
  - id: getBiblePassage
    intent: Get Bible verses by reference
    question: How do I read a specific Bible verse like John 3:16?
  - id: searchBible
    intent: Search the Bible for keywords or meaning
    question: How do I find Bible verses that match a keyword or phrase?
  - id: verifyBibleQuote
    intent: Check whether a quote is in the Bible
    question: Is a famous quote actually in the Bible, and where?
  - id: verifyBibleText
    intent: Check quotes in a block of text
    question: How do I check every Bible quote in a long block of text?
  phrasing_ops: 4
  slug: api-ninjas-com-bible-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Bitcoin API provides access to the latest Bitcoin price and market data.
  name: api-ninjas-com Bitcoin API
  phrasing_intents:
  - id: getBitcoinData
    intent: Get the latest Bitcoin price and market data
    question: What is the current Bitcoin price and market data?
  - id: getBitcoinHistoricalData
    intent: Get historical Bitcoin price data
    question: Can I get Bitcoin price history over a past time range?
  - id: getBitcoinTreasury
    intent: Get SEC-reported Bitcoin holdings of companies and ETFs
    question: Which companies and ETFs hold Bitcoin on their balance sheets?
  phrasing_ops: 3
  slug: api-ninjas-com-bitcoin-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The BSB API is a comprehensive BSB lookup and BSB checker tool. Validate any 6-digit Australian BSB number and retrieve the associated bank, branch, address, and supported payment systems.
  name: api-ninjas-com BSB API
  phrasing_intents:
  - id: getBsbInfo
    intent: Look up a bank branch by BSB number
    question: Which bank, branch and address go with an Australian BSB number?
  - id: searchBsb
    intent: Find Australian bank branches by bank, suburb or postcode
    question: What BSB numbers belong to a particular bank?
  phrasing_ops: 2
  slug: api-ninjas-com-bsb-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Bucket List API provides thousands of innovative bucket list ideas for every type of person.
  name: api-ninjas-com Bucket List API
  phrasing_intents:
  - id: getBucketListItem
    intent: Get a random bucket list idea
    question: Can I get a random bucket list idea?
  phrasing_ops: 1
  slug: api-ninjas-com-bucket-list-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Calories Burned API calculates the total calories burned for thousands of sports, exercises, jobs, and everyday activities. It supports custom weight and duration, and can personalize estimates wi
  name: api-ninjas-com Calories Burned API
  phrasing_intents:
  - id: calculateCaloriesBurned
    intent: Estimate calories burned for an activity
    question: How many calories does a 160-pound person burn doing push-ups for 30 minutes?
  - id: listActivities
    intent: List activities supported for calorie burn
    question: Which activities can I use to calculate calories burned?
  phrasing_ops: 2
  slug: api-ninjas-com-calories-burned-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Canada Routing Number API allows you to look up Canadian bank information using a routing number, transit number, or institution number. Our database covers every Canadian bank, credit union, and '
  name: api-ninjas-com Canada Routing Number API
  phrasing_intents:
  - id: getCanadaRoutingNumberInfo
    intent: Look up a Canadian bank branch by routing number
    question: Which Canadian bank and branch does a 9-digit routing number belong to?
  - id: searchCanadaRoutingNumbers
    intent: Search Canadian bank branches by name or location
    question: Which Canadian banks have branches in a given city or postal code?
  phrasing_ops: 2
  slug: api-ninjas-com-canada-routing-number-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: Specifications for cars from over 400 automakers. Look-ups are by name -- make=bmw&model=3-series -- and every car carries a handle you can store. /v2/cars answers a whole question in one call and alw
  name: api-ninjas-com Cars API
  phrasing_intents:
  - id: getV2Cars
    intent: Search or fetch cars by id
    question: How do I look up a car's full specs by its id?
  - id: getV2Carfacets
    intent: List available car values and counts
    question: Which makes and models exist for a given body style?
  - id: getV2Carmakes
    intent: List car manufacturers
    question: Which car manufacturers are in the catalogue?
  - id: getV2Carmodels
    intent: List models for a manufacturer
    question: What models does a given manufacturer make?
  - id: getV2Cargenerations
    intent: List model generations
    question: Which generations exist for a model, and how many cars in each?
  phrasing_ops: 5
  slug: api-ninjas-com-cars-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Cash Flow API returns cash flow statement data for any public company listed in the United States, including operating cash flow, investing cash flow, financing cash flow, free cash flow, capital '
  name: api-ninjas-com Cash Flow API
  phrasing_intents:
  - id: getCashFlow
    intent: Get a company's cash flow statement
    question: How much cash did a company generate from operations in a given year?
  - id: getCashFlowAvailability
    intent: Check which periods have cash flow data
    question: Which fiscal years and quarters have cash flow data for a company?
  phrasing_ops: 2
  slug: api-ninjas-com-cash-flow-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Cats API provides detailed, qualitative information on every recognized cat breed.
  name: api-ninjas-com Cats by API Ninjas API
  phrasing_intents:
  - id: getCats
    intent: Find cat breeds by traits
    question: Which cat breeds are playful and family-friendly?
  - id: getAllCatNames
    intent: List all cat breed names
    question: What are the names of every cat breed in the database?
  phrasing_ops: 2
  slug: api-ninjas-com-cats-by-api-ninjas-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Celebrity API provides the most popular information, such as net worth, profession, and birthday, on famous individuals all around the world. Our comprehensive database contains actors/actresses, '
  name: api-ninjas-com Celebrity API
  phrasing_intents:
  - id: getCelebrity
    intent: Look up a celebrity's net worth and details
    question: What is the net worth of a particular celebrity?
  phrasing_ops: 1
  slug: api-ninjas-com-celebrity-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Chuck Norris REST API provides thousands of funny Chuck Norris jokes for your entertainment app development needs.
  name: api-ninjas-com Chuck Norris API
  phrasing_intents:
  - id: getChuckNorrisJoke
    intent: Get a random Chuck Norris joke
    question: Can I get a random Chuck Norris joke?
  phrasing_ops: 1
  slug: api-ninjas-com-chuck-norris-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The City API provides useful statistics about tens of thousands of cities around the world.
  name: api-ninjas-com City API
  phrasing_intents:
  - id: getCityData
    intent: Find cities by name or population
    question: Which cities have a population between 100,000 and 1 million?
  phrasing_ops: 1
  slug: api-ninjas-com-city-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Cocktail API allows you to search thousands of cocktail recipes by name or ingredients.
  name: api-ninjas-com Cocktail API
  phrasing_intents:
  - id: searchCocktails
    intent: Search cocktail recipes
    question: What cocktails contain a particular ingredient?
  phrasing_ops: 1
  slug: api-ninjas-com-cocktail-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Commodity Price API provides access to real-time and historical commodity prices for dozens of commonly-traded commodities. It also provides access to commodity contract information, full-catalog '
  name: api-ninjas-com Commodity Price API
  phrasing_intents:
  - id: getCurrentCommodityPrice
    intent: Get the current price of a commodity
    question: What is the price of gold today?
  - id: getCommoditySpotPrice
    intent: Get the spot price of a commodity
    question: What is the spot price of Brent crude oil?
  - id: getHistoricalCommodityPrice
    intent: Get a historical price series for a commodity
    question: What has the price of crude oil been over the last year?
  - id: getCommoditySnapshot
    intent: Get current prices for all commodities
    question: What are the current prices for every supported commodity?
  - id: getCommodityContract
    intent: Get price info for a commodity contract
    question: What are the price details for a specific futures contract?
  - id: getCommodityContractList
    intent: List all available commodity contracts
    question: Which commodity contracts are available to query?
  - id: getCommodityForwardCurve
    intent: Get the forward curve for a commodity
    question: What are the active futures contracts for a commodity?
  phrasing_ops: 7
  slug: api-ninjas-com-commodity-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Counter API provides a integer counter service for your application. The counters are stored in our database and can be accessed via IDs unique to the provided API key.
  name: api-ninjas-com Counter API
  phrasing_intents:
  - id: getCounter
    intent: Get or update a stored counter
    question: How do I read a stored integer counter?
  phrasing_ops: 1
  slug: api-ninjas-com-counter-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Country API provides key geographic, demographic, and economic statistics about every country in the world.
  name: api-ninjas-com Country API
  phrasing_intents:
  - id: getAllCountries
    intent: List ISO country codes for all supported countries
    question: What ISO 2-letter country codes exist for every supported country?
  - id: getCountryData
    intent: Get country statistics for a name, currency or GDP range
    question: What GDP, population and unemployment does a country have?
  phrasing_ops: 2
  slug: api-ninjas-com-country-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Country Flag API provides SVG flag images for any country, territory, or area of special interest (over 250 supported). The small file sizes are perfect for displaying flag icons on your website o
  name: api-ninjas-com Country Flag API
  phrasing_intents:
  - id: getAllCountryFlags
    intent: List flag URLs for all countries
    question: Where can I get the SVG flag image URLs for every country?
  - id: getCountryFlag
    intent: Get a country's SVG flag image URLs
    question: How do I get the square and rectangle SVG flags for one country?
  phrasing_ops: 2
  slug: api-ninjas-com-country-flag-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Covid-19 API provides current and historical Covid-19 data for every country in the world. Available data includes confirmed case counts and deaths, and is updated everyday.
  name: api-ninjas-com Covid 19 API
  phrasing_intents:
  - id: getCovidData
    intent: Get daily Covid-19 case or death counts
    question: How many new Covid-19 cases were reported in a country yesterday?
  phrasing_ops: 1
  slug: api-ninjas-com-covid-19-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Crypto Price API provides access to live market prices for several hundred different cryptocurrencies.
  name: api-ninjas-com Crypto Price API
  phrasing_intents:
  - id: getCryptoPriceHistorical
    intent: Get OHLCV historical candles for a crypto
    question: Can I pull hourly candles for Bitcoin over the last month?
  - id: getCryptoPrice
    intent: Get the current price of a cryptocurrency
    question: What is the current market price of Ethereum?
  - id: getCryptoTreasury
    intent: Get corporate crypto holdings from SEC filings
    question: Which US companies hold Bitcoin on their balance sheets?
  phrasing_ops: 3
  slug: api-ninjas-com-crypto-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Crypto Symbols API provides a list of all available cryptocurrency ticker symbols. It can be used in conjunction with the Crypto Price API to retrieve price data.
  name: api-ninjas-com Crypto Symbols API
  phrasing_intents:
  - id: getCryptoSymbols
    intent: List available cryptocurrency symbols
    question: Which cryptocurrency ticker symbols can I request prices for?
  phrasing_ops: 1
  slug: api-ninjas-com-crypto-symbols-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Dad Jokes API provides thousands of hilarious dad jokes for your entertainment apps.
  name: api-ninjas-com Dad Jokes API
  phrasing_intents:
  - id: getDadJoke
    intent: Get a random dad joke
    question: Can I get a single dad joke to lighten the mood?
  phrasing_ops: 1
  slug: api-ninjas-com-dad-jokes-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Day in History API provides historical events that happened on a specific date. Free users receive events for today's date only - premium users can specify custom dates and control pagination.
  name: api-ninjas-com Day in History API
  phrasing_intents:
  - id: getDayInHistory
    intent: Get historical events for a date
    question: What happened on a specific day in history?
  phrasing_ops: 1
  slug: api-ninjas-com-day-in-history-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: This API allows you to check if an email address is from a disposable email provider.
  name: api-ninjas-com Disposable Email Checker by API Ninjas API
  phrasing_intents:
  - id: checkDisposableEmail
    intent: Check if an email is disposable
    question: Is this email address from a disposable email provider?
  phrasing_ops: 1
  slug: api-ninjas-com-disposable-email-checker-by-api-ninjas-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The DNS Lookup API retrieves DNS records for any given domain. Currently supports A, AAAA, CNAME, MX, NS, PTR, SRV, SOA, TXT, and CAA record types.
  name: api-ninjas-com DNS Lookup API
  phrasing_intents:
  - id: getDNSRecords
    intent: Look up DNS records for a domain
    question: What A, AAAA, MX and TXT records does a domain have?
  phrasing_ops: 1
  slug: api-ninjas-com-dns-lookup-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Dogs API provides detailed, qualitative information on over 200 different breeds of dogs.
  name: api-ninjas-com Dogs API
  phrasing_intents:
  - id: getDogs
    intent: Find dog breeds by traits
    question: Which dog breeds are small and shed little?
  - id: getAllDogs
    intent: List every dog breed name
    question: What are all the dog breed names in the database?
  phrasing_ops: 2
  slug: api-ninjas-com-dogs-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Domain API checks domain availability and retrieves basic registration information for any given domain. For detailed domain registration information from the WHOIS protocol, check out our Whois A
  name: api-ninjas-com Domain API
  phrasing_intents:
  - id: getDomainInfo
    intent: Check a domain's availability and registration info
    question: Is a particular domain still available to register?
  phrasing_ops: 1
  slug: api-ninjas-com-domain-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Earnings API provides comprehensive earnings report data for any company, including financial statements, balance sheets, cash flow statements, and key financial metrics. All data is sourced from '
  name: api-ninjas-com Earnings API
  phrasing_intents:
  - id: getEarnings
    intent: Get a company's earnings results
    question: What did a company report for earnings in a given quarter?
  phrasing_ops: 1
  slug: api-ninjas-com-earnings-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Earnings Calendar API provides access to earnings results and upcoming earning dates for all major companies.
  name: api-ninjas-com Earnings Calendar API
  phrasing_intents:
  - id: getEarningsCalendar
    intent: Get past and upcoming earnings reports
    question: Which companies reported earnings on a given date?
  - id: getEarningsCalendarList
    intent: List all companies in the earnings calendar
    question: Which tickers are covered in the earnings calendar?
  - id: getUpcomingEarnings
    intent: List upcoming earnings dates
    question: When are the next earnings dates for a stock?
  phrasing_ops: 3
  slug: api-ninjas-com-earnings-calendar-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Earnings Call Transcript API provides access to full transcripts of earnings calls for major companies every quarter.
  name: api-ninjas-com Earnings Call Transcript API
  phrasing_intents:
  - id: getEarningsTranscript
    intent: Get a company's earnings call transcript
    question: Can I get the full text of a company's quarterly earnings call?
  - id: listEarningsCallTranscripts
    intent: List all earnings call transcripts
    question: Which companies have earnings call transcripts in the database?
  - id: searchEarningsTranscripts
    intent: Find available earnings call transcripts
    question: Which companies held earnings calls on a given date?
  - id: getEarningsCallSpeaker
    intent: Look up an earnings call speaker
    question: Who spoke on a company's earnings call and what is their profile?
  - id: getEarningsCallParticipants
    intent: List executives and analysts on a company's calls
    question: Which executives and analysts appeared on a company's earnings calls?
  phrasing_ops: 5
  slug: api-ninjas-com-earnings-call-transcript-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Electric Vehicle API provides detailed data on electric vehicles including range, battery capacity, charging time, and performance metrics.
  name: api-ninjas-com Electric Vehicle API
  phrasing_intents:
  - id: getElectricVehicleData
    intent: Search electric vehicles by range or year
    question: Which electric cars have a range of over 300 km?
  - id: getElectricVehicleMakes
    intent: List electric vehicle manufacturers
    question: Which car companies make electric vehicles?
  - id: getElectricVehicleModels
    intent: List models for one electric car maker
    question: What models does Tesla offer?
  phrasing_ops: 3
  slug: api-ninjas-com-electric-vehicle-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Entertainment API from api-ninjas-com — 2 operation(s) for entertainment.
  name: api-ninjas-com Entertainment API
  phrasing_intents:
  - id: getEmojis
    intent: Search and list emojis
    question: What emoji matches a given name or Unicode code?
  - id: getHoroscope
    intent: Get the daily horoscope for a zodiac sign
    question: What is today's horoscope for Leo?
  phrasing_ops: 2
  slug: api-ninjas-com-entertainment-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The ETF API provides detailed information about Exchange-Traded Funds including their holdings, expense ratios, assets under management, identifiers, and trailing total-return performance. It also exp
  name: api-ninjas-com ETF API
  phrasing_intents:
  - id: getETFInfo
    intent: Get information about an ETF
    question: What are the holdings, expense ratio and assets under management of an ETF?
  - id: listETFs
    intent: List supported ETF tickers
    question: Which ETF ticker symbols does the ETF API support?
  - id: searchETFs
    intent: Search ETFs by name, AUM or holdings
    question: Which ETFs hold a particular stock in their portfolio?
  phrasing_ops: 3
  slug: api-ninjas-com-etf-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Euribor API provides current Euribor (Euro Interbank Offered Rate) rates for different maturities, from 1 week to 12 months. Euribor is a key benchmark interest rate at which Eurozone banks lend t
  name: api-ninjas-com Euribor API
  phrasing_intents:
  - id: getEuriborRates
    intent: Get current Euribor rates
    question: What is the current Euribor rate for a one-month deposit?
  phrasing_ops: 1
  slug: api-ninjas-com-euribor-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The EV Charger API helps you find electric vehicle charging stations in nearly 100 countries around the world. Get each station's address, coordinates, active status, and connector types and counts.
  name: api-ninjas-com EV Charger API
  phrasing_intents:
  - id: getEVCharger
    intent: Find EV charging stations near a location
    question: Where are the nearest EV charging stations to a latitude and longitude?
  phrasing_ops: 1
  slug: api-ninjas-com-ev-charger-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Exchange Rate API provides exchange rates on global currencies. Choose from hundreds of different currency pairs. Available endpoints: - GET /v1/exchangerate — current exchange rate for a given cu'
  name: api-ninjas-com Exchange Rate API
  phrasing_intents:
  - id: getExchangeRate
    intent: Get the current exchange rate between two currencies
    question: What is the current exchange rate from USD to EUR?
  - id: getHistoricalExchangeRate
    intent: Get daily historical exchange rates
    question: What was the exchange rate between USD and CAD on a past date?
  phrasing_ops: 2
  slug: api-ninjas-com-exchange-rate-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Executive Compensation API returns the pay of named executive officers (CEO, CFO, and the next three highest-paid officers) for US public companies, sourced directly from SEC proxy statements (for
  name: api-ninjas-com Executive Compensation API
  phrasing_intents:
  - id: getExecutiveCompensation
    intent: Get executive compensation for a US company
    question: How much did a company's CEO make last year?
  phrasing_ops: 1
  slug: api-ninjas-com-executive-compensation-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Exercises API provides access to a comprehensive list of thousands of exercises targeting every major muscle group.
  name: api-ninjas-com Exercises API
  phrasing_intents:
  - id: getExercises
    intent: Search exercises by name, type or muscle
    question: Which exercises work out the triceps?
  - id: getAllExercises
    intent: List all exercises for a muscle group
    question: What exercises work the hamstrings?
  phrasing_ops: 2
  slug: api-ninjas-com-exercises-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Facts API provides tons of random interesting facts about science, literature, philosophy, and other cool topics.
  name: api-ninjas-com Facts API
  phrasing_intents:
  - id: getFacts
    intent: Get random facts
    question: Can I get a random fact about animals or history?
  - id: getFactOfTheDay
    intent: Get today's fact of the day
    question: What is the fact of the day?
  phrasing_ops: 2
  slug: api-ninjas-com-facts-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Finance API from api-ninjas-com — 11 operation(s) for finance.
  name: api-ninjas-com Finance API
  phrasing_intents:
  - id: binLookup
    intent: Look up a bank by BIN
    question: Which bank issued a credit card with a given BIN?
  - id: convertCurrency
    intent: Convert an amount between currencies
    question: How do I convert US dollars into euros?
  - id: getCurrencyVolatility
    intent: Get a currency's latest realized volatility
    question: What is the current realized volatility of EUR/USD?
  - id: getCurrencyVolatilityHistorical
    intent: Get a currency's historical volatility time series
    question: How has the volatility of GBP/JPY changed over the past year?
  - id: getCurrencyVolatilityForecast
    intent: Forecast a currency's future volatility
    question: What does the GARCH forecast predict for EUR/USD volatility over the next month?
  - id: getMarketCap
    intent: Get a company's market capitalization
    question: What is the market cap of Tesla stock today?
  - id: getSalesTax
    intent: Get a US sales tax rate for a ZIP code
    question: What is the sales tax rate in a given ZIP code?
  - id: getSalesTaxFiling
    intent: Get US sales tax filing due dates
    question: When are sales tax returns due in California?
  phrasing_ops: 11
  slug: api-ninjas-com-finance-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: Fixtures, live scores and results, league tables, clubs and squads for the Premier League (epl), La Liga (laliga), Bundesliga, Serie A (seriea), Ligue 1 (ligue1), UEFA Champions League (ucl), UEFA Eur
  name: api-ninjas-com Football (Soccer) API
  phrasing_intents:
  - id: getSoccerMatches
    intent: Get football fixtures, live scores and results
    question: What are today's Premier League matches?
  - id: getSoccerStandings
    intent: Get league and conference rankings
    question: How is each team ranked in a soccer league?
  - id: getSoccerClubs
    intent: List football clubs with home venues
    question: Which clubs play in the Bundesliga?
  - id: getSoccerPlayers
    intent: Get rosters and player profiles
    question: Who is on the current roster of a given team?
  phrasing_ops: 4
  slug: api-ninjas-com-football-soccer-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The GDP API provides current and historical GDP (Gross Domestic Product) data for countries around the world.
  name: api-ninjas-com GDP API
  phrasing_intents:
  - id: getGDPData
    intent: Get a country's GDP for a year
    question: What was the GDP of Canada in 2020?
  phrasing_ops: 1
  slug: api-ninjas-com-gdp-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Geocoding API converts between place names and coordinates in both directions: /geocoding turns a city, state, or US ZIP code into latitude and longitude, and /reversegeocoding turns coordinates b'
  name: api-ninjas-com Geocoding API
  phrasing_intents:
  - id: getGeocoding
    intent: Get coordinates for a city or ZIP code
    question: What latitude and longitude does a US city sit at?
  - id: getReverseGeocoding
    intent: Convert coordinates to a place name
    question: Which city and state is at a given latitude and longitude?
  phrasing_ops: 2
  slug: api-ninjas-com-geocoding-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Gold Price API provides access to real-time and historical gold futures prices in the Chicago Mercantile Exchange (CME).
  name: api-ninjas-com Gold Price API
  phrasing_intents:
  - id: getCurrentGoldPrice
    intent: Get the current gold futures price
    question: What is the gold futures price in USD right now?
  - id: getGoldSpotPrice
    intent: Get the current gold spot price
    question: What is the spot price of gold right now in US dollars?
  - id: getHistoricalGoldPrice
    intent: Get historical gold futures price data
    question: What were gold futures prices over the last month?
  phrasing_ops: 3
  slug: api-ninjas-com-gold-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Helicopter API provides detailed technical specs on hundreds of helicopter models.
  name: api-ninjas-com Helicopter API
  phrasing_intents:
  - id: getHelicopterData
    intent: Look up helicopter technical specs
    question: What is the max speed and range of a Robinson R22?
  phrasing_ops: 1
  slug: api-ninjas-com-helicopter-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Hobbies API provides thousands of interesting hobby ideas for all types of environments.
  name: api-ninjas-com Hobbies API
  phrasing_intents:
  - id: getHobby
    intent: Get a random hobby suggestion
    question: What hobby could I try as a new hobby?
  phrasing_ops: 1
  slug: api-ninjas-com-hobbies-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: NHL (ice hockey) schedules, live and final scores by period with overtime and shootouts, standings with points, teams and rosters. league defaults to nhl. The free plan covers the current season and m
  name: api-ninjas-com Hockey API
  phrasing_intents:
  - id: getHockeyGames
    intent: Get hockey schedules and scores
    question: What are today's NHL games and scores?
  - id: getHockeyStandings
    intent: Get league standings
    question: Where does a team rank in its division?
  - id: getHockeyTeams
    intent: List hockey teams
    question: Which teams play in the Eastern Conference?
  - id: getHockeyPlayers
    intent: Get hockey rosters and player profiles
    question: Who is on a team's current roster?
  phrasing_ops: 4
  slug: api-ninjas-com-hockey-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Holidays API provides holiday information for over 230 countries and territories around the world, from 2005 to 2039. The data includes public holidays, religious dates, bank holidays, and many ot
  name: api-ninjas-com Holidays API
  phrasing_intents:
  - id: getHolidays
    intent: List a country's holidays for a year
    question: What holidays are observed in the United States each year?
  - id: isHoliday
    intent: Check whether a date is a holiday
    question: Is a given date a public holiday in a country?
  phrasing_ops: 2
  slug: api-ninjas-com-holidays-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Hospitals API provides detailed information about hospitals in the United States including location, contact information, bed count, and more.
  name: api-ninjas-com Hospitals API
  phrasing_intents:
  - id: getHospitals
    intent: Find US hospitals by name, city or ZIP
    question: Which hospitals are in a given city or ZIP code?
  phrasing_ops: 1
  slug: api-ninjas-com-hospitals-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The IBAN API allows you to look up and validate any International Bank Account Number (IBAN).
  name: api-ninjas-com IBAN API
  phrasing_intents:
  - id: getIBAN
    intent: Validate and decode an IBAN
    question: Is this IBAN valid and where is it issued?
  phrasing_ops: 1
  slug: api-ninjas-com-iban-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Income Statement API returns income statement data for any public company listed in the United States, including revenue, gross profit, operating income, net income, earnings per share, and detail
  name: api-ninjas-com Income Statement API
  phrasing_intents:
  - id: getIncomeStatement
    intent: Get a company's income statement
    question: What were Apple's revenues and net income for fiscal year 2025?
  - id: getIncomeStatementAvailability
    intent: Check which periods have income statement data
    question: Which fiscal quarters have income statement data for Microsoft?
  phrasing_ops: 2
  slug: api-ninjas-com-income-statement-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Income Tax API provides detailed information about current and historical income tax rates for different countries, including federal and state/provincial levels.
  name: api-ninjas-com Income Tax API
  phrasing_intents:
  - id: getIncomeTax
    intent: Get federal and state income tax brackets
    question: What are the federal and state income tax brackets for a given country?
  phrasing_ops: 1
  slug: api-ninjas-com-income-tax-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Income Tax Calculator API calculates detailed tax information based on income, location, and filing status using the latest tax rates for the United States (including state income tax and FICA) an
  name: api-ninjas-com Income Tax Calculator API
  phrasing_intents:
  - id: calculateIncomeTax
    intent: Calculate federal and state income tax
    question: How much federal and state tax would a $75,000 earner owe in California?
  - id: calculatePaycheckWithholding
    intent: Calculate per-paycheck withholding
    question: How much federal and FICA tax is withheld from a biweekly paycheck?
  phrasing_ops: 2
  slug: api-ninjas-com-income-tax-calculator-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Inflation API provides current economic inflation data for major countries, with options for CPI and HICP indicators.
  name: api-ninjas-com Inflation API
  phrasing_intents:
  - id: getCurrentInflation
    intent: Get current inflation data
    question: What is the current inflation rate for a country?
  - id: getHistoricalInflation
    intent: Get historical inflation rates
    question: What were a country's inflation rates over a past period?
  phrasing_ops: 2
  slug: api-ninjas-com-inflation-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Insider Transactions API provides comprehensive insider trading transaction data from SEC filings (Form 3, Form 4, Form 5). Search and filter transactions by company, insider, transaction type, da
  name: api-ninjas-com Insider Transactions API
  phrasing_intents:
  - id: getInsiderTransactions
    intent: List insider trading transactions
    question: Which company insiders bought or sold shares recently?
  - id: getInsiderDetails
    intent: Get detailed transactions for an insider
    question: What did a specific insider buy or sell, with details?
  - id: getInsidersList
    intent: List a company's insiders
    question: Who are the insiders at a given company?
  phrasing_ops: 3
  slug: api-ninjas-com-insider-transactions-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Institutional Holdings API exposes institutional investment-manager holdings parsed from SEC Form 13F-HR filings, sourced directly from SEC EDGAR. Free accounts can query the most recent quarter; '
  name: api-ninjas-com Institutional Holdings API
  phrasing_intents:
  - id: getInstitutionalHoldings
    intent: Get an institutional manager's 13F portfolio
    question: What does a hedge fund own in its 13F filing for a quarter?
  - id: getInstitutionalOwnership
    intent: List institutions holding a stock
    question: Which funds hold a particular stock in their 13F portfolio?
  - id: getInstitutionalInvestors
    intent: Search 13F-filing institutions
    question: Which institutions file 13F forms, and when did they file?
  - id: getInstitutionalMovers
    intent: Rank the biggest institutional buys and exits
    question: What are the largest institutional buys and exits in a quarter?
  phrasing_ops: 4
  slug: api-ninjas-com-institutional-holdings-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Interest Rate API provides current central bank interest rates for over 2 dozen countries, major benchmark rates such as SOFR, EFFR, and EURIBOR, and bank prime / base lending rates for the US, Ca
  name: api-ninjas-com Interest Rate API
  phrasing_intents:
  - id: getCurrentInterestRates
    intent: Get the latest value of a benchmark interest rate
    question: What is the latest value of the SOFR interest rate?
  - id: getHistoricalInterestRates
    intent: Get the published history of an interest rate
    question: Can I see the history of the 3-month Euribor rate?
  phrasing_ops: 2
  slug: api-ninjas-com-interest-rate-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The IP Lookup API provides location information for any valid IP address. It works with both IPv4 and IPv6 addresses.
  name: api-ninjas-com IP Lookup API
  phrasing_intents:
  - id: getIPInfo
    intent: Look up location info for an IP address
    question: Where is a given IP address located?
  phrasing_ops: 1
  slug: api-ninjas-com-ip-lookup-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The IPO API provides access to past, current, and upcoming Initial Public Offerings (IPOs) for U.S. companies. Filter by ticker, CIK, date range, status, deal type, exchange, and industry.
  name: api-ninjas-com IPO API
  phrasing_intents:
  - id: getIpoCalendar
    intent: List IPOs coming up or filed
    question: Which companies are going public this month?
  phrasing_ops: 1
  slug: api-ninjas-com-ipo-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Jokes API provides funny jokes from the Internet about pop culture, science, history, and other awesome topics.
  name: api-ninjas-com Jokes API
  phrasing_intents:
  - id: getJoke
    intent: Get a random joke
    question: Can I get a funny joke about science or history?
  - id: getJokeOfTheDay
    intent: Get today's joke of the day
    question: What is the joke of the day?
  phrasing_ops: 2
  slug: api-ninjas-com-jokes-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'Official WARN Act layoff notices filed with state labor agencies, from every state that publishes WARN notices plus Washington, DC, updated daily: search by company, ticker, state, city, county, ZIP c'
  name: api-ninjas-com Layoff Notices API
  phrasing_intents:
  - id: getLayoffNotices
    intent: Search WARN Act layoff notices
    question: How many workers were laid off by a company in a state last month?
  - id: getLayoffStats
    intent: Count layoff notices and workers affected
    question: How many layoff notices were filed nationally each month last year?
  - id: getLayoffCoverage
    intent: List states with layoff notice coverage
    question: Which states cover WARN notices and when was their latest one?
  phrasing_ops: 3
  slug: api-ninjas-com-layoff-notices-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The LIBOR API provides historical LIBOR (London Interbank Offered Rate) data for all tenors from overnight to 12 months. LIBOR is a key benchmark interest rate at which major global banks lend to one '
  name: api-ninjas-com LIBOR API
  phrasing_intents:
  - id: getHistoricalLiborRates
    intent: Get historical LIBOR rates for a tenor
    question: What was the LIBOR rate for a given tenor over a date range?
  phrasing_ops: 1
  slug: api-ninjas-com-libor-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Logo API provides logo images for tens of thousands of different public and private companies.
  name: api-ninjas-com Logo API
  phrasing_intents:
  - id: getLogos
    intent: Get company logos by name or ticker
    question: Can I get the logo URL for a company by its ticker symbol?
  phrasing_ops: 1
  slug: api-ninjas-com-logo-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Lorem Ipsum API generates configurable lorem ipsum placeholder text for your application.
  name: api-ninjas-com Lorem Ipsum API
  phrasing_intents:
  - id: generateLoremIpsum
    intent: Generate placeholder text
    question: How do I get filler text for a design mockup?
  phrasing_ops: 1
  slug: api-ninjas-com-lorem-ipsum-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Lottery API provides winning numbers, jackpots and draw history for Powerball, Mega Millions and the draw games of every US state lottery, plus Puerto Rico and the US Virgin Islands, including ken
  name: api-ninjas-com Lottery API
  phrasing_intents:
  - id: getLotteryDraw
    intent: Get the latest or dated lottery draw
    question: What were the winning numbers for Powerball last night?
  - id: getLotteryHistoricalDraws
    intent: Get past lottery draws
    question: What were the winning numbers for a game in past draws?
  - id: listLotteryGames
    intent: List lottery games with rules and odds
    question: Which lottery games are covered and what are their odds?
  - id: checkLotteryTicket
    intent: Check a lottery ticket for a prize
    question: Did my Powerball ticket win any prize?
  - id: listLotteryJackpots
    intent: List upcoming lottery jackpots
    question: What is the next advertised jackpot for each active lottery game?
  phrasing_ops: 5
  slug: api-ninjas-com-lottery-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Metals Price API returns live spot prices for gold (XAU), silver (XAG), platinum (XPT), palladium (XPD), copper, and aluminum, with the matching futures price and contract in the same response. Pr
  name: api-ninjas-com Metals Price API
  phrasing_intents:
  - id: getCurrentMetalsPrice
    intent: Get the spot and futures price of a metal
    question: What is the current spot price of gold?
  phrasing_ops: 1
  slug: api-ninjas-com-metals-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Miscellaneous API from api-ninjas-com — 5 operation(s) for miscellaneous.
  name: api-ninjas-com Miscellaneous API
  phrasing_intents:
  - id: getHistoricalEvents
    intent: Search historical events
    question: What happened on a given day in history?
  - id: searchHistoricalFigures
    intent: Search historical people
    question: Who was a famous person born on a certain date?
  - id: getRandomImage
    intent: Get a random royalty-free image
    question: Can I get a random placeholder image of a given category?
  - id: getRandomUsers
    intent: Generate fake user profiles
    question: Can I generate fake test users with names, emails and addresses?
  - id: convertUnit
    intent: Convert a number between units
    question: How do I convert a length from feet to meters?
  phrasing_ops: 5
  slug: api-ninjas-com-miscellaneous-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Mortgage Calculator API provides detailed mortgage and other home financing payment information. It uses the standard mortgage calculation formulas to calculate interest and monthly/annual payment
  name: api-ninjas-com Mortgage Calculator API
  phrasing_intents:
  - id: calculateMortgage
    intent: Calculate monthly and total mortgage payments
    question: What would my monthly payment be on a home with a given interest rate and downpayment?
  phrasing_ops: 1
  slug: api-ninjas-com-mortgage-calculator-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Mortgage Rate API provides access to current and historical mortgage rate data going back decades.
  name: api-ninjas-com Mortgage Rate API
  phrasing_intents:
  - id: getMortgageRate
    intent: Get 30-year and 15-year mortgage rates
    question: What were the 30-year and 15-year fixed mortgage rates on a given day?
  phrasing_ops: 1
  slug: api-ninjas-com-mortgage-rate-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'Look up any US motor carrier, broker or freight forwarder by USDOT or docket (MC) number. Returns identity, operating authority, insurance filings, safety rating, out-of-service status, and crash and '
  name: api-ninjas-com Motor Carrier API
  phrasing_intents:
  - id: getMotorCarrier
    intent: Look up a motor carrier by USDOT or MC number
    question: How do I get the official profile of a motor carrier from its USDOT number?
  - id: searchMotorCarriers
    intent: Search motor carriers by name or attributes
    question: How do I find motor carriers in a particular state or city?
  - id: getMotorCarrierInsurance
    intent: Get a carrier's insurance filings
    question: What insurance coverage does a motor carrier have on file?
  - id: getMotorCarrierSafety
    intent: Get a carrier's crash, inspection and BASIC results
    question: How do I see a motor carrier's crash counts and out-of-service rate?
  - id: getMotorCarrierLinks
    intent: Find carriers linked by address, phone or email
    question: Which motor carriers share the same address or phone number as a carrier?
  phrasing_ops: 5
  slug: api-ninjas-com-motor-carrier-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Motorcycles API provides highly-detailed technical data on over 20,000 motorcycle models from over 600 makes.
  name: api-ninjas-com Motorcycles API
  phrasing_intents:
  - id: searchMotorcycles
    intent: Search motorcycle models by make, model and year
    question: What specs does a 2023 Harley-Davidson Sportster have?
  - id: getMotorcycleMakes
    intent: List motorcycle manufacturers
    question: Which motorcycle brands does the API cover?
  - id: getMotorcycleModels
    intent: List models offered by a manufacturer
    question: What models does Kawasaki currently offer?
  phrasing_ops: 3
  slug: api-ninjas-com-motorcycles-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Mutual Fund API provides detailed information about Mutual Funds including their holdings, expense ratios, assets under management, identifiers, and trailing total-return performance.
  name: api-ninjas-com Mutual Fund API
  phrasing_intents:
  - id: getMutualFund
    intent: Get a mutual fund's holdings and performance
    question: What does a mutual fund hold and what is its expense ratio?
  phrasing_ops: 1
  slug: api-ninjas-com-mutual-fund-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The MX Lookup API retrieves mail exchange (MX) records for any given domain.
  name: api-ninjas-com MX Lookup API
  phrasing_intents:
  - id: getMXRecords
    intent: Look up a domain's mail-exchange servers
    question: Which mail servers accept email for a given domain?
  phrasing_ops: 1
  slug: api-ninjas-com-mx-lookup-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'Look up any North American Industry Classification System (NAICS) 2022 code: official title, description, full hierarchy, over 20,000 official Census index terms and the official cross-reference rules'
  name: api-ninjas-com NAICS Code API
  phrasing_intents:
  - id: getNaics
    intent: Look up a NAICS code
    question: What does a given NAICS code cover, and what is its full hierarchy?
  - id: searchNaics
    intent: Search NAICS codes by keyword
    question: Which NAICS codes match a keyword like 'software development'?
  - id: getNaicsSizeStandard
    intent: Get the SBA size standard for a NAICS code
    question: What size standard does the SBA set for a given NAICS code?
  - id: classifyNaics
    intent: Classify a business description to a NAICS code
    question: Which NAICS code best fits a business description?
  - id: getNaicsRisk
    intent: Get a KYC risk profile for an industry
    question: Is a given NAICS code high-risk for money services or cash?
  phrasing_ops: 5
  slug: api-ninjas-com-naics-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Nutrition API extracts nutrition information from text using natural language processing. It can read any text and calculate the corresponding nutrition data, automatically scaling the nutrition d
  name: api-ninjas-com Nutrition API
  phrasing_intents:
  - id: getNutrition
    intent: Extract nutrition from free-form text
    question: How do I get nutrition facts from a grocery list typed in plain text?
  - id: getNutritionItem
    intent: Get nutrition for one food at a quantity
    question: How many calories are in one cup of cooked rice?
  - id: getNutritionBarcode
    intent: Look up packaged food nutrition by barcode
    question: What are the nutrition facts for a product when I scan its barcode?
  phrasing_ops: 3
  slug: api-ninjas-com-nutrition-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Oil Price API provides real-time and historical prices for the major crude oil and energy benchmarks: WTI crude oil, Brent crude oil, natural gas, heating oil, and RBOB gasoline. Prices are return'
  name: api-ninjas-com Oil Price API
  phrasing_intents:
  - id: getCurrentOilPrice
    intent: Get today's benchmark oil price
    question: What is the price of Brent crude today?
  - id: getOilSpotPrice
    intent: Get the official daily oil spot price
    question: What is the official daily spot price for WTI at its delivery hub?
  - id: getHistoricalOilPrice
    intent: Get historical oil benchmark prices
    question: What were the daily oil prices for Brent last month?
  phrasing_ops: 3
  slug: api-ninjas-com-oil-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Password Generator API auto-generates random passwords that are incredibly hard to guess.
  name: api-ninjas-com Password Generator API
  phrasing_intents:
  - id: generatePassword
    intent: Generate a random password
    question: Can I generate a random password of a specific length?
  phrasing_ops: 1
  slug: api-ninjas-com-password-generator-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Phone Lookup API returns line intelligence for a phone number: carrier, line type, VOIP status, and MCC/MNC, worldwide.'
  name: api-ninjas-com Phone Lookup API
  phrasing_intents:
  - id: phoneLookup
    intent: Look up a phone number's carrier and line type
    question: Which carrier and line type does a phone number belong to?
  phrasing_ops: 1
  slug: api-ninjas-com-phone-lookup-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The PIN Code API looks up Indian PIN codes (Postal Index Numbers) and returns the city, district, state and coordinates. One PIN code often covers several post offices and localities, so responses are
  name: api-ninjas-com PIN Code API
  phrasing_intents:
  - id: getPinCode
    intent: Look up an Indian PIN code
    question: What locations does a given Indian PIN code cover?
  phrasing_ops: 1
  slug: api-ninjas-com-pin-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Places API from api-ninjas-com — 2 operation(s) for places.
  name: api-ninjas-com Places API
  phrasing_intents:
  - id: getCounty
    intent: Look up a county's details
    question: What is the population and area of a given county?
  - id: getUnemploymentData
    intent: Get a country's unemployment rate
    question: What is the national unemployment rate for a country?
  phrasing_ops: 2
  slug: api-ninjas-com-places-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Planets API provides key statistics for thousands of planets and exoplanets discovered in the known universe.
  name: api-ninjas-com Planets API
  phrasing_intents:
  - id: getV1Planets
    intent: List exoplanets matching criteria
    question: Which exoplanets are between 1 and 2 times Jupiter's mass?
  phrasing_ops: 1
  slug: api-ninjas-com-planets-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Population API provides historical, current, and projected future population statistics about every country in the world.
  name: api-ninjas-com Population API
  phrasing_intents:
  - id: getPopulationData
    intent: Get population statistics for countries
    question: What is the population of Japan?
  phrasing_ops: 1
  slug: api-ninjas-com-population-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Postal Code API enables you to look up detailed information for postal codes in Canada. You can input postal codes directly, or search for postal codes using city and province parameters.
  name: api-ninjas-com Postal Code API
  phrasing_intents:
  - id: getPostalCode
    intent: Look up a Canadian postal code
    question: What city and province does a Canadian postal code belong to?
  phrasing_ops: 1
  slug: api-ninjas-com-postal-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Property Tax API allows you to retrieve property tax rates for different locations in the United States by specifying parameters such as state, county, city, or zip. You can input location details
  name: api-ninjas-com Property Tax API
  phrasing_intents:
  - id: getPropertyTax
    intent: Get property tax rates by ZIP code
    question: What is the median property tax rate in a ZIP code?
  phrasing_ops: 1
  slug: api-ninjas-com-property-tax-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Public Holidays API provides the statutory days off for 240+ countries and territories, including regional holidays for states and provinces and the day a holiday is observed when it falls on a we
  name: api-ninjas-com Public Holidays API
  phrasing_intents:
  - id: getPublicHolidays
    intent: List a country's public holidays for a year
    question: Which public holidays fall in the United States this year?
  - id: isPublicHoliday
    intent: Check if a date is a public holiday
    question: Is a given date a public holiday in a country?
  phrasing_ops: 2
  slug: api-ninjas-com-public-holidays-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The QRCode API generates custom QR codes for any content. It supports custom colors, size, and several image formats.
  name: api-ninjas-com QR Code API
  phrasing_intents:
  - id: generateQRCode
    intent: Generate a QR code image
    question: How do I turn a URL into a scannable QR code?
  phrasing_ops: 1
  slug: api-ninjas-com-qr-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Quotes API provides tens of thousands of carefully curated, aphoristic quotes from famous people throughout history. All quotes are pre-vetted and pre-processed by our data team to ensure quality '
  name: api-ninjas-com Quotes API
  phrasing_intents:
  - id: getQuotes
    intent: List quotes in a stable paginated order
    question: How do I get a page of quotes sorted in a deterministic order?
  - id: getRandomQuotes
    intent: Get a random selection of quotes
    question: Can I get a random quote that isn't in a given category?
  - id: getQuoteOfTheDay
    intent: Get today's daily quote
    question: What quote is featured today?
  - id: getQuoteAuthors
    intent: List authors with many aphorisms
    question: Which authors have the most aphoristic quotes in the database?
  phrasing_ops: 4
  slug: api-ninjas-com-quotes-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Random Word API generates unique and interesting words for songs, games, and education applications.
  name: api-ninjas-com Random Word API
  phrasing_intents:
  - id: getRandomWord
    intent: Get a random word
    question: Can I get a random word from the dictionary?
  phrasing_ops: 1
  slug: api-ninjas-com-random-word-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Recipe API provides access to hundreds of thousands of creative recipes from all cuisines with detailed nutrition information.
  name: api-ninjas-com Recipe API
  phrasing_intents:
  - id: getRecipes
    intent: Search recipes by title or ingredients
    question: How do I find recipes that contain a given ingredient?
  phrasing_ops: 1
  slug: api-ninjas-com-recipe-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Rhyme API allows you to look up rhyming words for any given English word.
  name: api-ninjas-com Rhyme API
  phrasing_intents:
  - id: getRhyme
    intent: Get rhyming words for a word
    question: What rhymes with the word 'cat'?
  phrasing_ops: 1
  slug: api-ninjas-com-rhyme-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Riddles API provides quality riddles perfect for entertainment apps.
  name: api-ninjas-com Riddles API
  phrasing_intents:
  - id: getRiddles
    intent: Get random riddles
    question: Can I get a riddle to tell at a party?
  phrasing_ops: 1
  slug: api-ninjas-com-riddles-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Routing Number API allows you to look up bank information using routing numbers. Our database contains over 28,000 routing numbers from banks across the United States.
  name: api-ninjas-com Routing Number API
  phrasing_intents:
  - id: getBankInfo
    intent: Look up a bank by routing number
    question: Which bank has a given 9-digit routing number?
  - id: searchBanks
    intent: Search US banks by name, city or ZIP
    question: Which banks operate in a particular city or state?
  phrasing_ops: 2
  slug: api-ninjas-com-routing-number-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Sales Tax Calculator API provides accurate and detailed sales tax calculations for any purchase amount in the United States, including tax breakdowns and total amounts.
  name: api-ninjas-com Sales Tax Calculator by API Ninjas API
  phrasing_intents:
  - id: calculateSalesTax
    intent: Calculate sales tax for a purchase
    question: How much sales tax do I owe on a $200 purchase in Chicago?
  phrasing_ops: 1
  slug: api-ninjas-com-sales-tax-calculator-by-api-ninjas-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Sanctions Screening API screens a name (person, entity, vessel, or aircraft) against major government sanctions lists with fuzzy name matching and returns ranked matches with confidence scores. Av
  name: api-ninjas-com Sanctions Screening API
  phrasing_intents:
  - id: screenSanctions
    intent: Screen a name against sanctions lists
    question: Is this person on any sanctions lists?
  phrasing_ops: 1
  slug: api-ninjas-com-sanctions-screening-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The SEC API allows you to search millions of SEC filings from thousands of public companies.
  name: api-ninjas-com SEC API
  phrasing_intents:
  - id: searchSEC
    intent: Search SEC filings for a company
    question: What has Apple filed with the SEC this year?
  phrasing_ops: 1
  slug: api-ninjas-com-sec-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: Official US short interest as reported to FINRA under Rule 4560, covering 22,000+ exchange-listed and OTC equity securities with history back to December 2017. Enriched with data FINRA does not publis
  name: api-ninjas-com Short Interest API
  phrasing_intents:
  - id: getShortInterest
    intent: Get short interest for a stock
    question: What is the short interest and short percent of float for a stock?
  - id: getShortInterestScreener
    intent: Rank stocks by short interest
    question: Which stocks have the highest short percent of float?
  - id: getShortVolume
    intent: Get daily short sale volume
    question: What is the daily short sale volume for a stock?
  - id: getFailsToDeliver
    intent: Get SEC fails to deliver
    question: Which stocks failed to settle on their contractual date?
  - id: getShortInterestCalendar
    intent: Get the short interest calendar
    question: When are short interest settlements and publication dates?
  phrasing_ops: 5
  slug: api-ninjas-com-short-interest-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Sort Code API allows you to look up and validate any UK sort code. Free sort code checker and sort code lookup for every UK bank branch.
  name: api-ninjas-com Sort Code API
  phrasing_intents:
  - id: getSortCodeInfo
    intent: Look up a UK sort code
    question: Which bank and branch does a UK sort code belong to?
  - id: searchSortCodes
    intent: Find UK bank branches by bank, city or postcode
    question: Which branches of a bank are in a city or postcode area?
  phrasing_ops: 2
  slug: api-ninjas-com-sort-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Spell Check API checks spelling and provides corrections for any text.
  name: api-ninjas-com Spell Check API
  phrasing_intents:
  - id: spellCheck
    intent: Check spelling and suggest corrections
    question: How do I fix a misspelled word in a short phrase?
  phrasing_ops: 1
  slug: api-ninjas-com-spell-check-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'All-sports endpoints: schedules, live and final scores, standings, teams and rosters for any league of any sport. Each sport also has its own API (Football (Soccer), American Football, Basketball, Hoc'
  name: api-ninjas-com Sports API
  phrasing_intents:
  - id: getSportsGames
    intent: Get a team's schedule or a league's standings
    question: What are today's games in a league?
  - id: getSportsStandings
    intent: Get league standings
    question: Which team leads the league standings?
  - id: listSportsTeams
    intent: List teams in a league
    question: Which teams play in a league?
  - id: getSportsPlayers
    intent: Get rosters and player profiles
    question: Who is on a team's roster?
  phrasing_ops: 4
  slug: api-ninjas-com-sports-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Stars API provides key statistics for thousands of stars discovered in the known universe.
  name: api-ninjas-com Stars API
  phrasing_intents:
  - id: getV1Stars
    intent: Find stars by name, constellation or brightness
    question: Which stars are in the Orion constellation?
  phrasing_ops: 1
  slug: api-ninjas-com-stars-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Stock Exchange API provides comprehensive information about over 100 markets around the world, including trading hours, location details, and number of listings.
  name: api-ninjas-com Stock Exchange API
  phrasing_intents:
  - id: getStockExchange
    intent: Look up a stock exchange by MIC, name, city or country
    question: Which exchange has MIC XNYS and what are its trading hours?
  - id: getAllStockExchanges
    intent: List every supported stock exchange
    question: What stock exchanges does the API support in total?
  - id: getStockExchangeHours
    intent: Check whether stock exchanges are open on a date or time
    question: Is the stock market open today?
  - id: getStockExchangeHolidays
    intent: Get a stock exchange's holiday calendar
    question: When is the New York Stock Exchange closed for holidays?
  phrasing_ops: 4
  slug: api-ninjas-com-stock-exchange-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Stock News API returns the latest stock-market news headlines aggregated from major financial publishers, optionally filtered by one or more ticker symbols. Results are always sorted most recent f
  name: api-ninjas-com Stock News API
  phrasing_intents:
  - id: getStockNews
    intent: Get the latest stock news headlines
    question: What are the most recent headlines about a stock?
  phrasing_ops: 1
  slug: api-ninjas-com-stock-news-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Stock Price API provides access to real-time and historical stock market prices for companies in every major exchange around the world. Market index prices are also available.
  name: api-ninjas-com Stock Price API
  phrasing_intents:
  - id: getCurrentStockPrice
    intent: Get the current price of a stock
    question: What is the stock price of AAPL right now?
  - id: getHistoricalStockPrice
    intent: Get historical stock price bars
    question: How has a stock's price moved over time?
  - id: getStockPriceList
    intent: List all available companies and tickers
    question: Which companies can I look up stock prices for?
  phrasing_ops: 3
  slug: api-ninjas-com-stock-price-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The Stock Split API provides historical and upcoming stock split data for companies listed on the world''s largest stock exchanges. Look up a company''s full split history by ticker, or query a forward '
  name: api-ninjas-com Stock Split API
  phrasing_intents:
  - id: getStockSplit
    intent: Get stock split records
    question: What stock splits happened for a company last year?
  phrasing_ops: 1
  slug: api-ninjas-com-stock-split-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Sudoku API allows you to generate and solve Sudoku puzzles of various sizes and difficulty levels.
  name: api-ninjas-com Sudoku API
  phrasing_intents:
  - id: generateSudoku
    intent: Generate a new Sudoku puzzle
    question: Can I generate a new Sudoku puzzle at a given difficulty?
  - id: solveSudoku
    intent: Solve an existing Sudoku puzzle
    question: How do I solve a Sudoku puzzle I already have?
  phrasing_ops: 2
  slug: api-ninjas-com-sudoku-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The SWIFT Code API allows you to find the SWIFT (also known as BIC or Business Identifier Code) for any bank in the world. Our database contains hundreds of thousands of different bank branches on fil
  name: api-ninjas-com SWIFT Code API
  phrasing_intents:
  - id: findSwiftCodes
    intent: Find SWIFT codes for a bank
    question: What SWIFT code does a bank have?
  phrasing_ops: 1
  slug: api-ninjas-com-swift-code-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Text API from api-ninjas-com — 4 operation(s) for text.
  name: api-ninjas-com Text API
  phrasing_intents:
  - id: getDefinition
    intent: Look up a word's definition
    question: What does a given word mean?
  - id: filterProfanity
    intent: Censor profanity in text
    question: How do I censor swear words in a message?
  - id: detectLanguage
    intent: Detect the language of text
    question: Which language is a piece of text written in?
  - id: getThesaurus
    intent: Get synonyms and antonyms for a word
    question: What words mean the same as a given word?
  phrasing_ops: 4
  slug: api-ninjas-com-text-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Text Similarity API computes the similarity score between two pieces of text using state-of-the-art NLP machine learning models.
  name: api-ninjas-com Text Similarity API
  phrasing_intents:
  - id: computeTextSimilarity
    intent: Compute a similarity score between two texts
    question: How similar are two sentences or paragraphs?
  phrasing_ops: 1
  slug: api-ninjas-com-text-similarity-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Ticker API provides comprehensive company profile information for publicly traded companies, including executive details, financial metrics, identifiers, and contact information.
  name: api-ninjas-com Ticker API
  phrasing_intents:
  - id: getTicker
    intent: Get a company's profile from its ticker
    question: What does the company behind a ticker symbol do, and who runs it?
  - id: searchTickers
    intent: Find ticker symbols by company name
    question: Which ticker symbol belongs to a company I know by name?
  phrasing_ops: 2
  slug: api-ninjas-com-ticker-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Timezone API provides timezone and time offset data for any latitude/longitude coordinates or city in the world.
  name: api-ninjas-com Timezone API
  phrasing_intents:
  - id: getTimezone
    intent: Look up a timezone and local time
    question: What timezone and local time is it in Paris right now?
  phrasing_ops: 1
  slug: api-ninjas-com-timezone-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Transportation API from api-ninjas-com — 1 operation(s) for transportation.
  name: api-ninjas-com Transportation API
  phrasing_intents:
  - id: vinLookup
    intent: Look up a vehicle by VIN
    question: What year, make and model does a VIN decode to?
  phrasing_ops: 1
  slug: api-ninjas-com-transportation-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'Current and historical U.S. Treasury yield curve: nominal Constant Maturity Treasury (CMT) par yields (1 month to 30 years), the real (TIPS) yield curve, and Treasury bill rates, with precomputed 2s10'
  name: api-ninjas-com Treasury Yield API
  phrasing_intents:
  - id: getTreasuryYield
    intent: Get the US Treasury yield curve for a day
    question: What is the US Treasury yield curve today?
  - id: getTreasuryYieldHistorical
    intent: Get a Treasury yield time series over a date range
    question: How has the Treasury yield curve moved over a date range?
  phrasing_ops: 2
  slug: api-ninjas-com-treasury-yield-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Trivia API provides random trivia questions and answers from a large database. Topics include science, literature, philosophy, and more.
  name: api-ninjas-com Trivia API
  phrasing_intents:
  - id: getTrivia
    intent: Get a random trivia question
    question: Can I get a random trivia question on a particular category?
  - id: getTriviaOfTheDay
    intent: Get today's trivia question
    question: What trivia question is the same for everyone today?
  phrasing_ops: 2
  slug: api-ninjas-com-trivia-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: 'The University API provides information about over 80,000 universities, colleges and other institutions of higher learning in 227 countries and territories, including native-language names, acronyms, '
  name: api-ninjas-com University API
  phrasing_intents:
  - id: getUniversities
    intent: Search universities and colleges worldwide
    question: Which universities in a given city or state are listed?
  phrasing_ops: 1
  slug: api-ninjas-com-university-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The URL Lookup API provides location information for any valid URL or domain name, including geographical coordinates, city, country, and details about the ISP.
  name: api-ninjas-com URL Lookup API
  phrasing_intents:
  - id: getUrlInfo
    intent: Look up location and ISP details for a URL
    question: Where is a website hosted, and what ISP does it use?
  phrasing_ops: 1
  slug: api-ninjas-com-url-lookup-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The User Agent API from api-ninjas-com — 2 operation(s) for user agent.
  name: api-ninjas-com User Agent API
  phrasing_intents:
  - id: parseUserAgent
    intent: Parse a user agent string
    question: How do I tell which browser and OS a user agent string came from?
  - id: generateUserAgent
    intent: Generate a user agent string
    question: Can I generate a user agent string for a specific browser or OS?
  phrasing_ops: 2
  slug: api-ninjas-com-user-agent-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Validate Email API allows you to check whether a given email address is valid and return its metadata. This API will check the formatting of the email and the existence of DNS records for the doma
  name: api-ninjas-com Validate Email API
  phrasing_intents:
  - id: validateEmail
    intent: Check if an email address is valid
    question: Is this email address syntactically valid and deliverable?
  phrasing_ops: 1
  slug: api-ninjas-com-validate-email-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Validate Phone API allows you to check whether a given phone number is valid and return its metadata.
  name: api-ninjas-com Validate Phone API
  phrasing_intents:
  - id: validatePhone
    intent: Validate a phone number and get its country
    question: Is this phone number valid and in which country is it?
  phrasing_ops: 1
  slug: api-ninjas-com-validate-phone-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The VAT API from api-ninjas-com — 1 operation(s) for vat.
  name: api-ninjas-com VAT API
  phrasing_intents:
  - id: getVATRates
    intent: Get VAT rates for an EU country
    question: What VAT rates apply in France right now?
  phrasing_ops: 1
  slug: api-ninjas-com-vat-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The VAT Validation API validates EU VAT numbers with instant format and checksum checks and live EU registry status. It always returns an answer — cached last-known-good results are served when a nati
  name: api-ninjas-com VAT Validation API
  phrasing_intents:
  - id: validateVATNumber
    intent: Check an EU VAT number
    question: Is this VAT number valid in the EU?
  phrasing_ops: 1
  slug: api-ninjas-com-vat-validation-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Weather API provides the latest weather, forecast, and historical weather data for any city or geographic location in the world.
  name: api-ninjas-com Weather API
  phrasing_intents:
  - id: getCurrentWeather
    intent: Get current weather for a location
    question: What is the current temperature and wind in Paris?
  - id: getWeatherForecast
    intent: Get a 5-day weather forecast
    question: What will the weather be like over the next five days in Tokyo?
  - id: getWeatherIcons
    intent: Download the weather icon catalog
    question: Where do I get the weather icons used in the API?
  phrasing_ops: 3
  slug: api-ninjas-com-weather-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Web Scraper API provides web scraper services to retrieve HTML and plaintext data from any website URL.
  name: api-ninjas-com Web Scraper API
  phrasing_intents:
  - id: scrapeData
    intent: Scrape the visible text from a web page
    question: How do I get just the visible text from a web page?
  phrasing_ops: 1
  slug: api-ninjas-com-web-scraper-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Webpage API provides services to retrieve URL information and web page metadata from any website URL. All web page metadata is retrieved live from the URL by loading and parsing the page.
  name: api-ninjas-com Webpage API
  phrasing_intents:
  - id: getWebpageMetadata
    intent: Get metadata for a web page
    question: What title and description does a web page have?
  phrasing_ops: 1
  slug: api-ninjas-com-webpage-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Whois API retrieves domain registration information for any given domain using the WHOIS protocol.
  name: api-ninjas-com Whois API
  phrasing_intents:
  - id: getWhois
    intent: Get WHOIS registration details for a domain
    question: When does a domain expire and who registered it?
  phrasing_ops: 1
  slug: api-ninjas-com-whois-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Working Days API provides working and non-working days (weekends and public holidays) for 240+ countries and territories. It uses each country's own weekend, including regional weekend rules, coun
  name: api-ninjas-com Working Days API
  phrasing_intents:
  - id: getWorkingDays
    intent: Get a country's working and non-working days
    question: Which days are working days in the United States this year?
  - id: isWorkingDay
    intent: Check if a specific date is a working day
    question: Is a given date a working day in a country?
  phrasing_ops: 2
  slug: api-ninjas-com-working-days-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The World Time API provides the current date and time for any city, latitude/longitude coordinates or timezone in the world.
  name: api-ninjas-com World Time API
  phrasing_intents:
  - id: getWorldTime
    intent: Get the current time for a location
    question: What time is it in Paris right now?
  phrasing_ops: 1
  slug: api-ninjas-com-world-time-api
- baseURL: https://api.api-ninjas.com
  baseurl_source: declared
  description: The Zip Code API enables you to look up detailed information for every ZIP Code in the United States. You can input ZIP Codes directly, or search for ZIP Codes using city and state parameters.
  name: api-ninjas-com Zip Code API
  phrasing_intents:
  - id: getV1Zipcode
    intent: Look up ZIP code details
    question: What city and state does a ZIP code belong to?
  phrasing_ops: 1
  slug: api-ninjas-com-zip-code-api
artifact_total: 217
common:
- group: other
  href: https://artifacts.apis.io/api-ninjas-com/capabilities/api-ninjas-com-capability-edges.yml
  title: api-ninjas-com Business Capability Map
  type: CapabilityMap
  url: capabilities/api-ninjas-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/api-ninjas-com/agentic-access/api-ninjas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-ninjas-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/api-ninjas-com/plans/api-ninjas-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-ninjas-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/rules/api-ninjas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/api-ninjas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/json-ld/api-ninjas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/api-ninjas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/vocabulary/api-ninjas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-ninjas-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/api-ninjas-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/data-model/api-ninjas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-ninjas-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/api-ninjas-com/changelog/api-ninjas-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/api-ninjas-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/api-ninjas-com/authentication/api-ninjas-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-ninjas-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/errors/api-ninjas-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-ninjas-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-ninjas-com/conformance/api-ninjas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-ninjas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-ninjas-com/llms/api-ninjas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-ninjas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/api-ninjas-com/hosts/api-ninjas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-ninjas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-ninjas-com/vendors/api-ninjas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-ninjas-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api-ninjas.com/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://api-ninjas.com/status
- group: start
  title: ''
  type: Login
  url: https://api-ninjas.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-ninjas.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://api-ninjas.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/api-ninjas-com/security/api-ninjas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-ninjas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api-ninjas.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://api-ninjas.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://api-ninjas.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/API-Ninjas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api-ninjas.com/privacy
- group: commercial
  href: https://artifacts.apis.io/api-ninjas-com/terms/api-ninjas-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/api-ninjas-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/api-ninjas-com/privacy/api-ninjas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/api-ninjas-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/api-ninjas-com/eligibility/api-ninjas-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/api-ninjas-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/api-ninjas-com/ai-preferences/api-ninjas-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/api-ninjas-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/api-ninjas-com/data-license/api-ninjas-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/api-ninjas-com-data-license.yml
created: '2026-10-30'
description: API Ninjas provides over 100 production‑ready first‑party APIs covering finance, weather, sports, and more. Built in‑house from primary sources such as SEC filings, government datasets, and other authoritative data, the APIs deliver accurate, up‑to‑date information. The company offers transparent pricing, zero data retention, GDPR/CCPA compliance, and an SLA of up to 99.99% uptime, with support from the engineering team.
finops:
- has_sources: true
  method: derived
  name: api-ninjas-com Finops
  primary_unit: subscription
  service_category: ''
  slug: api-ninjas-com-finops
  template: false
image: https://api-ninjas.com/images/og-default.jpg
json_schemas:
- name: ActivitiesListResponse
  property_count: 0
  slug: api-ninjas-com-activities-list-response
- name: AirQualityResponse
  property_count: 7
  slug: api-ninjas-com-air-quality-response
- name: AircraftResponse
  property_count: 0
  slug: api-ninjas-com-aircraft-response
- name: Airline
  property_count: 10
  slug: api-ninjas-com-airline
- name: AirportConvert
  property_count: 21
  slug: api-ninjas-com-airport-convert
- name: AirportDistance
  property_count: 6
  slug: api-ninjas-com-airport-distance
- name: Airport
  property_count: 28
  slug: api-ninjas-com-airport
- name: AirportSuggestItem
  property_count: 8
  slug: api-ninjas-com-airport-suggest-item
- name: AmericanFootballGame
  property_count: 26
  slug: api-ninjas-com-american-football-game
- name: AmericanFootballPlayer
  property_count: 18
  slug: api-ninjas-com-american-football-player
- name: AmericanFootballStanding
  property_count: 35
  slug: api-ninjas-com-american-football-standing
- name: AmericanFootballTeam
  property_count: 14
  slug: api-ninjas-com-american-football-team
- name: AnalyticsResponse
  property_count: 8
  slug: api-ninjas-com-analytics-response
- name: BalanceSheetAvailabilityResponse
  property_count: 2
  slug: api-ninjas-com-balance-sheet-availability-response
- name: BalanceSheetResponse
  property_count: 3
  slug: api-ninjas-com-balance-sheet-response
- name: BankHoliday
  property_count: 9
  slug: api-ninjas-com-bank-holiday
- name: BaseballGame
  property_count: 25
  slug: api-ninjas-com-baseball-game
- name: BaseballPlayer
  property_count: 17
  slug: api-ninjas-com-baseball-player
- name: BaseballStanding
  property_count: 23
  slug: api-ninjas-com-baseball-standing
- name: BaseballTeam
  property_count: 11
  slug: api-ninjas-com-baseball-team
- name: BasketballGame
  property_count: 25
  slug: api-ninjas-com-basketball-game
- name: BasketballPlayer
  property_count: 18
  slug: api-ninjas-com-basketball-player
- name: BasketballStanding
  property_count: 34
  slug: api-ninjas-com-basketball-standing
- name: BasketballTeam
  property_count: 13
  slug: api-ninjas-com-basketball-team
- name: BiblePassageResponse
  property_count: 4
  slug: api-ninjas-com-bible-passage-response
- name: BibleSearchResponse
  property_count: 7
  slug: api-ninjas-com-bible-search-response
- name: BibleVerifyRequest
  property_count: 4
  slug: api-ninjas-com-bible-verify-request
- name: BibleVerifyResponse
  property_count: 11
  slug: api-ninjas-com-bible-verify-response
- name: BibleVerifyTextResponse
  property_count: 2
  slug: api-ninjas-com-bible-verify-text-response
- name: BitcoinResponse
  property_count: 7
  slug: api-ninjas-com-bitcoin-response
- name: BranchInfo
  property_count: 13
  slug: api-ninjas-com-branch-info
- name: CaloriesBurnedResponse
  property_count: 0
  slug: api-ninjas-com-calories-burned-response
- name: CanadaRoutingNumberOpenapi_BranchInfo
  property_count: 12
  slug: api-ninjas-com-canada-routing-number-openapi-branch-info
- name: Car
  property_count: 28
  slug: api-ninjas-com-car
- name: CashFlowAvailabilityResponse
  property_count: 2
  slug: api-ninjas-com-cash-flow-availability-response
- name: CashFlowResponse
  property_count: 3
  slug: api-ninjas-com-cash-flow-response
- name: Celebrity
  property_count: 9
  slug: api-ninjas-com-celebrity
- name: ClosestAirport
  property_count: 24
  slug: api-ninjas-com-closest-airport
- name: CommodityBatchPriceItem
  property_count: 10
  slug: api-ninjas-com-commodity-batch-price-item
- name: CommodityForwardCurveResponse
  property_count: 8
  slug: api-ninjas-com-commodity-forward-curve-response
- name: CommodityPriceResponse
  property_count: 16
  slug: api-ninjas-com-commodity-price-response
- name: CommoditySnapshotItem
  property_count: 10
  slug: api-ninjas-com-commodity-snapshot-item
- name: CommoditySpotResponse
  property_count: 17
  slug: api-ninjas-com-commodity-spot-response
- name: CountryFlagResponse
  property_count: 3
  slug: api-ninjas-com-country-flag-response
- name: CountryResponse
  property_count: 41
  slug: api-ninjas-com-country-response
- name: CovidData
  property_count: 3
  slug: api-ninjas-com-covid-data
- name: CryptoPriceResponse
  property_count: 4
  slug: api-ninjas-com-crypto-price-response
- name: CryptoTreasuryResponse
  property_count: 6
  slug: api-ninjas-com-crypto-treasury-response
- name: EmbeddingsResponse
  property_count: 1
  slug: api-ninjas-com-embeddings-response
- name: FaceDetectResponse
  property_count: 0
  slug: api-ninjas-com-face-detect-response
- name: FacetValue
  property_count: 2
  slug: api-ninjas-com-facet-value
- name: Generation
  property_count: 11
  slug: api-ninjas-com-generation
- name: GeocodingResponse
  property_count: 0
  slug: api-ninjas-com-geocoding-response
- name: HistoricalPriceResponse
  property_count: 0
  slug: api-ninjas-com-historical-price-response
- name: Holiday
  property_count: 7
  slug: api-ninjas-com-holiday
- name: ImageToTextRequest
  property_count: 1
  slug: api-ninjas-com-image-to-text-request
- name: ImageToTextResponse
  property_count: 1
  slug: api-ninjas-com-image-to-text-response
- name: IsBankHolidayResult
  property_count: 5
  slug: api-ninjas-com-is-bank-holiday-result
- name: LayoffNotice
  property_count: 24
  slug: api-ninjas-com-layoff-notice
- name: Make
  property_count: 4
  slug: api-ninjas-com-make
- name: Model
  property_count: 7
  slug: api-ninjas-com-model
- name: ObjectDetectionResponse
  property_count: 0
  slug: api-ninjas-com-object-detection-response
- name: SentimentResponse
  property_count: 3
  slug: api-ninjas-com-sentiment-response
- name: SportsGame
  property_count: 30
  slug: api-ninjas-com-sports-game
- name: University
  property_count: 39
  slug: api-ninjas-com-university
- name: ZipCodeResponse
  property_count: 0
  slug: api-ninjas-com-zip-code-response
jsonld:
- class_count: 120
  name: Api Ninjas Com Context
  property_count: 558
  slug: api-ninjas-com-context
layout: provider
modified: '2026-10-30'
name: api-ninjas-com
nav: Providers
network: true
overview: 'api-ninjas-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 141 APIs, including Advice API, AI API, Air Quality API, and 138 more. Tagged areas include Company, Data, Finance, and Developers.


  The api-ninjas-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  api-ninjas-com''s developer surface includes changelog, authentication, API reference, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: api-ninjas-com Plans Pricing
  plan_count: 5
  slug: api-ninjas-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: api-ninjas-com Rate Limits
  slug: api-ninjas-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: api-ninjas-com API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 2
  slug: api-ninjas-com-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.83
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 141
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/api-ninjas-com/api-ninjas-com-2026-11-03T120922.png
security:
- kind: authentication
  name: api-ninjas-com Authentication
  slug: api-ninjas-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: api-ninjas-com Domain Security
  slug: api-ninjas-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: crypto-price
  slug: api-ninjas-com-crypto-price
  url: https://artifacts.apis.io/api-ninjas-com/skills/api-ninjas-com-crypto-price.md
- name: currency-conversion
  slug: api-ninjas-com-currency-conversion
  url: https://artifacts.apis.io/api-ninjas-com/skills/api-ninjas-com-currency-conversion.md
slug: api-ninjas-com
tags:
- Company
- Data
- Finance
- Developers
website: https://api-ninjas.com/
---
