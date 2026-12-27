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
  href: https://artifacts.apis.io/bannerman/security/bannerman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bannerman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bannerman.com
- group: start
  title: ''
  type: Login
  url: https://app.bannerman.com/dashboard/
created: '2026-07-17'
description: Bannerman is a San Francisco-based technology company that operates a security guard marketplace, connecting businesses with screened, licensed, insured, and certified security professionals. Founded in 2014 (Y Combinator S14) and backed by Slow Ventures, FundersClub, and Y Combinator, Bannerman brings software and technology to the traditionally manual physical-security-services industry. Its web dashboard lets clients book, schedule, and manage on-site security officers, run real-time GPS patrol tracking and incident reporting, handle communications, and manage billing from a single security-officer-management platform. Clients have included Lyft, WeWork, BMW, Juul, and YSL, with service across San Francisco, Los Angeles, New York, and Chicago. No public API, developer portal, or machine-readable API artifacts are published at this time.
image: https://bannerman.com/assets/wf/5b72d3d9967f1b1e726d9625_5b59ca7469519d14b12ebada_city_bg-section-la.png
layout: provider
modified: '2026-07-18'
name: bannerman
nav: Providers
network: true
overview: bannerman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Physical Security, Security Guards, and Marketplace.
random_paper: 26
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.56
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bannerman/bannerman-2026-07-25T202352.png
security:
- kind: domain-security
  name: bannerman Domain Security
  slug: bannerman-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bannerman
tags:
- Company
- Security
- Physical Security
- Security Guards
- Marketplace
- Workforce Management
- Field Service Management
website: https://bannerman.com
---
