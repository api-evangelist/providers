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
  href: https://artifacts.apis.io/rangerpower/hosts/rangerpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rangerpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/rangerpower/vendors/rangerpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rangerpower-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://rangerpower.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://rangerpower.com/team/
- group: auth
  href: https://artifacts.apis.io/rangerpower/security/rangerpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rangerpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rangerpower.com
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine‑readable contract was found on rangerpower.com.
  evidence:
  - status: 200
    url: https://rangerpower.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Ranger Power is an energy development company focused on renewable solar and wind projects across the United States. Guided by a seasoned team of developers, environmental, legal, and interconnection experts, the company has spearheaded numerous utility‑scale energy projects and investments, fostering close collaborations with local communities. Their mission is to create sustainable, nature‑friendly energy solutions for future generations, emphasizing community‑focused development and personalized solutions.
image: https://rangerpower.com/wp-content/uploads/2022/06/Ranger-Power-1-scaled-e1655324597641.jpg
layout: provider
modified: '2026-12-14'
name: Rangerpower
nav: Providers
network: true
overview: Rangerpower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Solar, Wind, and Community.
random_paper: 36
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.55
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
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rangerpower Domain Security
  slug: rangerpower-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rangerpower
tags:
- Energy
- Renewables
- Solar
- Wind
- Community
website: https://rangerpower.com
---
