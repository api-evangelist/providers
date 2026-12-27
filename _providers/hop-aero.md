---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/hop-aero/security/hop-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hop-aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hop-aero.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hop-aero/
created: '2026-07-17'
description: Hop Aero is a Y Combinator (Summer 2026) aerospace and defense company based in Los Angeles, California, founded in 2024 by Jacob Balaj and Matija Milenovic. The company develops hypersonic rocket cargo vehicles that deliver payloads point-to-point into austere, contested environments hundreds of miles away in minutes, aiming to give the United States and its allies an asymmetric logistics advantage. Hop Aero has raised a $3M pre-seed round and won a $1.25M U.S. Air Force SBIR award; its team draws on experience from SpaceX, Virgin Orbit, Masten Space Systems, SpinLaunch, and Destinus. This is a hardware-stage company with no public API or developer surface at the time of profiling; this record was added to the API Evangelist network as a portfolio-lead stub and is maintained for network discovery and enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hop-aero.png
layout: provider
modified: '2026-07-19'
name: Hop Aero
nav: Providers
network: true
overview: Hop Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Defense, Space, and Logistics.
random_paper: 35
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 3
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hop-aero/hop-aero-2026-07-25T221416.png
security:
- kind: domain-security
  name: Hop Aero Domain Security
  slug: hop-aero-domain-security
  summary_line: TLSv1.3
slug: hop-aero
tags:
- Company
- Aerospace
- Defense
- Space
- Logistics
- Rocketry
- Hypersonics
- Y Combinator
website: https://hop-aero.com/
---
