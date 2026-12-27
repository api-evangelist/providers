---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: QUODD Agentic Access
  operation_count: 8
  slug: quodd-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.quodd.com
  baseurl_source: declared
  description: Single-ticker real-time or delayed pricing snapshot (Snap). Returns the current quote and trade fields - last price, bid/ask, volume, and related market data - for one instrument across QUODD's global
  name: QUODD Snap API
  provenance: modeled
  slug: quodd-snap-api
- baseURL: https://api.quodd.com
  baseurl_source: declared
  description: Batch snapshot retrieval for many tickers in a single request, via GET (query list) or POST (ticker array). Returns real-time or delayed pricing for each requested instrument. Documented in QUODD's RE
  name: QUODD Batch Snaps API
  slug: quodd-batch-snaps-api
- baseURL: https://api.quodd.com
  baseurl_source: declared
  description: Real-time or delayed options pricing snapshots for single contracts (Options Snap) and for many contracts at once (Batch Options Snaps, GET and POST). Documented in the QUODD REST API reference.
  name: QUODD Options Snaps API
  slug: quodd-options-snaps-api
- baseURL: https://api.quodd.com
  baseurl_source: declared
  description: Token generation for trial and firm users. Exchanges username and password credentials for an access token that is appended to REST requests as the _token query parameter. Tokens expire after 24 hours
  name: QUODD Authentication Token API
  slug: quodd-authentication-token-api
- description: Ticker and symbol lookup for discovering securities across asset classes and identifiers (Cloud Search). Listed as Beta Access on the QUODD Developer Platform; endpoint paths are modeled.
  name: QUODD Ticker Search API
  slug: quodd-ticker-search-api
- description: End-of-day and historical market data across 80-plus global exchanges - US equities and ETFs from 1994, global markets from 2000 - as OHLCV time series or point-in-time snapshots, with adjusted and un
  name: QUODD Historical Prices API
  provenance: modeled
  slug: quodd-historical-prices-api
- description: Global reference data and security master (Global Master) - intra-day global equity descriptive data, funds, corporate actions, dividends, and fixed income terms and conditions. Described in QUODD pro
  name: QUODD Reference Data & Security Master API
  provenance: modeled
  slug: quodd-reference-data-security-master-api
- description: Company fundamentals, metrics, ratios, and analyst estimates on global securities for fundamental analysis. Described in QUODD product documentation; concrete endpoints are modeled, not published.
  name: QUODD Fundamentals & Estimates API
  provenance: modeled
  slug: quodd-fundamentals-estimates-api
- description: gRPC delivery of pricing snapshots (Snap) and ticker information (Ticker Info) for high-performance, low-overhead integrations. Documented on the QUODD Developer Platform alongside the REST API.
  name: QUODD Snap gRPC API
  slug: quodd-snap-grpc-api
- description: Cloud Streaming pushes changing quote and trade fields continuously rather than requiring repeated REST polling, for live market data in servers, web, and mobile apps. QUODD's own developer platform d
  name: QUODD Cloud Streaming API
  slug: quodd-cloud-streaming-api
artifact_total: 23
collections:
- collection_type: open
  name: QUODD Market Data API (Modeled) Authentication API
  slug: open-quodd-authentication-api
- collection_type: open
  name: QUODD Market Data API (Modeled) Authentication Options API
  slug: open-quodd-options-api
- collection_type: open
  name: QUODD Market Data API (Modeled) Authentication Snapshots API
  slug: open-quodd-snapshots-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.quodd.com/insights/rss.xml
- group: auth
  href: https://artifacts.apis.io/quodd/security/quodd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quodd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quodd/agentic-access/quodd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quodd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quodd/authentication/quodd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quodd-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quodd-financial-information-services
- group: company
  title: ''
  type: Website
  url: https://www.quodd.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.quodd.com
- group: commercial
  href: https://artifacts.apis.io/quodd/plans/quodd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quodd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quodd/rate-limits/quodd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quodd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quodd/finops/quodd-finops.yml
  title: ''
  type: FinOps
  url: finops/quodd-finops.yml
- group: build
  href: https://artifacts.apis.io/quodd/packages/quodd-packages.yml
  title: ''
  type: Packages
  url: packages/quodd-packages.yml
- group: agent
  href: https://artifacts.apis.io/quodd/mcp/quodd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quodd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quodd/llms/quodd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quodd-llms.txt
- group: design
  href: https://artifacts.apis.io/quodd/conformance/quodd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quodd-conformance.yml
- group: design
  href: https://artifacts.apis.io/quodd/errors/quodd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quodd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quodd/lifecycle/quodd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quodd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quodd/conventions/quodd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quodd-conventions.yml
- group: design
  href: https://artifacts.apis.io/quodd/data-model/quodd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quodd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/quodd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.quodd.com
- group: operate
  title: ''
  type: Support
  url: https://www.quodd.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.quodd.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quodd.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quodd.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/quodd/terms/quodd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quodd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quodd/privacy/quodd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quodd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quodd/eligibility/quodd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quodd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/quodd/data-license/quodd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quodd-data-license.yml
created: '2026-07-11'
description: QUODD is a cloud-native market data provider delivering real-time, delayed, historical, end-of-day, and point-in-time pricing, plus reference data, a security master, fundamentals, estimates, corporate actions, ESG, and news across global equities, ETFs, options, fixed income, FX, funds, and indices. The QUODD Developer Platform (developer.quodd.com) exposes market data through REST and gRPC snapshot APIs, token-based authentication, and cloud delivery options - Cloud APIs, Cloud Streaming, Cloud Alerts, Cloud Search, and Cloud Files. QUODD advertises more than 250 billion data points across 150-plus global exchanges. Developer documentation is public, but production access is gated behind trial or firm credentials and enterprise contact-sales agreements; exact REST base URLs and full endpoint paths are not published openly.
finops:
- has_sources: true
  method: generated
  name: QUODD Finops
  primary_unit: ''
  service_category: Market Data and Financial Information
  slug: quodd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quodd.png
layout: provider
modified: '2026-10-06'
name: QUODD
nav: Providers
network: true
overview: 'QUODD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Snap API, Batch Snaps API, Options Snaps API, and 7 more. Tagged areas include Market Data, Real-Time Data, Financial Data, Streaming, and Historical Data.


  The QUODD catalog on APIs.io includes 1 Spectral governance ruleset.


  QUODD''s developer surface includes authentication, documentation, support, engineering blog, and 24 more developer resources.'
plans:
- name: QUODD Plans Pricing
  plan_count: 2
  slug: quodd-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: QUODD Rate Limits
  slug: quodd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: QUODD API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: quodd-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.39
  coverage:
    artifact_dirs: 32
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quodd/quodd-2026-07-22T202600.png
security:
- kind: authentication
  name: QUODD Authentication
  slug: quodd-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: QUODD Domain Security
  slug: quodd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate and get a pricing snapshot
  slug: quodd-authenticate-and-snap
  url: https://artifacts.apis.io/quodd/skills/quodd-authenticate-and-snap.md
- name: Batch snapshots for equities and options
  slug: quodd-batch-snapshots
  url: https://artifacts.apis.io/quodd/skills/quodd-batch-snapshots.md
- name: Stream and query market data over gRPC
  slug: quodd-grpc-market-data
  url: https://artifacts.apis.io/quodd/skills/quodd-grpc-market-data.md
slug: quodd
tags:
- Market Data
- Real-Time Data
- Financial Data
- Streaming
- Historical Data
- Reference Data
- Quotes
- Fintech
website: https://www.quodd.com
---
