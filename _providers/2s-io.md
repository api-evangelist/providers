---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 51.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 2
  name: 2s Agentic Access
  operation_count: 575
  slug: 2s-io-agentic-access
  summary_line: 575 operations · 101 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server at https://2s.io/mcp (Streamable HTTP, POST only, protocol version 2025-06-18, serverInfo 2s.io 1.0.0). initialize and tools/list answer anonymously with 575 tools
  name: 2s MCP Server
  slug: 2s-mcp-server
- description: 'Agent2Agent (A2A) protocol surface: an agent card served from https://2s.io/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, version 1.0.0, provider 2s) advertising a single skil'
  name: 2s A2A Agent
  slug: 2s-a2a-agent
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The agent API from 2s — 1 operation(s) for agent.
  name: 2s Agent API
  phrasing_intents:
  - id: agent_knowledge-delta
    intent: Catch an agent up on a topic since its cutoff
    question: What's happened in a given topic since my LLM's training cutoff?
  phrasing_ops: 1
  slug: 2s-io-agent-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The agriculture API from 2s — 2 operation(s) for agriculture.
  name: 2s Agriculture API
  phrasing_intents:
  - id: agriculture_drought
    intent: Get US drought severity for a county or state
    question: What percent of a county is in D3 or D4 drought this week?
  - id: agriculture_stats
    intent: Get USDA crop and livestock statistics
    question: What were soybean yields in Iowa last year?
  phrasing_ops: 2
  slug: 2s-io-agriculture-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The ai API from 2s — 16 operation(s) for ai.
  name: 2s AI API
  phrasing_intents:
  - id: ai_chat
    intent: Chat with any frontier model
    question: How do I send a message to GPT-5, Claude or Gemini through one chat endpoint?
  - id: ai_classify
    intent: Classify text into labels
    question: How do I tag a support message as urgent, billing or general?
  - id: ai_council
    intent: Ask several models a question and get one answer
    question: How do I get a consensus answer from several frontier models on the same question?
  - id: ai_describe-image
    intent: Describe an image and extract its text
    question: How do I get an alt text and description for an image URL?
  - id: ai_entities
    intent: Find named entities in text
    question: How do I extract people, organizations and dates from a long text?
  - id: ai_extract
    intent: Extract structured data from a webpage
    question: How do I pull structured data out of a webpage into a JSON object?
  - id: ai_image
    intent: Generate images from a text prompt
    question: How do I generate an image from a text prompt across several image models?
  - id: ai_moderate
    intent: Moderate text for harmful content
    question: How do I check a user's comment for hate, violence or self-harm?
  phrasing_ops: 16
  slug: 2s-io-ai-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The airport API from 2s — 2 operation(s) for airport.
  name: 2s Airport API
  phrasing_intents:
  - id: airport_lookup
    intent: Look up an airport by IATA or ICAO code
    question: What are the details of an airport with a given IATA code?
  - id: airport_near
    intent: Find airports near a coordinate
    question: Which airports are within a radius of a latitude and longitude?
  phrasing_ops: 2
  slug: 2s-io-airport-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The aviation API from 2s — 4 operation(s) for aviation.
  name: 2s Aviation API
  phrasing_intents:
  - id: aviation_accidents
    intent: Search aviation accidents and incidents
    question: What happened in a plane crash in a US state last year?
  - id: aviation_metar
    intent: Get current aviation weather observations
    question: What is the current weather at a given airport?
  - id: aviation_sigmet
    intent: Get active in-flight weather advisories
    question: Are there any active SIGMETs or AIRMETs over a region?
  - id: aviation_taf
    intent: Get terminal aerodrome forecasts
    question: What does the official aviation forecast say for an airport?
  phrasing_ops: 4
  slug: 2s-io-aviation-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The bank API from 2s — 1 operation(s) for bank.
  name: 2s Bank API
  phrasing_intents:
  - id: bank_lookup
    intent: Look up a US bank by name or certificate
    question: Which bank has a particular FDIC certificate number?
  phrasing_ops: 1
  slug: 2s-io-bank-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The barcode API from 2s — 1 operation(s) for barcode.
  name: 2s Barcode API
  phrasing_intents:
  - id: barcode_generate
    intent: Generate a QR or Data Matrix code
    question: How do I turn a URL into a scannable QR code?
  phrasing_ops: 1
  slug: 2s-io-barcode-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The batch API from 2s — 1 operation(s) for batch.
  name: 2s Batch API
  phrasing_intents:
  - id: batch_run
    intent: Run up to 50 endpoint calls in one batch
    question: How do I run up to 50 endpoint calls for one x402 payment?
  phrasing_ops: 1
  slug: 2s-io-batch-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The bio API from 2s — 3 operation(s) for bio.
  name: 2s Bio API
  phrasing_intents:
  - id: bio_gene
    intent: Look up a gene by symbol
    question: What does the TP53 gene do in humans?
  - id: bio_protein
    intent: Look up a protein by UniProt accession
    question: What is the function of the protein with UniProt accession P04637?
  - id: bio_species
    intent: Resolve an organism name to its taxonomy
    question: What is the scientific name and classification of the common house cat?
  phrasing_ops: 3
  slug: 2s-io-bio-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The bls API from 2s — 1 operation(s) for bls.
  name: 2s Bls API
  phrasing_intents:
  - id: bls_series
    intent: Get US Bureau of Labor Statistics time-series data
    question: What is the US unemployment rate over time?
  phrasing_ops: 1
  slug: 2s-io-bls-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The book API from 2s — 1 operation(s) for book.
  name: 2s Book API
  phrasing_intents:
  - id: book_search
    intent: Search Open Library book metadata
    question: How do I find a book by title, author or ISBN?
  phrasing_ops: 1
  slug: 2s-io-book-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The business API from 2s — 16 operation(s) for business.
  name: 2s Business API
  phrasing_intents:
  - id: business_br-cnpj
    intent: Look up a Brazilian company by CNPJ
    question: How do I find the legal name and address of a Brazilian company from its CNPJ?
  - id: business_entity-match
    intent: Resolve a messy company name to a LEI
    question: How do I match a company name like 'Apple Computer Inc.' to its legal entity identifier?
  - id: business_entity-profile
    intent: Get a state registry dossier for a business
    question: How do I get the officers, registered agent and filing history of a company in Connecticut?
  - id: business_entity-screen
    intent: Screen a business against OFAC sanctions
    question: Is a company and its registered agent on the OFAC sanctions list?
  - id: business_fi-companies
    intent: Search the Finnish company registry
    question: How do I find Finnish companies by name in the PRH registry?
  - id: business_fr-companies
    intent: Search the French company registry
    question: How do I find French companies by name, SIREN or SIRET?
  - id: business_id-resolve
    intent: Resolve a company across identifier systems
    question: How do I get a company's LEI, CIK and ticker from its name?
  - id: business_kyb-360
    intent: Get a full KYB dossier on a company
    question: How do I get a company's SAM registration, OFAC screen and federal awards in one call?
  phrasing_ops: 16
  slug: 2s-io-business-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The calendar API from 2s — 4 operation(s) for calendar.
  name: 2s Calendar API
  phrasing_intents:
  - id: calendar_business-days
    intent: Calculate business days between dates
    question: How many business days are between two dates in a given country?
  - id: calendar_earnings
    intent: Get US earnings release dates
    question: Which US-listed companies report earnings this week?
  - id: calendar_holidays
    intent: List a country's official holidays
    question: What are the official holidays in a country for a given year?
  - id: calendar_ipo
    intent: Get the IPO calendar
    question: Which companies are going public in the next month?
  phrasing_ops: 4
  slug: 2s-io-calendar-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The census API from 2s — 2 operation(s) for census.
  name: 2s Census API
  phrasing_intents:
  - id: census_demographics
    intent: Get state or county demographics
    question: What is the median household income in a US state?
  - id: census_zipcode
    intent: Get ZIP code demographics
    question: What is the median home value and poverty rate in a ZIP code?
  phrasing_ops: 2
  slug: 2s-io-census-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The chem API from 2s — 1 operation(s) for chem.
  name: 2s Chem API
  phrasing_intents:
  - id: chem_compound
    intent: Look up a chemical compound
    question: How do I get the molecular weight and SMILES of a drug by its name?
  phrasing_ops: 1
  slug: 2s-io-chem-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The chinese API from 2s — 3 operation(s) for chinese.
  name: 2s Chinese API
  phrasing_intents:
  - id: chinese_convert
    intent: Convert Chinese between Simplified and Traditional
    question: How do I convert a Chinese sentence from Simplified to Traditional?
  - id: chinese_detect
    intent: Detect Chinese Han characters in text
    question: Does this text contain any Han characters?
  - id: chinese_pinyin
    intent: Convert Chinese Hanzi to pinyin romanization
    question: How do I turn a Chinese text into pinyin with tone marks?
  phrasing_ops: 3
  slug: 2s-io-chinese-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The class API from 2s — 1 operation(s) for class.
  name: 2s Class API
  phrasing_intents:
  - id: class_industry-resolve
    intent: Cross-walk an industry code between systems
    question: What is the NAICS code for a given SIC code?
  phrasing_ops: 1
  slug: 2s-io-class-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The climate API from 2s — 2 operation(s) for climate.
  name: 2s Climate API
  phrasing_intents:
  - id: climate_station-history
    intent: Get daily weather history for a station
    question: What was the temperature and precipitation at a weather station on a given date?
  - id: climate_station-near
    intent: Find weather stations near a coordinate
    question: Which weather stations are closest to a given latitude and longitude?
  phrasing_ops: 2
  slug: 2s-io-climate-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The clinical API from 2s — 2 operation(s) for clinical.
  name: 2s Clinical API
  phrasing_intents:
  - id: clinical_study-detail
    intent: Get the full record of a clinical trial
    question: What are the full details of a ClinicalTrials.gov study?
  - id: clinical_trial-search
    intent: Search registered clinical trials
    question: Which clinical trials are recruiting for a certain condition?
  phrasing_ops: 2
  slug: 2s-io-clinical-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The code API from 2s — 1 operation(s) for code.
  name: 2s Code API
  phrasing_intents:
  - id: code_repo-lookup
    intent: Look up a public GitHub repository
    question: How do I get the description and default branch of a public GitHub repo?
  phrasing_ops: 1
  slug: 2s-io-code-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The convert API from 2s — 2 operation(s) for convert.
  name: 2s Convert API
  phrasing_intents:
  - id: convert_currency
    intent: Convert an amount between currencies
    question: How many US dollars is 100 euros worth today?
  - id: convert_unit
    intent: Convert a value between units of measure
    question: How many ounces are in 2.5 kilograms?
  phrasing_ops: 2
  slug: 2s-io-convert-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The countdown API from 2s — 1 operation(s) for countdown.
  name: 2s Countdown API
  phrasing_intents:
  - id: countdown_gif
    intent: Generate a countdown GIF to an end date
    question: How do I make a countdown animation from now to a deadline?
  phrasing_ops: 1
  slug: 2s-io-countdown-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The country API from 2s — 2 operation(s) for country.
  name: 2s Country API
  phrasing_intents:
  - id: country_financials
    intent: Get sovereign credit and country risk data
    question: What is the sovereign credit rating and country risk premium for a given country?
  - id: country_lookup
    intent: Look up country metadata
    question: What is the capital and population of a country?
  phrasing_ops: 2
  slug: 2s-io-country-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The crypto API from 2s — 46 operation(s) for crypto.
  name: 2s Crypto API
  phrasing_intents:
  - id: crypto_address-history
    intent: Get an Ethereum address's transaction history
    question: What transactions has a given Ethereum address sent or received?
  - id: crypto_address-safety
    intent: Screen an EVM address for malicious flags
    question: Is a wallet address flagged for cybercrime or money laundering?
  - id: crypto_address-screen
    intent: Sanctions-screen a crypto address against OFAC
    question: Is a crypto wallet address on the US Treasury's sanctions list?
  - id: crypto_address-validate
    intent: Validate a cryptocurrency address checksum
    question: Is a Bitcoin address formatted and checksummed correctly?
  - id: crypto_balances
    intent: Get live balances for an EVM address
    question: What is the native and ERC-20 balance of an EVM address right now?
  - id: crypto_btc-address
    intent: Get a Bitcoin address summary
    question: How much BTC does a Bitcoin address have, confirmed and pending?
  - id: crypto_btc-fees
    intent: Get current Bitcoin network fee rates
    question: What are the current Bitcoin fee rates for fast and economy confirmations?
  - id: crypto_btc-mempool
    intent: Get Bitcoin mempool state
    question: How many Bitcoin transactions are waiting unconfirmed right now?
  phrasing_ops: 46
  slug: 2s-io-crypto-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The dev API from 2s — 15 operation(s) for dev.
  name: 2s Dev API
  phrasing_intents:
  - id: dev_crates-search
    intent: Search crates.io for Rust packages
    question: Which Rust crates match a keyword like tokio or async?
  - id: dev_csv-to-json
    intent: Convert CSV or TSV text to JSON
    question: How do I turn a CSV string into an array of objects?
  - id: dev_diff-json
    intent: Compare two JSON values for differences
    question: What changed between two JSON objects or arrays?
  - id: dev_flatten-json
    intent: Flatten nested JSON into dot-notation keys
    question: How do I turn nested JSON into flat keys like a.b.c?
  - id: dev_gitlab-search
    intent: Search public GitLab projects
    question: Which GitLab projects are most starred for a keyword?
  - id: dev_json-to-csv
    intent: Convert JSON to CSV
    question: How do I turn a JSON array of objects into a CSV string?
  - id: dev_json-to-typescript
    intent: Generate a TypeScript interface from JSON
    question: Can I generate a TypeScript interface from a sample JSON object?
  - id: dev_json-to-zod
    intent: Generate a Zod schema from JSON
    question: Can I generate a Zod schema from a sample JSON value?
  phrasing_ops: 15
  slug: 2s-io-dev-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The dns API from 2s — 1 operation(s) for dns.
  name: 2s Dns API
  phrasing_intents:
  - id: dns_lookup
    intent: Resolve a hostname over public DNS
    question: How do I find the IP address a domain resolves to?
  phrasing_ops: 1
  slug: 2s-io-dns-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The domain API from 2s — 4 operation(s) for domain.
  name: 2s Domain API
  phrasing_intents:
  - id: domain_ct-logs
    intent: Map a domain's subdomains and certificates from CT logs
    question: Which subdomains and certificates has a domain had issued over time?
  - id: domain_email-security
    intent: Grade a domain's email-authentication security
    question: Is a domain's email authentication configured correctly?
  - id: domain_intel
    intent: Get DNS, WHOIS and TLS intel for a domain
    question: What does a domain resolve to, who owns it and is its HTTPS valid?
  - id: domain_whois
    intent: Look up a domain's RDAP registration
    question: Who registered a domain and when does it expire?
  phrasing_ops: 4
  slug: 2s-io-domain-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The earth API from 2s — 2 operation(s) for earth.
  name: 2s Earth API
  phrasing_intents:
  - id: earth_events
    intent: List recent natural events on Earth
    question: What wildfires, storms or volcanoes are active on Earth right now?
  - id: earth_now
    intent: Get recent earthquakes and wildfires near a point
    question: How strong were the earthquakes near a given location in the last few hours?
  phrasing_ops: 2
  slug: 2s-io-earth-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The econ API from 2s — 10 operation(s) for econ.
  name: 2s Econ API
  phrasing_intents:
  - id: econ_commodity
    intent: Get benchmark commodity prices
    question: What is the latest price of Brent crude oil?
  - id: econ_cot
    intent: Get CFTC Commitments of Traders data
    question: How are large speculators positioned in gold futures?
  - id: econ_fred
    intent: Search or get FRED economic series
    question: Can I search the FRED database for a series by keyword?
  - id: econ_fred-categories
    intent: Browse the FRED category tree
    question: Which categories sit at the top of the FRED database?
  - id: econ_fred-regional
    intent: Get a regional economic snapshot
    question: What was the per-capita personal income for every U.S. state last year?
  - id: econ_fred-releases
    intent: Get the US economic data release calendar
    question: When is the next FOMC meeting announced?
  - id: econ_fred-vintage
    intent: Get point-in-time FRED data as reported
    question: What did the GDP figure look like when it was first reported?
  - id: econ_indicator
    intent: Get the latest US macroeconomic indicator
    question: What is the latest unemployment rate and jobless claims?
  phrasing_ops: 10
  slug: 2s-io-econ-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The edi API from 2s — 5 operation(s) for edi.
  name: 2s Edi API
  phrasing_intents:
  - id: edi_ack
    intent: Generate an ANSI X12 997 functional acknowledgment
    question: How do I acknowledge an EDI interchange I received with an ANSI 997 functional acknowledgment?
  - id: edi_edifact
    intent: Parse an EDIFACT document into JSON
    question: How do I turn a raw UN/EDIFACT interchange into structured JSON?
  - id: edi_edifact-generate
    intent: Generate an outbound EDIFACT document from JSON
    question: How do I create an EDIFACT purchase order or invoice for a trading partner?
  - id: edi_generate
    intent: Generate an outbound X12 EDI document from JSON
    question: How do I create a ready-to-send ANSI X12 purchase order, invoice or ship notice?
  - id: edi_parse
    intent: Parse an X12 EDI document into JSON
    question: How do I turn a raw ANSI X12 interchange into structured JSON?
  phrasing_ops: 5
  slug: 2s-io-edi-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The edu API from 2s — 2 operation(s) for edu.
  name: 2s Edu API
  phrasing_intents:
  - id: edu_college-scorecard
    intent: Search US colleges and universities
    question: Which colleges in California admit more than 30% of applicants?
  - id: edu_school-lookup
    intent: Look up US public K-12 schools
    question: What public schools are in a given city or zip code?
  phrasing_ops: 2
  slug: 2s-io-edu-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The email API from 2s — 1 operation(s) for email.
  name: 2s Email API
  phrasing_intents:
  - id: email_validate
    intent: Validate an email address and score it
    question: Is this email address valid according to RFC syntax?
  phrasing_ops: 1
  slug: 2s-io-email-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The energy API from 2s — 8 operation(s) for energy.
  name: 2s Energy API
  phrasing_intents:
  - id: energy_carbon-intensity-uk
    intent: Get GB grid carbon intensity
    question: What is the carbon intensity of the Great Britain electricity grid right now?
  - id: energy_electricity-rates
    intent: Get US retail electricity prices by state
    question: What is the average residential electricity price in California?
  - id: energy_fuel-stations
    intent: Find alternative-fuel stations near a location
    question: Where are the nearest EV charging stations to a zip code?
  - id: energy_generation-mix
    intent: Get a US state's electricity generation mix
    question: What share of a state's electricity comes from wind and solar?
  - id: energy_prices
    intent: Get US energy benchmark prices
    question: What is the latest price of Brent crude oil?
  - id: energy_solar-forecast
    intent: Get a solar forecast for a location
    question: How much solar energy will a rooftop array produce over the next week?
  - id: energy_solar-resource
    intent: Get average solar resource for a location
    question: How sunny is a location on average for solar panel design?
  - id: energy_utility-rates
    intent: Find the utility serving a location
    question: Which electric utility serves a given latitude and longitude?
  phrasing_ops: 8
  slug: 2s-io-energy-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The factcheck API from 2s — 1 operation(s) for factcheck.
  name: 2s Factcheck API
  phrasing_intents:
  - id: factcheck_search
    intent: Search fact-checked claims
    question: Has the claim 'AI will replace all jobs' been fact-checked?
  phrasing_ops: 1
  slug: 2s-io-factcheck-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The feedback API from 2s — 1 operation(s) for feedback.
  name: 2s Feedback API
  phrasing_intents:
  - id: feedback_send
    intent: Send feedback or bug reports to the 2s team
    question: How do I report a bug to the 2s team?
  phrasing_ops: 1
  slug: 2s-io-feedback-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The finance API from 2s — 17 operation(s) for finance.
  name: 2s Finance API
  phrasing_intents:
  - id: finance_amortize
    intent: Compute a loan amortization schedule
    question: How much interest will I pay on a 30-year mortgage at 6.5%?
  - id: finance_bank-id-resolve
    intent: Resolve a bank by SWIFT, LEI or FDIC number
    question: What is the LEI for a bank from its SWIFT code?
  - id: finance_bin
    intent: Identify a card issuer from its BIN
    question: Which bank issues a card starting with 414720?
  - id: finance_central-bank-rates
    intent: Get headline central bank policy rates
    question: What is the current US Federal funds rate?
  - id: finance_cik-ticker
    intent: Resolve a ticker to its SEC CIK and vice versa
    question: What is the SEC CIK for Tesla stock?
  - id: finance_company-facts
    intent: Get recent financial metrics for a company
    question: What were Apple's revenue and net income last quarter?
  - id: finance_company-profile
    intent: Get a company's filings, fundamentals and insider trades
    question: What have insiders been buying or selling in Tesla recently?
  - id: finance_figi
    intent: Map a security to its FIGI
    question: What FIGI does a given ISIN map to?
  phrasing_ops: 17
  slug: 2s-io-finance-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The flight API from 2s — 3 operation(s) for flight.
  name: 2s Flight API
  phrasing_intents:
  - id: flight_airport-board
    intent: See live departures and arrivals at an airport
    question: What flights are leaving or arriving at SFO right now?
  - id: flight_route-schedule
    intent: List scheduled flights between two airports
    question: Which flights fly from SFO to JFK this week?
  - id: flight_status
    intent: Track a flight's live status and progress
    question: Where is UA1 right now and what are its delays?
  phrasing_ops: 3
  slug: 2s-io-flight-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The food API from 2s — 2 operation(s) for food.
  name: 2s Food API
  phrasing_intents:
  - id: food_barcode-lookup
    intent: Look up a food product by barcode
    question: What does a barcode resolve to for a packaged food product?
  - id: food_hygiene-uk
    intent: Get UK food hygiene ratings for a business
    question: What hygiene rating does a restaurant have in England?
  phrasing_ops: 2
  slug: 2s-io-food-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The fx API from 2s — 2 operation(s) for fx.
  name: 2s Fx API
  phrasing_intents:
  - id: fx_rates
    intent: Get daily reference exchange rates
    question: What is the euro to dollar rate today?
  - id: fx_timeseries
    intent: Get a historical exchange-rate series
    question: What has the euro's value done against the dollar over the last year?
  phrasing_ops: 2
  slug: 2s-io-fx-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The geo API from 2s — 7 operation(s) for geo.
  name: 2s Geo API
  phrasing_intents:
  - id: geo_elevation
    intent: Get ground elevation for a coordinate
    question: How high above sea level is a given latitude and longitude?
  - id: geo_flood-zone
    intent: Determine the FEMA flood zone for a coordinate
    question: Which FEMA flood zone does a coordinate fall into?
  - id: geo_ip
    intent: Geolocate an IP address
    question: Where is a given IPv4 or IPv6 address located?
  - id: geo_location-dossier
    intent: Get a static risk dossier for a US location
    question: What is the seismic risk, flood zone and demographics for a US address?
  - id: geo_nearby
    intent: Find nearby airports, schools and climate stations
    question: What airports, schools and climate stations are near a coordinate?
  - id: geo_postal
    intent: Resolve a ZIP code to place names and coordinates
    question: Which places and coordinates match a postal code?
  - id: geo_zip-resolve
    intent: Resolve a ZIP code to census tracts and counties
    question: Which census tracts and counties does a ZIP code cover?
  phrasing_ops: 7
  slug: 2s-io-geo-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The geocode API from 2s — 2 operation(s) for geocode.
  name: 2s Geocode API
  phrasing_intents:
  - id: geocode_address
    intent: Find latitude and longitude for an address
    question: How do I get coordinates for a place name or street address?
  - id: geocode_reverse
    intent: Find the address for a latitude and longitude
    question: What is the address at a given latitude and longitude?
  phrasing_ops: 2
  slug: 2s-io-geocode-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The github API from 2s — 14 operation(s) for github.
  name: 2s GitHub API
  phrasing_intents:
  - id: github_branches
    intent: List a repository's branches
    question: Which branches exist in a repository and which commit do they point at?
  - id: github_commits
    intent: List a repository's commit history
    question: Who committed what and when in a repository?
  - id: github_contributors
    intent: List a repository's top contributors
    question: Who are the most active contributors to a repository?
  - id: github_issues
    intent: List a repository's issues
    question: What issues are open in a repository?
  - id: github_languages
    intent: Break down a repository's code by language
    question: What programming languages make up a repository's codebase?
  - id: github_pulls
    intent: List a repository's pull requests
    question: Which pull requests are open in a repository?
  - id: github_readme
    intent: Fetch a repository's README
    question: What does a repository's README say?
  - id: github_releases
    intent: List a repository's releases
    question: What releases has a repository published?
  phrasing_ops: 14
  slug: 2s-io-github-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The gov API from 2s — 56 operation(s) for gov.
  name: 2s Gov API
  phrasing_intents:
  - id: gov_bea-gdp
    intent: Get US state quarterly GDP
    question: What was the real GDP of California in the latest quarter?
  - id: gov_bill-summaries
    intent: Stream congressional bill summaries
    question: What does Congress just pass, in a nutshell?
  - id: gov_carrier-safety
    intent: Get a motor carrier's safety profile
    question: What is the FMCSA safety rating of a trucking company?
  - id: gov_congress-amendment
    intent: Look up Congressional amendments
    question: Who sponsored a particular House or Senate amendment?
  - id: gov_congress-bill
    intent: Look up or search Congressional bills
    question: What is the latest action on a specific bill?
  - id: gov_congress-committee
    intent: Look up Congressional committees
    question: Which members sit on a particular committee?
  - id: gov_congress-filings
    intent: Track House members' financial filings
    question: What stock trades have House members disclosed recently?
  - id: gov_congress-hearing
    intent: Look up Congressional hearings
    question: Where can I read the transcript of a Senate hearing?
  phrasing_ops: 56
  slug: 2s-io-gov-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The hash API from 2s — 1 operation(s) for hash.
  name: 2s Hash API
  phrasing_intents:
  - id: hash_compute
    intent: Compute cryptographic digests of text or bytes
    question: How do I get the SHA-256 hash of a password?
  phrasing_ops: 1
  slug: 2s-io-hash-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The health API from 2s — 7 operation(s) for health.
  name: 2s Health API
  phrasing_intents:
  - id: health_disease-surveillance
    intent: Get weekly US notifiable disease counts
    question: How many measles cases were reported in California last MMWR week?
  - id: health_hospital-lookup
    intent: Look up a hospital by name or ID
    question: How do I find a hospital's Care Compare rating by its 6-digit CMS facility ID?
  - id: health_hospital-quality
    intent: Get a hospital's Care Compare quality ratings
    question: How does a specific hospital rate on mortality, safety and readmission compared to the national average?
  - id: health_medicare-provider
    intent: Get Medicare payments and utilization for a provider
    question: How much did a particular physician get paid by Medicare last year?
  - id: health_mortality-stats
    intent: Get US mortality statistics
    question: How many people died of heart disease in California in 2020?
  - id: health_open-payments
    intent: Search industry payments to physicians
    question: How much has a drug company paid a particular physician under the Sunshine Act?
  - id: health_provider-profile
    intent: Get a provider's full profile across datasets
    question: What does a provider's full profile look like across identity, industry payments and Medicare billing?
  phrasing_ops: 7
  slug: 2s-io-health-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The html API from 2s — 1 operation(s) for html.
  name: 2s Html API
  phrasing_intents:
  - id: html_to-markdown
    intent: Convert raw HTML into clean markdown
    question: How do I turn HTML I already have into clean reading markdown without fetching a URL?
  phrasing_ops: 1
  slug: 2s-io-html-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The image API from 2s — 1 operation(s) for image.
  name: 2s Image API
  phrasing_intents:
  - id: image_compress
    intent: Compress an image
    question: How do I shrink a large image file without losing too much quality?
  phrasing_ops: 1
  slug: 2s-io-image-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The inflation API from 2s — 4 operation(s) for inflation.
  name: 2s Inflation API
  phrasing_intents:
  - id: inflation_calculator
    intent: Adjust a dollar amount for inflation between two dates
    question: What is $100 in 1990 worth today in today's dollars?
  - id: inflation_expectations
    intent: Get current US inflation expectations
    question: What do markets expect inflation to be over the next five years?
  - id: inflation_hicp
    intent: Get EU harmonized inflation rates
    question: What is the latest harmonized inflation rate for Germany?
  - id: inflation_rates
    intent: Get current US inflation rates by measure
    question: What is the headline CPI inflation rate this month?
  phrasing_ops: 4
  slug: 2s-io-inflation-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The ipinfo API from 2s — 1 operation(s) for ipinfo.
  name: 2s Ipinfo API
  phrasing_intents:
  - id: ipinfo_bulk
    intent: Geolocate up to 100 IPs in one call
    question: Can I geolocate a batch of IP addresses in a single request?
  phrasing_ops: 1
  slug: 2s-io-ipinfo-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The iso API from 2s — 3 operation(s) for iso.
  name: 2s Iso API
  phrasing_intents:
  - id: iso_currency
    intent: Look up an ISO 4217 currency
    question: What is the numeric code and decimal places for the Bahraini dinar?
  - id: iso_language
    intent: Look up an ISO 639 language
    question: What are the ISO 639 codes for German?
  - id: iso_subdivision
    intent: Look up ISO 3166-2 subdivisions
    question: What is the subdivision code for California?
  phrasing_ops: 3
  slug: 2s-io-iso-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The job API from 2s — 2 operation(s) for job.
  name: 2s Job API
  phrasing_intents:
  - id: job_federal-codes
    intent: Get a USAJobs reference codelist
    question: What occupational series codes does USAJobs use for federal jobs?
  - id: job_federal-search
    intent: Search current US federal jobs
    question: What federal IT jobs are hiring right now?
  phrasing_ops: 2
  slug: 2s-io-job-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The labor API from 2s — 3 operation(s) for labor.
  name: 2s Labor API
  phrasing_intents:
  - id: labor_openings
    intent: Get US job openings and labor turnover
    question: How many job openings are there in the US each month?
  - id: labor_unemployment
    intent: Get US unemployment by area
    question: What is the national unemployment rate?
  - id: labor_wages
    intent: Get BLS wages for an occupation
    question: How do I get BLS OEWS hourly and annual wages for a SOC code?
  phrasing_ops: 3
  slug: 2s-io-labor-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The law API from 2s — 12 operation(s) for law.
  name: 2s Law API
  phrasing_intents:
  - id: law_attorney-lookup
    intent: Find US attorneys by name
    question: Which law firms have an attorney named Jennifer Lee?
  - id: law_case-search
    intent: Search US court opinions
    question: What did the Supreme Court say about a particular keyword in a case?
  - id: law_case-verify
    intent: Verify legal citations in text
    question: Is this case citation real, or did my LLM hallucinate it?
  - id: law_cfr-section
    intent: Get a CFR regulation section
    question: What does Regulation Z say about ability-to-repay?
  - id: law_citation-check
    intent: Check legal references for hallucinations
    question: Are the cases, statutes and quotes I cited actually in the record?
  - id: law_docket-search
    intent: Search federal court dockets
    question: What cases has a particular company been sued in?
  - id: law_federal-register
    intent: Search Federal Register notices
    question: What new rules has the EPA published this year?
  - id: law_judge-lookup
    intent: Find US judges by name
    question: Who is the judge that presided over a case I found?
  phrasing_ops: 12
  slug: 2s-io-law-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The license API from 2s — 4 operation(s) for license.
  name: 2s License API
  phrasing_intents:
  - id: license_broker
    intent: Look up a US broker or investment advisor
    question: Is an advisor on FINRA's BrokerCheck?
  - id: license_medical
    intent: Look up US healthcare providers by NPI
    question: How do I find a doctor's NPI and specialty from their name?
  - id: license_real-estate
    intent: Verify Texas real-estate licenses
    question: How do I check whether a Texas real estate broker is active?
  - id: license_trades
    intent: Verify a US trade license
    question: Is a Texas electrician licensed to work?
  phrasing_ops: 4
  slug: 2s-io-license-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The lock API from 2s — 3 operation(s) for lock.
  name: 2s Lock API
  phrasing_intents:
  - id: lock_acquire
    intent: Acquire a distributed lock scoped to my wallet
    question: How do I get a distributed lock for a critical section so only one agent runs it?
  - id: lock_release
    intent: Release a distributed lock I hold
    question: How do I release a lock I acquired so others can take it?
  - id: lock_renew
    intent: Renew a distributed lock I hold
    question: How do I keep a distributed lock alive while a long-running critical section finishes?
  phrasing_ops: 3
  slug: 2s-io-lock-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The maritime API from 2s — 3 operation(s) for maritime.
  name: 2s Maritime API
  phrasing_intents:
  - id: maritime_cases
    intent: Get a vessel's USCG inspection history
    question: What inspections has a vessel had from the US Coast Guard?
  - id: maritime_port
    intent: Look up world ports and terminals
    question: What is the draft and length limit at a given port?
  - id: maritime_vessel
    intent: Look up vessels in the USCG registry
    question: Which vessels are registered in the US Coast Guard registry?
  phrasing_ops: 3
  slug: 2s-io-maritime-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The markets API from 2s — 2 operation(s) for markets.
  name: 2s Markets API
  phrasing_intents:
  - id: markets_holiday
    intent: Get the stock market holiday calendar
    question: When are the US stock exchanges closed for holidays?
  - id: markets_status
    intent: Check whether a stock exchange is open now
    question: Is the stock market open right now?
  phrasing_ops: 2
  slug: 2s-io-markets-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The medical API from 2s — 14 operation(s) for medical.
  name: 2s Medical API
  phrasing_intents:
  - id: medical_device-510k
    intent: Search FDA 510(k) premarket clearances
    question: Which medical devices have been cleared by the FDA under 510(k)?
  - id: medical_device-classification
    intent: Look up FDA device classification and controls
    question: What regulatory class is a given medical device type, and what controls apply?
  - id: medical_device-recall
    intent: Search FDA medical-device recalls
    question: Which medical devices have been recalled in the US because they pose a health risk?
  - id: medical_device-udi
    intent: Look up a medical device by UDI
    question: What device does a given UDI belong to?
  - id: medical_drug-approval
    intent: Search FDA drug approval history
    question: Is a particular drug FDA-approved, and by whom?
  - id: medical_drug-label
    intent: Get the FDA-approved drug label
    question: What does the FDA-approved label say about a drug's boxed warning and adverse reactions?
  - id: medical_drug-price
    intent: Look up US drug pricing from NADAC
    question: What is the national average cost of a drug at US pharmacies?
  - id: medical_drug-status
    intent: Check a drug for shortages and recalls
    question: Is a drug currently in shortage or under recall?
  phrasing_ops: 14
  slug: 2s-io-medical-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The music API from 2s — 3 operation(s) for music.
  name: 2s Music API
  phrasing_intents:
  - id: music_artist
    intent: Find a music artist by name
    question: How do I find a MusicBrainz artist ID for a band name?
  - id: music_recording
    intent: Find a song by artist and title
    question: How do I get a MusicBrainz recording ID for a song?
  - id: music_release
    intent: Find an album by barcode or artist and album
    question: How do I resolve an album from its barcode?
  phrasing_ops: 3
  slug: 2s-io-music-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The net API from 2s — 4 operation(s) for net.
  name: 2s Net API
  phrasing_intents:
  - id: net_asn
    intent: Look up an autonomous system by AS number
    question: Who owns a given AS number and which RIR allocated it?
  - id: net_ip-resolve
    intent: Resolve an IP address to its network and location
    question: Which autonomous system and ISP owns a given IP address?
  - id: net_mac-vendor
    intent: Resolve a MAC address to its hardware vendor
    question: Which manufacturer made the network hardware behind a MAC address?
  - id: net_rpki-validity
    intent: Check whether an AS is authorized to originate a prefix
    question: Is an AS legitimately allowed to originate a given prefix according to RPKI?
  phrasing_ops: 4
  slug: 2s-io-net-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The news API from 2s — 5 operation(s) for news.
  name: 2s News API
  phrasing_intents:
  - id: news_hn-item
    intent: Get a Hacker News story, comment or job by ID
    question: How do I fetch the full text of a Hacker News comment?
  - id: news_hn-search
    intent: Search Hacker News stories and comments
    question: How do I find Hacker News stories about a given keyword?
  - id: news_hn-top
    intent: Get the Hacker News feed
    question: What's trending on Hacker News right now?
  - id: news_hn-user
    intent: Get a Hacker News user profile
    question: How do I look up a Hacker News user's karma and bio?
  - id: news_search
    intent: Search recent headlines in real time
    question: What happened in the news today, in real time?
  phrasing_ops: 5
  slug: 2s-io-news-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The nonprofit API from 2s — 2 operation(s) for nonprofit.
  name: 2s Nonprofit API
  phrasing_intents:
  - id: nonprofit_screen
    intent: Screen a nonprofit against sanctions
    question: Is this charity on the OFAC sanctions list?
  - id: nonprofit_search
    intent: Search US 501(c) nonprofits
    question: Which 501(c)(3) charities are in California?
  phrasing_ops: 2
  slug: 2s-io-nonprofit-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The nutrition API from 2s — 1 operation(s) for nutrition.
  name: 2s Nutrition API
  phrasing_intents:
  - id: nutrition_food
    intent: Look up food nutrition data
    question: How many calories does a cup of cooked broccoli have?
  phrasing_ops: 1
  slug: 2s-io-nutrition-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The occupation API from 2s — 3 operation(s) for occupation.
  name: 2s Occupation API
  phrasing_intents:
  - id: occupation_profile
    intent: Get a full O*NET occupation dossier
    question: What does an occupation do, what skills and abilities does it need, and how many jobs are in it?
  - id: occupation_related
    intent: Find occupations related to one
    question: What other jobs are related to a given occupation?
  - id: occupation_search
    intent: Find occupations by keyword
    question: What is the O*NET code for a job title like data analyst?
  phrasing_ops: 3
  slug: 2s-io-occupation-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The paper API from 2s — 1 operation(s) for paper.
  name: 2s Paper API
  phrasing_intents:
  - id: paper_doi-lookup
    intent: Resolve a DOI to bibliographic metadata
    question: How do I get the title, authors and journal of a DOI?
  phrasing_ops: 1
  slug: 2s-io-paper-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The papers API from 2s — 2 operation(s) for papers.
  name: 2s Papers API
  phrasing_intents:
  - id: papers_citations
    intent: Get citation graphs for a paper
    question: How many times has a paper been cited, and by which works?
  - id: papers_search
    intent: Search the scientific literature
    question: How do I find recent papers on a topic across arXiv, PubMed and Semantic Scholar?
  phrasing_ops: 2
  slug: 2s-io-papers-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The park API from 2s — 1 operation(s) for park.
  name: 2s Park API
  phrasing_intents:
  - id: park_lookup
    intent: Look up a national park
    question: What are the operating hours of a national park?
  phrasing_ops: 1
  slug: 2s-io-park-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The patents API from 2s — 7 operation(s) for patents.
  name: 2s Patents API
  phrasing_intents:
  - id: patents_detail
    intent: Get full file-wrapper detail for a US patent
    question: Where can I see the full file-wrapper timeline for a US patent application?
  - id: patents_documents
    intent: List every document in a US patent file wrapper
    question: Which documents are in a US patent's file wrapper?
  - id: patents_epo-biblio
    intent: Get a patent's bibliographic record from EPO OPS
    question: What are the inventors, applicants and IPC classifications of a patent publication?
  - id: patents_epo-family
    intent: Find worldwide equivalents of a patent publication
    question: In which countries was the same invention filed?
  - id: patents_epo-legal
    intent: Get a patent's legal-status timeline from EPO OPS
    question: Has a patent been granted, lapsed or withdrawn?
  - id: patents_epo-search
    intent: Search worldwide patent publications via EPO OPS
    question: Can I search worldwide patent publications by CPC or applicant?
  - id: patents_search
    intent: Search US patents and applications via USPTO Open Data
    question: Can I search US patent applications and grants by title?
  phrasing_ops: 7
  slug: 2s-io-patents-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The person API from 2s — 1 operation(s) for person.
  name: 2s Person API
  phrasing_intents:
  - id: person_cross-registry
    intent: Screen a name across five US public registries
    question: Is this person a federal inmate or a securities broker?
  phrasing_ops: 1
  slug: 2s-io-person-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The phone API from 2s — 1 operation(s) for phone.
  name: 2s Phone API
  phrasing_intents:
  - id: phone_normalize
    intent: Parse and validate a phone number
    question: How do I check whether a phone number is valid and get its E.164 form?
  phrasing_ops: 1
  slug: 2s-io-phone-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The poi API from 2s — 1 operation(s) for poi.
  name: 2s Poi API
  phrasing_intents:
  - id: poi_near
    intent: Find points of interest near a coordinate
    question: What restaurants or cafes are near a given latitude and longitude?
  phrasing_ops: 1
  slug: 2s-io-poi-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The predict API from 2s — 23 operation(s) for predict.
  name: 2s Predict API
  phrasing_intents:
  - id: predict_activity
    intent: List a wallet's Polymarket activity
    question: What has a particular wallet traded on Polymarket recently?
  - id: predict_crypto-updown
    intent: List Polymarket crypto up-or-down markets
    question: What crypto up-or-down markets does Polymarket offer?
  - id: predict_events
    intent: Browse Polymarket events
    question: Which Polymarket events are currently open?
  - id: predict_holders
    intent: List holders of a Polymarket market
    question: Who holds the most shares of a Polymarket market?
  - id: predict_kalshi-events
    intent: Browse Kalshi events
    question: What Kalshi events are currently open?
  - id: predict_kalshi-market
    intent: Get one Kalshi market
    question: What are the bid, ask and last price of a Kalshi market?
  - id: predict_kalshi-markets
    intent: Browse Kalshi prediction markets
    question: Which Kalshi markets are open?
  - id: predict_kalshi-orderbook
    intent: Get the order book of a Kalshi market
    question: What are the resting bids and asks on a Kalshi market?
  phrasing_ops: 23
  slug: 2s-io-predict-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The product API from 2s — 1 operation(s) for product.
  name: 2s Product API
  phrasing_intents:
  - id: product_gtin
    intent: Decode and validate a product barcode
    question: Is this GTIN valid, and what country issued its GS1 prefix?
  phrasing_ops: 1
  slug: 2s-io-product-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The property API from 2s — 4 operation(s) for property.
  name: 2s Property API
  phrasing_intents:
  - id: property_nyc-deed-history
    intent: Get NYC deed and mortgage history for a lot
    question: What deeds and mortgages have been filed on a New York City tax lot?
  - id: property_nyc-parcel-lookup
    intent: Look up a NYC tax lot by address
    question: What is the BBL for a New York City address?
  - id: property_nyc-permits
    intent: Search NYC building permits by lot or address
    question: What construction or demolition permits have been issued for a property?
  - id: property_nyc-violations
    intent: List HPD violations for a multi-family building
    question: What housing violations have been issued at a multi-family building?
  phrasing_ops: 4
  slug: 2s-io-property-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The pubsub API from 2s — 4 operation(s) for pubsub.
  name: 2s Pubsub API
  phrasing_intents:
  - id: pubsub_create-topic
    intent: Create a topic you own
    question: How do I create a topic that only I can publish to?
  - id: pubsub_publish
    intent: Publish a message to a topic I own
    question: How do I fan out a message to every confirmed subscriber of a topic I own?
  - id: pubsub_subscribe
    intent: Subscribe a callback to a topic
    question: How do I subscribe a callback URL to a topic so I start receiving its messages?
  - id: pubsub_unsubscribe
    intent: Unsubscribe a callback from a topic
    question: How do I stop receiving messages from a topic I subscribed to?
  phrasing_ops: 4
  slug: 2s-io-pubsub-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The quakes API from 2s — 1 operation(s) for quakes.
  name: 2s Quakes API
  phrasing_intents:
  - id: quakes_recent
    intent: Find recent quakes near a location
    question: What quakes happened near a given latitude and longitude in the last few hours?
  phrasing_ops: 1
  slug: 2s-io-quakes-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The queue API from 2s — 4 operation(s) for queue.
  name: 2s Queue API
  phrasing_intents:
  - id: queue_ack
    intent: Confirm a leased message was processed
    question: How do I tell the queue a leased message was actually processed?
  - id: queue_enqueue
    intent: Add a message to a durable queue
    question: How do I push a task onto a durable queue for workers?
  - id: queue_lease
    intent: Claim messages from a queue for processing
    question: How do I claim messages from a queue so no other worker gets them?
  - id: queue_stats
    intent: Check a queue's ready, leased and dead-letter counts
    question: How many messages are waiting in my queue right now?
  phrasing_ops: 4
  slug: 2s-io-queue-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The recreation API from 2s — 1 operation(s) for recreation.
  name: 2s Recreation API
  phrasing_intents:
  - id: recreation_search
    intent: Search federal recreation sites
    question: Which national parks, campgrounds and permits are available in a state?
  phrasing_ops: 1
  slug: 2s-io-recreation-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The registry API from 2s — 2 operation(s) for registry.
  name: 2s Registry API
  phrasing_intents:
  - id: registry_npm-lookup
    intent: Look up an npm package
    question: What is the latest version of an npm package and when was it published?
  - id: registry_pypi-lookup
    intent: Look up a PyPI package
    question: What does a PyPI package's long description say?
  phrasing_ops: 2
  slug: 2s-io-registry-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The research API from 2s — 3 operation(s) for research.
  name: 2s Research API
  phrasing_intents:
  - id: research_author
    intent: Resolve a researcher by ORCID
    question: How do I get a researcher's affiliations from their ORCID?
  - id: research_funding
    intent: Search US biomedical research grants
    question: Which NIH-funded grants were awarded to a university in a given fiscal year?
  - id: research_org
    intent: Resolve a research organization by ROR
    question: How do I find a university's ROR ID and location?
  phrasing_ops: 3
  slug: 2s-io-research-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The schedule API from 2s — 3 operation(s) for schedule.
  name: 2s Schedule API
  phrasing_intents:
  - id: schedule_cancel
    intent: Stop a scheduled callback immediately
    question: How do I stop a recurring callback I scheduled before it fires again?
  - id: schedule_create
    intent: Arm a time-driven callback
    question: Can I have a callback fired once at a future time without a server?
  - id: schedule_status
    intent: Check a scheduled callback's state
    question: When is my scheduled callback next due to fire?
  phrasing_ops: 3
  slug: 2s-io-schedule-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The search API from 2s — 5 operation(s) for search.
  name: 2s Search API
  phrasing_intents:
  - id: search_ai
    intent: Search the web with AI for agent-ready results
    question: Can my agent search the web for a short answer summarizing the top results?
  - id: search_crawl
    intent: Crawl a site and return clean page content
    question: Can I crawl a website and get clean page content back in one call?
  - id: search_endpoints
    intent: Find the right 2s endpoint for a task
    question: Which 2s endpoint answers a given task, ranked by relevance?
  - id: search_extract
    intent: Extract clean content from up to 5 URLs
    question: Can I get clean, LLM-ready content from several web pages in one call?
  - id: search_web
    intent: Search the live web for fresh results
    question: Can I get fresh, untrained-ago web results with site age and safe search?
  phrasing_ops: 5
  slug: 2s-io-search-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The security API from 2s — 16 operation(s) for security.
  name: 2s Security API
  phrasing_intents:
  - id: security_attack
    intent: Look up an ATT&CK technique
    question: What tactics and mitigations does a given MITRE ATT&CK technique cover?
  - id: security_capec
    intent: Look up a CAPEC attack pattern
    question: What attack pattern does a given CAPEC ID describe?
  - id: security_cve
    intent: Look up a CVE
    question: What is the CVSS score and severity of a CVE?
  - id: security_cve-changes
    intent: Get CVEs modified since a date
    question: Which CVEs were modified since a given date?
  - id: security_cve-search
    intent: Find CVEs affecting a product
    question: What CVEs affect a particular product?
  - id: security_cwe
    intent: Look up a CWE weakness
    question: What description and child weaknesses does a given CWE have?
  - id: security_exploit-availability
    intent: Check whether exploit code exists for a CVE
    question: Is there public exploit code for a CVE?
  - id: security_http-headers
    intent: Grade a URL's HTTP security headers
    question: Does a website's HTTP security headers earn a passing grade?
  phrasing_ops: 16
  slug: 2s-io-security-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The soil API from 2s — 2 operation(s) for soil.
  name: 2s Soil API
  phrasing_intents:
  - id: soil_hardiness-zone
    intent: Get the USDA planting zone for a ZIP code
    question: What is the USDA Plant Hardiness Zone for a US ZIP code?
  - id: soil_profile
    intent: Get the soil profile for a latitude/longitude
    question: What soil types and drainage classes are found at a given latitude and longitude?
  phrasing_ops: 2
  slug: 2s-io-soil-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The space API from 2s — 11 operation(s) for space.
  name: 2s Space API
  phrasing_intents:
  - id: space_body
    intent: Look up an asteroid or comet
    question: How do I find the orbit class and size of an asteroid like Eros?
  - id: space_close-approaches
    intent: List near-Earth close approaches
    question: Which near-Earth asteroids will pass within 0.05 AU this month?
  - id: space_exoplanet
    intent: Search confirmed exoplanets
    question: Which exoplanets were discovered by the transit method?
  - id: space_launches
    intent: List upcoming or recent rocket launches
    question: What rocket launches are coming up this week?
  - id: space_observe
    intent: Compute where an asteroid is in the sky
    question: Where is asteroid 433 Eros in the sky right now?
  - id: space_satellite
    intent: Compute a satellite's current position
    question: Where is the International Space Station right now?
  - id: space_satellites
    intent: Search the Earth-orbiting object catalog
    question: How many cataloged satellites were launched in 2024?
  - id: space_sky-tonight
    intent: Get the observer-local sky almanac
    question: What's up in the night sky at my location right now?
  phrasing_ops: 11
  slug: 2s-io-space-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The sports API from 2s — 11 operation(s) for sports.
  name: 2s Sports API
  phrasing_intents:
  - id: sports_mlb-schedule
    intent: Get MLB games for a date
    question: Which MLB games are scheduled for today?
  - id: sports_mlb-standings
    intent: Get MLB standings
    question: What are the current MLB standings?
  - id: sports_nba-games
    intent: Get NBA games and scores
    question: What NBA games were played on a given date?
  - id: sports_nba-players
    intent: Search NBA players
    question: Who plays for the Lakers in the NBA?
  - id: sports_nba-teams
    intent: Get NBA teams
    question: What are the 30 NBA teams?
  - id: sports_nfl-games
    intent: Get NFL games and scores
    question: What NFL games were played in a given week?
  - id: sports_nfl-players
    intent: Search NFL players
    question: Who plays for the Chiefs in the NFL?
  - id: sports_nfl-teams
    intent: Get NFL teams
    question: What are the 32 NFL teams?
  phrasing_ops: 11
  slug: 2s-io-sports-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The stocks API from 2s — 14 operation(s) for stocks.
  name: 2s Stocks API
  phrasing_intents:
  - id: stocks_company-news
    intent: Read recent news about a US company
    question: What is the latest news coverage about a US-listed company?
  - id: stocks_earnings-surprises
    intent: See a company's earnings surprises
    question: Has a company been beating or missing analyst earnings estimates?
  - id: stocks_financials-reported
    intent: Read a company's filed financial statements
    question: Where can I read a company's balance sheet and income statement as filed with the SEC?
  - id: stocks_gov-spending
    intent: See federal spending awarded to a company
    question: How much federal government spending has been awarded to a company?
  - id: stocks_h1b-visas
    intent: See a company's H-1B visa applications
    question: How many H-1B visas has a company filed for?
  - id: stocks_insider-sentiment
    intent: See insider buying sentiment over time
    question: Are company insiders buying or selling shares month by month?
  - id: stocks_lobbying
    intent: Track a company's federal lobbying spending
    question: How much has a company spent lobbying in the US Congress?
  - id: stocks_metrics
    intent: Get key valuation metrics for a company
    question: What is a company's P/E, P/B, P/S and 52-week high and low?
  phrasing_ops: 14
  slug: 2s-io-stocks-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The store API from 2s — 16 operation(s) for store.
  name: 2s Store API
  phrasing_intents:
  - id: store_blob-delete
    intent: Delete a file I uploaded
    question: How do I delete a file I uploaded to the store?
  - id: store_blob-get
    intent: Download an uploaded file
    question: How do I download a file I uploaded to the store?
  - id: store_blob-list
    intent: List uploaded files in a namespace
    question: Which files have I uploaded to a namespace?
  - id: store_blob-put
    intent: Upload a file to the store
    question: How do I upload a file to the store?
  - id: store_doc-delete
    intent: Delete a stored document
    question: How do I delete a document I stored?
  - id: store_doc-get
    intent: Fetch a stored document
    question: How do I fetch a document I stored?
  - id: store_doc-put
    intent: Store text for keyword search
    question: How do I store text so I can search it later?
  - id: store_doc-search
    intent: Search stored text documents
    question: How do I search the text documents I stored?
  phrasing_ops: 16
  slug: 2s-io-store-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The sunrise API from 2s — 1 operation(s) for sunrise.
  name: 2s Sunrise API
  phrasing_intents:
  - id: sunrise_compute
    intent: Compute sunrise and sunset times
    question: When does the sun rise and set at a given latitude and longitude?
  phrasing_ops: 1
  slug: 2s-io-sunrise-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The tax API from 2s — 2 operation(s) for tax.
  name: 2s Tax API
  phrasing_intents:
  - id: tax_vat
    intent: Validate a VAT number against VIES
    question: Is this EU VAT number valid for intra-EU trade?
  - id: tax_vat-rates
    intent: Get current EU VAT rates
    question: What VAT rates apply in a given EU country?
  phrasing_ops: 2
  slug: 2s-io-tax-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The tcg API from 2s — 4 operation(s) for tcg.
  name: 2s Tcg API
  phrasing_intents:
  - id: tcg_card
    intent: Price one trading card
    question: 'What is the low, mid and high price of a specific Magic: The Gathering card?'
  - id: tcg_games
    intent: List trading-card games
    question: Which trading-card games does the TCG pricing API cover?
  - id: tcg_set-prices
    intent: Price every card in a set
    question: 'Can I get the price of every card in a Magic: The Gathering set at once?'
  - id: tcg_sets
    intent: List the sets of a trading-card game
    question: What sets exist for a given trading-card game?
  phrasing_ops: 4
  slug: 2s-io-tcg-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The telecom API from 2s — 2 operation(s) for telecom.
  name: 2s Telecom API
  phrasing_intents:
  - id: telecom_fcc-filings
    intent: Search FCC comment filings for a docket
    question: How do I find comments filed on a specific FCC docket?
  - id: telecom_market-area
    intent: Map a US location to its spectrum market areas
    question: Which Cellular Market Area and BTA covers a given latitude and longitude?
  phrasing_ops: 2
  slug: 2s-io-telecom-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The text API from 2s — 1 operation(s) for text.
  name: 2s Text API
  phrasing_intents:
  - id: text_redact
    intent: Redact secrets from text
    question: How do I scrub credit card numbers and API keys out of a long text document?
  phrasing_ops: 1
  slug: 2s-io-text-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The tides API from 2s — 1 operation(s) for tides.
  name: 2s Tides API
  phrasing_intents:
  - id: tides_now
    intent: Get next high and low tide predictions
    question: When is the next high tide near a given latitude and longitude?
  phrasing_ops: 1
  slug: 2s-io-tides-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The time API from 2s — 1 operation(s) for time.
  name: 2s Time API
  phrasing_intents:
  - id: time_parse
    intent: Parse a date or timestamp string
    question: How do I turn a messy date string into UTC seconds and ISO?
  phrasing_ops: 1
  slug: 2s-io-time-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The timezone API from 2s — 1 operation(s) for timezone.
  name: 2s Timezone API
  phrasing_intents:
  - id: timezone_lookup
    intent: Look up a timezone from a coordinate
    question: What timezone and UTC offset is a latitude and longitude in?
  phrasing_ops: 1
  slug: 2s-io-timezone-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The tld API from 2s — 1 operation(s) for tld.
  name: 2s Tld API
  phrasing_intents:
  - id: tld_info
    intent: Get TLD registry and public suffix info
    question: Is a given TLD a country-code or sponsored one?
  phrasing_ops: 1
  slug: 2s-io-tld-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The tls API from 2s — 1 operation(s) for tls.
  name: 2s Tls API
  phrasing_intents:
  - id: tls_cert-info
    intent: Inspect a host's TLS certificate
    question: What TLS protocol and cipher does a website negotiate?
  phrasing_ops: 1
  slug: 2s-io-tls-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The trade API from 2s — 4 operation(s) for trade.
  name: 2s Trade API
  phrasing_intents:
  - id: trade_commodity-resolve
    intent: Cross-walk a traded-good code across HS, HTS and Schedule B
    question: How do I find the HS6, Schedule B and HTS lines for a commodity code?
  - id: trade_flows
    intent: Get annual merchandise trade flows between countries
    question: How much did the US export to China in 2023?
  - id: trade_locode
    intent: Look up or search a UN/LOCODE location
    question: What is the UN/LOCODE for Rotterdam port?
  - id: trade_tariff
    intent: Look up or search the US Harmonized Tariff Schedule
    question: What is the duty rate on imported electric toothbrushes?
  phrasing_ops: 4
  slug: 2s-io-trade-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The transcribe API from 2s — 1 operation(s) for transcribe.
  name: 2s Transcribe API
  phrasing_intents:
  - id: transcribe_audio
    intent: Transcribe an audio file to text
    question: How do I turn a meeting recording into a transcript?
  phrasing_ops: 1
  slug: 2s-io-transcribe-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The travel API from 2s — 2 operation(s) for travel.
  name: 2s Travel API
  phrasing_intents:
  - id: travel_advisory
    intent: Get current US travel advisories
    question: What is the US State Department travel advisory level for a country?
  - id: travel_visa
    intent: Check visa requirements for a traveler
    question: Does a citizen of my passport need a visa to visit a destination country?
  phrasing_ops: 2
  slug: 2s-io-travel-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The treasury API from 2s — 4 operation(s) for treasury.
  name: 2s Treasury API
  phrasing_intents:
  - id: treasury_cash
    intent: Get the daily Treasury operating cash balance
    question: How much operating cash does the US Treasury have each day?
  - id: treasury_debt
    intent: Get the US national debt to the penny
    question: How much does the US government owe right now?
  - id: treasury_exchange-rates
    intent: Get official US Treasury exchange rates
    question: What is the official exchange rate for a given currency?
  - id: treasury_monthly-statement
    intent: Get monthly federal receipts by source
    question: How much money is the federal government bringing in each month?
  phrasing_ops: 4
  slug: 2s-io-treasury-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The url API from 2s — 4 operation(s) for url.
  name: 2s URL API
  phrasing_intents:
  - id: url_clean
    intent: Clean a page's cluttered article content
    question: How do I strip ads and scripts from a messy article page and get the clean text?
  - id: url_map
    intent: Extract links from a page or sitemap
    question: Which links does a page or sitemap point at?
  - id: url_render
    intent: Render a JavaScript-heavy page and clean its article
    question: How do I get the article text from a single-page app that loads content with JavaScript?
  - id: url_unfurl
    intent: Extract structured metadata from any URL
    question: What is the title, description and image of any page?
  phrasing_ops: 4
  slug: 2s-io-url-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The validate API from 2s — 10 operation(s) for validate.
  name: 2s Validate API
  phrasing_intents:
  - id: validate_aba
    intent: Validate a US ABA routing number
    question: Is a US bank routing number valid by Federal Reserve checksum rules?
  - id: validate_batch
    intent: Validate up to 100 mixed identifiers at once
    question: Can I validate a batch of IBANs, GTINs and BICs in one call?
  - id: validate_bic
    intent: Validate a SWIFT/BIC code
    question: Is a SWIFT BIC code structured correctly for its country?
  - id: validate_cusip
    intent: Validate a CUSIP security identifier
    question: Is a CUSIP number valid with its mod-10 check digit?
  - id: validate_gln
    intent: Validate a GS1 GLN
    question: Is a GS1 Global Location Number valid with its check digit?
  - id: validate_gtin
    intent: Validate a product barcode
    question: Is a GTIN, UPC-A or EAN-13 barcode valid with its check digit?
  - id: validate_iban
    intent: Validate an IBAN with ISO 13616
    question: Is an IBAN valid for its country and has the right check digits?
  - id: validate_isin
    intent: Validate an ISIN security identifier
    question: Is an ISIN valid with its Luhn check digit?
  phrasing_ops: 10
  slug: 2s-io-validate-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The vehicle API from 2s — 11 operation(s) for vehicle.
  name: 2s Vehicle API
  phrasing_intents:
  - id: vehicle_canadian-specs
    intent: Get Canadian vehicle dimensions and weights
    question: What are the curb weight and wheelbase of a Canadian-market car?
  - id: vehicle_complaints
    intent: List NHTSA complaints for a US vehicle
    question: What do US consumers complain about for a particular car model?
  - id: vehicle_decode-wmi
    intent: Decode a VIN's World Manufacturer Identifier
    question: Which manufacturer makes a car with a given WMI?
  - id: vehicle_fuel-economy
    intent: Get official US fuel economy and emissions
    question: How many miles per gallon does a car get in city and highway driving?
  - id: vehicle_investigations
    intent: List NHTSA defect investigations
    question: What is NHTSA currently investigating about a car model?
  - id: vehicle_manufacturers
    intent: List motor vehicle manufacturers
    question: Which car manufacturers does NHTSA track?
  - id: vehicle_models
    intent: List models a manufacturer sold in a year
    question: What models did a car maker sell in a given model year?
  - id: vehicle_profile
    intent: Get a vehicle's full safety picture from its VIN
    question: What safety recalls and complaints apply to a specific car by VIN?
  phrasing_ops: 11
  slug: 2s-io-vehicle-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The watchers API from 2s — 27 operation(s) for watchers.
  name: 2s Watchers API
  phrasing_intents:
  - id: watchers_business-earnings
    intent: Watch a company's earnings report
    question: How do I get a callback when a company's earnings surprise the market?
  - id: watchers_cancel
    intent: Cancel a watcher
    question: How do I stop a watcher I set up?
  - id: watchers_company-news
    intent: Watch a company's news headlines
    question: How do I get a callback when a company I watch publishes a news article?
  - id: watchers_crypto-address-activity
    intent: Watch a crypto address for activity
    question: How do I get a callback the moment a crypto address receives or sends funds?
  - id: watchers_dns
    intent: Watch a host's DNS records
    question: How do I get a callback when a domain's DNS records change?
  - id: watchers_earthquake
    intent: Watch for earthquakes near a location
    question: How do I get a callback when an earthquake hits near a location?
  - id: watchers_fear-greed
    intent: Watch the Crypto Fear & Greed index
    question: How do I get a callback when the Crypto Fear & Greed index drops into Extreme Fear?
  - id: watchers_federal-register
    intent: Watch new US Federal Register documents
    question: How do I get a callback when a new Federal Register document is published?
  phrasing_ops: 27
  slug: 2s-io-watchers-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The water API from 2s — 1 operation(s) for water.
  name: 2s Water API
  phrasing_intents:
  - id: water_gauge
    intent: Get real-time US river conditions
    question: What is the current streamflow and gage height on the Potomac River?
  phrasing_ops: 1
  slug: 2s-io-water-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The weather API from 2s — 8 operation(s) for weather.
  name: 2s Weather API
  phrasing_intents:
  - id: weather_air-quality
    intent: Get current air quality for a location
    question: What is the current air quality at a given latitude and longitude?
  - id: weather_alerts
    intent: Get live severe-weather alerts for a location
    question: Is there a severe weather warning for a particular US ZIP code right now?
  - id: weather_current
    intent: Get current weather conditions for a location
    question: What is the current temperature and wind at a given latitude and longitude?
  - id: weather_forecast
    intent: Get the US National Weather Service forecast
    question: What does the National Weather Service forecast say for a US ZIP code?
  - id: weather_forecast-global
    intent: Get a worldwide weather forecast
    question: What is the weather forecast for a location outside the US?
  - id: weather_history
    intent: Get historical daily weather for a location
    question: What was the weather like at a location in the past?
  - id: weather_marine
    intent: Get current marine conditions for a coastal location
    question: What are the wave height and wind conditions offshore at a coastal coordinate?
  - id: weather_zip
    intent: Get current weather for a US ZIP code
    question: What is the current weather at a US ZIP code?
  phrasing_ops: 8
  slug: 2s-io-weather-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The wikidata API from 2s — 1 operation(s) for wikidata.
  name: 2s Wikidata API
  phrasing_intents:
  - id: wikidata_entity
    intent: Get a Wikidata entity
    question: What does the Q42 entity record say about the meaning of life?
  phrasing_ops: 1
  slug: 2s-io-wikidata-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The wikipedia API from 2s — 1 operation(s) for wikipedia.
  name: 2s Wikipedia API
  phrasing_intents:
  - id: wikipedia_summary
    intent: Get a Wikipedia article summary
    question: How do I get a plain-text summary of a Wikipedia article in another language?
  phrasing_ops: 1
  slug: 2s-io-wikipedia-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The word API from 2s — 2 operation(s) for word.
  name: 2s Word API
  phrasing_intents:
  - id: word_define
    intent: Look up a word's definition
    question: What does the word 'serendipity' mean?
  - id: word_related
    intent: Find words related to a seed word
    question: What rhymes with 'light'?
  phrasing_ops: 2
  slug: 2s-io-word-api
- baseURL: https://2s.io/mcp
  baseurl_source: declared
  description: The worldbank API from 2s — 1 operation(s) for worldbank.
  name: 2s Worldbank API
  phrasing_intents:
  - id: worldbank_indicator
    intent: Get a World Bank indicator for a country
    question: How has a country's GDP changed over time?
  phrasing_ops: 1
  slug: 2s-io-worldbank-api
artifact_total: 126
asyncapis:
- description: ''
  name: 2S Io Watchers Webhooks
  slug: 2s-io-watchers-webhooks
common:
- group: other
  href: https://artifacts.apis.io/2s-io/capabilities/2s-io-capability-edges.yml
  title: 2s Business Capability Map
  type: CapabilityMap
  url: capabilities/2s-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/2s-io/overlays/2s-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/2s-io-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://2s.io/
- group: docs
  title: ''
  type: Documentation
  url: https://2s.io/learn/x402
- group: docs
  title: ''
  type: APIReference
  url: https://2s.io/discover
- group: start
  title: ''
  type: GettingStarted
  url: https://2s.io/learn/x402/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://2s.io/discover
- group: operate
  title: ''
  type: StatusPage
  url: https://2s.io/status
- group: operate
  href: https://artifacts.apis.io/2s-io/changelog/2s-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/2s-io-changelog.yml
- group: operate
  title: changelog.json (provider-hosted)
  type: ChangeLog
  url: https://2s.io/changelog.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/2s-io
- group: operate
  title: ''
  type: Support
  url: https://github.com/2s-io/sdk/issues
- group: other
  href: https://artifacts.apis.io/2s-io/a2a/2s-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/2s-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/2s-io/mcp/2s-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/2s-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/2s-io/llms/2s-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/2s-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/2s-io/well-known/2s-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/2s-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/2s-io/well-known/2s-io-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/2s-io-api-catalog.json
- group: other
  title: ''
  type: APIsJson
  url: https://2s.io/apis.json
- group: build
  href: https://artifacts.apis.io/2s-io/well-known/2s-io-ai-plugin.json
  title: ''
  type: AIPlugin
  url: well-known/2s-io-ai-plugin.json
- group: build
  href: https://artifacts.apis.io/2s-io/packages/2s-io-packages.yml
  title: ''
  type: Packages
  url: packages/2s-io-packages.yml
- group: build
  href: https://artifacts.apis.io/2s-io/packages/2s-io-packages.yml
  title: ''
  type: SDKs
  url: packages/2s-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/2s-io/authentication/2s-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/2s-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/2s-io/conventions/2s-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/2s-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/2s-io/conventions/2s-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/2s-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/2s-io/errors/2s-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/2s-io-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/2s-io/rate-limits/2s-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/2s-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/2s-io/plans/2s-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2s-io-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/2s-io/sandbox/2s-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/2s-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/2s-io/conformance/2s-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/2s-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/2s-io/lifecycle/2s-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/2s-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/2s-io/asyncapi/2s-io-watchers-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/2s-io-watchers-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/2s-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/2s-io/agentic-access/2s-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/2s-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/2s-io/data-model/2s-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/2s-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/2s-io/security/2s-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/2s-io-domain-security.yml
created: '2026-09-19'
description: '2s ("the (most) everything API", 2s.io) is a pay-per-call REST API built for AI agents: 575 endpoints across 112 groups on one origin — US public records and government data, company and legal identifiers (GLEIF, OFAC, state registries), SEC filings, crypto and web3, security and CVEs, patents and case law, medical codes, weather and geocoding, ANSI X12 / EDIFACT EDI, an OpenAI-compatible AI gateway (chat, image, multi-model council) and wallet-scoped agent infrastructure (kv/doc/vector/blob store, locks, queues, schedules, pub/sub and 26 kinds of signed-callback watchers). There are no accounts and no API keys: every call is paid in USDC on Base or Solana through the x402 protocol (HTTP 402 → sign → retry), with a free trial call per endpoint per hour and actual-usage "upto" billing on AI endpoints. The same catalog is published as an OpenAPI 3.1.0 contract at https://2s.io/openapi.json, a remote MCP server at https://2s.io/mcp (plus the npx @2sio/mcp local server), an A2A
  0.3.0 agent card whose one skill is endpoint discovery, an RFC 9727 API catalog, an APIs.json index, an llms.txt, an MCP server card, an x402 manifest and an ERC-8004 on-chain agent registration. Maintained by an individual operator (alley@2s.io); the SDK monorepo is github.com/2s-io/sdk.'
finops:
- has_sources: true
  method: derived
  name: 2s Finops
  primary_unit: call
  service_category: ''
  slug: 2s-io-finops
  template: false
image: https://2s.io/icon-512.png
layout: provider
mcp_servers:
- description: '2s ships the same MCP server two ways. HOSTED: https://2s.io/mcp — the apex host that also serves the website, the OpenAPI and the A2A endpoint — is POST-only Streamable HTTP (a GET returns 405 with a'
  name: 2s MCP Server
  slug: 2s-io-mcp-yml
modified: '2026-09-19'
name: 2s
nav: Providers
network: true
overview: '2s publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 114 APIs, including Agent API, Agriculture API, AI API, and 111 more. Tagged areas include Agents, Agentic Commerce, x402, MCP, and A2A.


  The 2s catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  2s'' developer surface includes documentation, API reference, getting-started guide, pricing, changelog, support, authentication, and 28 more developer resources.'
plans:
- name: 2s Plans Pricing
  plan_count: 5
  slug: 2s-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: 2s Rate Limits
  slug: 2s-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: 2s API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: 2s-io-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 59.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.65
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 66.4
    developer_ergonomics: 65.1
    discoverability: 91.7
    operational_transparency: 69.0
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 112
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/2s-io/2s-io-2026-10-11T092036.png
security:
- kind: authentication
  name: 2s Authentication
  slug: 2s-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: 2s Domain Security
  slug: 2s-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: 2s-everything-api
  slug: 2s-io-skill
  url: https://artifacts.apis.io/2s-io/skills/2s-io-skill.md
- name: twosio
  slug: 2s-io-twosio-SKILL
  url: https://artifacts.apis.io/2s-io/skills/2s-io-twosio-SKILL.md
- name: 2s-io-watchers-and-callbacks
  slug: 2s-io-watchers-and-callbacks
  url: https://artifacts.apis.io/2s-io/skills/2s-io-watchers-and-callbacks.md
slug: 2s-io
tags:
- Agents
- Agentic Commerce
- x402
- MCP
- A2A
- Public Records
- Government Data
- Finance
- Cryptocurrency
- Security
- Legal
- Weather
- Geocoding
- EDI
- AI Gateway
- Agent Infrastructure
- Webhook
- Agent-Native
website: https://2s.io/
---
