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
  href: https://artifacts.apis.io/infina/llms/infina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infina-llms.txt
- group: other
  href: https://artifacts.apis.io/infina/hosts/infina-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infina-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.infina.vn/
- group: auth
  href: https://artifacts.apis.io/infina/security/infina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infina.vn
coverage:
  checked: '2026-12-17'
  detail: OpenAPI spec endpoints return 403 Missing Authentication Token, indicating the API is behind authentication.
  evidence:
  - status: 403
    url: https://api.infina.vn/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Infina is a Vietnamese fintech platform offering a smart investment and savings application that enables users to earn daily returns on idle funds. The service provides flexible, competitive yields with the ability to withdraw anytime, targeting Vietnamese citizens aged 18 and over. It positions itself as an alternative to traditional savings accounts, emphasizing higher returns, safety, and convenience through a mobile-friendly web interface.
layout: provider
modified: '2026-12-17'
name: Infina
nav: Providers
network: true
overview: 'Infina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investment, Savings, Vietnam, and Financial Services.


  Infina''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.6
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
  name: Infina Domain Security
  slug: infina-domain-security
  summary_line: TLSv1.2 · DMARC
slug: infina
tags:
- Fintech
- Investment
- Savings
- Vietnam
- Financial Services
website: https://infina.vn
---
