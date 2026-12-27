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
  href: https://artifacts.apis.io/coolenergy/hosts/coolenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coolenergy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/coolenergy/security/coolenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coolenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coolenergyinc.com
coverage:
  checked: '2026-10-11'
  detail: OpenAPI spec URLs returned 406 errors, no machine‑readable contract was found.
  evidence:
  - status: 406
    url: https://coolenergyinc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Coolenergy is a Boulder‑based clean‑energy technology company that develops and commercializes the ThermoHeart Engine™, a low‑temperature Stirling‑cycle engine that converts waste heat into electricity. Founded in 2006, the firm targets industrial exhaust, stationary power generation, and pollution control applications, offering solutions that improve energy efficiency and reduce emissions. Coolenergy provides engineering services, licensing, and turnkey installations for customers in the United States and Europe, aiming to accelerate the adoption of sustainable power conversion technologies.
layout: provider
modified: '2026-10-10'
name: Coolenergy
nav: Providers
network: true
overview: Coolenergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Cleantech, Stirling Engine, and Waste Heat.
random_paper: 39
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coolenergy/coolenergy-2026-11-03T125250.png
security:
- kind: domain-security
  name: Coolenergy Domain Security
  slug: coolenergy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coolenergy
tags:
- Company
- Energy
- Cleantech
- Stirling Engine
- Waste Heat
website: https://coolenergyinc.com
---
