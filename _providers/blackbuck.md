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
  url: https://www.blackbuck.com
- group: company
  title: ''
  type: Blog
  url: https://eng.blackbuck.com/
- group: operate
  title: ''
  type: Support
  url: https://www.blackbuck.com/contact-us.html
- group: auth
  href: https://artifacts.apis.io/blackbuck/security/blackbuck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackbuck-domain-security.yml
created: '2026-07-17'
description: BlackBuck, operated by Zinka Logistics Solutions and incorporated in 2015, runs India's largest digital trucking platform, digitizing the truck-operator lifecycle for roughly a million truck operators (about 28% of India's truckers) across 100,000+ villages. Its super-app spans a loads marketplace, FASTag toll payments, fuel, GPS/telematics, vehicle and working-capital financing, and a used-trucks marketplace. Listed on the NSE as BLACKBUCK since November 2024, the company was surfaced as a portfolio company of Accel and added to the API Evangelist network. No public developer program, API documentation, or OpenAPI surface was found during enrichment; this profile carries the company identity plus a probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blackbuck.png
layout: provider
modified: '2026-07-18'
name: BlackBuck
nav: Providers
network: true
overview: 'BlackBuck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Logistics, Trucking, and Transportation.


  BlackBuck''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.62
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blackbuck/blackbuck-2026-07-25T203247.png
security:
- kind: domain-security
  name: BlackBuck Domain Security
  slug: blackbuck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blackbuck
tags:
- Company
- Marketplace
- Logistics
- Trucking
- Transportation
- Fintech
- Supply Chain
- India
website: https://www.blackbuck.com
---
