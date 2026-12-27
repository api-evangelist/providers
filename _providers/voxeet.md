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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://voxeet.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voxeet
- group: build
  href: https://artifacts.apis.io/voxeet/packages/voxeet-packages.yml
  title: ''
  type: Packages
  url: packages/voxeet-packages.yml
- group: build
  href: https://artifacts.apis.io/voxeet/packages/voxeet-packages.yml
  title: ''
  type: SDKs
  url: packages/voxeet-packages.yml
- group: design
  href: https://artifacts.apis.io/voxeet/lifecycle/voxeet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voxeet-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/voxeet/llms/voxeet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voxeet-llms.txt
- group: auth
  href: https://artifacts.apis.io/voxeet/security/voxeet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxeet-domain-security.yml
created: '2026-07-17'
description: Voxeet was a San Francisco-based startup that built spatial-audio voice and video conferencing APIs and SDKs for web and mobile applications, backed by 500 Global. Dolby Laboratories acquired Voxeet in 2019 and rebranded its technology as the Dolby.io Communications APIs and SDKs. That surface has since been retired -- the voxeet GitHub org archived all 88 repositories on 2024-08-30 and the Dolby.io Communications documentation now redirects to Dolby OptiView. This profile preserves the historical record; see the dolby and dolby-io profiles for the successor platform.
image: https://avatars.githubusercontent.com/u/18720732?v=4
layout: provider
modified: '2026-07-21'
name: Voxeet
nav: Providers
network: true
overview: Voxeet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conferencing, Voice, Video, and WebRTC.
random_paper: 27
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voxeet Domain Security
  slug: voxeet-domain-security
  summary_line: TLSv1.3
slug: voxeet
tags:
- Company
- Conferencing
- Voice
- Video
- WebRTC
- Spatial Audio
- Communications
- Acquired
website: https://voxeet.com
---
