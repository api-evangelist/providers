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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The APILayer marketplace gateway at api.apilayer.com fronts the third-party APIs listed on marketplace.apilayer.com (Bank Data, Tax Data and others) behind a single subscription. Authentication here i
  name: APILayer Marketplace API
  slug: apilayer-api
- baseURL: https://api.apilayer.com
  baseurl_source: declared
  description: The Endpoints API from APILayer — 12 operation(s) for endpoints.
  name: APILayer Endpoints API
  phrasing_intents:
  - id: exchangeratehostChange
    intent: Get currency change over a period from USD
    question: How much has the euro moved against the dollar since yesterday's close, in margin and percent?
  - id: exchangeratehostTimeframe
    intent: Get USD-based rates for each day of a time frame
    question: Can I pull ExchangeRate.host rates for every day across a period of up to 365 days?
  - id: exchangeratehostHistorical
    intent: Get USD-based exchange rates for a past date
    question: What were the dollar exchange rates on a specific day back in 2005?
  - id: exchangeratehostConvert
    intent: Convert an amount from one currency to another
    question: How do I convert 250 US dollars into Japanese yen?
  - id: exchangeratehostLive
    intent: Get real-time exchange rates from a USD source
    question: What are the live ExchangeRate.host rates against the US dollar right now?
  - id: exchangeratesapiFluctuation
    intent: Get rate fluctuation between two dates from EUR
    question: How much did the pound fluctuate against the euro between two dates, with start and end rates?
  - id: exchangeratesapiTimeseries
    intent: Get a daily EUR-based rate time series
    question: How do I get a daily time series of euro exchange rates between two dates?
  - id: exchangeratesapiSymbols
    intent: List supported currency codes and names
    question: Which currencies are supported, with their full names?
  phrasing_ops: 12
  slug: apilayer-endpoints-api
- description: Instant IBAN and SWIFT number validation across the globe
  name: Bank Data API
  slug: bank-data-api
- description: Instant VAT number and tax validation across the globe
  name: Tax Data API
  slug: tax-data-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/apilayer/capabilities/apilayer-capability-edges.yml
  title: APILayer Business Capability Map
  type: CapabilityMap
  url: capabilities/apilayer-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/apilayer/overlays/apilayer-exchangerate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apilayer-exchangerate-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apilayer/overlays/apilayer-exchangeratesapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apilayer-exchangeratesapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/apilayer/overlays/apilayer-ipapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apilayer-ipapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://apilayer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apilayer.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/apilayer/docs/api-layer-hub
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apilayer.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://apilayer.com/developers/suite/
- group: start
  title: ''
  type: SignUp
  url: https://app.apilayer.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.apilayer.com/login
- group: operate
  title: ''
  type: Support
  url: https://apilayer.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://apilayer.com/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/hgjA78638n
- group: operate
  title: ''
  type: FAQ
  url: https://apilayer.com/faqs/
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.apilayer.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/apilayer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apilayer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ideracorp.com/legal/APILayer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ideracorp.com/en/legal/privacypolicy
- group: agent
  href: https://artifacts.apis.io/apilayer/llms/apilayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apilayer-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://apilayer.com/llms.txt
- group: build
  href: https://artifacts.apis.io/apilayer/packages/apilayer-packages.yml
  title: ''
  type: Packages
  url: packages/apilayer-packages.yml
- group: build
  href: https://artifacts.apis.io/apilayer/packages/apilayer-packages.yml
  title: ''
  type: SDKs
  url: packages/apilayer-packages.yml
- group: agent
  href: https://artifacts.apis.io/apilayer/well-known/apilayer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apilayer-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apilayer/mcp/apilayer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apilayer-mcp.yml
- group: build
  href: https://artifacts.apis.io/apilayer/mcp/apilayer-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apilayer-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/apilayer/authentication/apilayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apilayer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apilayer/scopes/apilayer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apilayer-scopes.yml
- group: design
  href: https://artifacts.apis.io/apilayer/conformance/apilayer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apilayer-conformance.yml
- group: design
  href: https://artifacts.apis.io/apilayer/errors/apilayer-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/apilayer-error-codes.yml
- group: design
  href: https://artifacts.apis.io/apilayer/lifecycle/apilayer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apilayer-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apilayer/lifecycle/apilayer-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/apilayer-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/apilayer/changelog/apilayer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apilayer-changelog.yml
- group: design
  href: https://artifacts.apis.io/apilayer/conventions/apilayer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apilayer-conventions.yml
- group: design
  href: https://artifacts.apis.io/apilayer/data-model/apilayer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apilayer-data-model.yml
- group: agent
  href: https://artifacts.apis.io/apilayer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/apilayer/plans/apilayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apilayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apilayer/rate-limits/apilayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apilayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apilayer/finops/apilayer-finops.yml
  title: ''
  type: FinOps
  url: finops/apilayer-finops.yml
- group: design
  href: https://artifacts.apis.io/apilayer/vocabulary/apilayer-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apilayer-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/apilayer/rules/apilayer-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/apilayer-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/apilayer/examples/apilayer-api-example.json
  title: ''
  type: Examples
  url: examples/apilayer-api-example.json
- group: auth
  href: https://artifacts.apis.io/apilayer/security/apilayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apilayer-domain-security.yml
created: '2025-03-01'
description: APILayer is an API marketplace and hub, an Idera, Inc. brand headquartered in Vienna, Austria, that publishes and operates a portfolio of self-service REST data APIs alongside a gateway marketplace of third-party APIs. The house products cover IP geolocation (IPstack, ipapi), foreign exchange (Fixer, Currencylayer, ExchangeRate.host, Exchange Rates API), weather (Weatherstack), market data (Marketstack), news (Mediastack), aviation (Aviationstack), scraping and SERP (Scrapestack, Serpstack), and validation utilities (Numverify, Mailboxlayer, Vatlayer, Userstack, Countrylayer, Positionstack, Pdflayer, Screenshotlayer). One account and one dashboard cover every product, each product is keyed and billed separately, and every API has a free plan. APILayer publishes 22 OpenAPI documents from its own SwaggerHub organization, an llms.txt, and an OAuth-protected hosted MCP server.
examples:
- key_count: 9
  name: APILayer Api Example
  slug: apilayer-api-example
features:
- description: Browse and integrate 100+ high-quality APIs across categories including geolocation, currency, weather, dev tools, and more.
  name: API Marketplace
- description: Single API key management across multiple APIs from the APILayer platform.
  name: Unified Authentication
- description: High-performance, reliable API infrastructure with global CDN for low-latency responses.
  name: Low Latency Infrastructure
- description: Centralized dashboard to manage API subscriptions, monitor usage, and access documentation.
  name: Developer Dashboard
- description: Real-time usage tracking and analytics across all subscribed APIs.
  name: Usage Analytics
finops:
- has_sources: true
  method: derived
  name: APILayer Finops
  primary_unit: requests
  service_category: ''
  slug: apilayer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apilayer.png
integrations:
- description: IP geolocation API for geographic profiling and location intelligence.
  name: IPstack
- description: Real-time and historical currency exchange rate data API.
  name: Fixer
- description: Real-time weather data and forecasting API.
  name: Weatherstack
- description: Search engine results page scraping and SERP data API.
  name: Serpstack
- description: Live and historical news data API for media monitoring.
  name: Mediastack
- description: Global phone number validation and carrier lookup API.
  name: Numverify
- description: Real-time cryptocurrency exchange rate data API.
  name: Coinlayer
- description: HTML to PDF conversion and document generation API.
  name: Pdflayer
json_schemas:
- name: APILayer API
  property_count: 9
  slug: apilayer-api
json_structures:
- name: APILayer Api Structure
  property_count: 9
  slug: apilayer-api-structure
jsonld:
- class_count: 12
  name: Apilayer Context
  property_count: 1
  slug: apilayer-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apilayer.com over HTTP requiring OAuth.
  name: APILayer MCP Server
  slug: apilayer
modified: '2026-09-12'
name: APILayer
nav: Providers
network: true
overview: 'APILayer publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Endpoints API, and 3 more. Tagged areas include API Marketplace, API Catalog, API Discovery, Developer Tools, and SaaS APIs.


  The APILayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  APILayer''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, FAQ, engineering blog, and 39 more developer resources.'
plans:
- name: APILayer Plans Pricing
  plan_count: 8
  slug: apilayer-plans-pricing
- name: APILayer Price Estimates
  plan_count: 0
  slug: apilayer-price-estimates
random_paper: 15
rate_limits:
- limit_count: 8
  name: APILayer Rate Limits
  slug: apilayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: APILayer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apilayer-jsonschema-spectral-rules
scopes:
- name: APILayer Scopes
  scope_count: 5
  slug: apilayer-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 62.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.4
  coverage:
    artifact_dirs: 36
    catalog_earned: 88.2
    catalog_earned_first_party: 24.0
    catalog_gap: 26.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 41.7
    contract_quality: 64.9
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 64.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apilayer/apilayer-2026-06-20T172242.png
security:
- kind: authentication
  name: APILayer Authentication
  slug: apilayer-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: APILayer Domain Security
  slug: apilayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: apilayer-convert-currency
  slug: apilayer-convert-currency
  url: https://artifacts.apis.io/apilayer/skills/apilayer-convert-currency.md
- name: apilayer-geolocate-ip
  slug: apilayer-geolocate-ip
  url: https://artifacts.apis.io/apilayer/skills/apilayer-geolocate-ip.md
- name: apilayer-historical-fx-series
  slug: apilayer-historical-fx-series
  url: https://artifacts.apis.io/apilayer/skills/apilayer-historical-fx-series.md
slug: apilayer
solutions:
- description: Limited free tier for each API to explore and prototype integrations.
  name: Free Plan
- description: Entry-level paid plan with increased request limits for individual APIs.
  name: Basic Plan
- description: Higher volume plans for production applications requiring reliable API access.
  name: Professional Plan
- description: Custom volume and SLA guarantees for enterprise-scale API consumption.
  name: Enterprise Plan
tags:
- API Marketplace
- API Catalog
- API Discovery
- Developer Tools
- SaaS APIs
- Geolocation
- Currency
- Data API
use_cases:
- description: Determine user location, timezone, and geographic data from IP addresses using IPstack or IPapi.
  name: IP Geolocation
- description: Access real-time and historical currency exchange rates using Fixer or Currencylayer APIs.
  name: Currency Conversion
- description: Integrate real-time weather forecasts and historical weather data using Weatherstack.
  name: Weather Data
- description: Scrape search engine results programmatically using the Serpstack API.
  name: Search Engine Data
- description: Validate and look up phone number details globally using Numverify.
  name: Phone Validation
website: https://apilayer.com/
---
