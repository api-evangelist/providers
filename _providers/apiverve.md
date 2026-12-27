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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 0
  name: APIVerve Agentic Access
  operation_count: 367
  slug: apiverve-agentic-access
  summary_line: 367 operations · 101 acting
api_count: 1
apis:
- description: Single GraphQL endpoint that fans out to multiple APIs in one request. Explicitly labeled alpha / not for production.
  name: APIVerve GraphQL API (alpha)
  slug: apiverve-graphql-api-alpha
- description: 'Hosted remote MCP server (streamable HTTP) exposing every catalog endpoint as individual MCP tools with input/output schemas. Auth is negotiated: OAuth 2.0 by default or API key via x-api-key. New end'
  name: APIVerve MCP Server
  slug: apiverve-mcp-server
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The AI/Computer Vision API from APIVerve — 6 operation(s) for ai/computer vision.
  name: APIVerve AI/Computer Vision API
  phrasing_intents:
  - id: articleideas
    intent: Generate article ideas from a topic
    question: Can I get fresh article ideas on a given topic?
  - id: codedetector
    intent: Detect the language of a code snippet
    question: Which programming language is my code snippet written in?
  - id: imagecaption
    intent: Describe an image with a caption
    question: Can I get a natural language caption describing what is in an image?
  - id: imagetotext
    intent: Extract text from an image
    question: Can I pull the text out of a scanned document or photo?
  - id: languagedetector
    intent: Detect the language of text
    question: What language is this text written in?
  - id: sentimentanalysis
    intent: Analyze the sentiment of text
    question: Is this text positive, negative or neutral?
  phrasing_ops: 6
  slug: apiverve-ai-computer-vision-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Astrology API from APIVerve — 6 operation(s) for astrology.
  name: APIVerve Astrology API
  phrasing_intents:
  - id: chinesezodiac
    intent: Get Chinese zodiac for a date
    question: Which Chinese zodiac sign does a given birth date fall under?
  - id: horoscope
    intent: Get today's horoscope for a sign
    question: What does today's horoscope say for Aries?
  - id: moonphases
    intent: Get today's moon phase
    question: What phase is the moon in today?
  - id: moonposition
    intent: Get the moon's position at a location
    question: Where is the moon right now from my location?
  - id: planetpositions
    intent: Get a planet's position from a location
    question: Where is Mars in the sky from my location?
  - id: sunposition
    intent: Get the sun's position at a location
    question: Where is the sun in the sky from my location?
  phrasing_ops: 6
  slug: apiverve-astrology-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Calendar API from APIVerve — 5 operation(s) for calendar.
  name: APIVerve Calendar API
  phrasing_intents:
  - id: agecalculator
    intent: Calculate a person's age from a birth date
    question: How old is someone born on a given date?
  - id: datecalculator
    intent: Calculate the difference between two dates
    question: How many days are between two dates?
  - id: liturgicalcalendar
    intent: Get the Catholic liturgical calendar for a month
    question: What celebrations are on the Catholic liturgical calendar for a given month?
  - id: workingdays
    intent: Count working days in a month for a country
    question: How many working days are in a month for a given country?
  - id: worldholidays
    intent: List a country's holidays for a year
    question: What holidays does a country have in a given year?
  phrasing_ops: 5
  slug: apiverve-calendar-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Conversion API from APIVerve — 33 operation(s) for data conversion.
  name: APIVerve Data Conversion API
  phrasing_intents:
  - id: ascii85encoder
    intent: Encode text as ASCII85
    question: How do I encode a string using ASCII85 encoding?
  - id: base64
    intent: Encode or decode text as Base64
    question: How do I Base64-encode a string?
  - id: colorconverter
    intent: Convert a hex color to another format
    question: How do I convert a hex color code to RGB or HSL?
  - id: csvtojson
    intent: Convert CSV to JSON
    question: How do I turn a CSV file into JSON?
  - id: filesizeformatter
    intent: Format bytes as human-readable file size
    question: How do I turn a number of bytes into something like 1.2 GB?
  - id: htmlentities
    intent: Encode HTML special characters as entities
    question: How do I prevent XSS by escaping HTML characters?
  - id: htmltoimage
    intent: Render HTML as an image
    question: How do I turn an HTML page into an image?
  - id: jsontocsv
    intent: Convert JSON to CSV
    question: How do I turn an array of JSON objects into a CSV file?
  phrasing_ops: 33
  slug: apiverve-data-conversion-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Generation API from APIVerve — 32 operation(s) for data generation.
  name: APIVerve Data Generation API
  phrasing_intents:
  - id: acronymgenerator
    intent: Generate an acronym from a phrase
    question: How do I turn a company slogan into an acronym?
  - id: babynamegenerator
    intent: Generate baby names by gender
    question: Can I get a list of baby names for a newborn boy or girl?
  - id: barcodegenerator
    intent: Generate a barcode image
    question: How do I create a barcode from a product code?
  - id: bingocardgenerator
    intent: Generate a bingo card
    question: Can I generate a random bingo card?
  - id: boggleboardgenerator
    intent: Generate a Boggle board
    question: Can I generate a random Boggle board for a game?
  - id: captchagenerator
    intent: Generate a captcha string
    question: How do I get a random captcha string for a form?
  - id: cardgenerator
    intent: Generate test credit card numbers
    question: Can I generate test card numbers for a payment sandbox?
  - id: chartgenerator
    intent: Generate a chart image from data
    question: How do I turn labels and datasets into a chart image?
  phrasing_ops: 32
  slug: apiverve-data-generation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Lookup API from APIVerve — 17 operation(s) for data lookup.
  name: APIVerve Data Lookup API
  phrasing_intents:
  - id: asnlookup
    intent: Look up an Autonomous System Number
    question: What information is available for a given ASN?
  - id: bible
    intent: Read a Bible verse
    question: What does a specific Bible verse say?
  - id: callingcode
    intent: Get a country's international calling code
    question: What country code do I dial to call a given country?
  - id: dictionary
    intent: Look up a word's definition
    question: What does a particular word mean?
  - id: dogbreeds
    intent: Get information about a dog breed
    question: What are the characteristics of a specific dog breed?
  - id: emoji
    intent: Look up an emoji's text name
    question: What text name describes a given emoji?
  - id: genderdetector
    intent: Detect the gender of a name
    question: Is a given name more likely to be male or female?
  - id: gravatarlookup
    intent: Look up a Gravatar profile by email
    question: Does a person have a Gravatar profile for their email?
  phrasing_ops: 17
  slug: apiverve-data-lookup-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Processing API from APIVerve — 6 operation(s) for data processing.
  name: APIVerve Data Processing API
  phrasing_intents:
  - id: counter
    intent: Get a cloud counter value
    question: What is the current value of a named cloud counter?
  - id: htmltotext
    intent: Convert HTML to plain text
    question: How do I strip HTML tags and get just the text from a page?
  - id: metadataextractor
    intent: Extract metadata from a web page
    question: How do I get the title, description and image of a web page?
  - id: morsecode
    intent: Encode or decode Morse code
    question: How do I turn a message into Morse code?
  - id: murmurhash
    intent: Generate a MurmurHash3 hash
    question: How do I hash a string with MurmurHash3?
  - id: sqlexplainer
    intent: Explain a SQL query in plain English
    question: How do I understand a complex SQL query in plain language?
  phrasing_ops: 6
  slug: apiverve-data-processing-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Scraping API from APIVerve — 5 operation(s) for data scraping.
  name: APIVerve Data Scraping API
  phrasing_intents:
  - id: contactextractor
    intent: Extract contact details from a web page
    question: How do I pull phone numbers and emails out of a company's website?
  - id: linkscraper
    intent: Scrape all links from a web page
    question: How do I get every link on a web page, including the query strings?
  - id: seoscraper
    intent: Scrape SEO data from a web page
    question: How do I pull the title, meta description and Open Graph tags from a web page?
  - id: webimagescraper
    intent: Scrape image URLs from a website
    question: How do I get all the image URLs from a website?
  - id: webscreenshots
    intent: Take a screenshot of a web page
    question: How do I capture a full-page screenshot of a web page?
  phrasing_ops: 5
  slug: apiverve-data-scraping-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Data Validation API from APIVerve — 9 operation(s) for data validation.
  name: APIVerve Data Validation API
  phrasing_intents:
  - id: cardvalidator
    intent: Validate a credit card number
    question: Is this card number valid before I charge it?
  - id: disposablephone
    intent: Check if a phone number is disposable
    question: Is this phone number a temporary number from a SMS receiving service?
  - id: emaildisposablechecker
    intent: Check if an email is disposable
    question: Is this email address disposable?
  - id: emailvalidator
    intent: Validate an email address
    question: Does this email address actually exist?
  - id: passwordstrength
    intent: Check password strength
    question: How strong is this password?
  - id: phonenumbervalidator
    intent: Validate a phone number for a country
    question: Is this phone number valid in its country?
  - id: seovalidator
    intent: Validate a web page's SEO metrics
    question: How is this web page scoring on SEO?
  - id: spamdetector
    intent: Detect spam in text
    question: Is this text spam?
  phrasing_ops: 9
  slug: apiverve-data-validation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Documents API from APIVerve — 3 operation(s) for documents.
  name: APIVerve Documents API
  phrasing_intents:
  - id: htmltopdf
    intent: Convert HTML to a PDF
    question: How do I turn an HTML page into a PDF?
  - id: invoicegenerator
    intent: Generate an invoice
    question: How do I generate a professional invoice from a list of items?
  - id: websitetopdf
    intent: Convert a website to a PDF
    question: How do I save a whole webpage as a PDF?
  phrasing_ops: 3
  slug: apiverve-documents-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Domain Data API from APIVerve — 18 operation(s) for domain data.
  name: APIVerve Domain Data API
  phrasing_intents:
  - id: bimivalidator
    intent: Check a domain's BIMI record
    question: Does my domain have a valid BIMI record for email branding?
  - id: dkimvalidator
    intent: Check a domain's DKIM record
    question: Is my domain's DKIM record present and correctly formatted?
  - id: dmarcvalidator
    intent: Check a domain's DMARC record
    question: Is my domain's DMARC record correctly configured?
  - id: dnslookup
    intent: Look up DNS records for a domain
    question: What DNS records does a domain have?
  - id: dnspropagation
    intent: Check DNS propagation globally
    question: Has my DNS change propagated across the world?
  - id: dnsseccheck
    intent: Check a domain's DNSSEC configuration
    question: Is DNSSEC enabled on my domain?
  - id: domainavailability
    intent: Check if a domain is available
    question: Is a domain still available to register?
  - id: domainexpiration
    intent: Check a domain's expiration date
    question: When does my domain expire?
  phrasing_ops: 18
  slug: apiverve-domain-data-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Entertainment API from APIVerve — 24 operation(s) for entertainment.
  name: APIVerve Entertainment API
  phrasing_intents:
  - id: advice
    intent: Get a random piece of advice
    question: Can I get a random piece of advice on demand?
  - id: bucketlist
    intent: Get a random bucket list item
    question: What's a random bucket list item I could try?
  - id: charades
    intent: Generate a random charades word
    question: Can I get a random charades word from a category?
  - id: chessmovevalidator
    intent: Validate algebraic chess notation
    question: Is a given algebraic chess move valid?
  - id: chucknorris
    intent: Get a random Chuck Norris joke
    question: Can I get a random Chuck Norris joke?
  - id: compliments
    intent: Generate a compliment
    question: Can I get a unique compliment for someone?
  - id: dadjokes
    intent: Get a dad joke
    question: Can I get a dad joke for a groan?
  - id: dndgenerator
    intent: Generate random D&D content
    question: Can I generate random D&D content like spells or monsters?
  phrasing_ops: 24
  slug: apiverve-entertainment-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Finance API from APIVerve — 49 operation(s) for finance.
  name: APIVerve Finance API
  phrasing_intents:
  - id: balancesheet
    intent: Get a company's balance sheet
    question: What are a company's assets, liabilities and equity for a given year and quarter?
  - id: benchmarkrate
    intent: Get a benchmark interest rate
    question: What is the current benchmark rate for a country's central bank?
  - id: binlookup
    intent: Look up credit card BIN details
    question: What issuer and card type does a given BIN belong to?
  - id: bitcoin
    intent: Get the current Bitcoin price
    question: What is the current price of Bitcoin in USD?
  - id: cashflow
    intent: Get a company's cash flow statement
    question: Where does a company's cash come from and where does it go?
  - id: companylookup
    intent: Get company information from a ticker
    question: What is the full name and sector of a company from its stock ticker?
  - id: costliving
    intent: Get a location's cost of living index
    question: How expensive is it to live in a given city or state?
  - id: cpiinflation
    intent: Get CPI inflation data
    question: What is the current inflation rate according to the CPI?
  phrasing_ops: 49
  slug: apiverve-finance-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Food API from APIVerve — 3 operation(s) for food.
  name: APIVerve Food API
  phrasing_intents:
  - id: cocktail
    intent: Get a cocktail recipe
    question: How do I get the recipe for a cocktail by its name?
  - id: nutrition
    intent: Get nutrition facts for a food
    question: How many calories are in a banana?
  - id: recipe
    intent: Generate a recipe with ingredients and instructions
    question: Can I generate a complete recipe with ingredients and instructions from a description?
  phrasing_ops: 3
  slug: apiverve-food-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Games API from APIVerve — 21 operation(s) for games.
  name: APIVerve Games API
  phrasing_intents:
  - id: acrostic
    intent: Generate an acrostic puzzle
    question: Can I spell a keyword in a poem with an acrostic puzzle?
  - id: anagrampuzzle
    intent: Generate anagram puzzles
    question: Can I scramble a specific word into an anagram puzzle?
  - id: carddeckshuffler
    intent: Shuffle a card deck
    question: Can I shuffle several standard decks together?
  - id: coinflipper
    intent: Flip coins and get results
    question: Can I flip a set number of coins and see the outcome of each?
  - id: crossword
    intent: Generate a crossword puzzle
    question: Can I generate a crossword puzzle on a theme like animals or science?
  - id: cryptogram
    intent: Generate a cryptogram puzzle
    question: Can I turn a famous quote into a cryptogram puzzle?
  - id: diceroller
    intent: Roll dice with XdY notation
    question: Can I roll dice using the 3d6 notation and add a modifier?
  - id: fillintheblanks
    intent: Generate fill-in-the-blank puzzles
    question: Can I generate fill-in-the-blank puzzles for a specific category?
  phrasing_ops: 21
  slug: apiverve-games-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Geography API from APIVerve — 13 operation(s) for geography.
  name: APIVerve Geography API
  phrasing_intents:
  - id: citieslookup
    intent: Look up a city's data by name
    question: What is the latitude and longitude of a city I only know by name?
  - id: coordinatesaresea
    intent: Check whether coordinates are in the sea
    question: Is a given latitude and longitude over land or in the sea?
  - id: countryborders
    intent: List a country's neighboring countries
    question: Which countries border a given country?
  - id: countryboundaries
    intent: Get a country's border shape
    question: Can I get the shape of a country's border as coordinates?
  - id: countryflags
    intent: Get a country's flag in a format and shape
    question: Can I download a country's flag as a PNG or SVG?
  - id: countrylanguages
    intent: List a country's official and spoken languages
    question: What languages are spoken in a given country?
  - id: countrylookup
    intent: Look up a country by name or ISO code
    question: What is the capital and population of a country I only know by its ISO code?
  - id: countydata
    intent: Get data about a US county
    question: What is the population and area of a specific US county?
  phrasing_ops: 13
  slug: apiverve-geography-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Health/Wellness API from APIVerve — 2 operation(s) for health/wellness.
  name: APIVerve Health/Wellness API
  phrasing_intents:
  - id: bmicalculator
    intent: Calculate BMI and body metrics
    question: How do I calculate my BMI from weight and height?
  - id: exercises
    intent: Get exercises for a muscle group
    question: What exercises work the biceps?
  phrasing_ops: 2
  slug: apiverve-health-wellness-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Images API from APIVerve — 7 operation(s) for images.
  name: APIVerve Images API
  phrasing_intents:
  - id: facedetect
    intent: Detect faces in an image
    question: How do I find the faces in a photo and get their bounding boxes?
  - id: heicconverter
    intent: Convert HEIC/HEIF images to another format
    question: How do I turn a HEIC photo into JPG or PNG?
  - id: imageconverter
    intent: Convert an image file to another format
    question: How do I convert a GIF or BMP image into another format?
  - id: nsfwimagedetector
    intent: Detect NSFW content in an image
    question: Is this image adult or explicit content?
  - id: qrcodereader
    intent: Read text from a QR code in an image
    question: How do I extract the URL encoded in a QR code?
  - id: svgconverter
    intent: Convert an SVG to a raster format
    question: How do I turn a scalable vector graphic into a PNG?
  - id: webpconverter
    intent: Convert images to or from WebP
    question: Can I convert a PNG into WebP with controlled quality?
  phrasing_ops: 7
  slug: apiverve-images-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Lifestyle API from APIVerve — 3 operation(s) for lifestyle.
  name: APIVerve Lifestyle API
  phrasing_intents:
  - id: duedatecalculator
    intent: Calculate a pregnancy due date
    question: When is my baby due if my last period started on a given date?
  - id: menstrualcycle
    intent: Predict future menstrual cycles
    question: When will my next period start and how long will it last?
  - id: ovulationcalculator
    intent: Calculate ovulation and fertile window
    question: When am I most likely to ovulate and fertile?
  phrasing_ops: 3
  slug: apiverve-lifestyle-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Math/Calculations API from APIVerve — 8 operation(s) for math/calculations.
  name: APIVerve Math/Calculations API
  phrasing_intents:
  - id: colorsimilarity
    intent: Calculate similarity between two hex colors
    question: How similar are two hex colors?
  - id: daylightduration
    intent: Calculate sunrise, sunset and daylight hours for a location
    question: How long is the daylight at a given latitude and longitude?
  - id: fibonaccigenerator
    intent: Generate Fibonacci numbers
    question: Can I get the first n Fibonacci numbers?
  - id: permutationcombination
    intent: Calculate permutations and combinations
    question: How many ways can I choose r items from n?
  - id: romannumeralmath
    intent: Add, subtract Roman numerals
    question: Can I add or subtract Roman numerals?
  - id: tipcalculator
    intent: Calculate a tip and split a bill
    question: How much should I tip on a bill?
  - id: truthtable
    intent: Generate a truth table for a boolean expression
    question: Can I see the truth table for a logic expression?
  - id: utmconverter
    intent: Convert latitude/longitude to UTM coordinates
    question: How do I convert a latitude and longitude to UTM?
  phrasing_ops: 8
  slug: apiverve-math-calculations-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Networking API from APIVerve — 14 operation(s) for networking.
  name: APIVerve Networking API
  phrasing_intents:
  - id: bluetoothlookup
    intent: Look up a Bluetooth company by ID
    question: Which company owns a given Bluetooth SIG company ID?
  - id: botdetector
    intent: Detect whether a user agent is a bot
    question: Is this user agent string from a known bot or crawler?
  - id: contentfilter
    intent: Check a URL or domain against a blocklist
    question: Is this domain on the fake news or gambling blocklist?
  - id: ipblacklistlookup
    intent: Check an IP against attacker and destination blocklists
    question: Is this IP address on any inbound or outbound blocklists?
  - id: iplookup
    intent: Geolocate an IP address
    question: Where is a given IP address located geographically?
  - id: macaddresslookup
    intent: Look up a MAC address
    question: Which manufacturer made a device with a given MAC address?
  - id: nameservers
    intent: Get a domain's authoritative nameservers
    question: Which nameservers are authoritative for a domain?
  - id: phishingcheck
    intent: Check a domain for phishing
    question: Is this domain in the active phishing database?
  phrasing_ops: 14
  slug: apiverve-networking-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The News API from APIVerve — 1 operation(s) for news.
  name: APIVerve News API
  phrasing_intents:
  - id: news
    intent: Get world news by category
    question: What's the latest business news?
  phrasing_ops: 1
  slug: apiverve-news-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Parsers API from APIVerve — 4 operation(s) for parsers.
  name: APIVerve Parsers API
  phrasing_intents:
  - id: humannameparser
    intent: Parse a full name into components
    question: How do I split a full name into first, middle and last name?
  - id: rsstojson
    intent: Convert an RSS feed to JSON
    question: How do I turn an RSS feed into JSON?
  - id: streetaddressparser
    intent: Parse a street address into components
    question: How do I split a street address into house number, street, city and zip?
  - id: useragentparser
    intent: Parse a user agent string
    question: How do I find out which browser and OS a user agent string came from?
  phrasing_ops: 4
  slug: apiverve-parsers-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Reference Data API from APIVerve — 11 operation(s) for reference data.
  name: APIVerve Reference Data API
  phrasing_intents:
  - id: birthstones
    intent: Look up a birthstone for a month
    question: What birthstone is assigned to a given month?
  - id: caaparser
    intent: Parse a DNS CAA record
    question: How do I extract the authorization details from a DNS CAA record?
  - id: colorbrightness
    intent: Calculate brightness and contrast of a color
    question: How bright is a given hex color, and what's its contrast ratio?
  - id: colornamefinder
    intent: Find the closest named color for a hex value
    question: What is the closest named color to a hex color?
  - id: httpstatuslookup
    intent: Look up an HTTP status code
    question: What does a particular HTTP status code mean?
  - id: mayancalendar
    intent: Convert a Gregorian date to Mayan formats
    question: How do I convert a modern date to the Mayan calendar?
  - id: mimetypelookup
    intent: Look up a MIME type by file extension
    question: What MIME type does a file extension map to?
  - id: portnumberlookup
    intent: Look up a port number's service
    question: Which service runs on a given port number?
  phrasing_ops: 11
  slug: apiverve-reference-data-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Science API from APIVerve — 4 operation(s) for science.
  name: APIVerve Science API
  phrasing_intents:
  - id: julianday
    intent: Convert a Gregorian date to Julian Day Number
    question: What is the Julian Day Number for a given Gregorian date?
  - id: meteorites
    intent: Look up meteorite landings
    question: Which meteorites fell to Earth in a given year?
  - id: periodictable
    intent: Look up a chemical element
    question: What are the atomic number, mass and symbol of an element?
  - id: starslookup
    intent: Look up star data
    question: What data is available for a given star?
  phrasing_ops: 4
  slug: apiverve-science-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Security API from APIVerve — 4 operation(s) for security.
  name: APIVerve Security API
  phrasing_intents:
  - id: csrparser
    intent: Parse a certificate signing request
    question: How do I extract the public key and subject from a CSR?
  - id: danevalidator
    intent: Validate a DANE TLSA DNS record
    question: Is a DANE TLSA record valid for a domain?
  - id: hashgenerator
    intent: Generate cryptographic hashes
    question: Can I hash a string with SHA-256 or MD5?
  - id: hmac
    intent: Generate an HMAC signature
    question: How do I sign a message with a secret key?
  phrasing_ops: 4
  slug: apiverve-security-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Text Processing API from APIVerve — 45 operation(s) for text processing.
  name: APIVerve Text Processing API
  phrasing_intents:
  - id: acronymexpander
    intent: Expand an acronym to its full meaning
    question: What does a given acronym stand for?
  - id: anagramdetector
    intent: Check whether two texts are anagrams
    question: Are these two phrases anagrams of each other?
  - id: antonym
    intent: Find antonyms of a word
    question: What is the opposite of a given word?
  - id: cronparser
    intent: Parse and validate a cron expression
    question: Is this cron expression valid?
  - id: datamasking
    intent: Detect and mask sensitive data in text
    question: How do I redact credit card numbers or email addresses from text?
  - id: didyoumean
    intent: Correct spelling mistakes in text
    question: Did I spell this word wrong, and what should it be?
  - id: emojidecorator
    intent: Decorate text with emojis
    question: Can I add emojis to a plain text message?
  - id: gibberishdetector
    intent: Detect gibberish in text
    question: Is this text gibberish or nonsense?
  phrasing_ops: 45
  slug: apiverve-text-processing-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Transportation API from APIVerve — 6 operation(s) for transportation.
  name: APIVerve Transportation API
  phrasing_intents:
  - id: airlinelookup
    intent: Look up an airline by IATA code
    question: What is the name and country of an airline with a given IATA code?
  - id: airportcodeconverter
    intent: Convert airport codes between IATA and ICAO
    question: How do I turn an IATA airport code into its ICAO equivalent?
  - id: airportdistance
    intent: Find the distance between two airports
    question: How far apart are two airports in miles?
  - id: airports
    intent: Look up an airport by IATA code
    question: What is the name and city of an airport with a given IATA code?
  - id: carmodels
    intent: List car models for a make and year
    question: Which car models does a manufacturer make in a given year?
  - id: vindecoder
    intent: Decode a VIN into vehicle details
    question: What car does a VIN identify?
  phrasing_ops: 6
  slug: apiverve-transportation-api
- baseURL: https://api.apiverve.com/v1
  baseurl_source: declared
  description: The Weather API from APIVerve — 8 operation(s) for weather.
  name: APIVerve Weather API
  phrasing_intents:
  - id: airquality
    intent: Get air quality for a city
    question: What is the air quality like in a city?
  - id: earthquake
    intent: Get recent worldwide earthquakes
    question: What earthquakes happened in the last hour?
  - id: marineweather
    intent: Get marine weather for coordinates
    question: What is the marine weather like at a given latitude and longitude?
  - id: moonrisemoonset
    intent: Get moonrise and moonset times
    question: When does the moon rise and set at a location?
  - id: solarpotential
    intent: Estimate solar energy potential
    question: How much solar energy can a PV system produce at a location?
  - id: sunrisesunset
    intent: Get sunrise and sunset times
    question: When does the sun rise and set at a location?
  - id: weatherforecast
    intent: Get current weather for a city
    question: What is the current weather in a city?
  - id: weatherseasons
    intent: Get solstice and equinox dates
    question: When do the solstices and equinoxes happen in a year?
  phrasing_ops: 8
  slug: apiverve-weather-api
artifact_total: 45
common:
- group: commercial
  href: https://artifacts.apis.io/apiverve/finops/apiverve-finops.yml
  title: ''
  type: FinOps
  url: finops/apiverve-finops.yml
- group: design
  href: https://artifacts.apis.io/apiverve/rules/apiverve-rules.yml
  title: ''
  type: Spectral
  url: rules/apiverve-rules.yml
- group: design
  href: https://artifacts.apis.io/apiverve/vocabulary/apiverve-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiverve-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/apiverve/changelog/apiverve-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apiverve-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://apiverve.com/security
- group: other
  href: https://artifacts.apis.io/apiverve/hosts/apiverve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiverve-hosts.yml
- group: build
  href: https://artifacts.apis.io/apiverve/integrations/apiverve-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apiverve-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apiverve/vendors/apiverve-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiverve-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://apiverve.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://apiverve.com/marketplace/news
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apiverve-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apiverve-vulnerability-disclosure.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.apiverve.com/rss.xml
- group: agent
  href: https://artifacts.apis.io/apiverve/agentic-access/apiverve-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiverve-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/security/apiverve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiverve-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apiverve/authentication/apiverve-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiverve-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apiverve.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.apiverve.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apiverve.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apiverve.com/api-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apiverve.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://apiverve.com/contact
- group: company
  title: ''
  type: Blog
  url: https://apiverve.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apiverve
- group: operate
  title: ''
  type: Roadmap
  url: https://apiverve.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://apiverve.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.apiverve.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evlarsoft.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evlarsoft.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apiverve
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apiverve.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://apiverve.com/changelog
- group: build
  href: https://artifacts.apis.io/apiverve/packages/apiverve-packages.yml
  title: ''
  type: Packages
  url: packages/apiverve-packages.yml
- group: build
  href: https://artifacts.apis.io/apiverve/packages/apiverve-packages.yml
  title: ''
  type: SDKs
  url: packages/apiverve-packages.yml
- group: build
  href: https://artifacts.apis.io/apiverve/cli/apiverve-cli.yml
  title: ''
  type: CLI
  url: cli/apiverve-cli.yml
- group: agent
  href: https://artifacts.apis.io/apiverve/well-known/apiverve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiverve-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apiverve/llms/apiverve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiverve-llms.txt
- group: design
  href: https://artifacts.apis.io/apiverve/conformance/apiverve-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiverve-conformance.yml
- group: design
  href: https://artifacts.apis.io/apiverve/errors/apiverve-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiverve-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiverve/lifecycle/apiverve-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apiverve-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apiverve/rate-limits/apiverve-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiverve-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apiverve/plans/apiverve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiverve-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiverve/conventions/apiverve-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apiverve-conventions.yml
- group: start
  href: https://artifacts.apis.io/apiverve/sandbox/apiverve-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apiverve-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apiverve/components/apiverve-components.yml
  title: ''
  type: Components
  url: components/apiverve-components.yml
- group: other
  href: https://artifacts.apis.io/apiverve/overlays/apiverve-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apiverve-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apiverve/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/apiverve/mcp/apiverve-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apiverve-tool-crosswalk.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://evlarsoft.com/legal/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://evlarsoft.com/legal/data-processing
- group: commercial
  href: https://artifacts.apis.io/apiverve/terms/apiverve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apiverve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apiverve/privacy/apiverve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apiverve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apiverve/compliance/apiverve-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apiverve-compliance.yml
- group: other
  href: https://artifacts.apis.io/apiverve/eligibility/apiverve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apiverve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/apiverve/ai-preferences/apiverve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/apiverve-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/apiverve/data-license/apiverve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apiverve-data-license.yml
created: '2026-09-19'
description: An agent-native API marketplace exposing 300+ (367+ enumerated) ready-made REST APIs behind a single API key with a uniform JSON envelope. Offers REST, an alpha GraphQL gateway, OpenAPI + Postman contracts, a self-hosted apis.json, an llms.txt, and a hosted remote MCP server that turns the whole catalog into agent tools.
finops:
- has_sources: true
  method: derived
  name: APIVerve Finops
  primary_unit: credits
  service_category: ''
  slug: apiverve-finops
  template: false
image: https://apiverve.com/images/favicon.png
layout: provider
mcp_servers:
- description: ''
  name: APIVerve MCP Server
  slug: mcp
modified: '2026-10-06'
name: APIVerve
nav: Providers
network: true
overview: 'APIVerve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including AI/Computer Vision API, Astrology API, Calendar API, and 28 more. Tagged areas include API Marketplace, REST, JSON, GraphQL, and OpenAPI.


  The APIVerve catalog on APIs.io includes 1 Spectral governance ruleset.


  APIVerve''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 49 more developer resources.'
plans:
- name: APIVerve Plans Pricing
  plan_count: 5
  slug: apiverve-plans-pricing
- name: APIVerve Price Estimates
  plan_count: 0
  slug: apiverve-price-estimates
random_paper: 26
rate_limits:
- limit_count: 8
  name: APIVerve Rate Limits
  slug: apiverve-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: APIVerve API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: apiverve-rules
score:
  band: exemplar
  composite: 75.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.68
      facet: regulatory
      mean: 15.1
      score: 46.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.8
  coverage:
    artifact_dirs: 46
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 83.1
    discoverability: 83.3
    operational_transparency: 76.2
  previous_composite: 75.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apiverve/apiverve-2026-10-11T095934.png
security:
- kind: authentication
  name: APIVerve Authentication
  slug: apiverve-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIVerve Domain Security
  slug: apiverve-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: APIVerve Vulnerability Disclosure
  slug: apiverve-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: APIVerve Trust Center
  slug: apiverve-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: domain-intelligence-sweep-with-apiverve
  slug: apiverve-domain-intelligence
  url: https://artifacts.apis.io/apiverve/skills/apiverve-domain-intelligence.md
- name: ip-risk-geolocation-check-with-apiverve
  slug: apiverve-ip-risk-check
  url: https://artifacts.apis.io/apiverve/skills/apiverve-ip-risk-check.md
- name: validate-a-signup-with-apiverve
  slug: apiverve-validate-signup
  url: https://artifacts.apis.io/apiverve/skills/apiverve-validate-signup.md
slug: apiverve
tags:
- API Marketplace
- REST
- JSON
- GraphQL
- OpenAPI
- Postman
- MCP
- llms.txt
- Agent-Native
- APIKeys
- IP Geolocation
- DNS
- WHOIS
- SSL
- Email Verification
- Phone Validation
- Exchange Rates
- metals prices
- Weather
- Geocoding
- Text Processing
- Developer Tools
website: https://apiverve.com
---
