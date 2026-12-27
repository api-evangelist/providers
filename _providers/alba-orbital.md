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
api_count: 1
apis:
- description: API documentation for Alba Orbital services such as Unicorn-2 platform, NightLights imagery, and launch ordering.
  name: Alba Orbital API
  slug: alba-orbital-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/alba-orbital/hosts/alba-orbital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alba-orbital-hosts.yml
- group: other
  href: https://artifacts.apis.io/alba-orbital/vendors/alba-orbital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alba-orbital-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.albaorbital.com/news
- group: auth
  href: https://artifacts.apis.io/alba-orbital/security/alba-orbital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alba-orbital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.albaorbital.com
coverage:
  checked: '2026-12-09'
  detail: The provider's website serves only a JavaScript shell and no machine‑readable API specifications were found.
  evidence:
  - status: 200
    url: https://www.albaorbital.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Alba Orbital builds PocketQube spacecraft, offering inexpensive satellites with impressive performance for a range of missions. The company provides end‑to‑end solutions from design and manufacturing to launch integration, targeting education, research, and commercial customers seeking low‑cost space access. Their platform enables rapid development and deployment of small satellite payloads, fostering innovation in Earth observation, communications, and scientific experiments.
image: http://static1.squarespace.com/static/53d7dcdce4b07a1cdbbc08a4/t/5979b966e3df28e4239e826b/1501149549942/albaorbital_col_wh.png?format=1500w
layout: provider
modified: '2026-12-08'
name: Alba Orbital
nav: Providers
network: true
overview: Alba Orbital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pocket Qube, Satellite Launch, Pico‑satellite Platform, Ground Station, and Test Services.
random_paper: 34
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alba Orbital Domain Security
  slug: alba-orbital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alba-orbital
tags:
- Pocket Qube
- Satellite Launch
- Pico‑satellite Platform
- Ground Station
- Test Services
website: https://www.albaorbital.com
---
