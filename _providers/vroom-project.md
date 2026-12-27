---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/vroom-project/plans/vroom-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vroom-project-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vroom-project/hosts/vroom-project-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vroom-project-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://verso-optim.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.verso-optim.com/login
- group: other
  title: ''
  type: Leadership
  url: https://verso-optim.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vroom-Project
- group: docs
  title: ''
  type: Documentation
  url: https://docs.verso-optim.com/
- group: auth
  href: https://artifacts.apis.io/vroom-project/security/vroom-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vroom-project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://vroom-project.org/
coverage:
  checked: '2026-11-15'
  detail: No public API documentation or machine‑readable contract is available; the repository only mentions a premium API without exposing endpoints.
  evidence:
  - status: 200
    url: https://github.com/VROOM-Project/vroom
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: VROOM (Vehicle Routing Open-source Optimization Machine) is an open‑source C++20 route optimization engine that solves complex vehicle routing problems (VRP) in milliseconds. It supports TSP, CVRP, VRPTW, MDHVRPTW, and PDPTW, allowing fleet managers to quickly generate optimal routes. The project is maintained by Verso, which also offers a premium hosted API for users preferring a managed solution.
layout: provider
modified: '2026-11-15'
name: VROOM (Vehicle Routing Open-source Optimization Machine)
nav: Providers
network: true
overview: 'VROOM (Vehicle Routing Open-source Optimization Machine) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Routing, Optimization, Open Source, and Logistics.


  VROOM (Vehicle Routing Open-source Optimization Machine)''s developer surface includes pricing, documentation, and 7 more developer resources.'
plans:
- name: VROOM (Vehicle Routing Open-source Optimization Machine) Plans Pricing
  plan_count: 2
  slug: vroom-project-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VROOM (Vehicle Routing Open-source Optimization Machine) Domain Security
  slug: vroom-project-domain-security
  summary_line: no transport/DNS hardening detected
slug: vroom-project
tags:
- Company
- Routing
- Optimization
- Open Source
- Logistics
- Vehicles
website: http://vroom-project.org/
---
