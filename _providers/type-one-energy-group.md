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
  href: https://artifacts.apis.io/type-one-energy-group/hosts/type-one-energy-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/type-one-energy-group-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typeoneenergy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://typeoneenergy.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://typeoneenergy.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/type-one-energy-group/security/type-one-energy-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/type-one-energy-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typeoneenergy.com
coverage:
  checked: '2026-12-14'
  detail: No public API contracts were discovered despite probing the documented API host.
  evidence:
  - status: 0
    url: https://api.typeoneenergy.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Type One Energy Group is a pioneering clean‑energy company developing safe, affordable fusion power for a sustainable future. Their mission is to bring the power of the stars to Earth, delivering clean, reliable electricity while reducing carbon emissions and advancing scientific innovation. The company focuses on advanced stellarator technology, strategic partnerships, and transparent operations to accelerate the commercialization of fusion energy worldwide.
image: https://typeoneenergy.com/wp-content/uploads/2026/12/Stellarator_Render_Update_16x9_fusion-reaction-view-2b.jpg
layout: provider
modified: '2026-12-14'
name: Type One Energy Group
nav: Providers
network: true
overview: 'Type One Energy Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Fusion, Cleantech, and Renewables.


  Type One Energy Group''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 13.2
      score: 5.5
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.01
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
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
  name: Type One Energy Group Domain Security
  slug: type-one-energy-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: type-one-energy-group
tags:
- Company
- Energy
- Fusion
- Cleantech
- Renewables
website: https://typeoneenergy.com
---
