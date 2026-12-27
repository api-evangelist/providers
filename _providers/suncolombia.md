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
api_count: 1
apis:
- description: API surface for Suncolombia (no public machine-readable contract found)
  name: Suncolombia API
  slug: suncolombia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/suncolombia/well-known/suncolombia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suncolombia-well-known.yml
- group: other
  href: https://artifacts.apis.io/suncolombia/hosts/suncolombia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/suncolombia-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://suncolombia.com/blog/
- group: auth
  href: https://artifacts.apis.io/suncolombia/security/suncolombia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suncolombia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suncolombia.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec found on api.suncolombia.com or suncolombia.com.
  evidence:
  - status: 0
    url: https://api.suncolombia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SunColombia is a Colombian renewable energy company that provides innovative, reliable, and high‑quality energy solutions for businesses. It focuses on solar, generation, and integrated energy projects, aiming to drive sustainable growth and transition to clean power across Colombia.
image: https://suncolombia.com/wp-content/uploads/opengraph-6.jpg
layout: provider
modified: '2026-12-22'
name: Suncolombia
nav: Providers
network: true
overview: 'Suncolombia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Renewable Energy, Colombia, Solar Power, and Cleantech.


  Suncolombia''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Suncolombia Domain Security
  slug: suncolombia-domain-security
  summary_line: DMARC
slug: suncolombia
tags:
- Company
- Renewable Energy
- Colombia
- Solar Power
- Cleantech
website: https://suncolombia.com
---
