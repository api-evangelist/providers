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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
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
artifact_total: 18
collections:
- collection_type: open
  name: Geofabrik Download Downloads API
  slug: open-geofabrik-downloads-api
- collection_type: open
  name: Geofabrik Download Downloads Index API
  slug: open-geofabrik-index-api
common:
- group: design
  href: https://artifacts.apis.io/geofabrik/rules/geofabrik-rules.yml
  title: ''
  type: Spectral
  url: rules/geofabrik-rules.yml
- group: design
  href: https://artifacts.apis.io/geofabrik/rules/geofabrik-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/geofabrik-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/geofabrik/json-ld/geofabrik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geofabrik-context.jsonld
- group: design
  href: https://artifacts.apis.io/geofabrik/vocabulary/geofabrik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geofabrik-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geofabrik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geofabrik/data-model/geofabrik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geofabrik-data-model.yml
- group: design
  href: https://artifacts.apis.io/geofabrik/errors/geofabrik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geofabrik-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geofabrik/conformance/geofabrik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geofabrik-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geofabrik/well-known/geofabrik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geofabrik-well-known.yml
- group: other
  href: https://artifacts.apis.io/geofabrik/hosts/geofabrik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geofabrik-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.overpass-api.de/overpass-doc/de/more_info/setup.html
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
coverage:
  checked: '2026-12-09'
  detail: Documentation pages exist but provide no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://download.geofabrik.de/technical.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Geofabrik is a geographic data processing company specializing in OpenStreetMap data extraction, processing, and distribution. Their download REST API provides daily-updated OSM extracts in PBF, shapefile, and GeoPackage formats for every region of the world, alongside paid managed services for geocoding (Nominatim/Photon), routing (OSRM/GraphHopper), and the Overpass API for advanced OSM queries. All public downloads are free under the ODbL 1.0 license. Geofabrik also contributes to the OSM community through data updates, tool development, and support for humanitarian mapping projects, ensuring high‑quality geographic data for developers and researchers worldwide.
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
- name: ExtractIndexNoGeom
  property_count: 2
  slug: geofabrik-extract-index-no-geom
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


  The Geofabrik catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Geofabrik''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Geofabrik Plans Pricing
  plan_count: 5
  slug: geofabrik-plans-pricing
random_paper: 18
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
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Geofabrik API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: geofabrik-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 67.1
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
