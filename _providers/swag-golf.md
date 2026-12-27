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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/swag-golf/llms/swag-golf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swag-golf-llms.txt
- group: agent
  href: https://artifacts.apis.io/swag-golf/well-known/swag-golf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swag-golf-well-known.yml
- group: other
  href: https://artifacts.apis.io/swag-golf/hosts/swag-golf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swag-golf-hosts.yml
- group: other
  href: https://artifacts.apis.io/swag-golf/vendors/swag-golf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swag-golf-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://swag.golf/blogs/news
- group: start
  title: ''
  type: Login
  url: https://swag.golf/account/login
- group: auth
  href: https://artifacts.apis.io/swag-golf/security/swag-golf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swag-golf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swag.golf
coverage:
  checked: '2026-12-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be verified as belonging to Swag Golf.
  evidence:
  - status: 200
    url: https://swag.golf/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Swag Golf is a premium brand offering milled golf putters designed and assembled in the USA, along with limited‑release headcovers, men’s golf clothing, and a range of accessories. The company targets players who appreciate high‑quality, stylish equipment and unique limited‑edition items, delivering a distinctive golf lifestyle experience.
image: http://swag.golf/cdn/shop/files/IMG_1122_3600_b859831b-8918-4a7e-849b-090c3e8fa81a.jpg?v=1617253197
layout: provider
modified: '2026-12-22'
name: Swag Golf
nav: Providers
network: true
overview: Swag Golf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Team Gear, and Accessories.
random_paper: 23
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swag Golf Domain Security
  slug: swag-golf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swag-golf
tags:
- Apparel
- Team Gear
- Accessories
website: https://swag.golf
---
