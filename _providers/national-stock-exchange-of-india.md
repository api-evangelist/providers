---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'JSON over HTTPS Web API for the NSE Request-for-Quote (RFQ) platform for corporate bonds and debt securities. Documented in the "RFQ - Protocol for Web API" PDF published on the NSE trading protocols '
  name: NSE RFQ Web API
  slug: nse-rfq-web-api
- description: JSON over HTTPS Web API for CBRICS (Corporate Bond Reporting and Integrated Clearing System), NSE's reporting and settlement platform for corporate bond trades. Documented in the "WEB CBRICS PROTOCOL"
  name: NSE CBRICS Web API
  slug: nse-cbrics-web-api
- description: JSON over HTTPS Web API for the NSE Offer-For-Sale platform, used by members to place, modify, cancel and query OFS orders and to stream market messages. Bearer access-token authentication with a refr
  name: NSE Offer For Sale (OFS) Web API
  slug: nse-offer-for-sale-ofs-web-api
artifact_total: 6
asyncapis:
- description: ''
  name: National Stock Exchange Of India Webhooks
  slug: national-stock-exchange-of-india-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/national-stock-exchange-of-india/security/national-stock-exchange-of-india-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-stock-exchange-of-india-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nseindia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nseindia.com/static/trade/platform-services-neat-trading-system-protocols
- group: docs
  title: ''
  type: APIReference
  url: https://www.nseindia.com/static/trade/platform-services-neat-trading-system-protocols
- group: operate
  title: ''
  type: Support
  url: https://www.nseindia.com/static/list-contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nseindia.com/static/nse-data-and-analytics/data-information-vending
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nseindia.com/static/nse-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nseindia.com/static/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nseindia.com/resources/exchange-communication-circulars
- group: operate
  href: https://artifacts.apis.io/national-stock-exchange-of-india/changelog/national-stock-exchange-of-india-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/national-stock-exchange-of-india-changelog.yml
- group: auth
  href: https://artifacts.apis.io/national-stock-exchange-of-india/authentication/national-stock-exchange-of-india-authentication.yml
  title: ''
  type: Authentication
  url: authentication/national-stock-exchange-of-india-authentication.yml
- group: design
  href: https://artifacts.apis.io/national-stock-exchange-of-india/conventions/national-stock-exchange-of-india-conventions.yml
  title: ''
  type: Conventions
  url: conventions/national-stock-exchange-of-india-conventions.yml
- group: design
  href: https://artifacts.apis.io/national-stock-exchange-of-india/errors/national-stock-exchange-of-india-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/national-stock-exchange-of-india-problem-types.yml
- group: design
  href: https://artifacts.apis.io/national-stock-exchange-of-india/asyncapi/national-stock-exchange-of-india-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/national-stock-exchange-of-india-webhooks.yml
- group: start
  href: https://artifacts.apis.io/national-stock-exchange-of-india/sandbox/national-stock-exchange-of-india-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/national-stock-exchange-of-india-sandbox.yml
- group: design
  href: https://artifacts.apis.io/national-stock-exchange-of-india/lifecycle/national-stock-exchange-of-india-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/national-stock-exchange-of-india-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/national-stock-exchange-of-india/conformance/national-stock-exchange-of-india-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-stock-exchange-of-india-conformance.yml
- group: build
  href: https://artifacts.apis.io/national-stock-exchange-of-india/packages/national-stock-exchange-of-india-packages.yml
  title: ''
  type: Packages
  url: packages/national-stock-exchange-of-india-packages.yml
- group: agent
  href: https://artifacts.apis.io/national-stock-exchange-of-india/llms/national-stock-exchange-of-india-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/national-stock-exchange-of-india-llms.txt
- group: commercial
  href: https://artifacts.apis.io/national-stock-exchange-of-india/terms/national-stock-exchange-of-india-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/national-stock-exchange-of-india-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/national-stock-exchange-of-india/privacy/national-stock-exchange-of-india-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/national-stock-exchange-of-india-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/national-stock-exchange-of-india/eligibility/national-stock-exchange-of-india-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/national-stock-exchange-of-india-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/national-stock-exchange-of-india/ai-preferences/national-stock-exchange-of-india-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/national-stock-exchange-of-india-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/national-stock-exchange-of-india/data-license/national-stock-exchange-of-india-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/national-stock-exchange-of-india-data-license.yml
created: '2026-08-04'
description: 'National Stock Exchange of India Ltd (NSE) is India''s largest stock exchange, operating the Capital Market, Futures & Options, Currency Derivatives, Commodity Derivatives, Debt and Electronic Gold Receipts segments, together with NSE Clearing, NSE Indices and NSE Data & Analytics Ltd (formerly DotEx International). NSE exposes its trading and post-trade systems to members and empanelled vendors through a published protocol surface rather than a public developer portal: binary Non-NEAT Front-End (NNF) and multicast tick-by-tick (MTBT) trading protocols, a Drop Copy facility, an Extranet API, a FIX 5.0 (SP2) interface for the RFQ platform, and JSON/HTTPS Web APIs for the RFQ, CBRICS bond, e-IPO/ASBA, Offer-For-Sale and MFSS platforms. Every one of those interfaces is documented only as a PDF or ZIP protocol document — NSE publishes no OpenAPI, AsyncAPI, SDK, Postman collection or machine-readable contract of any kind. Market data itself is vended commercially by NSE Data & Analytics
  under a subscription and data-vending agreement.'
image: https://www.nseindia.com/assets/images/NSE_Logo.svg
layout: provider
modified: '2026-08-04'
name: National Stock Exchange of India
nav: Providers
network: true
overview: 'National Stock Exchange of India is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Exchange, Capital Markets, Market Data, and Trading.


  The National Stock Exchange of India catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  National Stock Exchange of India''s developer surface includes documentation, API reference, support, pricing, changelog, authentication, sandbox, and 17 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 20.6
      score: 22.6
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 29.1
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 32.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-stock-exchange-of-india/national-stock-exchange-of-india-2026-08-07T184648.png
security:
- kind: authentication
  name: National Stock Exchange of India Authentication
  slug: national-stock-exchange-of-india-authentication
  summary_line: http/apiKey/mutualTLS · 5 schemes
- kind: domain-security
  name: National Stock Exchange of India Domain Security
  slug: national-stock-exchange-of-india-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-stock-exchange-of-india
tags:
- Company
- Stock Exchange
- Capital Markets
- Market Data
- Trading
- Financial Services
- Securities
- India
- FIX Protocol
- Bonds
website: https://www.nseindia.com/
---
