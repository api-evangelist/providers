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
  href: https://artifacts.apis.io/littlefund/security/littlefund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/littlefund-domain-security.yml
- group: other
  title: UNest
  type: ParentCompany
  url: https://apis.io/providers/unest/
- group: company
  title: ''
  type: Website
  url: https://littlefund.co
created: '2026-07-17'
description: LittleFund (styled Littlefund) was a New York City-based consumer fintech mobile app that let families create long-term savings and gift funds for their children. Instead of physical presents, relatives and friends could contribute money toward a child's fund for birthdays, holidays, and milestones, with funding from bank accounts or credit/debit cards and savings goals tracked in-app. The company was backed by 500 Global (500 Startups) and was acquired by UNest, a children's investment and savings platform, around 2020. LittleFund operated as a B2C mobile product and never published a public developer platform, API, or documentation. Its original site at littlefund.co is offline and littlefund.com is now a parked domain; this record is retained as a historical company profile in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/littlefund.png
layout: provider
modified: '2026-07-20'
name: LittleFund
nav: Providers
network: true
overview: LittleFund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer Finance, Savings, and Gifting.
random_paper: 3
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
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
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LittleFund Domain Security
  slug: littlefund-domain-security
  summary_line: no transport/DNS hardening detected
slug: littlefund
tags:
- Company
- Fintech
- Consumer Finance
- Savings
- Gifting
- Kids
- Family
- Mobile App
- Acquired
website: https://littlefund.co
---
