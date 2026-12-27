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
- group: auth
  href: https://artifacts.apis.io/seasats/security/seasats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seasats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seasats.com/
created: '2026-07-17'
description: Seasats designs and manufactures autonomous uncrewed surface vehicles (USVs) for ocean intelligence, maritime domain awareness, and defense missions. Its platform lines include the hand-deployable Lightfish (6-month endurance), the fast-response Quickfish (35+ knots with an integrated drone bay), and the heavy-payload Heavyfish. Vessels carry modular payloads, run persistent autonomous surveys, and integrate with existing command-and-control (C2) architectures. Seasats is a Techstars-backed company. As of this enrichment pass Seasats publishes no public developer API, SDK, documentation portal, or machine-readable discovery surface; its integration story is C2 interoperability, not a web API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seasats.png
layout: provider
modified: '2026-07-21'
name: Seasats
nav: Providers
network: true
overview: Seasats is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Autonomous Vehicles, Robotics, and Defense.
random_paper: 36
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seasats/seasats-2026-09-02T154653.png
security:
- kind: domain-security
  name: Seasats Domain Security
  slug: seasats-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seasats
tags:
- Company
- Maritime
- Autonomous Vehicles
- Robotics
- Defense
- Ocean Intelligence
- Uncrewed Surface Vehicles
website: https://seasats.com/
---
