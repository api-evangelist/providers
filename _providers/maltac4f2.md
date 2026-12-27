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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maltainc.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://maltainc.com/news/
- group: other
  href: https://artifacts.apis.io/maltac4f2/hosts/maltac4f2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maltac4f2-hosts.yml
- group: auth
  href: https://artifacts.apis.io/maltac4f2/security/maltac4f2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maltac4f2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maltainc.com
coverage:
  checked: '2026-12-15'
  detail: Provider's website offers no API documentation and all attempted OpenAPI endpoints on api.maltainc.com returned no data.
  evidence:
  - status: 0
    url: https://api.maltainc.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Malta Inc. provides an ultra‑high temperature steam‑based heat pump that delivers 250–550 °C process heat for industrial decarbonization and can serve as the core of a utility‑scale long‑duration energy storage system. The technology is offered to heavy‑industry operators such as iron and steel, refining, chemicals, pulp and paper, food and beverage, and aluminum producers, as well as to utility operators for applications like combined‑cycle gas turbine transition, district heating, and desalination.
image: https://maltainc.com/wp-content/uploads/2025/08/image-shared.jpg
layout: provider
modified: '2026-12-15'
name: Maltac4f2
nav: Providers
network: true
overview: Maltac4f2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Heat Pump, Industrial Process Heat, Energy Storage, Decarbonization, and Utilities.
random_paper: 30
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maltac4f2 Domain Security
  slug: maltac4f2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maltac4f2
tags:
- Heat Pump
- Industrial Process Heat
- Energy Storage
- Decarbonization
- Utilities
- Process Heat
website: https://www.maltainc.com
---
