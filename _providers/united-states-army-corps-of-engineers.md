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
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: United States Army Corps of Engineers Agentic Access
  operation_count: 20
  slug: united-states-army-corps-of-engineers-agentic-access
  summary_line: 20 operations · 3 acting
api_count: 1
apis:
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  conformant_ops: 0
  description: River basin information
  name: United States Army Corps of Engineers Basins API
  slug: united-states-army-corps-of-engineers-basins-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: Browse available data in the CWMS catalog
  name: United States Army Corps of Engineers Catalog API
  slug: united-states-army-corps-of-engineers-catalog-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  conformant_ops: 0
  description: Forecast instances and specifications
  name: United States Army Corps of Engineers Forecasts API
  slug: united-states-army-corps-of-engineers-forecasts-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: Location levels and stage-discharge relationships
  name: United States Army Corps of Engineers Levels API
  slug: united-states-army-corps-of-engineers-levels-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: USACE location data including dams, reservoirs, streamgages, and sites
  name: United States Army Corps of Engineers Locations API
  slug: united-states-army-corps-of-engineers-locations-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  conformant_ops: 0
  description: Physical parameters and units
  name: United States Army Corps of Engineers Parameters API
  slug: united-states-army-corps-of-engineers-parameters-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: USACE project management including locks, gates, turbines, and outlets
  name: United States Army Corps of Engineers Projects API
  slug: united-states-army-corps-of-engineers-projects-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: Rating tables for converting between measured values
  name: United States Army Corps of Engineers Ratings API
  slug: united-states-army-corps-of-engineers-ratings-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: Time series data retrieval and management
  name: United States Army Corps of Engineers Time Series API
  slug: united-states-army-corps-of-engineers-time-series-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: API version information
  name: United States Army Corps of Engineers Version API
  slug: united-states-army-corps-of-engineers-version-api
artifact_total: 37
collections:
- collection_type: open
  name: CWMS Data API
  slug: open-cwms-data-api
- collection_type: open
  name: CWMS Data Basins API
  slug: open-united-states-army-corps-of-engineers-basins-api
- collection_type: open
  name: CWMS Data Basins Catalog API
  slug: open-united-states-army-corps-of-engineers-catalog-api
- collection_type: open
  name: CWMS Data Basins Forecasts API
  slug: open-united-states-army-corps-of-engineers-forecasts-api
- collection_type: open
  name: CWMS Data Basins Levels API
  slug: open-united-states-army-corps-of-engineers-levels-api
- collection_type: open
  name: CWMS Data Basins Locations API
  slug: open-united-states-army-corps-of-engineers-locations-api
- collection_type: open
  name: CWMS Data Basins Parameters API
  slug: open-united-states-army-corps-of-engineers-parameters-api
- collection_type: open
  name: CWMS Data Basins Projects API
  slug: open-united-states-army-corps-of-engineers-projects-api
- collection_type: open
  name: CWMS Data Basins Ratings API
  slug: open-united-states-army-corps-of-engineers-ratings-api
- collection_type: open
  name: CWMS Data Basins Time Series API
  slug: open-united-states-army-corps-of-engineers-time-series-api
- collection_type: open
  name: CWMS Data Basins Version API
  slug: open-united-states-army-corps-of-engineers-version-api
common:
- group: commercial
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/plans/united-states-army-corps-of-engineers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-states-army-corps-of-engineers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/rate-limits/united-states-army-corps-of-engineers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-states-army-corps-of-engineers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/finops/united-states-army-corps-of-engineers-finops.yml
  title: ''
  type: FinOps
  url: finops/united-states-army-corps-of-engineers-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/USACE/cwms-data-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/USACE/cwms-data-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/USACE/cwms-data-api/blob/develop/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/USACE/cwms-data-api/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/agentic-access/united-states-army-corps-of-engineers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-states-army-corps-of-engineers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/security/united-states-army-corps-of-engineers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-states-army-corps-of-engineers-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-states-army-corps-of-engineers/authentication/united-states-army-corps-of-engineers-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-states-army-corps-of-engineers-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-army-corps-of-engineers
- group: company
  title: ''
  type: Website
  url: https://www.usace.army.mil/
- group: other
  title: ''
  type: OpenData
  url: https://www.usace.army.mil/open/
- group: other
  title: ''
  type: GeospatialData
  url: https://geospatial-usace.opendata.arcgis.com/
- group: other
  title: ''
  type: WaterData
  url: https://water.usace.army.mil/data
- group: build
  title: ''
  type: DigitalLibrary
  url: https://usace.contentdm.oclc.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/USACE
- group: other
  title: ''
  type: PermitsData
  url: https://permits.ops.usace.army.mil/
created: '2024-12-25'
description: The U.S. Army Corps of Engineers (USACE) provides engineering and construction services for the nation, managing water resources, infrastructure, and environmental projects. USACE operates the Corps Water Management System (CWMS) Data API, a RESTful service for accessing real-time and historical water management data including time series measurements, location information, ratings, forecasts, and project data for USACE-managed water resources across the United States.
examples:
- key_count: 2
  name: Cwms Data Api Getcatalog Example
  slug: cwms-data-api-getCatalog-example
- key_count: 2
  name: Cwms Data Api Getlocations Example
  slug: cwms-data-api-getLocations-example
- key_count: 2
  name: Cwms Data Api Gettimeseries Example
  slug: cwms-data-api-getTimeSeries-example
finops:
- has_sources: false
  method: generated
  name: United States Army Corps of Engineers Finops
  primary_unit: request
  service_category: API
  slug: united-states-army-corps-of-engineers-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-states-army-corps-of-engineers.png
json_schemas:
- name: CWMS Location
  property_count: 18
  slug: cwms-data-api-location
- name: CWMS Time Series
  property_count: 10
  slug: cwms-data-api-timeseries
json_structures:
- name: Cwms Data Api Location Structure
  property_count: 0
  slug: cwms-data-api-location-structure
- name: Cwms Data Api Timeseries Structure
  property_count: 0
  slug: cwms-data-api-timeseries-structure
jsonld:
- class_count: 4
  name: United States Army Corps Of Engineers Context
  property_count: 24
  slug: united-states-army-corps-of-engineers-context
layout: provider
modified: '2026-05-19'
name: United States Army Corps of Engineers
nav: Providers
network: true
overview: 'United States Army Corps of Engineers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Basins API, Catalog API, Forecasts API, and 7 more. Tagged areas include Engineering, Federal Government, Water Resources, Hydrology, and Civil Engineering.


  The United States Army Corps of Engineers catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United States Army Corps of Engineers'' developer surface includes authentication, GitHub presence, and 16 more developer resources.'
plans:
- name: United States Army Corps of Engineers Plans Pricing
  plan_count: 3
  slug: united-states-army-corps-of-engineers-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: United States Army Corps of Engineers Rate Limits
  slug: united-states-army-corps-of-engineers-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: United States Army Corps of Engineers — cwms data api rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: cwms-data-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United States Army Corps of Engineers — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-states-army-corps-of-engineers-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.3
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 1.69
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 50.0
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/united-states-army-corps-of-engineers/united-states-army-corps-of-engineers-2026-06-20T200046.png
security:
- kind: authentication
  name: United States Army Corps of Engineers Authentication
  slug: united-states-army-corps-of-engineers-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: United States Army Corps of Engineers Domain Security
  slug: united-states-army-corps-of-engineers-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: united-states-army-corps-of-engineers
tags:
- Engineering
- Federal Government
- Water Resources
- Hydrology
- Civil Engineering
website: https://www.usace.army.mil/
---
