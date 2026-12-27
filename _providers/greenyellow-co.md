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
  href: https://artifacts.apis.io/greenyellow-co/hosts/greenyellow-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenyellow-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenyellow.co.th/terms-and-conditions/
- group: company
  title: ''
  type: Newsroom
  url: https://www.greenyellow.co.th/news/greenyellow-supports-dana-and-suppliers-charity-golf-2024/
- group: company
  title: ''
  type: Blog
  url: https://www.greenyellow.co.th/blog/
- group: auth
  href: https://artifacts.apis.io/greenyellow-co/security/greenyellow-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenyellow-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greenyellow.co.th
coverage:
  checked: '2026-12-13'
  detail: Greenyellow Co provides solar energy services and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.greenyellow.co.th/
  reason: not-a-software-company
  state: none
created: '2026-12-13'
description: Greenyellow Co, operating as GreenYellow Thailand, provides solar power purchase agreements (PPA) and renewable energy solutions across Thailand. The company invests, installs, and maintains solar projects for partners, offering free installation and management services. It focuses on clean energy generation, supporting Thailand’s transition to sustainable power sources through innovative solar technologies and financing models.
image: https://www.greenyellow.co.th/wp-content/uploads/2025/03/GreenYellow-Solar-Energy-PPA-Provider-In-Thailand-Solar-Rooftop.png
layout: provider
modified: '2026-12-13'
name: Greenyellow Co
nav: Providers
network: true
overview: 'Greenyellow Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Solar, Thailand, and Renewables.


  Greenyellow Co''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 13.2
      score: 4.3
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 6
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Greenyellow Co Domain Security
  slug: greenyellow-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greenyellow-co
tags:
- Company
- Energy
- Solar
- Thailand
- Renewables
website: https://greenyellow.co.th
---
