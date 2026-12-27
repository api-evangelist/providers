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
  href: https://artifacts.apis.io/deepctrls/hosts/deepctrls-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepctrls-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepctrls.com/deepctrls_com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://deepctrls.com/deepctrls_com/news
- group: auth
  href: https://artifacts.apis.io/deepctrls/security/deepctrls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepctrls-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepctrls.com
coverage:
  checked: '2026-11-30'
  detail: Website provides no API documentation or machine-readable contracts
  evidence:
  - status: 0
    url: https://api.deepctrls.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Deepctrls (深度智控) provides physical‑AI driven energy optimization solutions for high‑consumption industries such as data centers, manufacturing, and public utilities. Their platform combines AI‑enhanced modeling, real‑time control, and proprietary hardware to reduce energy use, improve efficiency, and lower operational costs across complex HVAC, compression, and power systems.
image: https://www.deepctrls.com/deepctrls_com/images/home/deepctrls-og.png
layout: provider
modified: '2026-11-30'
name: Deepctrls
nav: Providers
network: true
overview: Deepctrls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Artificial Intelligence, Industrial, and Optimization.
random_paper: 6
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deepctrls Domain Security
  slug: deepctrls-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: deepctrls
tags:
- Company
- Energy
- Artificial Intelligence
- Industrial
- Optimization
website: https://deepctrls.com
---
