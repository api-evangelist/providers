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
- group: company
  title: ''
  type: Website
  url: https://quickride.in
- group: company
  title: ''
  type: Blog
  url: https://quickride.in/blog
- group: auth
  href: https://artifacts.apis.io/quick-ride/security/quick-ride-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quick-ride-domain-security.yml
created: '2026-07-17'
description: Quick Ride is an Indian mobility platform offering carpooling, bikepool, and taxi services across major cities including Bangalore, Chennai, Mumbai, Pune, Kochi, NCR, and Chandigarh. Riders book airport, outstation, rental, and local trips across vehicle classes from hatchbacks to luxury SUVs, or share commutes via car and bike pooling to cut cost and congestion. The service is delivered through consumer iOS and Android apps. No public developer program, API documentation, or machine-readable API surface (OpenAPI, AsyncAPI, MCP, SDKs) is published; this profile was surfaced as a portfolio company of prosus-ventures and enriched via live web and DNS/TLS probes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quick-ride.png
layout: provider
modified: '2026-07-20'
name: Quick Ride
nav: Providers
network: true
overview: 'Quick Ride is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Ride Hailing, Carpooling, and Bikepool.


  Quick Ride''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quick-ride/quick-ride-2026-09-02T152652.png
security:
- kind: domain-security
  name: Quick Ride Domain Security
  slug: quick-ride-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quick-ride
tags:
- Company
- Mobility
- Ride Hailing
- Carpooling
- Bikepool
- Taxi
- Transportation
- India
website: https://quickride.in
---
