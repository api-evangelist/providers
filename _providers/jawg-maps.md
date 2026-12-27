---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Jawg Maps Agentic Access
  operation_count: 13
  slug: jawg-maps-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Isochrone API from Jawg Maps — 1 operation(s) for isochrone.
  name: Jawg Maps Isochrone API
  slug: jawg-maps-isochrone-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Matrix API from Jawg Maps — 1 operation(s) for matrix.
  name: Jawg Maps Matrix API
  slug: jawg-maps-matrix-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Places API from Jawg Maps — 4 operation(s) for places.
  name: Jawg Maps Places API
  slug: jawg-maps-places-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Routing API from Jawg Maps — 2 operation(s) for routing.
  name: Jawg Maps Routing API
  slug: jawg-maps-routing-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Static Maps API from Jawg Maps — 1 operation(s) for static maps.
  name: Jawg Maps Static Maps API
  slug: jawg-maps-static-maps-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Styles API from Jawg Maps — 2 operation(s) for styles.
  name: Jawg Maps Styles API
  slug: jawg-maps-styles-api
- baseURL: https://tile.jawg.io
  baseurl_source: declared
  description: The Tiles API from Jawg Maps — 2 operation(s) for tiles.
  name: Jawg Maps Tiles API
  slug: jawg-maps-tiles-api
artifact_total: 22
collections:
- collection_type: open
  name: Jawg Maps Isochrone API
  slug: open-jawg-maps-isochrone-api
- collection_type: open
  name: Jawg Maps Isochrone Matrix API
  slug: open-jawg-maps-matrix-api
- collection_type: open
  name: Jawg Maps Isochrone Places API
  slug: open-jawg-maps-places-api
- collection_type: open
  name: Jawg Maps Isochrone Routing API
  slug: open-jawg-maps-routing-api
- collection_type: open
  name: Jawg Maps Isochrone Static Maps API
  slug: open-jawg-maps-static-maps-api
- collection_type: open
  name: Jawg Maps Isochrone Styles API
  slug: open-jawg-maps-styles-api
- collection_type: open
  name: Jawg Maps Isochrone Tiles API
  slug: open-jawg-maps-tiles-api
- collection_type: open
  name: Jawg Maps API
  slug: open-jawg-maps
common:
- group: agent
  href: https://artifacts.apis.io/jawg-maps/agentic-access/jawg-maps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jawg-maps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jawg-maps/security/jawg-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jawg-maps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jawg-maps/authentication/jawg-maps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jawg-maps-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jawg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jawg-maps
- group: company
  title: ''
  type: Website
  url: https://www.jawg.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jawg.io/docs/
- group: commercial
  href: https://artifacts.apis.io/jawg-maps/plans/jawg-maps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jawg-maps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jawg-maps/rate-limits/jawg-maps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jawg-maps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jawg-maps/finops/jawg-maps-finops.yml
  title: ''
  type: FinOps
  url: finops/jawg-maps-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.jawg.io/feed/
created: '2026-07-01'
description: Jawg is a French location platform delivering customizable vector and raster map tiles, hosted map styles, geocoding and places search, routing, isochrones, distance matrices, and static maps. All surfaces are authenticated with a Jawg access token passed as an access-token query parameter (or header) and are served from tile.jawg.io and api.jawg.io.
finops:
- has_sources: true
  method: generated
  name: Jawg Maps Finops
  primary_unit: ''
  service_category: Maps and Location
  slug: jawg-maps-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jawg-maps.png
layout: provider
modified: '2026-07-01'
name: Jawg Maps
nav: Providers
network: true
overview: 'Jawg Maps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Isochrone API, Matrix API, Places API, and 4 more. Tagged areas include Maps, Geospatial, Tiles, Geocoding, and Routing.


  The Jawg Maps catalog on APIs.io includes 1 Spectral governance ruleset.


  Jawg Maps'' developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Jawg Maps Plans Pricing
  plan_count: 4
  slug: jawg-maps-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Jawg Maps Rate Limits
  slug: jawg-maps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Jawg Maps API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: jawg-maps-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.5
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jawg-maps/jawg-maps-2026-07-25T223104.png
security:
- kind: authentication
  name: Jawg Maps Authentication
  slug: jawg-maps-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Jawg Maps Domain Security
  slug: jawg-maps-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jawg-maps
tags:
- Maps
- Geospatial
- Tiles
- Geocoding
- Routing
- Location
website: https://www.jawg.io/
---
