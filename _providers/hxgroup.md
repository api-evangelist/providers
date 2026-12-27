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
  href: https://artifacts.apis.io/hxgroup/security/hxgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hxgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hxgroup.com
- group: agent
  href: https://artifacts.apis.io/hxgroup/llms/hxgroup-llms.txt
  title: Hexing AI Knowledge File (llms.txt)
  type: LLMsTxt
  url: llms/hxgroup-llms.txt
created: '2026-07-17'
description: Hexing Electrical Co., Ltd. (海兴电力 / Hexing) is a Chinese energy-technology company focused on smart power distribution and utilization, new energy, smart water and gas, water treatment and clean water, and marine electrification. Beyond hardware, Hexing delivers integrated solutions and project delivery spanning metering devices, communication networks (RF, PLC, cellular, NB-IoT), MDC / MDM / AMI platforms, billing systems, distribution automation, energy storage (BESS), EV charging, water metering, seawater desalination and electric marine propulsion. The company reports 34 years of industry experience, operations across 110+ countries and 17 global manufacturing hubs. Surfaced as a portfolio company of qiming and profiled in the API Evangelist network; Hexing publishes no public developer/API surface today, so this profile captures corporate identity plus the AI knowledge file (llms.txt) the company publishes for AI search / RAG.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hxgroup.png
layout: provider
modified: '2026-07-19'
name: Hexing Electrical
nav: Providers
network: true
overview: Hexing Electrical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Smart Grid, Smart Metering, and AMI.
random_paper: 21
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hxgroup/hxgroup-2026-07-25T221804.png
security:
- kind: domain-security
  name: Hexing Electrical Domain Security
  slug: hxgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hxgroup
tags:
- Company
- Energy
- Smart Grid
- Smart Metering
- AMI
- New Energy
- Energy Storage
- EV Charging
- Water
- IoT
website: https://www.hxgroup.com
---
