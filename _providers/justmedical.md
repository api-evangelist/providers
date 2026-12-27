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
  href: https://artifacts.apis.io/justmedical/security/justmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justmedical.cn
created: '2026-07-17'
description: JUST Medical Devices (Tianjin) Co., Ltd. (嘉思特医疗器材（天津）股份有限公司) is a Chinese orthopedic medical device manufacturer based in Tianjin, China, and a portfolio company of Qiming Venture Partners. The company designs and produces joint replacement implants and orthopedic prosthetics, applying 3D printing and additive manufacturing to hip, knee, and other joint reconstruction systems. Its public presence at justmedical.cn is a corporate marketing website (built on the Faisco/fkw.com site builder); the company publishes no developer program, API, SDK, or machine-readable API surface. This profile is retained as a company identity record in the API Evangelist network rather than an API provider entry.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/justmedical.png
layout: provider
modified: '2026-07-19'
name: justmedical
nav: Providers
network: true
overview: justmedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Orthopedics, and Medical.
random_paper: 13
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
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
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justmedical/justmedical-2026-07-25T223346.png
security:
- kind: domain-security
  name: justmedical Domain Security
  slug: justmedical-domain-security
  summary_line: no transport/DNS hardening detected
slug: justmedical
tags:
- Company
- Medical Devices
- Healthcare
- Orthopedics
- Medical
- Manufacturing
- 3D Printing
- China
website: https://justmedical.cn
---
