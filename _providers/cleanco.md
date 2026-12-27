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
  - '{''url'': ''https://www.cleanliquor.com'', ''status'': 301, ''note'': ''declared website redirects to https://clean.co/ — a different registrable domain (cleanliquor.com -> clean.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cleanco/security/cleanco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanco-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cleanco/well-known/cleanco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleanco-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleanliquor.com
created: '2026-07-17'
description: CleanCo is a United Kingdom-based beverage company, founded in 2019 by Spencer Matthews, that produces premium low- and no-alcohol alternative spirits. Its product line replicates the flavour profiles of traditional spirits across key categories, including CleanGin, CleanRum, CleanVodka and CleanTequila, aimed at consumers who want to reduce alcohol consumption without sacrificing taste. The company sells direct-to-consumer through cleanliquor.com and through grocery and hospitality retail channels across the UK and international markets. CleanCo raised venture funding from Lightspeed Venture Partners in 2020. It is a consumer packaged-goods brand and does not publish a developer API, developer portal, or any machine-readable API surface; it is retained in the API Evangelist network only as an identified Lightspeed portfolio company, not as an API provider.
image: https://www.cleanliquor.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: CleanCo
nav: Providers
network: true
overview: CleanCo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Spirits, Non-Alcoholic, and Low-Alcohol.
random_paper: 5
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleanco/cleanco-2026-08-07T163443.png
security:
- kind: domain-security
  name: CleanCo Domain Security
  slug: cleanco-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cleanco
tags:
- Company
- Beverages
- Spirits
- Non-Alcoholic
- Low-Alcohol
- Consumer Packaged Goods
- Direct to Consumer
- Retail
website: https://www.cleanliquor.com
---
