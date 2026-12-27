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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/9-mothers-corporation/security/9-mothers-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9-mothers-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://9mothers.com
- group: company
  title: ''
  type: About
  url: https://9mothers.com/company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/9-mothers/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/9mothers
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/9-mothers
created: '2026-07-17'
description: 9 Mothers Corporation is a defense technology company founded in 2024 and based in Austin, Texas, building AI-powered counter-drone (C-sUAS) point defense systems for the FPV drone era. Its flagship product, EDDA, is a small, low-power, autonomous-capable point-defense turret that engages Group 1 suicide drones at 10-100+ meter range to protect soldiers, vehicles, and critical assets. A Y Combinator Spring 2026 company with reported sales to the U.S. Department of War, its roadmap includes Vor (passive acoustic sensor), Atla (belt-fed shotgun system), and Gleipnir (counter-drone for larger platforms). This profile was surfaced as a Y Combinator portfolio company and added to the API Evangelist network. The company publishes no public API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/9-mothers-corporation.png
layout: provider
modified: '2026-07-17'
name: 9 Mothers
nav: Providers
network: true
overview: 9 Mothers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Counter-Drone, Autonomous Systems, and Robotics.
random_paper: 37
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/9-mothers-corporation/9-mothers-corporation-2026-07-25T181246.png
security:
- kind: domain-security
  name: 9 Mothers Domain Security
  slug: 9-mothers-corporation-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: 9-mothers-corporation
tags:
- Company
- Defense
- Counter-Drone
- Autonomous Systems
- Robotics
- Hardware
- Security
- Y Combinator
website: https://9mothers.com
---
