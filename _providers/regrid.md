---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Regrid Agentic Access
  operation_count: 22
  slug: regrid-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- description: Tile Map Service (TMS) providing interactive vector and raster map layers of the full Regrid parcel dataset for embedding in web and mobile mapping applications. Supports both Standard and Premium sch
  name: Regrid Tile API
  slug: regrid-tile-api
- description: API delivering building footprint geometries matched to parcel records, including building square footage and building count per parcel.
  name: Regrid Matched Building Footprints API
  slug: regrid-matched-building-footprints-api
- description: API providing standardized zoning data and classifications covering major US metropolitan areas, matched to parcel records.
  name: Regrid Standardized Zoning API
  slug: regrid-standardized-zoning-api
- description: API providing current owner information and deeded property details with daily refresh cycles for up-to-date ownership tracking.
  name: Regrid Daily Ownership Updates API
  slug: regrid-daily-ownership-updates-api
- baseURL: https://app.regrid.com
  baseurl_source: declared
  description: Coverage, usage, and data quality endpoints
  name: Regrid Metadata API
  slug: regrid-metadata-api
- baseURL: https://app.regrid.com
  baseurl_source: declared
  description: Filter parcel dataset by indexed schema attributes
  name: Regrid Parcel Query API
  slug: regrid-parcel-query-api
- baseURL: https://app.regrid.com
  baseurl_source: declared
  description: Search parcel records by various criteria
  name: Regrid Parcel Search API
  slug: regrid-parcel-search-api
- baseURL: https://app.regrid.com
  baseurl_source: declared
  description: Field schema definitions for parcel data products
  name: Regrid Schemas API
  slug: regrid-schemas-api
- baseURL: https://app.regrid.com
  baseurl_source: declared
  description: Address autocomplete suggestions
  name: Regrid Typeahead API
  slug: regrid-typeahead-api
artifact_total: 25
collections:
- collection_type: open
  name: Regrid Parcel Metadata API
  slug: open-regrid-metadata-api
- collection_type: open
  name: Regrid Parcel Metadata Parcel Query API
  slug: open-regrid-parcel-query-api
- collection_type: open
  name: Regrid Parcel Metadata Parcel Search API
  slug: open-regrid-parcel-search-api
- collection_type: open
  name: Regrid Parcel Metadata Schemas API
  slug: open-regrid-schemas-api
- collection_type: open
  name: Regrid Parcel Metadata Typeahead API
  slug: open-regrid-typeahead-api
common:
- group: agent
  href: https://artifacts.apis.io/regrid/agentic-access/regrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regrid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/regrid/security/regrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regrid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/regrid/authentication/regrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regrid-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://regrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.regrid.com/api/section/parcel-api
- group: commercial
  title: ''
  type: Pricing
  url: https://app.regrid.com/api/plans
- group: company
  title: ''
  type: Blog
  url: https://regrid.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.regrid.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regridapp
- group: other
  title: ''
  type: X
  url: https://x.com/regridapp
- group: commercial
  href: https://artifacts.apis.io/regrid/plans/regrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regrid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/regrid/rate-limits/regrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regrid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regrid/finops/regrid-finops.yml
  title: ''
  type: FinOps
  url: finops/regrid-finops.yml
- group: design
  href: https://artifacts.apis.io/regrid/vocabulary/regrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regrid-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/regrid/json-schema/regrid-parcel-properties.json
  title: ''
  type: JSONSchema
  url: json-schema/regrid-parcel-properties.json
- group: design
  href: https://artifacts.apis.io/regrid/json-ld/regrid-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/regrid-context.jsonld
- group: build
  href: https://artifacts.apis.io/regrid/examples/parcel-point-lookup-response.json
  title: ''
  type: Examples
  url: examples/parcel-point-lookup-response.json
- group: build
  href: https://artifacts.apis.io/regrid/examples/parcel-area-search-request.json
  title: ''
  type: Examples
  url: examples/parcel-area-search-request.json
created: 2026-06-12
description: Regrid is a national land parcel data platform providing REST APIs for querying parcel boundaries, ownership, zoning, assessed values, and deed records across all US counties and Canadian provinces. The platform offers a Parcel API for retrieving structured GeoJSON parcel records by location, address, APN, owner, or polygon area, alongside a Tile API delivering raster and vector map layers. Additional APIs cover matched secondary addresses, building footprints, standardized zoning, and daily ownership updates. Authentication uses API token parameters, billing is metered by parcel records returned, and self-serve monthly subscriptions are available in Standard and Premium schema tiers with enterprise custom packages also offered.
examples:
- key_count: 3
  name: Parcel Area Search Request
  slug: parcel-area-search-request
- key_count: 4
  name: Parcel Point Lookup Response
  slug: parcel-point-lookup-response
finops:
- has_sources: false
  method: generated
  name: Regrid Finops
  primary_unit: ''
  service_category: ''
  slug: regrid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regrid.png
json_schemas:
- name: Regrid Parcel Properties
  property_count: 53
  slug: regrid-parcel-properties
jsonld:
- class_count: 2
  name: Regrid Context
  property_count: 56
  slug: regrid-context
layout: provider
modified: '2026-06-12'
name: Regrid
nav: Providers
network: true
overview: 'Regrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Metadata API, Parcel Query API, Parcel Search API, and 6 more. Tagged areas include Land Data, Property Data, GeoJSON, Real Estate, and Zoning.


  The Regrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regrid''s developer surface includes authentication, documentation, pricing, engineering blog, code examples, and 13 more developer resources.'
plans:
- name: Regrid Plans Pricing
  plan_count: 4
  slug: regrid-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Regrid Rate Limits
  slug: regrid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Regrid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: regrid-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 62.4
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/regrid/regrid-2026-06-20T192759.png
security:
- kind: authentication
  name: Regrid Authentication
  slug: regrid-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Regrid Domain Security
  slug: regrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regrid
tags:
- Land Data
- Property Data
- GeoJSON
- Real Estate
- Zoning
- Ownership
- Geospatial
- Mapping
- Tiles
- Land Parcels
website: https://regrid.com
---
