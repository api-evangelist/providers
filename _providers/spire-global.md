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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Single GraphQL endpoint delivering Spire's satellite AIS maritime data - vessel positions, voyages, port calls, and predicted ETAs - with flexible querying for analytics and integration use cases. Now
  name: Spire Maritime 2.0 API (GraphQL)
  slug: maritime-graphql
- description: REST APIs and real-time event and tracking streams for global flight data, including space-based ADS-B positions, flight metadata, historic flights, and delayed tracking streams.
  name: Spire Aviation API
  slug: aviation
- description: RESTful weather and climate APIs covering global numerical weather prediction outputs, ocean currents, salinity, and 30 years of maritime weather history.
  name: Spire Weather and Climate API
  slug: weather
- description: Developer portal and APIs for Spire Space Services, exposing managed satellite operations, hosted payloads, and on-orbit asset interactions.
  name: Spire Space Services Developer API
  slug: space-services
- description: Radio-frequency geolocation data products delivering detected emitter positions for maritime domain awareness, security, and dark-vessel detection use cases. Delivered through enterprise data feeds.
  name: Spire RF Geolocation
  slug: rf-geolocation
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/spire-global/plans/spire-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spire-global-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spire-global/rate-limits/spire-global-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spire-global-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spire-global/finops/spire-global-finops.yml
  title: ''
  type: FinOps
  url: finops/spire-global-finops.yml
- group: auth
  href: https://artifacts.apis.io/spire-global/security/spire-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spire-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spire.com/
- group: other
  title: ''
  type: DeveloperResources
  url: https://spire.com/developers/
- group: docs
  title: ''
  type: MaritimeDocs
  url: https://documentation.spire.com/
- group: docs
  title: ''
  type: AviationDocs
  url: https://aviation-docs.spire.com/
- group: docs
  title: ''
  type: WeatherDocs
  url: https://developers.wx.spire.com/
- group: docs
  title: ''
  type: SpaceServicesDocs
  url: https://developers.spire.com/
- group: other
  title: ''
  type: Products
  url: https://www.spire.com/products/
- group: company
  title: ''
  type: Newsroom
  url: https://spire.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spire-global
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spire-global/
- group: other
  title: ''
  type: X
  url: https://x.com/SpireGlobal
- group: company
  title: ''
  type: BlogRSS
  url: https://spire.com/feed/
created: '2026-05-23'
description: 'Spire Global operates a constellation of more than 100 LEMUR nanosatellites collecting maritime AIS, aviation ADS-B, GNSS-RO weather profiles, and RF geolocation data, and offers Space Services for hosted payloads and managed satellite missions. Its data products are exposed as developer-friendly APIs: Spire Maritime 2.0 (now operated by Kpler) delivers vessel-tracking AIS through a GraphQL endpoint; Spire Aviation publishes REST APIs and real-time streams for flight metadata, live ADS-B tracking, historic positions, and event feeds; Spire Weather and Climate provides RESTful weather and ocean data APIs including 30 years of maritime weather history; and Spire Space Services exposes a developer portal for managed satellite operations. Spire''s APIs are documented at product-specific subdomains and authenticated with API keys.'
finops:
- has_sources: false
  method: generated
  name: Spire Global Finops
  primary_unit: ''
  service_category: API
  slug: spire-global-finops
  template: true
graphqls:
- description: Single GraphQL endpoint delivering Spire's satellite AIS maritime data - vessel positions, voyages, port calls, and predicted ETAs - with flexible querying for analytics and integration use cases. Now
  name: Spire Global GraphQL API
  slug: spire-global-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spire-global.png
layout: provider
modified: '2026-05-23'
name: Spire Global
nav: Providers
network: true
overview: Spire Global is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Earth Observation, AIS, Maritime, and ADS-B.
plans:
- name: Spire Global Plans Pricing
  plan_count: 1
  slug: spire-global-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Spire Global Rate Limits
  slug: spire-global-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/spire-global/spire-global-2026-06-20T194320.png
security:
- kind: domain-security
  name: Spire Global Domain Security
  slug: spire-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spire-global
tags:
- Satellite
- Earth Observation
- AIS
- Maritime
- ADS-B
- Aviation
- Weather
- RF Geolocation
- GraphQL
- LEMUR
- GNSS-RO
- Geospatial
website: https://spire.com/
---
