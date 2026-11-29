---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stooq Agentic Access
  operation_count: 1
  slug: stooq-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://stooq.com/q/d/l/
  baseurl_source: declared
  description: The Q API from Stooq — 1 operation(s) for q.
  name: Stooq Q API
  slug: stooq-q-api
artifact_total: 13
collections:
- collection_type: open
  name: Stooq Historical Data Q API
  slug: open-stooq-q-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.stooq.com/
- group: agent
  href: https://artifacts.apis.io/stooq/agentic-access/stooq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stooq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stooq/security/stooq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stooq-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://stooq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stooq.com/db/h/
- group: other
  title: ''
  type: BulkData
  url: https://stooq.com/db/h/
- group: commercial
  href: https://artifacts.apis.io/stooq/plans/stooq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stooq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stooq/rate-limits/stooq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stooq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stooq/finops/stooq-finops.yml
  title: ''
  type: FinOps
  url: finops/stooq-finops.yml
created: '2026-06-13'
description: Stooq is a Poland-based financial data platform offering free access to historical and current market data for global equities, indices, currencies, cryptocurrencies, commodities, bonds, and economic indicators. Data is delivered as CSV via a simple REST-style URL interface at https://stooq.com/q/d/l/ using query parameters for ticker symbol, date range, and interval. As of early 2026 an API key (obtained via CAPTCHA on the site) is required. A known daily request quota applies; exceeding it returns an "Exceeded the daily hits limit" message. Bulk point-in-time snapshots of the full database (12,000+ securities) are also available as ZIP-compressed CSVs from https://stooq.com/db/h/.
examples:
- key_count: 4
  name: Stooq Apple Daily Ohlcv Example
  slug: stooq-apple-daily-ohlcv-example
- key_count: 4
  name: Stooq Bitcoin Weekly Ohlcv Example
  slug: stooq-bitcoin-weekly-ohlcv-example
- key_count: 4
  name: Stooq Quota Exceeded Example
  slug: stooq-quota-exceeded-example
finops:
- has_sources: true
  method: generated
  name: Stooq Finops
  primary_unit: ''
  service_category: Fintech
  slug: stooq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stooq.png
json_schemas:
- name: Stooq OHLCV Record
  property_count: 6
  slug: stooq-ohlcv-record
- name: Stooq Historical Data API Query Parameters
  property_count: 5
  slug: stooq-query-parameters
layout: provider
modified: '2026-06-13'
name: Stooq
nav: Providers
network: true
overview: 'Stooq publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Q API. Tagged areas include Fintech, Market Data, Stocks, Indices, and Currency.


  The Stooq catalog on APIs.io includes 1 Spectral governance ruleset.


  Stooq''s developer surface includes developer portal, documentation, and 7 more developer resources.'
plans:
- name: Stooq Plans Pricing
  plan_count: 1
  slug: stooq-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Stooq Rate Limits
  slug: stooq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stooq — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stooq-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 30.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.73
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 62.3
    developer_ergonomics: 19.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/stooq/stooq-2026-06-20T194600.png
security:
- kind: domain-security
  name: Stooq Domain Security
  slug: stooq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stooq
tags:
- Fintech
- Market Data
- Stocks
- Indices
- Currency
- Cryptocurrency
- Commodities
- Historical Data
- Free
website: https://www.stooq.com/
---
