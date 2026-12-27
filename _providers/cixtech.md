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
  href: https://artifacts.apis.io/cixtech/security/cixtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cixtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cixtech.com
- group: operate
  title: ''
  type: Support
  url: https://support.cixtech.com/
- group: company
  title: ''
  type: Blog
  url: https://cixtech.com/news/
created: '2026-07-17'
description: CIX Technology (此芯科技) is a Chinese fabless semiconductor company founded in 2021 that designs high-performance, general-purpose heterogeneous intelligent CPU chips for AI computing. The company builds low-power, high-efficiency compute platforms spanning personal computing (PC), vehicle/automotive computing, and edge computing, and partners across the Arm ecosystem (Arm, Arm China, Lenovo and others). It was surfaced as a portfolio company of the venture firm qiming and added to the API Evangelist network. CIX is a silicon/hardware company and publishes no public developer API, OpenAPI, SDK, or developer portal at this time; this profile captures its verifiable public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cixtech.png
layout: provider
modified: '2026-07-18'
name: CIX Technology
nav: Providers
network: true
overview: 'CIX Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, CPU, Artificial Intelligence, and Edge Computing.


  CIX Technology''s developer surface includes support, engineering blog, and 2 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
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
    developer_ergonomics: 2.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cixtech/cixtech-2026-07-25T205457.png
security:
- kind: domain-security
  name: CIX Technology Domain Security
  slug: cixtech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cixtech
tags:
- Company
- Semiconductors
- CPU
- Artificial Intelligence
- Edge Computing
- Automotive
- Hardware
- ARM
website: https://cixtech.com
---
