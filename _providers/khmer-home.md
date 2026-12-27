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
  href: https://artifacts.apis.io/khmer-home/security/khmer-home-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khmer-home-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khmerhome.com
- group: company
  title: ''
  type: About
  url: https://khmerhome.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khmerhome.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://khmerhome.com/articles
created: '2026-07-17'
description: Khmerhome (khmerhome.com) is Cambodia's real estate marketplace, based in Phnom Penh, connecting buyers, renters, and property owners across houses, apartments, condos, villas, boreys, land, warehouses, and commercial spaces. The platform offers property search and browsing, sales and rental listings with photos and agent details, property valuation and appraisal tools, an articles section covering Cambodian economic and property developments, and community events for real estate professionals and expats. Khmerhome ships native iOS and Android mobile apps and operates alongside sister sites khmerload.com and khmercars.com. It was surfaced as a portfolio company of 500 Global and profiled in the API Evangelist network. No public developer/API surface, OpenAPI specification, or documentation portal has been found at this time.
image: https://khmerhome.com/images/logo.png
layout: provider
modified: '2026-07-19'
name: Khmer Home
nav: Providers
network: true
overview: 'Khmer Home is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property, Marketplace, and Cambodia.


  Khmer Home''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.48
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - cambodia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khmer-home/khmer-home-2026-07-25T223709.png
security:
- kind: domain-security
  name: Khmer Home Domain Security
  slug: khmer-home-domain-security
  summary_line: no transport/DNS hardening detected
slug: khmer-home
tags:
- Company
- Real Estate
- Property
- Marketplace
- Cambodia
- PropTech
- Rentals
- Property Listings
- Valuation
website: https://khmerhome.com
---
