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
- group: other
  title: Valmont Industries
  type: ParentCompany
  url: https://apis.io/providers/valmont-industries/
- group: auth
  href: https://artifacts.apis.io/prospera/security/prospera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prospera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prospera.ag/
created: '2026-07-17'
description: 'Prospera Technologies was an Israeli agricultural-technology company, founded in 2014 and headquartered in Tel Aviv with US offices in Austin, TX, that applied machine learning and computer vision to continuously monitor plant development, health and stress from crop-field imagery and deliver irrigation and crop-growth recommendations to growers through mobile and web dashboards. Backed by Bessemer Venture Partners, Cisco and Qualcomm, Prospera was acquired by Valmont Industries for roughly $300M in 2021 and its technology was folded into Valmont''s Valley Insights and the Valley 365 connected crop-management platform. Prospera no longer operates an independent public developer surface: the prospera.ag domain still resolves in DNS but its HTTPS endpoint is unreachable, and no public API, developer portal, or API documentation was found during enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prospera.png
layout: provider
modified: '2026-07-20'
name: Prospera
nav: Providers
network: true
overview: Prospera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agriculture, AgTech, and Machine Learning.
random_paper: 36
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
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
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prospera Domain Security
  slug: prospera-domain-security
  summary_line: no transport/DNS hardening detected
slug: prospera
tags:
- Company
- Artificial Intelligence
- Agriculture
- AgTech
- Machine Learning
- Computer Vision
- Crop Analytics
- Acquired
website: https://www.prospera.ag/
---
