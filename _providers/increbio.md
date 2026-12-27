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
  href: https://artifacts.apis.io/increbio/security/increbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/increbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incredible.inc
created: '2026-07-17'
description: IncreBio (formerly JuiceInnov8) is a Thai food-biotech company founded in 2017 that uses biology to create the next generation of healthier food and drinks. Its flagship product, INCREDIBLE Juice, is a 100% juice with roughly 70% less sugar than standard juice, about 30 calories and 5g of fiber per serving, under the tagline "Make Juice and War on Sugar." IncreBio is backed by 500 Global. It is a consumer food-and-beverage brand with no public API, developer platform, or SDKs; this profile captures its identity and domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/increbio.png
layout: provider
modified: '2026-07-19'
name: IncreBio
nav: Providers
network: true
overview: IncreBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Beverages, Biotechnology, and Health.
random_paper: 3
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.55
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
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/increbio/increbio-2026-07-25T222247.png
security:
- kind: domain-security
  name: IncreBio Domain Security
  slug: increbio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: increbio
tags:
- Company
- Food
- Beverages
- Biotechnology
- Health
- Sugar Reduction
- Consumer Packaged Goods
- Thailand
website: https://incredible.inc
---
