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
  href: https://artifacts.apis.io/luxwall/hosts/luxwall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luxwall-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luxwall.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.luxwall.com/resources/news/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.luxwall.com/
- group: auth
  href: https://artifacts.apis.io/luxwall/security/luxwall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luxwall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.luxwall.com
coverage:
  checked: '2026-12-06'
  detail: Luxwall provides insulation products and does not expose a public API.
  evidence:
  - status: 200
    url: https://dev.luxwall.com/
  reason: not-a-software-company
  state: none
created: '2026-12-06'
description: LuxWall provides transparent insulation technology called Enthermal® and Enthermal Plus® that replaces traditional glass with high‑performance insulating profiles. By integrating thin, lightweight thermal panels into existing window frames, LuxWall enables architects, developers, and building owners to achieve R‑18 to R‑23 insulation values without sacrificing aesthetics or natural light. The solution reduces energy consumption, lowers operating costs, and delivers rapid ROI for commercial, residential, and institutional projects, supporting climate‑friendly building upgrades at scale.
image: https://www.luxwall.com/wp-content/uploads/2026/02/LW-block-homepage-energy-efficiency-3-1001x1024.jpg
layout: provider
modified: '2026-12-06'
name: Luxwall
nav: Providers
network: true
overview: 'Luxwall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insulation, Energy Efficiency, Building Technology, and Transparent Glass.


  Luxwall''s developer surface includes documentation and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance: null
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
  name: Luxwall Domain Security
  slug: luxwall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luxwall
tags:
- Company
- Insulation
- Energy Efficiency
- Building Technology
- Transparent Glass
website: https://www.luxwall.com
---
