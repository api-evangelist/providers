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
  name: Currencylayer Agentic Access
  operation_count: 6
  slug: currencylayer-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.apilayer.com/currency_data
  baseurl_source: declared
  description: Currency change (margin and percentage) analysis between two dates.
  name: Currencylayer Change API
  phrasing_intents:
  - id: getChange
    intent: Get currency change between two dates
    question: How much has the euro changed against the dollar between two dates?
  phrasing_ops: 1
  slug: currencylayer-change-api
- baseURL: https://api.apilayer.com/currency_data
  baseurl_source: declared
  description: On-demand currency amount conversion.
  name: Currencylayer Conversion API
  phrasing_intents:
  - id: convertCurrency
    intent: Convert an amount between currencies
    question: How do I convert US dollars to euros at today's exchange rate?
  phrasing_ops: 1
  slug: currencylayer-conversion-api
- baseURL: https://api.apilayer.com/currency_data
  baseurl_source: declared
  description: Real-time and historical foreign exchange rate operations.
  name: Currencylayer Rates API
  phrasing_intents:
  - id: getLive
    intent: Get live exchange rates
    question: What are the latest exchange rates for EUR and GBP?
  - id: getHistorical
    intent: Get historical exchange rates
    question: What were the exchange rates on a past date?
  phrasing_ops: 2
  slug: currencylayer-rates-api
- baseURL: https://api.apilayer.com/currency_data
  baseurl_source: declared
  description: Discovery of supported currency symbols.
  name: Currencylayer Symbols API
  phrasing_intents:
  - id: listCurrencies
    intent: List supported currencies
    question: Which currencies does Currencylayer support?
  phrasing_ops: 1
  slug: currencylayer-symbols-api
- baseURL: https://api.apilayer.com/currency_data
  baseurl_source: declared
  description: Daily historical rates between two dates.
  name: Currencylayer Time Frame API
  phrasing_intents:
  - id: getTimeFrame
    intent: Get daily exchange rates between two dates
    question: Can I pull daily historical rates between two dates?
  phrasing_ops: 1
  slug: currencylayer-time-frame-api
artifact_total: 72
collections:
- collection_type: postman
  name: Currencylayer Change API
  slug: postman-currencylayer-change-api
- collection_type: postman
  name: Currencylayer Change Conversion API
  slug: postman-currencylayer-conversion-api
- collection_type: postman
  name: Currencylayer Change Rates API
  slug: postman-currencylayer-rates-api
- collection_type: postman
  name: Currencylayer Change Symbols API
  slug: postman-currencylayer-symbols-api
- collection_type: postman
  name: Currencylayer Change Time Frame API
  slug: postman-currencylayer-time-frame-api
- collection_type: open
  name: Currencylayer Change API
  slug: open-currencylayer-change-api
- collection_type: open
  name: Currencylayer Change Conversion API
  slug: open-currencylayer-conversion-api
- collection_type: open
  name: Currencylayer Change Rates API
  slug: open-currencylayer-rates-api
- collection_type: open
  name: Currencylayer Change Symbols API
  slug: open-currencylayer-symbols-api
- collection_type: open
  name: Currencylayer Change Time Frame API
  slug: open-currencylayer-time-frame-api
- collection_type: open
  name: Currencylayer API
  slug: open-currencylayer
common:
- group: other
  href: https://artifacts.apis.io/currencylayer/capabilities/currencylayer-capability-edges.yml
  title: Currencylayer Business Capability Map
  type: CapabilityMap
  url: capabilities/currencylayer-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/currencylayer-API/issues
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/currencylayer/overview
- group: agent
  href: https://artifacts.apis.io/currencylayer/agentic-access/currencylayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currencylayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/currencylayer/security/currencylayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currencylayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/currencylayer/authentication/currencylayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currencylayer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://currencylayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/currencylayer/docs/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://apilayer.com/marketplace/currency_data-api
- group: commercial
  title: ''
  type: Pricing
  url: https://currencylayer.com/product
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
  url: https://currencylayer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://currencylayer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://currencylayer.com/contact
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
  url: https://github.com/apilayer/currencylayer-API
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/currencylayer/rules/currencylayer-rules.yml
  title: ''
  type: SpectralRules
  url: rules/currencylayer-rules.yml
- group: design
  href: https://artifacts.apis.io/currencylayer/vocabulary/currencylayer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currencylayer-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/currencylayer/plans/currencylayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/currencylayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/currencylayer/rate-limits/currencylayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currencylayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/currencylayer/finops/currencylayer-finops.yml
  title: ''
  type: FinOps
  url: finops/currencylayer-finops.yml
- group: build
  title: APILayer MCP Server Pattern (currencylayer example)
  type: Tools
  url: https://blog.apilayer.com/how-to-turn-any-rest-api-into-an-mcp-server-for-claude-complete-2026-pillar-guide/
- group: other
  href: https://artifacts.apis.io/currencylayer/privacy/currencylayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/currencylayer-privacy-policy.yml
created: '2026-05-28'
description: Currencylayer is a real-time and historical foreign exchange rate JSON API delivering bank-grade exchange rate data for 168 world currencies and precious metals, sourced from 15+ commercial-grade providers. The service is delivered through the APILayer marketplace under a freemium subscription model with refresh cadence ranging from hourly on Free up to 60 seconds on Enterprise tiers.
examples:
- key_count: 2
  name: Currencylayer Convertcurrency Example
  slug: currencylayer-convertcurrency-example
- key_count: 2
  name: Currencylayer Getchange Example
  slug: currencylayer-getchange-example
- key_count: 2
  name: Currencylayer Gethistorical Example
  slug: currencylayer-gethistorical-example
- key_count: 2
  name: Currencylayer Getlive Example
  slug: currencylayer-getlive-example
- key_count: 2
  name: Currencylayer Gettimeframe Example
  slug: currencylayer-gettimeframe-example
- key_count: 2
  name: Currencylayer Listcurrencies Example
  slug: currencylayer-listcurrencies-example
features:
- description: Coverage of fiat currencies plus precious metals, sourced from 15+ commercial-grade providers.
  name: 168 World Currencies
- description: Latest rates with refresh cadence ranging from hourly (Free) to 60 seconds (Enterprise and above).
  name: Real-Time Exchange Rates
- description: End-of-day rates for any day since 1999, available on every plan including Free.
  name: Historical Exchange Rates
- description: On-demand conversion between any two currencies at real-time or historical rates.
  name: Currency Conversion Endpoint
- description: Daily rates between two arbitrary dates (max 365 days) for trend analysis.
  name: Time-Frame Endpoint
- description: Start rate, end rate, absolute change, and percentage change for a chosen window.
  name: Change Endpoint
- description: SSL-secured transport on Basic plan and above; Free is HTTP only.
  name: HTTPS Encryption
- description: Choose any of the 168 codes as the base currency on Basic plan and above.
  name: Source Currency Switching
- description: One APILayer `apikey` works across Currencylayer and other APILayer marketplace APIs.
  name: APILayer Unified Auth
- description: Aggregated from 15+ commercial-grade providers, suitable for finance and treasury workloads.
  name: Bank-Grade Data Sourcing
finops:
- has_sources: true
  method: derived
  name: Currencylayer Finops
  primary_unit: requests
  service_category: ''
  slug: currencylayer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/currencylayer.png
integrations:
- description: Currencylayer is distributed via the APILayer hub; signup, billing, and key management share the marketplace.
  name: APILayer Marketplace
- description: Sister APILayer FX product with overlapping surface; commonly used interchangeably or for redundancy.
  name: Fixer
- description: Cryptocurrency exchange rate API on the same APILayer platform.
  name: Coinlayer
- description: Competing FX API that consumers benchmark Currencylayer against.
  name: Open Exchange Rates
- description: Free/community FX alternatives often evaluated alongside Currencylayer.
  name: Frankfurter / ExchangeRate.host
- description: Server- and browser-side libraries paired with Currencylayer for conversion math.
  name: Money / money.js
json_schemas:
- name: Currencylayer Change Response
  property_count: 8
  slug: currencylayer-change
- name: Currencylayer Convert Response
  property_count: 8
  slug: currencylayer-convert
- name: Currencylayer Currencies Response
  property_count: 4
  slug: currencylayer-currencies
- name: Currencylayer Error Response
  property_count: 2
  slug: currencylayer-error
- name: Currencylayer Quotes Response
  property_count: 8
  slug: currencylayer-quotes
- name: Currencylayer Time-Frame Response
  property_count: 8
  slug: currencylayer-timeframe
json_structures:
- name: Currencylayer Change Structure
  property_count: 6
  slug: currencylayer-change-structure
- name: Currencylayer Convert Structure
  property_count: 6
  slug: currencylayer-convert-structure
- name: Currencylayer Currencies Structure
  property_count: 2
  slug: currencylayer-currencies-structure
- name: Currencylayer Quotes Structure
  property_count: 6
  slug: currencylayer-quotes-structure
- name: Currencylayer Timeframe Structure
  property_count: 6
  slug: currencylayer-timeframe-structure
jsonld:
- class_count: 8
  name: Currencylayer Context
  property_count: 21
  slug: currencylayer-context
layout: provider
modified: '2026-05-29'
name: Currencylayer
nav: Providers
network: true
overview: 'Currencylayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Change API, Conversion API, Rates API, and 2 more. Tagged areas include Foreign Exchange, Conversion, Historical Rates, Time Frame, and Change Report.


  The Currencylayer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Currencylayer''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 19 more developer resources.'
plans:
- name: Currencylayer Plans Pricing
  plan_count: 8
  slug: currencylayer-plans-pricing
- name: Currencylayer Price Estimates
  plan_count: 0
  slug: currencylayer-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Currencylayer Rate Limits
  slug: currencylayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Currencylayer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: currencylayer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Currencylayer API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 8
  slug: currencylayer-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 56.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 27.3
    contract_quality: 73.1
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 57.3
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/currencylayer/currencylayer-2026-06-20T175338.png
security:
- kind: authentication
  name: Currencylayer Authentication
  slug: currencylayer-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Currencylayer Domain Security
  slug: currencylayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: currencylayer
solutions:
- description: 100 requests/month, hourly refresh, USD base only, HTTP only. Best for prototyping.
  name: Free Plan
- description: 10,000 requests/month at $14.99/mo, HTTPS, source-currency switching, /convert endpoint.
  name: Basic Plan
- description: 100,000 requests/month at $39.99/mo, 10-minute refresh, /convert endpoint.
  name: Professional Plan
- description: 100,000 requests/month at $59.99/mo, 60-second refresh, /timeframe endpoint.
  name: Enterprise Plan
- description: 500,000 requests/month at $99.99/mo, 60-second refresh, /timeframe and /change endpoints.
  name: Enterprise Plus Plan
- description: Volume-based pricing, 60-second refresh, dedicated account team and priority support.
  name: Custom Plan
tags:
- Foreign Exchange
- Conversion
- Historical Rates
- Time Frame
- Change Report
- Precious Metals
- APILayer
- Public APIs
use_cases:
- description: Convert prices into the shopper's local currency at checkout using /convert and /live.
  name: E-Commerce Multi-Currency Pricing
- description: Daily mark-to-market of multi-currency balances using /timeframe and /change.
  name: Treasury and Cash Reporting
- description: Power in-app FX widgets, traveler wallets, and remittance quotes with /live.
  name: Travel and Fintech Apps
- description: Look up the official end-of-day rate for any historical transaction with /historical.
  name: Accounting and Ledger Reconciliation
- description: Pull windowed rate history with /timeframe to feed quant or BI models.
  name: Backtesting and Analytics
- description: Reference an immutable end-of-day rate when auditing cross-border payments.
  name: Compliance and Audit Trails
- description: Expose live and historical rates to LLM agents via APILayer's MCP server pattern.
  name: AI Agents and MCP Tools
website: https://currencylayer.com
---
