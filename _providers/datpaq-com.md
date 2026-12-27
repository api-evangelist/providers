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
    cli: full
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 0
  name: DATPAQ Agentic Access
  operation_count: 215
  slug: datpaq-com-agentic-access
  summary_line: 215 operations · 59 acting
api_count: 1
apis:
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: FAA aircraft registration lookup by tail, ICAO hex, and type code
  name: DATPAQ Aircraft API
  slug: datpaq-com-aircraft-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Email breach exposure, password k-anonymity checks, and breach catalog
  name: DATPAQ Breach Check API
  slug: datpaq-com-breach-check-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Month, day, and range calendars with optional public-holiday overlays
  name: DATPAQ Calendar API
  slug: datpaq-com-calendar-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Color conversion across formats with contrast and gradient helpers
  name: DATPAQ Color Convert API
  slug: datpaq-com-color-convert-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Timezone-aware datetime conversion
  name: DATPAQ Convert Time API
  slug: datpaq-com-convert-time-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: ISO 3166-1 country lookup, search, fuzzy match, and export
  name: DATPAQ Country Codes API
  slug: datpaq-com-country-codes-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Current time by IANA timezone identifier
  name: DATPAQ Current Time API
  slug: datpaq-com-current-time-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Convert data between JSON, CSV, XML, YAML, and spreadsheet formats
  name: DATPAQ Data Format Convert API
  slug: datpaq-com-data-format-convert-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Detect and rewrite AI writing patterns in text
  name: DATPAQ Deslop API
  slug: datpaq-com-deslop-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: English word definitions, phonetics, and fuzzy suggestions
  name: DATPAQ Dictionary API
  slug: datpaq-com-dictionary-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Web page snapshots and change diffs against a previous snapshot
  name: DATPAQ Diffy API
  slug: datpaq-com-diffy-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Forward and reverse DNS resolution for domains and IP addresses
  name: DATPAQ DNS Lookup API
  slug: datpaq-com-dns-lookup-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Convert office documents, PDF, and text formats
  name: DATPAQ Document Convert API
  slug: datpaq-com-document-convert-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Generate business documents (invoices, letters, forms) as PDF, DOCX, or HTML
  name: DATPAQ Document Generation API
  slug: datpaq-com-document-generation-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Domain TLD classification, regional metadata, and DNS presence checks
  name: DATPAQ Domain Lookup API
  slug: datpaq-com-domain-lookup-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Macroeconomic indicator catalog, series history, and interest rates
  name: DATPAQ Economic Indicators API
  slug: datpaq-com-economic-indicators-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Encode, decode, hash, JWT-decode, normalize, and data-URI conversions
  name: DATPAQ Encoding Convert API
  slug: datpaq-com-encoding-convert-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: EV charging station search, station detail, and network/plug/level reference data
  name: DATPAQ EV Charger API
  slug: datpaq-com-ev-charger-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: US GDP levels, history, growth, and dataset comparison
  name: DATPAQ GDP API
  slug: datpaq-com-gdp-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Forward, reverse, and batch geocoding via OpenStreetMap Nominatim
  name: DATPAQ Geocoding API
  slug: datpaq-com-geocoding-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: FAA rotorcraft lookup by tail, ICAO hex, serial, manufacturer, and model
  name: DATPAQ Helicopter API
  slug: datpaq-com-helicopter-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: IBAN structure and mod-97 checksum validation with country metadata
  name: DATPAQ IBAN API
  slug: datpaq-com-iban-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Image resize, compress, convert, crop, and pipeline operations
  name: DATPAQ Image Processing API
  slug: datpaq-com-image-processing-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: US federal income tax estimates and brackets
  name: DATPAQ Income Tax API
  slug: datpaq-com-income-tax-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Current benchmark interest rates and the Treasury yield curve
  name: DATPAQ Interest Rate API
  slug: datpaq-com-interest-rate-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Geographic location data for IPv4 and IPv6 addresses
  name: DATPAQ IP Geolocation API
  slug: datpaq-com-ip-geolocation-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Threat intelligence and risk scoring for IP addresses
  name: DATPAQ IP Intelligence API
  slug: datpaq-com-ip-intelligence-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: SOFR-first benchmark rates with archival LIBOR history and tenor spreads
  name: DATPAQ LIBOR API
  slug: datpaq-com-libor-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Discover a company's logos, icons, and brand palette by domain
  name: DATPAQ Logo API
  slug: datpaq-com-logo-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Placeholder text generation as JSON, text, or HTML
  name: DATPAQ Lorem Ipsum API
  slug: datpaq-com-lorem-ipsum-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: MAC address vendor identification from IEEE OUI registry data
  name: DATPAQ MAC Address API
  slug: datpaq-com-mac-address-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Markdown to HTML, HTML to Markdown, plaintext, and document outlines
  name: DATPAQ Markdown Convert API
  slug: datpaq-com-markdown-convert-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Company market capitalization lookups, history, trends, and rankings
  name: DATPAQ Market Cap API
  slug: datpaq-com-market-cap-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Mortgage payment, refinance break-even, and current mortgage rates
  name: DATPAQ Mortgage Calculator API
  slug: datpaq-com-mortgage-calculator-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Mail exchange record lookup with optional SPF and SMTP checks
  name: DATPAQ MX Lookup API
  slug: datpaq-com-mx-lookup-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Extract text from PDFs and images, with optional OCR
  name: DATPAQ OCR API
  slug: datpaq-com-ocr-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: SSRF-safe PDF rendering from a public URL or sanitized HTML
  name: DATPAQ PDF Generation API
  slug: datpaq-com-pdf-generation-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Merge, split, extract, rotate, watermark, compress, encrypt, and inspect PDFs
  name: DATPAQ PDF Toolkit API
  slug: datpaq-com-pdf-toolkit-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Escalate a decision to a human via Slack or email and collect the reply
  name: DATPAQ Ping Human API
  slug: datpaq-com-ping-human-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Content moderation and profanity detection
  name: DATPAQ Profanity API
  slug: datpaq-com-profanity-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Public holiday lookup for 200+ countries with JSON or CSV output
  name: DATPAQ Public Holidays API
  slug: datpaq-com-public-holidays-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: QR code generation (PNG/SVG) and decode from a base64 image
  name: DATPAQ QR Code API
  slug: datpaq-com-qr-code-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Mock data generation for testing and development (Faker.js)
  name: DATPAQ Sample Data API
  slug: datpaq-com-sample-data-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: SEC EDGAR company profiles, filings, and XBRL facts
  name: DATPAQ SEC Filings API
  slug: datpaq-com-sec-filings-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Multilingual spelling correction with optional grammar hints
  name: DATPAQ Spell Check API
  slug: datpaq-com-spell-check-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Extract structured fields from a web page or HTML using CSS selectors
  name: DATPAQ Structured Extraction API
  slug: datpaq-com-structured-extraction-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Detect the technologies a website uses
  name: DATPAQ Tech Stack Detection API
  slug: datpaq-com-tech-stack-detection-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Language detection with ISO codes and confidence scores
  name: DATPAQ Text Language API
  slug: datpaq-com-text-language-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Synonyms, antonyms, and related terms from WordNet
  name: DATPAQ Thesaurus API
  slug: datpaq-com-thesaurus-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Text translation between supported languages
  name: DATPAQ Translate API
  slug: datpaq-com-translate-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: US unemployment rates, labor force, claims, demographics, and states
  name: DATPAQ Unemployment API
  slug: datpaq-com-unemployment-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Unit conversion across 100+ measurement types
  name: DATPAQ Unit Conversion API
  slug: datpaq-com-unit-conversion-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: US state list, abbreviation, FIPS, and batch abbreviation lookup
  name: DATPAQ US States API
  slug: datpaq-com-us-states-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Dynamic user avatar generation in PNG, WebP, or SVG
  name: DATPAQ User Avatar API
  slug: datpaq-com-user-avatar-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: IP address validation and classification (IPv4, IPv6, CIDR)
  name: DATPAQ Validate IP API
  slug: datpaq-com-validate-ip-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: VAT number validation, VAT rates by country, and VAT price calculation
  name: DATPAQ VAT Validation And Rates API
  slug: datpaq-com-vat-validation-and-rates-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: NHTSA VIN decode, makes list, and prefix suggestions
  name: DATPAQ VIN Lookup API
  slug: datpaq-com-vin-lookup-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Normalized current conditions and forecast by latitude and longitude
  name: DATPAQ Weather API
  slug: datpaq-com-weather-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Headless scrape, batch, crawl, and site-map extraction
  name: DATPAQ Web Scraping API
  slug: datpaq-com-web-scraping-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Web page screenshot capture via headless browser
  name: DATPAQ Web Screenshot API
  slug: datpaq-com-web-screenshot-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Web search for a single query or a batch of up to 10 queries
  name: DATPAQ Web Search API
  slug: datpaq-com-web-search-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Domain WHOIS registration data lookup
  name: DATPAQ WHOIS API
  slug: datpaq-com-whois-api
- baseURL: https://datpaq.com/api/v1
  baseurl_source: declared
  description: Business day calculations with regional holiday support
  name: DATPAQ Working Days API
  slug: datpaq-com-working-days-api
artifact_total: 74
common:
- group: other
  href: https://artifacts.apis.io/datpaq-com/capabilities/datpaq-com-capability-edges.yml
  title: DATPAQ Business Capability Map
  type: CapabilityMap
  url: capabilities/datpaq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datpaq-com/agentic-access/datpaq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datpaq-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/datpaq-com/plans/datpaq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datpaq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datpaq-com/rules/datpaq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/datpaq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/datpaq-com/json-ld/datpaq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datpaq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/datpaq-com/vocabulary/datpaq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datpaq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/datpaq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/datpaq-com/data-model/datpaq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datpaq-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/datpaq-com/cli/datpaq-com-cli.yml
  title: ''
  type: CLI
  url: cli/datpaq-com-cli.yml
- group: design
  href: https://artifacts.apis.io/datpaq-com/errors/datpaq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datpaq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datpaq-com/conformance/datpaq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datpaq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datpaq-com/llms/datpaq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datpaq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/datpaq-com/hosts/datpaq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datpaq-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datpaq.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://datpaq.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datpaq.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://datpaq.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/datpaq-com/authentication/datpaq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datpaq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datpaq-com/security/datpaq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datpaq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datpaq-com/security/datpaq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datpaq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datpaq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://datpaq.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://datpaq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://datpaq.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://datpaq.com/sign-up
created: '2026-11-05'
description: DATPAQ provides a platform offering a wide range of APIs for developers, agents, and CLI tools. Their services include sample data generation, image processing, profanity detection, human interaction via ping, and IP intelligence. The company emphasizes fast, secure, and scalable API access with transparent pricing and extensive documentation, targeting developers building AI agents and applications.
finops:
- has_sources: true
  method: derived
  name: DATPAQ Finops
  primary_unit: subscription
  service_category: ''
  slug: datpaq-com-finops
  template: false
image: https://datpaq.com/images/brand/datpaq-social-share.png
json_schemas:
- name: GenericSuccess
  property_count: 3
  slug: datpaq-com-generic-success
jsonld:
- class_count: 2
  name: Datpaq Com Context
  property_count: 5
  slug: datpaq-com-context
layout: provider
modified: '2026-11-05'
name: DATPAQ
nav: Providers
network: true
overview: 'DATPAQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Aircraft API, Breach Check API, Calendar API, and 60 more. Tagged areas include Platform, Data, Artificial Intelligence, and Developers.


  The DATPAQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DATPAQ''s developer surface includes CLI, API reference, authentication, documentation, pricing, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: DATPAQ Plans Pricing
  plan_count: 4
  slug: datpaq-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: DATPAQ API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 9
  slug: datpaq-com-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.43
  coverage:
    artifact_dirs: 30
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DATPAQ Authentication
  slug: datpaq-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: DATPAQ Domain Security
  slug: datpaq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DATPAQ Vulnerability Disclosure
  slug: datpaq-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: datpaq-com-generate-document
  slug: datpaq-com-generate-document
  url: https://artifacts.apis.io/datpaq-com/skills/datpaq-com-generate-document.md
- name: datpaq-com-qr-code-workflow
  slug: datpaq-com-qr-code-workflow
  url: https://artifacts.apis.io/datpaq-com/skills/datpaq-com-qr-code-workflow.md
slug: datpaq-com
tags:
- Platform
- Data
- Artificial Intelligence
- Developers
website: https://datpaq.com/
---
