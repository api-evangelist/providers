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
  href: https://artifacts.apis.io/movement-labs/hosts/movement-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movement-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/movement-labs/vendors/movement-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/movement-labs-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.movementlabs.com/
- group: auth
  href: https://artifacts.apis.io/movement-labs/security/movement-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movement-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.movementlabs.com/
coverage:
  checked: '2026-12-16'
  detail: Developer portal requires login, blocking access to API documentation
  evidence:
  - status: 200
    url: https://portal.movementlabs.com
  reason: auth-required
  state: gated
created: '2026-12-16'
description: Movement Labs is the research and development engine of the pro‑democracy movement. It designs, tests, and scales evidence‑based political innovations to improve voter participation and election outcomes. The organization works with campaigns, NGOs, and civic tech partners to create measurable impact through data‑driven interventions, offering services such as program design, experimental testing, and strategic scaling.
image: https://cdn.prod.website-files.com/695d492a8dbd0f6657ff3865/69a774623d660ce2b0c1cbb3_MovementLabs_OpenGraph.jpg
layout: provider
modified: '2026-12-16'
name: Movement Labs
nav: Providers
network: true
overview: Movement Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Political Innovation, GOTV, Randomized Controlled Trials, and Election Strategy.
random_paper: 18
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Movement Labs Domain Security
  slug: movement-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: movement-labs
tags:
- Political Innovation
- GOTV
- Randomized Controlled Trials
- Election Strategy
website: https://www.movementlabs.com/
---
