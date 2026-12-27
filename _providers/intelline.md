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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/intelline/llms/intelline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intelline-llms.txt
- group: agent
  href: https://artifacts.apis.io/intelline/well-known/intelline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intelline-well-known.yml
- group: other
  href: https://artifacts.apis.io/intelline/hosts/intelline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intelline-hosts.yml
- group: other
  href: https://artifacts.apis.io/intelline/vendors/intelline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intelline-vendors.yml
- group: auth
  href: https://artifacts.apis.io/intelline/security/intelline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.intelline.ca/
coverage:
  checked: '2026-12-17'
  detail: Intelline's website provides no public API documentation or developer program.
  evidence:
  - status: 200
    url: https://www.intelline.ca/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Intelline provides modular, fuel‑agnostic power generation solutions as an Energy‑as‑a‑Service platform. Their patented CAVIE technology delivers high‑efficiency, low‑emission generators for industrial, marine, defense, and remote‑site applications. Customers receive fixed‑price contracts, full installation, maintenance, and fuel management, enabling predictable energy costs and rapid scaling from kilowatts to megawatts. Intelline’s services aim to simplify energy procurement and support sustainable operations across diverse sectors.
layout: provider
modified: '2026-12-17'
name: Intelline
nav: Providers
network: true
overview: Intelline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Power Generation, Fuel‑Agnostic, Industrial, and Sustainable.
random_paper: 4
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 8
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
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Intelline Domain Security
  slug: intelline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intelline
tags:
- Energy
- Power Generation
- Fuel‑Agnostic
- Industrial
- Sustainable
website: https://www.intelline.ca/
---
