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
  href: https://artifacts.apis.io/adiabatic-machines/hosts/adiabatic-machines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adiabatic-machines-hosts.yml
- group: other
  href: https://artifacts.apis.io/adiabatic-machines/vendors/adiabatic-machines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adiabatic-machines-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://adiabaticmachines.com/team/
- group: auth
  href: https://artifacts.apis.io/adiabatic-machines/security/adiabatic-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adiabatic-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adiabaticmachines.com/
coverage:
  checked: '2026-10-24'
  detail: The provider's documentation site is a JavaScript‑rendered Next.js application, preventing machine‑readable extraction of an API contract.
  evidence:
  - status: 200
    url: https://adiabaticmachines.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Adiabatic Machines builds computers for AI that replace conventional semiconductor GPUs with superconducting chips, cutting the power needed for AI inference by 10‑100×. Their technology leverages adiabatic quantum‑computing principles to deliver ultra‑low‑energy, high‑throughput processors for modern artificial‑intelligence workloads, targeting data‑center scale deployments and edge AI applications.
image: https://adiabaticmachines.com/chip-tweezers.jpg
layout: provider
modified: '2026-10-24'
name: Adiabatic Machines
nav: Providers
network: true
overview: Adiabatic Machines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Supercomputing, Quantum Computing, and Low Power.
random_paper: 39
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 13.2
      score: 2.6
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adiabatic-machines/adiabatic-machines-2026-11-03T120255.png
security:
- kind: domain-security
  name: Adiabatic Machines Domain Security
  slug: adiabatic-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adiabatic-machines
tags:
- Company
- Artificial Intelligence
- Supercomputing
- Quantum Computing
- Low Power
website: https://adiabaticmachines.com/
---
