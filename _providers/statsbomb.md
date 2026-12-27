---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Licensed client REST API delivering StatsBomb event data, 360 freeze frames, player-location data, and derived metrics (xG, OBV, HOPS) for contracted competitions. Access is granted under commercial a
  name: StatsBomb Data API
  slug: data-api
- description: Hosted analytics platform layered on top of StatsBomb Data for recruitment, tactical analysis, and performance evaluation. Includes customizable visualizations and native integration with Hudl Sportsc
  name: StatsBomb IQ
  slug: iq-platform
- description: Free, publicly released sample of StatsBomb event data (and selected 360 data) distributed via GitHub for academic and community research. JSON files keyed by competition, season, and match.
  name: StatsBomb Open Data
  slug: open-data
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/statsbomb/plans/statsbomb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statsbomb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/statsbomb/rate-limits/statsbomb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/statsbomb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/statsbomb/finops/statsbomb-finops.yml
  title: ''
  type: FinOps
  url: finops/statsbomb-finops.yml
- group: auth
  href: https://artifacts.apis.io/statsbomb/security/statsbomb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/statsbomb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/statsbomb/security/statsbomb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statsbomb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hudl.com/en_gb/products/statsbomb
- group: build
  title: ''
  type: GitHub
  url: https://github.com/statsbomb
- group: other
  title: ''
  type: OpenData
  url: https://github.com/statsbomb/open-data
- group: other
  title: Hudl (parent company)
  type: Parent
  url: https://www.hudl.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/statsbomb
- group: operate
  title: ''
  type: Contact
  url: https://www.hudl.com/en_gb/products/statsbomb
created: '2026-05-23'
description: StatsBomb, now part of Hudl, supplies advanced football (soccer) analytics and data to professional clubs, federations, broadcasters, and media. The StatsBomb Data product captures 3,400+ events per match across 190+ competitions with proprietary models (Expected Goals, On-Ball Value, HOPS) and bundled player-location and 360 data. Delivery is sales-led through licensed client APIs and standard file formats (JSON, XML, CSV), with the StatsBomb Open Data set published publicly on GitHub for the research community.
finops:
- has_sources: false
  method: generated
  name: StatsBomb (Hudl) Finops
  primary_unit: ''
  service_category: API
  slug: statsbomb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/statsbomb.png
layout: provider
modified: '2026-05-23'
name: StatsBomb (Hudl)
nav: Providers
network: true
overview: 'StatsBomb (Hudl) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Football, Soccer, Analytics, Event Data, and Tracking.


  StatsBomb (Hudl)''s developer surface includes GitHub presence and 10 more developer resources.'
plans:
- name: StatsBomb (Hudl) Plans Pricing
  plan_count: 1
  slug: statsbomb-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: StatsBomb (Hudl) Rate Limits
  slug: statsbomb-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/statsbomb/statsbomb-2026-06-20T194528.png
security:
- kind: domain-security
  name: StatsBomb (Hudl) Domain Security
  slug: statsbomb-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: StatsBomb (Hudl) Trust Center
  slug: statsbomb-trust-center
  summary_line: SOC 2, GDPR
slug: statsbomb
tags:
- Football
- Soccer
- Analytics
- Event Data
- Tracking
- xG
- On-Ball Value
- Hudl
website: https://www.hudl.com/en_gb/products/statsbomb
---
