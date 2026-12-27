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
  href: https://artifacts.apis.io/lucira-health/security/lucira-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucira-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucirahealth.com
created: '2026-07-17'
description: Lucira Health (formerly Diassess Inc.) was a molecular diagnostics company based in Emeryville, California that developed single-use, disposable RT-LAMP test kits designed for at-home use. Its Lucira COVID-19 All-In-One Test Kit received the first FDA Emergency Use Authorization for an over-the-counter at-home molecular COVID-19 test, and the company later introduced the first at-home combination COVID-19 and influenza (flu) test. Lucira Health filed for Chapter 11 bankruptcy in February 2023 and its assets were subsequently acquired by Pfizer. The company is a consumer medical-device and diagnostics business; it published no public developer API, developer portal, or machine-readable API specification. This profile is maintained in the API Evangelist network as a company record; the legacy lucirahealth.com domain is now managed under Pfizer's email/DNS infrastructure and no longer serves a working web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lucira-health.png
layout: provider
modified: '2026-07-20'
name: Lucira Health
nav: Providers
network: true
overview: Lucira Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Health, Medical Devices, and COVID-19.
random_paper: 35
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lucira Health Domain Security
  slug: lucira-health-domain-security
  summary_line: DMARC
slug: lucira-health
tags:
- Company
- Diagnostics
- Health
- Medical Devices
- COVID-19
- Molecular Diagnostics
- At-Home Testing
- Life Sciences
website: https://lucirahealth.com
---
