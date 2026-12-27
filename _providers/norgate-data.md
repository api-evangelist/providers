---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Retrieve daily EOD open/high/low/close, volume, turnover, unadjusted close, dividends and open interest as a Pandas DataFrame or NumPy array. Supports date ranges, record limits, weekly/monthly/quarte
  name: Norgate Data Price and Volume Data
  slug: norgate-data-price-volume-data
- description: Single-value reference and metadata lookups for a security - name, symbol, asset id, domicile, currency, exchange, GICS-style classification at any level, corresponding industry index, base type, list
  name: Norgate Data Security Metadata and Classifications
  slug: norgate-data-security-metadata-classifications
- description: Futures-specific reference data covering around 100 markets across 11 worldwide exchange groups - market and session names/symbols, session contracts, point value, margin and first notice date. Norgat
  name: Norgate Data Futures Metadata
  slug: norgate-data-futures-metadata
- description: Company fundamental lookups - named fundamental fields, financial summary, business summary, shares outstanding and shares float. Availability depends on subscription package. Served from the local ND
  name: Norgate Data Fundamentals
  slug: norgate-data-fundamentals
- description: Enumerate and resolve the security lists in the local database - user and Norgate-maintained watchlists, built-in databases, and their member symbols - plus database and price update timestamps used t
  name: Norgate Data Watchlists and Databases
  slug: norgate-data-watchlists-databases
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/norgate-data/security/norgate-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norgate-data-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/norgatedata
- group: company
  title: ''
  type: Website
  url: https://norgatedata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pypi.org/project/norgatedata/
- group: commercial
  href: https://artifacts.apis.io/norgate-data/plans/norgate-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norgate-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/norgate-data/rate-limits/norgate-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/norgate-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/norgate-data/finops/norgate-data-finops.yml
  title: ''
  type: FinOps
  url: finops/norgate-data-finops.yml
created: '2026-07-11'
description: Norgate Data provides high-quality, survivorship-bias-free end-of-day (EOD) historical market data for US, Australian and Canadian stocks, around 100 worldwide futures markets, and foreign exchange. Data is not delivered as a hosted REST API. Instead, subscribers install the Norgate Data Updater (NDU), a Windows desktop application that downloads and maintains a complete local database and runs a local data service. Programmatic access is through the norgatedata Python package (on PyPI), which talks to that local NDU service and returns price/volume history, corporate actions, index constituent history, security metadata, fundamentals, and watchlists as Pandas DataFrames or NumPy arrays. Norgate also ships plugins for platforms such as Amibroker and is widely used with Python backtesting frameworks (Zipline, Backtrader). This entry honestly models the norgatedata library's logical operations as capability areas; it is a client library over a local service, not a public HTTP/REST
  API.
finops:
- has_sources: true
  method: generated
  name: Norgate Data Finops
  primary_unit: ''
  service_category: Market Data and Financial Data
  slug: norgate-data-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/norgate-data.png
layout: provider
modified: '2026-07-25'
name: Norgate Data
nav: Providers
network: true
overview: 'Norgate Data is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Financial Data, Historical Data, Futures, and Stocks.


  Norgate Data''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: Norgate Data Plans Pricing
  plan_count: 6
  slug: norgate-data-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Norgate Data Rate Limits
  slug: norgate-data-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 10.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/norgate-data/norgate-data-2026-08-07T185515.png
security:
- kind: domain-security
  name: Norgate Data Domain Security
  slug: norgate-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: norgate-data
tags:
- Market Data
- Financial Data
- Historical Data
- Futures
- Stocks
- End of Day
- EOD
- Backtesting
- Survivorship Bias Free
- Python
website: https://norgatedata.com/
---
