---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/apis-point-energy/hosts/apis-point-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apis-point-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/apis-point-energy/vendors/apis-point-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apis-point-energy-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apispoint.energy/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/apis-point-energy/security/apis-point-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apis-point-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apispoint.energy/
- group: other
  href: https://artifacts.apis.io/apis-point-energy/privacy/apis-point-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apis-point-energy-privacy-policy.yml
coverage:
  checked: 2026-09-25
  detail: OpenAPI spec endpoints returned empty responses (0 bytes) with HTTP 200.
  evidence:
  - status: 200
    url: https://api.apispoint.energy/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Apis Point Energy is a physical commodity trading house specializing in distillate in the Northeast United States. It provides risk management solutions, hedging products priced off local terminal prices, and over‑the‑counter swaps and options on a principal‑to‑principal basis. The company serves fuel providers across the country, offering locally‑protected fuel contracts and focusing on Northeast Distillate markets.
layout: provider
modified: '2026-09-25'
name: Apis Point Energy
nav: Providers
network: true
overview: Apis Point Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Trading, Distillate, and Risk Management.
random_paper: 3
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apis-point-energy/apis-point-energy-2026-10-11T095935.png
security:
- kind: domain-security
  name: Apis Point Energy Domain Security
  slug: apis-point-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apis-point-energy
tags:
- Company
- Energy
- Trading
- Distillate
- Risk Management
website: https://www.apispoint.energy/
---
