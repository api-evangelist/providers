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
- group: company
  title: ''
  type: Website
  url: https://newmo.me/
- group: company
  title: ''
  type: Blog
  url: https://note.com/newmohq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newmo.me/pp
- group: auth
  href: https://artifacts.apis.io/newmo/security/newmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newmo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/newmo/privacy/newmo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newmo-privacy-policy.yml
created: '2026-07-17'
description: newmo (newmo株式会社, "ニューモ") is a Japanese mobility company with the mission "移動で地域をカラフルに" — coloring regions through movement. It modernizes regional transportation through a consumer ride-hailing app and taxi service (newmo-taxi.jp), driver recruitment and dispatch, and its newmo Autonomy initiative (newmo.ai), which since 2025 has run Level 4 autonomous-driving taxi trials spanning safety, remote monitoring, operations design, and vehicle integration. newmo is a consumer transportation service rather than a developer/API platform; probing found no public API, developer portal, documentation, or well-known discovery surface. Backed by DCM Ventures.
image: https://newmo.me/images/ogp.webp
layout: provider
modified: '2026-07-20'
name: newmo
nav: Providers
network: true
overview: 'newmo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mobility, Transportation, and Ride Hailing.


  newmo''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.63
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newmo/newmo-2026-08-07T185117.png
security:
- kind: domain-security
  name: newmo Domain Security
  slug: newmo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: newmo
tags:
- Company
- Consumer
- Mobility
- Transportation
- Ride Hailing
- Taxi
- Autonomous Vehicles
- Japan
website: https://newmo.me/
---
