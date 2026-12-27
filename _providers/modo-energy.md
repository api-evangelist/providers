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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Modo Energy Agentic Access
  operation_count: 5
  slug: modo-energy-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Modo Energy's API is designed for battery operators, owners, and utilities looking to build state-of-the-art energy data systems. RESTful, JSON-encoded, authenticated via x-token header.
  name: Modo Energy
  slug: modo-energy
- baseURL: https://api.modoenergy.com/pub/v1
  baseurl_source: declared
  description: ERCOT (Texas) battery operations
  name: Modo Energy ERCOT API
  slug: modo-energy-ercot-api
- baseURL: https://api.modoenergy.com/pub/v1
  baseurl_source: declared
  description: Great Britain market datasets
  name: Modo Energy GB API
  slug: modo-energy-gb-api
- baseURL: https://api.modoenergy.com/pub/v1
  baseurl_source: declared
  description: Australian National Electricity Market
  name: Modo Energy NEM API
  slug: modo-energy-nem-api
artifact_total: 15
collections:
- collection_type: open
  name: Modo Energy ERCOT API
  slug: open-modo-energy-ercot-api
- collection_type: open
  name: Modo Energy ERCOT GB API
  slug: open-modo-energy-gb-api
- collection_type: open
  name: Modo Energy ERCOT NEM API
  slug: open-modo-energy-nem-api
- collection_type: open
  name: Modo Energy API
  slug: open-modo-energy
common:
- group: commercial
  href: https://artifacts.apis.io/modo-energy/plans/modo-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modo-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/modo-energy/rate-limits/modo-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modo-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modo-energy/finops/modo-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/modo-energy-finops.yml
- group: company
  title: ''
  type: Website
  url: https://modoenergy.com
- group: agent
  href: https://artifacts.apis.io/modo-energy/agentic-access/modo-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modo-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/modo-energy/security/modo-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modo-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/modo-energy/authentication/modo-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modo-energy-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modo-energy
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.modoenergy.com/llms.txt
created: '2025-05-02'
description: Modo Energy's API is designed for battery operators, owners, and utilities looking to build state-of-the-art energy data systems.
finops:
- has_sources: false
  method: generated
  name: Modo Energy Finops
  primary_unit: request
  service_category: API
  slug: modo-energy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modo-energy.png
layout: provider
modified: '2026-09-16'
name: Modo Energy
nav: Providers
network: true
overview: 'Modo Energy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ERCOT API, GB API, NEM API, and 1 more. Tagged areas include Energy, Battery Storage, Utilities, and Data.


  The Modo Energy catalog on APIs.io includes 1 Spectral governance ruleset.


  Modo Energy''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: Modo Energy Plans Pricing
  plan_count: 3
  slug: modo-energy-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Modo Energy Rate Limits
  slug: modo-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Modo Energy API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: modo-energy-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 13.2
      score: 7.5
      weight: 0.15
    base: 29.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/modo-energy/modo-energy-2026-06-20T185702.png
security:
- kind: authentication
  name: Modo Energy Authentication
  slug: modo-energy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Modo Energy Domain Security
  slug: modo-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modo-energy
tags:
- Energy
- Battery Storage
- Utilities
- Data
website: https://modoenergy.com
---
