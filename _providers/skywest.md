---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SkyWest Airlines flight data including flight status, schedules, and routes is accessible through third-party aviation APIs such as AirLabs. SkyWest operates under IATA code OO / ICAO code SKW and ser
  name: SkyWest Flight Data
  slug: flight-data
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/skywest/plans/skywest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skywest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skywest/rate-limits/skywest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skywest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skywest/finops/skywest-finops.yml
  title: ''
  type: FinOps
  url: finops/skywest-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.skywest.com/feed/
- group: auth
  href: https://artifacts.apis.io/skywest/security/skywest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skywest-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skywestairlines
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skywest-airlines
- group: company
  title: ''
  type: Website
  url: https://www.skywest.com
- group: company
  title: ''
  type: About
  url: https://www.skywest.com/about-skywest-airlines/
- group: other
  title: ''
  type: FactSheet
  url: https://www.skywest.com/about-skywest-airlines/facts
- group: other
  title: ''
  type: History
  url: https://www.skywest.com/about-skywest-airlines/skywest-history
- group: company
  title: ''
  type: Careers
  url: https://www.skywest.com/careers/
- group: operate
  title: ''
  type: FlightStatus
  url: https://www.skywest.com/fly-skywest-airlines/flight-status/
- group: other
  title: ''
  type: ThirdPartyAPI
  url: https://airlabs.co/skywest-airlines-developer-api
- group: other
  title: ''
  type: FlightTracking
  url: https://www.flightradar24.com/data/airlines/oo-skw
- group: company
  title: ''
  type: Press
  url: https://www.skywest.com/about-skywest-airlines/press-room/
- group: design
  href: https://artifacts.apis.io/skywest/json-ld/skywest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skywest-context.jsonld
- group: design
  href: https://artifacts.apis.io/skywest/vocabulary/skywest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skywest-vocabulary.yml
created: '2026-05-02'
description: SkyWest Airlines is the largest regional airline in North America, headquartered in St. George, Utah. Operating under partnership agreements with United Airlines, Delta Air Lines, American Airlines, and Alaska Airlines, SkyWest serves over 256 destinations across the United States, Canada, and Mexico with a fleet of 500+ Bombardier regional jets (CRJ200, CRJ550, CRJ900). Founded in 1972, SkyWest carries over 46 million passengers annually operating as United Express, Delta Connection, American Eagle, and Alaska SkyWest. The company does not offer a public developer API; flight data is accessible through third-party aviation data providers.
finops:
- has_sources: false
  method: generated
  name: SkyWest Airlines Finops
  primary_unit: request
  service_category: API
  slug: skywest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skywest.png
jsonld:
- class_count: 0
  name: Skywest Context
  property_count: 6
  slug: skywest-context
layout: provider
modified: '2026-10-06'
name: SkyWest Airlines
nav: Providers
network: true
overview: 'SkyWest Airlines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Airlines, Aviation, Regional Airline, Transportation, and Fortune 1000.


  The SkyWest Airlines catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: SkyWest Airlines Plans Pricing
  plan_count: 3
  slug: skywest-plans-pricing
press:
- date: ''
  title: 2024 ANNUAL REPORT - SkyWest Incorporated
  url: https://inc.skywest.com/assets/Uploads/AnnualReports/2024-Annual-Report-and-Proxy-Statement.pdf
- date: ''
  title: Barkley Regional Airport prepares for SkyWest launch ...
  url: https://www.wpsdlocal6.com/news/barkley-regional-airport-prepares-for-skywest-launch-mobile-id-upgrades/article_522bc4f6-b4a8-4719-b708-3792d2d9d3d1.html
- date: ''
  title: 2025 ANNUAL REPORT - SkyWest Incorporated
  url: https://inc.skywest.com/assets/Uploads/AnnualReports/2025Annual-Report-and-Proxy-Statement.pdf
- date: ''
  title: Could AI Have Prevented SkyWest Airliner's Near Collision ...
  url: https://www.scientificamerican.com/article/could-ai-have-prevented-skywest-airliners-near-collision-with-a-b52-bomber/
- date: ''
  title: SkyWest set to deploy CAE's next-generation Flight ...
  url: https://www.prnewswire.com/news-releases/skywest-set-to-deploy-caes-next-generation-flight-operations-solutions-301836499.html
random_paper: 34
rate_limits:
- limit_count: 5
  name: SkyWest Airlines Rate Limits
  slug: skywest-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 7.9
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skywest/skywest-2026-06-20T194019.png
security:
- kind: domain-security
  name: SkyWest Airlines Domain Security
  slug: skywest-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skywest
tags:
- Airlines
- Aviation
- Regional Airline
- Transportation
- Fortune 1000
website: https://www.skywest.com
---
