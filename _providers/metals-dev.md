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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Metals.Dev Agentic Access
  operation_count: 6
  slug: metals-dev-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.metals.dev/v1
  baseurl_source: declared
  description: Usage and quota information.
  name: Metals.Dev Account API
  slug: metals-dev-account-api
- baseURL: https://api.metals.dev/v1
  baseurl_source: declared
  description: Authority pricing from LBMA, LME, MCX, and IBJA.
  name: Metals.Dev Authority API
  slug: metals-dev-authority-api
- baseURL: https://api.metals.dev/v1
  baseurl_source: declared
  description: Currency rates and conversions.
  name: Metals.Dev Currency API
  slug: metals-dev-currency-api
- baseURL: https://api.metals.dev/v1
  baseurl_source: declared
  description: Latest and historical metal and currency rates.
  name: Metals.Dev Rates API
  slug: metals-dev-rates-api
- baseURL: https://api.metals.dev/v1
  baseurl_source: declared
  description: Spot pricing for individual metals.
  name: Metals.Dev Spot Prices API
  slug: metals-dev-spot-prices-api
artifact_total: 18
collections:
- collection_type: open
  name: Metals.Dev Account API
  slug: open-metals-dev-account-api
- collection_type: open
  name: Metals.Dev Account Authority API
  slug: open-metals-dev-authority-api
- collection_type: open
  name: Metals.Dev Account Currency API
  slug: open-metals-dev-currency-api
- collection_type: open
  name: Metals.Dev Account Rates API
  slug: open-metals-dev-rates-api
- collection_type: open
  name: Metals.Dev Account Spot Prices API
  slug: open-metals-dev-spot-prices-api
- collection_type: open
  name: Metals.Dev API
  slug: open-metals-dev
common:
- group: commercial
  href: https://artifacts.apis.io/metals-dev/plans/metals-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metals-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metals-dev/rate-limits/metals-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metals-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metals-dev/finops/metals-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/metals-dev-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.metals.dev/
- group: agent
  href: https://artifacts.apis.io/metals-dev/agentic-access/metals-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metals-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metals-dev/security/metals-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metals-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metals-dev/authentication/metals-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metals-dev-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetalsDev
- group: start
  title: ''
  type: Portal
  url: https://metals.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://metals.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://metals.dev/status
- group: start
  title: ''
  type: Signup
  url: https://metals.dev/sign-up
created: '2025-03-01'
description: Metals.Dev provides a developer-friendly JSON API for spot prices of precious metals, industrial metals, and currency conversion rates. It offers real-time prices from leading authorities including LBMA, LME, MCX, and IBJA, plus 5+ years of historical data.
finops:
- has_sources: false
  method: generated
  name: Metals.Dev Finops
  primary_unit: request
  service_category: API
  slug: metals-dev-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metals-dev.png
layout: provider
modified: '2026-05-19'
name: Metals.Dev
nav: Providers
network: true
overview: 'Metals.Dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Authority API, Currency API, and 2 more. Tagged areas include Financial Data, Gold, Precious Metals, Silver, and Spot Prices.


  The Metals.Dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Metals.Dev''s developer surface includes authentication, developer portal, pricing, signup flow, and 8 more developer resources.'
plans:
- name: Metals.Dev Plans Pricing
  plan_count: 3
  slug: metals-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Metals.Dev Rate Limits
  slug: metals-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Metals.Dev API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: metals-dev-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 38.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.03
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 37.0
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
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/metals-dev/metals-dev-2026-06-20T185246.png
security:
- kind: authentication
  name: Metals.Dev Authentication
  slug: metals-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Metals.Dev Domain Security
  slug: metals-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: metals-dev
tags:
- Financial Data
- Gold
- Precious Metals
- Silver
- Spot Prices
website: https://www.metals.dev/
---
