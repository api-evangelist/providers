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
api_count: 1
apis:
- description: Developer portal for Zeekr's open platform providing APIs for vehicle data and services.
  name: Zeekr Open Platform
  slug: zeekr-open-platform
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zeekrlife-com/hosts/zeekrlife-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeekrlife-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.zeekrlife.com/global/news
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zeekrlife.com/
- group: auth
  href: https://artifacts.apis.io/zeekrlife-com/security/zeekrlife-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeekrlife-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeekrlife.com
coverage:
  checked: '2026-12-15'
  detail: Developer portal pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://developer.zeekrlife.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Zeekr (极氪) is a premium electric vehicle brand under Geely, offering luxury EV models such as the ZEEKR 001, 009, and X. The company focuses on high‑tech, connected mobility experiences, with a brand story, factory tours, dealership network, news, and an app ecosystem. It positions itself as a new‑era luxury tech brand redefining automotive segments with cutting‑edge design, performance, and digital services.
image: https://www.datocms-assets.com/143770/1726303077-group-1739331927.jpg?auto=format&fit=max&w=1200
layout: provider
modified: '2026-12-14'
name: Zeekr
nav: Providers
network: true
overview: 'Zeekr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Luxury, and Technology.


  Zeekr''s developer surface includes documentation and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance: null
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
  name: Zeekr Domain Security
  slug: zeekrlife-com-domain-security
  summary_line: TLSv1.2
slug: zeekrlife-com
tags:
- Company
- Automotive
- Electric Vehicles
- Luxury
- Technology
website: https://zeekrlife.com
---
