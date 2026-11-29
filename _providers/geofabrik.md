---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Geofabrik Agentic Access
  operation_count: 5
  slug: geofabrik-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Managed Overpass API service providing a reliable, low-latency alternative to the public OpenStreetMap Overpass servers for running complex OSM data queries. Available in Small (10k req/mo), Medium (1
  name: Geofabrik Overpass API
  slug: overpass-api
- description: Managed geocoding service powered by Nominatim and Photon, converting addresses to coordinates and vice versa using OpenStreetMap data. Photon supports auto-completion and typo tolerance. Available in
  name: Geofabrik Geocoding API
  slug: geocoding-api
- description: Managed routing service powered by OSRM and GraphHopper for route calculation, turn-by-turn instructions, distance matrix computation, isochrones, and map matching. OSRM supports car routing and matri
  name: Geofabrik Routing API
  slug: routing-api
- baseURL: https://download.geofabrik.de
  baseurl_source: declared
  description: Direct download of OSM data extract files
  name: Geofabrik Downloads API
  slug: geofabrik-downloads-api
- baseURL: https://download.geofabrik.de
  baseurl_source: declared
  conformant_ops: 2
  description: Machine-readable index of all available extracts
  name: Geofabrik Index API
  slug: geofabrik-index-api
artifact_total: 16
collections:
- collection_type: open
  name: Geofabrik Download Downloads API
  slug: open-geofabrik-downloads-api
- collection_type: open
  name: Geofabrik Download Downloads Index API
  slug: open-geofabrik-index-api
common:
- group: agent
  href: https://artifacts.apis.io/geofabrik/agentic-access/geofabrik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geofabrik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geofabrik/security/geofabrik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geofabrik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geofabrik.de
- group: docs
  title: ''
  type: Documentation
  url: https://download.geofabrik.de/technical.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/geofabrik
- group: company
  title: ''
  type: Blog
  url: https://blog.geofabrik.de
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geofabrik.de/data/overpass-api.html
- group: other
  title: ''
  type: X
  url: https://twitter.com/geofabrik
- group: company
  title: ''
  type: Mastodon
  url: https://en.osm.town/@geofabrik
- group: commercial
  href: https://artifacts.apis.io/geofabrik/plans/geofabrik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geofabrik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geofabrik/rate-limits/geofabrik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geofabrik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geofabrik/finops/geofabrik-finops.yml
  title: ''
  type: FinOps
  url: finops/geofabrik-finops.yml
created: '2026-06-13'
description: Geofabrik is a geographic data processing company specializing in OpenStreetMap data extraction, processing, and distribution. Their download REST API provides daily-updated OSM extracts in PBF, shapefile, and GeoPackage formats for every region of the world, alongside paid managed services for geocoding (Nominatim/Photon), routing (OSRM/GraphHopper), and the Overpass API for advanced OSM queries. All public downloads are free under the ODbL 1.0 license.
examples:
- key_count: 2
  name: Geofabrik Extract Index Example
  slug: geofabrik-extract-index-example
finops:
- has_sources: false
  method: generated
  name: Geofabrik Finops
  primary_unit: ''
  service_category: ''
  slug: geofabrik-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geofabrik.png
json_schemas:
- name: Geofabrik Extract Index
  property_count: 2
  slug: geofabrik-extract-index
jsonld:
- class_count: 30
  name: Geofabrik Context
  property_count: 12
  slug: geofabrik-context
layout: provider
modified: '2026-06-13'
name: Geofabrik
nav: Providers
network: true
overview: 'Geofabrik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Downloads API, Index API, and 3 more. Tagged areas include OpenStreetMap, Geospatial, GIS, Maps, and Downloads.


  The Geofabrik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Geofabrik''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Geofabrik Plans Pricing
  plan_count: 5
  slug: geofabrik-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Geofabrik Rate Limits
  slug: geofabrik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Geofabrik — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: geofabrik-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 28.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 59.8
    developer_ergonomics: 11.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/geofabrik/geofabrik-2026-06-20T181750.png
security:
- kind: domain-security
  name: Geofabrik Domain Security
  slug: geofabrik-domain-security
  summary_line: TLSv1.3
slug: geofabrik
tags:
- OpenStreetMap
- Geospatial
- GIS
- Maps
- Downloads
- OSM
- Routing
- Geocoding
website: https://www.geofabrik.de
---
