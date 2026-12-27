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
  href: https://artifacts.apis.io/curefoods/security/curefoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curefoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curefoods.in/
- group: company
  title: ''
  type: About
  url: https://curefoods.in/about
- group: company
  title: ''
  type: Blog
  url: https://curefoods.in/blog
- group: operate
  title: ''
  type: Support
  url: https://curefoods.in/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curefoods.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curefoods.in/terms-conditions
- group: company
  title: ''
  type: Careers
  url: https://curefoods.in/careers
created: '2026-07-17'
description: Curefoods is a Bengaluru-based multi-brand cloud kitchen and quick-service restaurant company founded in 2020 that builds and operates iconic Indian food brands. As of March 2025 it runs roughly 502 outlets across India (about 281 cloud kitchens, 99 kiosks, and 122 restaurants) under a house-of-brands model including Kitchens of EatFit, Sharief Bhai, Olio Pizza, Nomad Pizza, Arambam, CakeZone, Frozen Bottle, and Krispy Kreme. Backed by Accel, Chiratae Ventures, and Iron Pillar, the company crossed roughly Rs 746 crore in FY25 revenue and has received SEBI approval for an IPO. Curefoods is a consumer food operator with no public developer API or documentation surface; this profile was added to the API Evangelist network as a portfolio lead and carries only identity, domain-security, and public-property signals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curefoods.png
layout: provider
modified: '2026-07-18'
name: Curefoods
nav: Providers
network: true
overview: 'Curefoods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, Cloud Kitchen, and Restaurant.


  Curefoods'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.03
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curefoods/curefoods-2026-07-25T210934.png
security:
- kind: domain-security
  name: Curefoods Domain Security
  slug: curefoods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curefoods
tags:
- Company
- Consumer
- Food and Beverage
- Cloud Kitchen
- Restaurant
- Food Delivery
- India
website: https://curefoods.in/
---
