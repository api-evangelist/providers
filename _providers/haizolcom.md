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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/haizolcom/well-known/haizolcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haizolcom-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.haizol.com/news
- group: start
  title: ''
  type: Login
  url: https://www.haizol.com/pst/login
- group: company
  title: ''
  type: Blog
  url: https://www.haizol.com/blog
- group: other
  href: https://artifacts.apis.io/haizolcom/hosts/haizolcom-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/haizolcom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/haizolcom/security/haizolcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haizolcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haizol.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found on discovered API host https://api.haizol.com
  evidence:
  - status: '0'
    url: https://api.haizol.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Haizol operates an online marketplace that connects customers with verified Chinese factories for custom parts manufacturing. Users can upload designs, receive multiple factory quotations within 24 hours, and manage production from inquiry to delivery. The platform offers services including CNC machining, molding, metal fabrication, casting, forging, stamping, prototyping, and assembly for industries such as aerospace, automotive, electronics, industrial equipment, medical devices, and new energy.
image: https://www.haizol.com/favicon.ico
layout: provider
modified: '2026-12-03'
name: Haizolcom
nav: Providers
network: true
overview: 'Haizolcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Custom Manufacturing, Marketplace, CNC Machining, Molding, and Metal Fabrication.


  Haizolcom''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 10.6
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
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haizolcom/haizolcom-2026-12-08T213751.png
security:
- kind: domain-security
  name: Haizolcom Domain Security
  slug: haizolcom-domain-security
  summary_line: TLSv1.3
slug: haizolcom
tags:
- Custom Manufacturing
- Marketplace
- CNC Machining
- Molding
- Metal Fabrication
- Casting
- Prototyping
- Assembly
website: https://www.haizol.com
---
