---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SkyWatch Agentic Access
  operation_count: 26
  slug: skywatch-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Query historical imagery and retrieve matching search results.
  name: SkyWatch Archive Search API
  slug: skywatch-archive-search-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Estimate the cost of locations, intervals, and pipelines.
  name: SkyWatch Cost Estimation API
  slug: skywatch-cost-estimation-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Results and delivery URLs produced by pipeline intervals.
  name: SkyWatch Interval Results API
  slug: skywatch-interval-results-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Reusable server-side areas of interest from KML or GeoJSON.
  name: SkyWatch Locations API
  slug: skywatch-locations-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Reusable output configurations - format, bands, and mosaicking.
  name: SkyWatch Outputs API
  slug: skywatch-outputs-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Standing orders that monitor an AOI and deliver imagery on a schedule.
  name: SkyWatch Pipelines API
  slug: skywatch-pipelines-api
- baseURL: https://api.skywatch.co/earthcache
  baseurl_source: declared
  description: Callback-based subscriptions to EarthCache platform events.
  name: SkyWatch Subscriptions API
  slug: skywatch-subscriptions-api
artifact_total: 22
collections:
- collection_type: open
  name: SkyWatch EarthCache Archive Search API
  slug: open-skywatch-archive-search-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Cost Estimation API
  slug: open-skywatch-cost-estimation-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Interval Results API
  slug: open-skywatch-interval-results-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Locations API
  slug: open-skywatch-locations-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Outputs API
  slug: open-skywatch-outputs-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Pipelines API
  slug: open-skywatch-pipelines-api
- collection_type: open
  name: SkyWatch EarthCache Archive Search Subscriptions API
  slug: open-skywatch-subscriptions-api
- collection_type: open
  name: SkyWatch EarthCache API
  slug: open-skywatch
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://skywatch.com/feed/
- group: other
  href: https://artifacts.apis.io/skywatch/capabilities/skywatch-capability-edges.yml
  title: SkyWatch Business Capability Map
  type: CapabilityMap
  url: capabilities/skywatch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skywatch/agentic-access/skywatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skywatch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skywatch/security/skywatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skywatch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/skywatch/authentication/skywatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skywatch-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skywatch-apps
- group: company
  title: ''
  type: Website
  url: https://skywatch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.earthcache.com/
- group: commercial
  href: https://artifacts.apis.io/skywatch/plans/skywatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skywatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skywatch/rate-limits/skywatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skywatch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skywatch/finops/skywatch-finops.yml
  title: ''
  type: FinOps
  url: finops/skywatch-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://skywatch.com/blog/
created: '2026-07-04'
description: SkyWatch Space Applications is an Earth observation company whose EarthCache platform gives developers a single API to discover, price, order, and deliver commercial satellite imagery and geospatial data from many providers - Pleiades, SPOT, PlanetScope, SkySat, Sentinel-1, Sentinel-2, TripleSat, Kompsat, and more. The EarthCache API (base https://api.skywatch.co/earthcache, x-api-key auth) exposes Archive Search over historical imagery, Pipelines that monitor an area of interest and deliver imagery on a schedule, interval results with analytics and metadata download URLs, cost estimation, reusable output configurations (format, bands, mosaicking), saved locations, and callback-based subscriptions for platform events. Imagery is billed per square kilometre with resolution-based minimums.
finops:
- has_sources: true
  method: generated
  name: SkyWatch Finops
  primary_unit: ''
  service_category: Geospatial and Earth Observation Data
  slug: skywatch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skywatch.png
layout: provider
modified: '2026-10-06'
name: SkyWatch
nav: Providers
network: true
overview: 'SkyWatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Archive Search API, Cost Estimation API, Interval Results API, and 4 more. Tagged areas include Satellite Imagery, Earth Observation, Geospatial, Remote Sensing, and Earth Cache.


  The SkyWatch catalog on APIs.io includes 1 Spectral governance ruleset.


  SkyWatch''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: SkyWatch Plans Pricing
  plan_count: 3
  slug: skywatch-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: SkyWatch Rate Limits
  slug: skywatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SkyWatch API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: skywatch-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 15.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skywatch/skywatch-2026-09-02T155822.png
security:
- kind: authentication
  name: SkyWatch Authentication
  slug: skywatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SkyWatch Domain Security
  slug: skywatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skywatch
tags:
- Satellite Imagery
- Earth Observation
- Geospatial
- Remote Sensing
- Earth Cache
- Imagery
website: https://skywatch.com/
---
