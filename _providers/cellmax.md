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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cellmax/well-known/cellmax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cellmax-well-known.yml
- group: other
  href: https://artifacts.apis.io/cellmax/hosts/cellmax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cellmax-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cellmax.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://cellmax.com/news/
- group: auth
  href: https://artifacts.apis.io/cellmax/security/cellmax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellmax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cellmax.com
- group: other
  href: https://artifacts.apis.io/cellmax/privacy/cellmax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cellmax-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: The provider's website is open but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec locations.
  evidence:
  - status: 0
    url: https://api.cellmax.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: CellMax Technologies designs and manufactures high‑efficiency base‑station antennas for mobile networks. Founded in 2001 and part of the Rosenberger group since 2018, CellMax delivers patented antenna technology that boosts coverage and capacity by up to 50%, reduces total cost of ownership, and improves subscriber experience worldwide. The company operates from Sweden with a global sales network, serving Tier‑1 carriers and regional operators.
image: https://cellmax.com/wp-content/uploads/2019/05/startheropic.jpg
layout: provider
modified: '2026-10-07'
name: Cellmax
nav: Providers
network: true
overview: Cellmax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Antennas and Mobile Networking.
random_paper: 22
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 6.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellmax/cellmax-2026-11-03T123619.png
security:
- kind: domain-security
  name: Cellmax Domain Security
  slug: cellmax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cellmax
tags:
- Antennas
- Mobile Networking
website: https://cellmax.com
---
