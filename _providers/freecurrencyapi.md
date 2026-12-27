---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Free Currency API Agentic Access
  operation_count: 4
  slug: freecurrencyapi-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.freecurrencyapi.com/v1
  baseurl_source: declared
  description: Supported currencies and account status.
  name: Free Currency API Metadata API
  slug: freecurrencyapi-metadata-api
- baseURL: https://api.freecurrencyapi.com/v1
  baseurl_source: declared
  description: Latest and historical exchange rates.
  name: Free Currency API Rates API
  slug: freecurrencyapi-rates-api
artifact_total: 21
collections:
- collection_type: open
  name: Free Currency Currencies API
  slug: open-freecurrencyapi-currencies-api
- collection_type: open
  name: Free Currency Currencies Exchange Rates API
  slug: open-freecurrencyapi-exchange-rates-api
- collection_type: open
  name: Free Currency Currencies Status API
  slug: open-freecurrencyapi-status-api
common:
- group: other
  href: https://artifacts.apis.io/freecurrencyapi/capabilities/freecurrencyapi-capability-edges.yml
  title: Free Currency API Business Capability Map
  type: CapabilityMap
  url: capabilities/freecurrencyapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freecurrencyapi/agentic-access/freecurrencyapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freecurrencyapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freecurrencyapi/security/freecurrencyapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freecurrencyapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freecurrencyapi/authentication/freecurrencyapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freecurrencyapi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://freecurrencyapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://freecurrencyapi.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/everapihq
- group: commercial
  title: ''
  type: Pricing
  url: https://freecurrencyapi.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://api.freecurrencyapi.com/v1/status
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/freecurrencyapi/refs/heads/main/plans/freecurrencyapi-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/freecurrencyapi/refs/heads/main/rate-limits/freecurrencyapi-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/freecurrencyapi/refs/heads/main/finops/freecurrencyapi-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://freecurrencyapi.com/.well-known/agent-skills/index.json
created: '2026-06-13'
description: Free Currency API provides real-time and historical currency exchange rate data for 150+ currencies via a simple REST API. No registration is required for basic usage, making it ideal for hobby and development projects. The API offers daily-updated current exchange rates, historical rates dating back to 1999, and multi-currency support with official SDKs for JavaScript, Python, PHP, Go, Ruby, Rust, C#, and R.
examples:
- key_count: 4
  name: Get Currencies
  slug: get-currencies
- key_count: 4
  name: Get Historical Rates
  slug: get-historical-rates
- key_count: 4
  name: Get Latest Rates
  slug: get-latest-rates
- key_count: 4
  name: Get Status
  slug: get-status
finops:
- has_sources: false
  method: generated
  name: Free Currency API Finops
  primary_unit: ''
  service_category: ''
  slug: freecurrencyapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freecurrencyapi.png
json_schemas:
- name: CurrenciesResponse
  property_count: 1
  slug: currencies-response
- name: ExchangeRatesResponse
  property_count: 1
  slug: exchange-rates-response
- name: HistoricalRatesResponse
  property_count: 1
  slug: historical-rates-response
- name: StatusResponse
  property_count: 1
  slug: status-response
jsonld:
- class_count: 0
  name: Freecurrencyapi Context
  property_count: 0
  slug: freecurrencyapi
layout: provider
modified: '2026-06-13'
name: Free Currency API
nav: Providers
network: true
overview: 'Free Currency API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Metadata API and Rates API. Tagged areas include Currency, Exchange Rates, Finance, Historical Data, and Free.


  The Free Currency API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Free Currency API''s developer surface includes authentication, documentation, pricing, and 10 more developer resources.'
plans:
- name: Free Currency API Plans Pricing
  plan_count: 2
  slug: freecurrencyapi-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Free Currency API Rate Limits
  slug: freecurrencyapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Free Currency API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: freecurrencyapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 68.9
    developer_ergonomics: 27.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/freecurrencyapi/freecurrencyapi-2026-06-20T181521.png
security:
- kind: authentication
  name: Free Currency API Authentication
  slug: freecurrencyapi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Free Currency API Domain Security
  slug: freecurrencyapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freecurrencyapi
tags:
- Currency
- Exchange Rates
- Finance
- Historical Data
- Free
website: https://freecurrencyapi.com/
---
