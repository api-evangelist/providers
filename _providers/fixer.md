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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fixer Agentic Access
  operation_count: 6
  slug: fixer-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.apilayer.com/fixer
  baseurl_source: declared
  description: On-demand currency amount conversion.
  name: Fixer Conversion API
  phrasing_intents:
  - id: convertCurrency
    intent: Convert an amount between currencies
    question: How do I convert 100 US dollars into euros?
  phrasing_ops: 1
  slug: fixer-conversion-api
- baseURL: https://api.apilayer.com/fixer
  baseurl_source: declared
  description: Currency fluctuation analysis between two dates.
  name: Fixer Fluctuation API
  phrasing_intents:
  - id: getFluctuation
    intent: Get currency rate fluctuation between dates
    question: How much has the euro changed against the dollar between two dates?
  phrasing_ops: 1
  slug: fixer-fluctuation-api
- baseURL: https://api.apilayer.com/fixer
  baseurl_source: declared
  description: Real-time and historical foreign exchange rate operations.
  name: Fixer Rates API
  phrasing_intents:
  - id: getLatest
    intent: Get the latest exchange rates
    question: What is the exchange rate from USD to EUR right now?
  - id: getHistorical
    intent: Get exchange rates for a past date
    question: What were the exchange rates on a specific day in the past?
  phrasing_ops: 2
  slug: fixer-rates-api
- baseURL: https://api.apilayer.com/fixer
  baseurl_source: declared
  description: Discovery of supported currency symbols.
  name: Fixer Symbols API
  phrasing_intents:
  - id: getSymbols
    intent: List supported currency symbols
    question: Which currencies does Fixer support for exchange rates?
  phrasing_ops: 1
  slug: fixer-symbols-api
- baseURL: https://api.apilayer.com/fixer
  baseurl_source: declared
  description: Daily historical rates between two dates.
  name: Fixer Time Series API
  phrasing_intents:
  - id: getTimeSeries
    intent: Get daily exchange rates between two dates
    question: Can I get daily exchange rates between two dates?
  phrasing_ops: 1
  slug: fixer-time-series-api
artifact_total: 69
collections:
- collection_type: postman
  name: Fixer Conversion API
  slug: postman-fixer-conversion-api
- collection_type: postman
  name: Fixer Conversion Fluctuation API
  slug: postman-fixer-fluctuation-api
- collection_type: postman
  name: Fixer Conversion Rates API
  slug: postman-fixer-rates-api
- collection_type: postman
  name: Fixer Conversion Symbols API
  slug: postman-fixer-symbols-api
- collection_type: postman
  name: Fixer Conversion Time Series API
  slug: postman-fixer-time-series-api
- collection_type: open
  name: Fixer Conversion API
  slug: open-fixer-conversion-api
- collection_type: open
  name: Fixer Conversion Fluctuation API
  slug: open-fixer-fluctuation-api
- collection_type: open
  name: Fixer Conversion Rates API
  slug: open-fixer-rates-api
- collection_type: open
  name: Fixer Conversion Symbols API
  slug: open-fixer-symbols-api
- collection_type: open
  name: Fixer Conversion Time Series API
  slug: open-fixer-time-series-api
- collection_type: open
  name: Fixer API
  slug: open-fixer
common:
- group: other
  href: https://artifacts.apis.io/fixer/capabilities/fixer-capability-edges.yml
  title: Fixer Business Capability Map
  type: CapabilityMap
  url: capabilities/fixer-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/apilayer/fixer/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fixer/overview
- group: agent
  href: https://artifacts.apis.io/fixer/agentic-access/fixer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fixer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fixer/security/fixer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fixer/authentication/fixer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://fixer.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/fixer/docs/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://apilayer.com/marketplace/fixer-api
- group: commercial
  title: ''
  type: Pricing
  url: https://fixer.io/product
- group: start
  title: ''
  type: Signup
  url: https://apilayer.com/signup
- group: start
  title: ''
  type: Login
  url: https://apilayer.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixer.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixer.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://fixer.io/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/fixer
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/fixer/rules/fixer-rules.yml
  title: ''
  type: SpectralRules
  url: rules/fixer-rules.yml
- group: design
  href: https://artifacts.apis.io/fixer/vocabulary/fixer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixer-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/fixer/plans/fixer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fixer/rate-limits/fixer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fixer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fixer/finops/fixer-finops.yml
  title: ''
  type: FinOps
  url: finops/fixer-finops.yml
- group: other
  href: https://artifacts.apis.io/fixer/privacy/fixer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fixer-privacy-policy.yml
created: '2026-05-28'
description: Fixer is a lightweight JSON API for real-time and historical foreign exchange rates and currency conversion. Built on top of European Central Bank reference rates and 15+ additional data sources, Fixer supports 170+ world currencies and is delivered through the APILayer marketplace under a freemium subscription model.
examples:
- key_count: 2
  name: Fixer Convertcurrency Example
  slug: fixer-convertcurrency-example
- key_count: 2
  name: Fixer Getfluctuation Example
  slug: fixer-getfluctuation-example
- key_count: 2
  name: Fixer Gethistorical Example
  slug: fixer-gethistorical-example
- key_count: 2
  name: Fixer Getlatest Example
  slug: fixer-getlatest-example
- key_count: 2
  name: Fixer Getsymbols Example
  slug: fixer-getsymbols-example
- key_count: 2
  name: Fixer Gettimeseries Example
  slug: fixer-gettimeseries-example
features:
- description: Coverage of fiat currencies, sourced from the European Central Bank and 15+ additional providers.
  name: 170+ World Currencies
- description: Latest rates with refresh cadence ranging from hourly (Free) to 60 seconds (Professional Plus, Enterprise).
  name: Real-Time Exchange Rates
- description: End-of-day rates for any working day since 1999-01-04, available on every plan including Free.
  name: Historical Exchange Rates
- description: On-demand conversion between any two currencies at real-time or historical rates.
  name: Currency Conversion Endpoint
- description: Daily rates between two arbitrary dates (max 365 days) for trend analysis.
  name: Time Series Endpoint
- description: Start rate, end rate, absolute change, and percentage change for a chosen window.
  name: Fluctuation Endpoint
- description: SSL-secured transport on Basic plan and above; Free is HTTP only.
  name: HTTPS Encryption
- description: Choose any of the 170+ symbols as the base currency on Basic plan and above.
  name: Source Currency Switching
- description: One APILayer `apikey` works across Fixer and other APILayer marketplace APIs.
  name: APILayer Unified Auth
finops:
- has_sources: true
  method: derived
  name: Fixer Finops
  primary_unit: api calls
  service_category: ''
  slug: fixer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fixer.png
integrations:
- description: Fixer is distributed via the APILayer hub; signup, billing, and key management share the marketplace.
  name: APILayer Marketplace
- description: Primary upstream data source for daily reference exchange rates.
  name: European Central Bank
- description: Client-side JavaScript library historically paired with Fixer for browser-side conversion.
  name: money.js
- description: Sister APILayer product with similar FX surface; often used interchangeably or for redundancy.
  name: Currencylayer
- description: Cryptocurrency exchange rate API on the same APILayer platform.
  name: Coinlayer
- description: Competing FX APIs that consumers benchmark Fixer against.
  name: Currencyfreaks / Open Exchange Rates
json_schemas:
- name: Fixer Convert Response
  property_count: 6
  slug: fixer-convert
- name: Fixer Error Response
  property_count: 2
  slug: fixer-error
- name: Fixer Fluctuation Response
  property_count: 6
  slug: fixer-fluctuation
- name: Fixer Rates Response
  property_count: 6
  slug: fixer-rates
- name: Fixer Symbols Response
  property_count: 2
  slug: fixer-symbols
- name: Fixer Time Series Response
  property_count: 6
  slug: fixer-timeseries
json_structures:
- name: Fixer Convert Structure
  property_count: 6
  slug: fixer-convert-structure
- name: Fixer Fluctuation Structure
  property_count: 6
  slug: fixer-fluctuation-structure
- name: Fixer Rates Structure
  property_count: 6
  slug: fixer-rates-structure
- name: Fixer Symbols Structure
  property_count: 2
  slug: fixer-symbols-structure
- name: Fixer Timeseries Structure
  property_count: 6
  slug: fixer-timeseries-structure
jsonld:
- class_count: 9
  name: Fixer Context
  property_count: 20
  slug: fixer-context
layout: provider
modified: '2026-05-29'
name: Fixer
nav: Providers
network: true
overview: 'Fixer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Conversion API, Fluctuation API, Rates API, and 2 more. Tagged areas include Foreign Exchange, ECB, Conversion, Historical Rates, and Time Series.


  The Fixer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Fixer''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 18 more developer resources.'
plans:
- name: Fixer Plans Pricing
  plan_count: 5
  slug: fixer-plans-pricing
- name: Fixer Price Estimates
  plan_count: 0
  slug: fixer-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Fixer Rate Limits
  slug: fixer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fixer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fixer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Fixer API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: fixer-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.7
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 27.3
    contract_quality: 75.1
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fixer/fixer-2026-06-20T181258.png
security:
- kind: authentication
  name: Fixer Authentication
  slug: fixer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fixer Domain Security
  slug: fixer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fixer
solutions:
- description: 100 requests/month, hourly refresh, EUR base only, HTTP only. Best for prototyping.
  name: Free Plan
- description: 10,000 requests/month at $14.99/mo, HTTPS, source currency switching, /convert endpoint.
  name: Basic Plan
- description: 100,000 requests/month at $59.99/mo, 10-minute refresh, /timeseries endpoint.
  name: Professional Plan
- description: 500,000 requests/month at $99.99/mo, 60-second refresh, /fluctuation endpoint.
  name: Professional Plus Plan
- description: Custom volume, 60-second refresh, dedicated account team and priority support.
  name: Enterprise Plan
tags:
- Foreign Exchange
- ECB
- Conversion
- Historical Rates
- Time Series
- Fluctuation
- APILayer
- Public APIs
use_cases:
- description: Convert prices into the shopper's local currency at checkout using /convert.
  name: E-Commerce Multi-Currency Pricing
- description: Daily mark-to-market of multi-currency balances using /timeseries and /fluctuation.
  name: Treasury and Cash Reporting
- description: Power in-app FX widgets, traveler wallets, and remittance quotes with /latest.
  name: Travel and Fintech Apps
- description: Look up the official end-of-day rate for any historical transaction with /{date}.
  name: Accounting and Ledger Reconciliation
- description: Pull windowed rate history with /timeseries to feed quant or BI models.
  name: Backtesting and Analytics
- description: Reference an immutable ECB-sourced rate when auditing cross-border payments.
  name: Compliance and Audit Trails
website: https://fixer.io
---
