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
  href: https://artifacts.apis.io/nanograf-corporation/hosts/nanograf-corporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanograf-corporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanograf-corporation/vendors/nanograf-corporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanograf-corporation-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nanograf.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nanograf.com/team
- group: auth
  href: https://artifacts.apis.io/nanograf-corporation/security/nanograf-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanograf-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nanograf.com
coverage:
  checked: '2026-12-16'
  detail: NanoGraf provides battery materials and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.nanograf.com
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: NanoGraf leads in high‑energy anode solutions for lithium‑ion batteries, enhancing electric‑vehicle range, charging speed, and longevity. The company provides advanced battery technology, research, and engineering services to automotive and energy‑storage markets, aiming to improve performance and sustainability of next‑generation power systems.
image: http://static1.squarespace.com/static/5e626ac85e19856752c2051f/t/6602ea6c9c5cdb738e22b427/1711467116922/NG+Corporation+Logo+1+%28purple%29%404x.png?format=1500w
layout: provider
modified: '2026-12-16'
name: NanoGraf Corporation
nav: Providers
network: true
overview: NanoGraf Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Energy, Automotive, and Materials.
random_paper: 9
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 13.2
      score: 3.5
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NanoGraf Corporation Domain Security
  slug: nanograf-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nanograf-corporation
tags:
- Company
- Battery
- Energy
- Automotive
- Materials
website: https://www.nanograf.com
---
