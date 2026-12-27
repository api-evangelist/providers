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
    agentic_commerce: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/optimatics/well-known/optimatics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optimatics-well-known.yml
- group: other
  href: https://artifacts.apis.io/optimatics/hosts/optimatics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optimatics-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optimatics.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://optimatics.com/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://optimatics.com/category/leadership/
- group: auth
  href: https://artifacts.apis.io/optimatics/security/optimatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optimatics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optimatics.com
coverage:
  checked: '2026-12-17'
  detail: Optimatics provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://optimatics.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Optimatics provides water infrastructure optimization software for utilities and municipalities. Their platform enables smarter planning, reduces operational costs, and improves system performance through advanced analytics and simulation tools. Optimatics serves the water sector with solutions that help manage assets, forecast demand, and optimize resource allocation, supporting sustainable water management initiatives worldwide.
image: https://optimatics.com/wp-content/uploads/2025/12/the-future-of-water-and-wastewat.jpg
layout: provider
modified: '2026-12-17'
name: Optimatics
nav: Providers
network: true
overview: Optimatics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, Infrastructure, Optimization, and Utilities.
random_paper: 5
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 13.2
      score: 11.6
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.64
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optimatics Domain Security
  slug: optimatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optimatics
tags:
- Company
- Water
- Infrastructure
- Optimization
- Utilities
website: https://optimatics.com
---
