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
    consent_identity: signal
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted MCP server over streamable-HTTP with 5 discovery-first tools (search_engines, get_catalog, get_engine_schema, get_action_schema, call_engine). Auth via Authorization: Bearer ak_live_ key. Compa'
  name: ReefAPI MCP Server
  slug: reefapi-mcp-server
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Classifieds & Second-hand API from ReefAPI — 29 operation(s) for classifieds & second-hand.
  name: ReefAPI Classifieds & Second-hand API
  phrasing_intents:
  - id: autoscout24_search
    intent: Search used cars across EU TLDs
    question: What used cars are for sale in Germany under €20,000 with under 50,000 km?
  - id: autoscout24_listing
    intent: Get a used car listing's full details
    question: What are the full details of a used car listing, including description and images?
  - id: autoscout24_makes
    intent: List vehicle makes available for search
    question: Which car makes can I search for on Autoscout24?
  - id: autoscout24_models
    intent: List models for a car make
    question: Which models does a particular car make offer?
  - id: autoscout24_filter_options
    intent: List available search filters for a make
    question: What fuel types, body styles and transmissions can I filter used cars by?
  - id: autoscout24_seller_listings
    intent: List a seller's active listings on Autotrader
    question: How do I see all active listings a private seller has on Autotrader?
  - id: autoscout24_browse_links
    intent: Browse used car categories and top models
    question: What are the top used car models and body types to browse?
  - id: kleinanzeigen_search
    intent: Search Kleinanzeigen classifieds
    question: What is for sale on Kleinanzeigen in a given location?
  phrasing_ops: 29
  slug: reefapi-classifieds-second-hand-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Developer Tools API from ReefAPI — 263 operation(s) for developer tools.
  name: ReefAPI Developer Tools API
  slug: reefapi-developer-tools-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The E-commerce & Marketplaces API from ReefAPI — 264 operation(s) for e-commerce & marketplaces.
  name: ReefAPI E-commerce & Marketplaces API
  slug: reefapi-e-commerce-marketplaces-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Finance & Data API from ReefAPI — 103 operation(s) for finance & data.
  name: ReefAPI Finance & Data API
  slug: reefapi-finance-data-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Government & Tenders API from ReefAPI — 5 operation(s) for government & tenders.
  name: ReefAPI Government & Tenders API
  phrasing_intents:
  - id: sam_gov_search
    intent: Search US federal contract opportunities
    question: How do I find federal government contract opportunities that match a keyword?
  - id: sam_gov_opportunity
    intent: Get the full text of a federal contract notice
    question: Where can I read the complete solicitation text of a US federal contract notice?
  - id: sam_gov_attachments
    intent: List documents attached to a federal contract notice
    question: What documents are attached to a US federal contract notice, like the statement of work?
  - id: uk_tenders_search
    intent: Search UK public-sector contract notices
    question: How do I find UK government contract notices matching a keyword?
  - id: uk_tenders_notice
    intent: Get one UK public-sector contract notice
    question: Where can I see the full text of a UK public-sector contract notice?
  phrasing_ops: 5
  slug: reefapi-government-tenders-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Jobs & Hiring API from ReefAPI — 69 operation(s) for jobs & hiring.
  name: ReefAPI Jobs & Hiring API
  phrasing_intents:
  - id: ats_jobs_company_jobs
    intent: List a company's open jobs
    question: What open jobs does a company have listed in its ATS?
  - id: ats_jobs_job_detail
    intent: Get full details of one job
    question: What does a specific job listing include, like description and requirements?
  - id: ats_jobs_search
    intent: Search open jobs across companies
    question: Which open jobs are available across all companies in the Workable aggregator?
  - id: ats_jobs_providers
    intent: List supported ATS providers
    question: Which applicant tracking systems does the jobs API support?
  - id: enrich_hiring_hiring_signal
    intent: Get a company's hiring snapshot
    question: How many direct open roles does a company have?
  - id: enrich_hiring_hiring_signal_rich
    intent: Get a company's hiring snapshot with firmographics
    question: Can I get a company's hiring snapshot along with its firmographics?
  - id: enrich_hiring_batch
    intent: Get hiring signals for several domains
    question: Can I get hiring signals for up to ten companies in one call?
  - id: fiverr_search
    intent: Search Fiverr gigs by keyword
    question: What gigs are available on Fiverr for a given keyword?
  phrasing_ops: 69
  slug: reefapi-jobs-hiring-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Media, Film & Knowledge API from ReefAPI — 274 operation(s) for media, film & knowledge.
  name: ReefAPI Media, Film & Knowledge API
  slug: reefapi-media-film-knowledge-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Other API from ReefAPI — 57 operation(s) for other.
  name: ReefAPI Other API
  phrasing_intents:
  - id: alibaba_search
    intent: Search Alibaba wholesale listings by keyword
    question: How do I find wholesale suppliers on Alibaba for a product?
  - id: alibaba_product_detail
    intent: Get the full wholesale listing for one Alibaba product
    question: How do I see the quantity price breaks for a single Alibaba product?
  - id: alibaba_rfq_search
    intent: Search live buyer requests (RFQs) on Alibaba
    question: How do I find buyers posting RFQs on Alibaba?
  - id: autodoc_vehicle_lookup
    intent: Find a car's vehicle tree for Autodoc
    question: How do I find the vehicle tree for a car in Autodoc?
  - id: autodoc_search
    intent: Find parts that fit a car in a category
    question: Which parts fit my car in a given category?
  - id: autodoc_product_detail
    intent: Get full details for one Autodoc part
    question: How do I see the full details of one Autodoc part?
  - id: autodoc_part_search
    intent: Search Autodoc's catalogue-wide part database
    question: How do I search all 6.7 million Autodoc parts by keyword?
  - id: autodoc_oem_lookup
    intent: Cross-reference a vehicle OEM part number
    question: How do I find which parts match a vehicle manufacturer's original part number?
  phrasing_ops: 57
  slug: reefapi-other-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Real Estate API from ReefAPI — 57 operation(s) for real estate.
  name: ReefAPI Real Estate API
  phrasing_intents:
  - id: enrich_property_snapshot
    intent: Get a normalized snapshot of a property
    question: Can I get a normalized price, status and address for a property from its listing URL?
  - id: enrich_property_resolve
    intent: Resolve an address to candidate listings
    question: Which listing URLs match a given address?
  - id: enrich_property_batch
    intent: Batch enrich several property addresses or URLs
    question: Can I enrich up to ten property addresses or listing URLs in one call?
  - id: enrich_property_coverage
    intent: List supported countries and sources for property enrichment
    question: Which countries and sources does property enrichment support?
  - id: funda_search
    intent: Search Funda.nl for sale or rent listings
    question: Can I search Funda.nl for for-sale properties in a given area?
  - id: funda_detail
    intent: Get the full record of a Funda listing
    question: Can I fetch the full record of a Funda listing from its URL?
  - id: funda_area
    intent: Map a Dutch place name to a Funda area slug
    question: How do I turn a free-text Dutch place name into a Funda area slug?
  - id: hemnet_search
    intent: Search Hemnet for sale listings
    question: Can I search Hemnet for sale properties in a location?
  phrasing_ops: 57
  slug: reefapi-real-estate-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Reputation & Reviews API from ReefAPI — 76 operation(s) for reputation & reviews.
  name: ReefAPI Reputation & Reviews API
  phrasing_intents:
  - id: app_store_reviews
    intent: Get Apple and Play reviews for apps
    question: How do I pull ratings and reviews from the Apple App Store and Google Play for my apps?
  - id: app_store_search
    intent: Search the app stores
    question: How do I find apps by keyword in the Apple App Store and Google Play?
  - id: app_store_topCharts
    intent: Get top chart apps
    question: Which apps are trending on the Apple App Store and Google Play?
  - id: app_store_listCategories
    intent: List app store categories
    question: What categories are available in the Apple App Store and Google Play?
  - id: app_store_appDetails
    intent: Get full app profiles
    question: How do I get the full profile of an app, including its ratings and description?
  - id: app_store_developerApps
    intent: List other apps by the same developer
    question: Which other apps has the same developer published?
  - id: app_store_similarApps
    intent: Find apps similar to one
    question: What apps are similar to a given app?
  - id: enrich_app_app_reputation
    intent: Get app store ratings and reputation
    question: How do I get store ratings and reputation for an app by name or URL?
  phrasing_ops: 76
  slug: reefapi-reputation-reviews-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Search & SEO API from ReefAPI — 8 operation(s) for search & seo.
  name: ReefAPI Search & SEO API
  phrasing_intents:
  - id: bing_search
    intent: Search the web with Bing
    question: How do I get Bing's ranked organic results for a keyword?
  - id: bing_news
    intent: Search news with Bing
    question: How do I find news articles about a keyword?
  - id: bing_videos
    intent: Search videos with Bing
    question: How do I find videos on a keyword?
  - id: bing_autocomplete
    intent: Get Bing search suggestions
    question: How do I get Bing's typeahead suggestions for a search term?
  - id: google_trends_trending_now
    intent: See what's trending now
    question: What's trending on Google right now?
  - id: google_trends_suggest
    intent: Get Google Trends keyword suggestions
    question: How do I get Google Trends suggestions for a keyword?
  - id: google_trends_categories
    intent: List Google Trends categories
    question: What categories does Google Trends use?
  - id: google_trends_realtime_trending
    intent: See real-time trending story clusters
    question: How do I see real-time trending story clusters for a country?
  phrasing_ops: 8
  slug: reefapi-search-seo-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Social Media API from ReefAPI — 117 operation(s) for social media.
  name: ReefAPI Social Media API
  slug: reefapi-social-media-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Travel & Lodging API from ReefAPI — 43 operation(s) for travel & lodging.
  name: ReefAPI Travel & Lodging API
  phrasing_intents:
  - id: agoda_destinations
    intent: Resolve a place name into destination IDs
    question: How do I get Agoda destination IDs for a city like Bangkok or Tokyo?
  - id: agoda_city_browse
    intent: Browse a city's popular hotels and themes
    question: Which hotels and accommodation themes are popular in a city?
  - id: agoda_detail
    intent: Get a hotel's full record
    question: What is the full record for a hotel, including star rating and amenities?
  - id: agoda_reviews
    intent: Get guest reviews for a hotel
    question: What do guests say about a hotel, and how are the reviews sorted?
  - id: airbnb_stays.search
    intent: Search Airbnb stays by location and dates
    question: How do I find Airbnb stays in Paris for a specific check-in and checkout?
  - id: airbnb_stays.detail
    intent: Get full details of an Airbnb listing
    question: What is the full listing detail for an Airbnb, including title and room type?
  - id: airbnb_host.profile
    intent: Get the host profile for an Airbnb listing
    question: Who is the host of an Airbnb listing, and are they a Superhost?
  - id: airbnb_stays.reviews
    intent: Get guest reviews for an Airbnb listing
    question: What do guests say about an Airbnb listing?
  phrasing_ops: 43
  slug: reefapi-travel-lodging-api
- baseURL: https://api.reefapi.com
  baseurl_source: declared
  description: The Utilities & AI API from ReefAPI — 163 operation(s) for utilities & ai.
  name: ReefAPI Utilities & AI API
  slug: reefapi-utilities-ai-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/reefapi/capabilities/reefapi-capability-edges.yml
  title: ReefAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/reefapi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/reefapi/overlays/reefapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reefapi-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.reefapi.com/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/reefapi/reefapi-mcp/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/reefapi/security/reefapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reefapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reefapi/authentication/reefapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reefapi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/reefapi/well-known/reefapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reefapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/reefapi/well-known/reefapi-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/reefapi-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/reefapi/llms/reefapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reefapi-llms.txt
- group: build
  href: https://artifacts.apis.io/reefapi/packages/reefapi-packages.yml
  title: ''
  type: Packages
  url: packages/reefapi-packages.yml
- group: design
  href: https://artifacts.apis.io/reefapi/conformance/reefapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reefapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/reefapi/lifecycle/reefapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reefapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://reefapi.com/status
- group: start
  href: https://artifacts.apis.io/reefapi/sandbox/reefapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/reefapi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/reefapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/reefapi/plans/reefapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reefapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reefapi/rate-limits/reefapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reefapi-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://reefapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://reefapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://reefapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reefapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reefapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://reefapi.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reefapi
- group: start
  title: ''
  type: Console
  url: https://reefapi.com/playground
- group: start
  title: ''
  type: GettingStarted
  url: https://reefapi.com/guides
- group: commercial
  href: https://artifacts.apis.io/reefapi/terms/reefapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reefapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reefapi/privacy/reefapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reefapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reefapi/eligibility/reefapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reefapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reefapi/ai-preferences/reefapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reefapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reefapi/data-license/reefapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reefapi-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.reefapi.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://reefapi.com/.well-known/agent-skills/index.json
created: '2026-08-30'
description: 'ReefAPI is a unified web-data gateway that fronts 183 production data engines - Amazon, Zillow, Reddit, Trustpilot, LinkedIn Jobs, Indeed, Google Maps, Booking.com, StockX, YouTube and more - behind ONE JSON contract, ONE API key and ONE shared credit pool. Every one of its 1,528 operations is POST https://api.reefapi.com/{engine}/v1/{action} with an x-api-key header, and every response - success or failure - is the same { ok, data, meta, error } envelope with a stable error code and a machine-readable `retryable` flag. The company handles proxies, headless browsers, logins and anti-bot walls server-side, so a caller gets parsed JSON from sites that block scrapers, with no per-site plan to buy and no scraper to maintain. Credits never expire, failed or blocked calls cost zero, and a 1,000-credit free tier needs no card. The agent surface is unusually complete: a live hosted MCP server at https://api.reefapi.com/mcp with five discovery-first tools whose manifest is anonymously
  introspectable, an RFC 9727 /.well-known/api-catalog linkset, a published OpenAPI 3.0.3 on the API host root, llms.txt plus a per-engine markdown twin at /docs/{engine}.md, and a robots.txt that explicitly allow-lists fifteen named AI crawlers.'
finops:
- has_sources: true
  method: derived
  name: ReefAPI Finops
  primary_unit: credits
  service_category: ''
  slug: reefapi-finops
  template: false
image: https://reefapi.com/icon.svg
layout: provider
mcp_servers:
- description: 'LIVE remote MCP over streamable-HTTP. PROBED 2026-08-31: initialize returned protocolVersion 2025-06-18, serverInfo {name reefapi, version 1.27.2}; tools/list returned 5 tools ANONYMOUSLY (no key). A '
  name: ReefAPI MCP Server
  slug: mcp
modified: '2026-08-31'
name: ReefAPI
nav: Providers
network: true
overview: 'ReefAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Classifieds & Second-hand API, Developer Tools API, E-commerce & Marketplaces API, and 12 more. Tagged areas include Web Data, Data Aggregation, Web Scraping, SERP, and E-Commerce.


  The ReefAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  ReefAPI''s developer surface includes authentication, sandbox, pricing, signup flow, support, developer console, getting-started guide, and 26 more developer resources.'
plans:
- name: ReefAPI Plans Pricing
  plan_count: 5
  slug: reefapi-plans-pricing
- name: ReefAPI Price Estimates
  plan_count: 0
  slug: reefapi-price-estimates
random_paper: 12
rate_limits:
- limit_count: 2
  name: ReefAPI Rate Limits
  slug: reefapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ReefAPI API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: reefapi-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.45
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 50.1
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 61.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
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
    score: 27.8
screenshot: https://apis.io/screenshots/reefapi/reefapi-2026-09-02T153219.png
security:
- kind: authentication
  name: ReefAPI Authentication
  slug: reefapi-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: ReefAPI Domain Security
  slug: reefapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: reefapi-engine-discovery
  slug: reefapi-engine-discovery
  url: https://artifacts.apis.io/reefapi/skills/reefapi-engine-discovery.md
- name: reefapi-market-research-sweep
  slug: reefapi-market-research-sweep
  url: https://artifacts.apis.io/reefapi/skills/reefapi-market-research-sweep.md
- name: reefapi-product-intelligence
  slug: reefapi-product-intelligence
  url: https://artifacts.apis.io/reefapi/skills/reefapi-product-intelligence.md
slug: reefapi
tags:
- Web Data
- Data Aggregation
- Web Scraping
- SERP
- E-Commerce
- Social Media
- Real Estate
- Job
- Travel
- News
- Finance
- Reviews
- Company Intelligence
- MCP
- Agent-Native
- REST
- OpenAPI
- llms.txt
- API Catalog
- Free Tier
- Credit
- Gateways
website: https://www.reefapi.com/
---
