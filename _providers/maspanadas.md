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
- group: agent
  href: https://artifacts.apis.io/maspanadas/llms/maspanadas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maspanadas-llms.txt
- group: other
  href: https://artifacts.apis.io/maspanadas/hosts/maspanadas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maspanadas-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://maspanadas.com/press/
- group: company
  title: ''
  type: Blog
  url: https://maspanadas.com/blog/
- group: auth
  href: https://artifacts.apis.io/maspanadas/security/maspanadas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maspanadas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maspanadas.com/
coverage:
  checked: '2026-12-15'
  detail: MasPanadas is a food company with no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://maspanadas.com/
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: MasPanadas is a Latina‑founded food company that produces artisanal Latin‑style empanadas. Hand‑crimped, frozen fresh, and sold in major US retailers such as Walmart, Whole Foods, Sprouts and regional markets. The brand emphasizes clean ingredients, authentic flavors, and community‑focused values, offering a variety of beef, chicken, cheese and vegetarian options. Founded by Margarita and Andy, MasPanadas aims to bring bold, convenient Latin flavors to families across the United States.
layout: provider
modified: '2026-12-15'
name: MasPanadas
nav: Providers
network: true
overview: 'MasPanadas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Empanadas, Frozen Food, Latin Food, and Food Service.


  MasPanadas'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MasPanadas Domain Security
  slug: maspanadas-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maspanadas
tags:
- Empanadas
- Frozen Food
- Latin Food
- Food Service
website: https://maspanadas.com/
---
