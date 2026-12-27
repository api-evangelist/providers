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
  href: https://artifacts.apis.io/ecor-global/hosts/ecor-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecor-global-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecorglobal.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ecorglobal.com/category/press/
- group: company
  title: ''
  type: Blog
  url: https://ecorglobal.com/blog/
- group: auth
  href: https://artifacts.apis.io/ecor-global/security/ecor-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecor-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecorglobal.com/
coverage:
  checked: '2026-12-02'
  detail: The company provides sustainable building materials and does not expose a software API.
  evidence:
  - status: 404
    url: https://ecorglobal.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: ECOR Global transforms agricultural and urban waste fibers into high-performance, sustainable building materials. Their technology upcycles cellulose waste into durable, recyclable panels, reducing deforestation and landfill use. The company operates in the USA and Serbia, offering bio‑based products such as Ecor‑1, Ecor‑Ply and Ecor‑HB, and emphasizes circularity, third‑party certifications, and environmental impact mitigation.
image: https://ecorglobal.com/wp-content/uploads/2026/09/Post-3-Proof-1.png
layout: provider
modified: '2026-11-30'
name: ECOR Global
nav: Providers
network: true
overview: 'ECOR Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Materials, Circular Economy, and Manufacturing.


  ECOR Global''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 8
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
  previous_composite: 5.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ECOR Global Domain Security
  slug: ecor-global-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ecor-global
tags:
- Company
- Sustainability
- Materials
- Circular Economy
- Manufacturing
website: https://ecorglobal.com/
---
