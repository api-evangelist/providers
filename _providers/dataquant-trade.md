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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DataQuant Agentic Access
  operation_count: 11
  slug: dataquant-trade-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: Daily OHLCV, single or batched, with optional price adjustment
  name: DataQuant Candles API
  slug: dataquant-trade-candles-api
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: Symbol lookup and listings
  name: DataQuant Instruments API
  slug: dataquant-trade-instruments-api
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: China and overseas macroeconomic time series
  name: DataQuant Macro API
  slug: dataquant-trade-macro-api
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: Plan and usage for the current key
  name: DataQuant Quota API
  slug: dataquant-trade-quota-api
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: Numeric range filters over the latest snapshot, with sorting and paging
  name: DataQuant Screening API
  slug: dataquant-trade-screening-api
- baseURL: https://api.dataquant.trade
  baseurl_source: declared
  description: 'Latest snapshot per symbol: valuation, market cap, turnover, momentum, moving-average position'
  name: DataQuant Snapshots API
  slug: dataquant-trade-snapshots-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/dataquant-trade/capabilities/dataquant-trade-capability-edges.yml
  title: DataQuant Business Capability Map
  type: CapabilityMap
  url: capabilities/dataquant-trade-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dataquant-trade/agentic-access/dataquant-trade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dataquant-trade-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dataquant-trade/plans/dataquant-trade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dataquant-trade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dataquant-trade/rules/dataquant-trade-rules.yml
  title: ''
  type: Spectral
  url: rules/dataquant-trade-rules.yml
- group: design
  href: https://artifacts.apis.io/dataquant-trade/json-ld/dataquant-trade-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dataquant-trade-context.jsonld
- group: design
  href: https://artifacts.apis.io/dataquant-trade/vocabulary/dataquant-trade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataquant-trade-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dataquant-trade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dataquant-trade/data-model/dataquant-trade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dataquant-trade-data-model.yml
- group: design
  href: https://artifacts.apis.io/dataquant-trade/errors/dataquant-trade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dataquant-trade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dataquant-trade/conformance/dataquant-trade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataquant-trade-conformance.yml
- group: other
  href: https://artifacts.apis.io/dataquant-trade/hosts/dataquant-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataquant-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataquant-trade/vendors/dataquant-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataquant-trade-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dataquant-trade/authentication/dataquant-trade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataquant-trade-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dataquant-trade/security/dataquant-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataquant-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://app.dataquant.trade
- group: docs
  title: ''
  type: Documentation
  url: https://app.dataquant.trade/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://app.dataquant.trade/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.dataquant.trade/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.dataquant.trade/privacy
- group: operate
  title: ''
  type: Support
  url: https://app.dataquant.trade/contact
created: '2026-12-08'
description: DataQuant provides a financial data API for quantitative research, covering A‑shares, Hong Kong and US equities, indices, ETFs, cryptocurrencies, and macroeconomic data. The platform offers over 6,000 symbols and 20 million historical K‑line records, with daily automatic synchronization. Users can register and start accessing the API immediately, with free tier limits of 5,000 rows per day and paid plans for higher usage.
json_schemas:
- name: CandleResponse
  property_count: 7
  slug: dataquant-trade-candle-response
- name: MacroGlobalIndicatorList
  property_count: 2
  slug: dataquant-trade-macro-global-indicator-list
- name: MacroGlobalResponse
  property_count: 6
  slug: dataquant-trade-macro-global-response
- name: MacroResponse
  property_count: 5
  slug: dataquant-trade-macro-response
- name: ScreenResponse
  property_count: 9
  slug: dataquant-trade-screen-response
- name: SnapshotBatchResponse
  property_count: 4
  slug: dataquant-trade-snapshot-batch-response
jsonld:
- class_count: 15
  name: Dataquant Trade Context
  property_count: 46
  slug: dataquant-trade-context
layout: provider
modified: '2026-12-08'
name: DataQuant
nav: Providers
network: true
overview: 'DataQuant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Candles API, Instruments API, Macro API, and 3 more. Tagged areas include Company, Financial Data, Market Data, and Quantitative Research.


  The DataQuant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataQuant''s developer surface includes authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: DataQuant Plans Pricing
  plan_count: 3
  slug: dataquant-trade-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: DataQuant API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: dataquant-trade-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 43.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 31.9
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: DataQuant Authentication
  slug: dataquant-trade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DataQuant Domain Security
  slug: dataquant-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dataquant-trade
tags:
- Company
- Financial Data
- Market Data
- Quantitative Research
website: https://app.dataquant.trade
---
