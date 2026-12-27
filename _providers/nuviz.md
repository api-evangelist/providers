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
  href: https://artifacts.apis.io/nuviz/hosts/nuviz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuviz-hosts.yml
- group: other
  href: https://artifacts.apis.io/nuviz/vendors/nuviz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nuviz-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://ridenuviz.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridenuviz.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://ridenuviz.com/category/news/
- group: auth
  href: https://artifacts.apis.io/nuviz/security/nuviz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuviz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ridenuviz.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found after probing common spec endpoints on all known hosts.
  evidence:
  - status: 0
    url: https://api.ridenuviz.com/openapi.json
  - status: 404
    url: https://www.ridenuviz.com/openapi.json
  - status: 404
    url: https://ridenuviz.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: NUVIZ sells an all‑in‑one motorcycle head‑up display that mounts on a helmet and combines navigation, communication, an action camera, and music playback into a single device. The HUD presents turn‑by‑turn directions, speed limits, and other data within the rider’s line of sight, while also allowing calls, photo/video capture, and streaming from services such as Spotify and Apple Music. It is intended for motorcyclists seeking to replace multiple separate gadgets with one integrated solution.
layout: provider
modified: '2026-12-17'
name: NUVIZ
nav: Providers
network: true
overview: 'NUVIZ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Head-Up Display, Navigation, Communications, and Action Camera.


  NUVIZ''s developer surface includes support and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 6.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NUVIZ Domain Security
  slug: nuviz-domain-security
  summary_line: TLSv1.3
slug: nuviz
tags:
- Head-Up Display
- Navigation
- Communications
- Action Camera
website: https://www.ridenuviz.com
---
