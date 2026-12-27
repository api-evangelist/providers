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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Metals-API Agentic Access
  operation_count: 9
  slug: metals-api-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://metals-api.com/api
  baseurl_source: declared
  description: Time series, fluctuation, and OHLC analytics.
  name: Metals-API Analytics API
  slug: metals-api-analytics-api
- baseURL: https://metals-api.com/api
  baseurl_source: declared
  description: Currency and metal conversion endpoints.
  name: Metals-API Conversion API
  slug: metals-api-conversion-api
- baseURL: https://metals-api.com/api
  baseurl_source: declared
  description: Real-time and historical precious metals rates.
  name: Metals-API Rates API
  slug: metals-api-rates-api
- baseURL: https://metals-api.com/api
  baseurl_source: declared
  description: Symbols and reference data.
  name: Metals-API Reference API
  slug: metals-api-reference-api
artifact_total: 16
collections:
- collection_type: open
  name: Metals Analytics API
  slug: open-metals-api-analytics-api
- collection_type: open
  name: Metals Analytics Conversion API
  slug: open-metals-api-conversion-api
- collection_type: open
  name: Metals Analytics Rates API
  slug: open-metals-api-rates-api
- collection_type: open
  name: Metals Analytics Reference API
  slug: open-metals-api-reference-api
- collection_type: open
  name: Metals-API
  slug: open-metals-api
common:
- group: commercial
  href: https://artifacts.apis.io/metals-api/plans/metals-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metals-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metals-api/rate-limits/metals-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metals-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metals-api/finops/metals-api-finops.yml
  title: ''
  type: FinOps
  url: finops/metals-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://metals-api.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.metals-api.com/
- group: agent
  href: https://artifacts.apis.io/metals-api/agentic-access/metals-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metals-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metals-api/security/metals-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metals-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metals-api/authentication/metals-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metals-api-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zyla-labs
- group: start
  title: ''
  type: Portal
  url: https://metals-api.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://metals-api.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://metals-api.com/signup
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.metals-api.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://metals-api.com/.well-known/agent-skills/index.json
created: '2025-03-01'
description: Metals-API provides a free, simple, and lightweight JSON API for current and historical precious metals rates and currency conversion. It supports real-time and historical data for gold, silver, platinum, palladium, and other metals in 170 world currencies.
finops:
- has_sources: false
  method: generated
  name: Metals-API Finops
  primary_unit: request
  service_category: API
  slug: metals-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metals-api.png
layout: provider
modified: '2026-10-06'
name: Metals-API
nav: Providers
network: true
overview: 'Metals-API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Conversion API, Rates API, and 1 more. Tagged areas include Currency, Financial Data, Gold, Precious Metals, and Silver.


  The Metals-API catalog on APIs.io includes 1 Spectral governance ruleset.


  Metals-API''s developer surface includes engineering blog, authentication, developer portal, pricing, signup flow, and 9 more developer resources.'
plans:
- name: Metals-API Plans Pricing
  plan_count: 3
  slug: metals-api-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Metals-API Rate Limits
  slug: metals-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Metals-API API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: metals-api-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 38.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/metals-api/metals-api-2026-06-20T185245.png
security:
- kind: authentication
  name: Metals-API Authentication
  slug: metals-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Metals-API Domain Security
  slug: metals-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: metals-api
tags:
- Currency
- Financial Data
- Gold
- Precious Metals
- Silver
website: https://www.metals-api.com/
---
