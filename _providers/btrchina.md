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
  href: https://artifacts.apis.io/btrchina/security/btrchina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btrchina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://btrchina.com
created: '2026-07-17'
description: BTR New Material Group Co., Ltd. (贝特瑞新材料集团股份有限公司) is a globally leading supplier of lithium-ion battery materials headquartered in China. The company produces anode materials for high-capacity batteries across soft-pack, aluminum-shell, and cylindrical formats; cathode materials for consumer electronics, power tools, energy storage, and electric vehicles; and advanced new materials used in smartphones, tablets, PCs, and displays. BTR operates a central research institute of roughly 50,000 square meters staffed by about 900 researchers. It is a portfolio company of Qiming Venture Partners. BTR is a materials manufacturer and publishes no developer API, documentation portal, or SDK surface; this profile captures its public web and domain-security footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/btrchina.png
layout: provider
modified: '2026-07-18'
name: BTR New Material Group
nav: Providers
network: true
overview: BTR New Material Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Materials, Lithium-Ion Batteries, Anode Materials, and Cathode Materials.
random_paper: 3
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.19
  coverage:
    artifact_dirs: 2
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BTR New Material Group Domain Security
  slug: btrchina-domain-security
  summary_line: DMARC
slug: btrchina
tags:
- Company
- Battery Materials
- Lithium-Ion Batteries
- Anode Materials
- Cathode Materials
- Advanced Materials
- Energy Storage
- Manufacturing
website: https://btrchina.com
---
