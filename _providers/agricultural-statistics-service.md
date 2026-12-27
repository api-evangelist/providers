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
    pagination_ratio: false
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agricultural Statistics Service Agentic Access
  operation_count: 3
  slug: agricultural-statistics-service-agentic-access
  summary_line: 3 operations
api_count: 5
apis:
- description: The CroplandCROS API provides access to the Cropland Data Layer (CDL), a crop-specific land cover data layer with 30-meter spatial resolution covering the continental United States. Historical CDL dat
  name: USDA NASS CroplandCROS API
  slug: cropland-cros-api
- description: The VegScape API delivers vegetation condition indices at 250-meter spatial resolution covering the continental United States. Data includes daily and weekly vegetation index composites available sinc
  name: USDA NASS VegScape API
  slug: vegscape-api
- description: The Crop CASMA API provides programmatic access to crop vegetation and soil moisture conditions using NASA SMAP and MODIS satellite data for agricultural drought monitoring and crop condition analysis
  name: USDA NASS Crop CASMA API
  slug: crop-casma-api
- baseURL: https://quickstats.nass.usda.gov/api
  baseurl_source: declared
  description: Parameter value discovery for query building
  name: Agricultural Statistics Service Parameters API
  slug: agricultural-statistics-service-parameters-api
- baseURL: https://quickstats.nass.usda.gov/api
  baseurl_source: declared
  description: Agricultural statistics data retrieval and filtering
  name: Agricultural Statistics Service Statistics API
  slug: agricultural-statistics-service-statistics-api
artifact_total: 49
collections:
- collection_type: postman
  name: USDA NASS QuickStats Parameters API
  slug: postman-agricultural-statistics-service-parameters-api
- collection_type: postman
  name: USDA NASS QuickStats Parameters Statistics API
  slug: postman-agricultural-statistics-service-statistics-api
- collection_type: open
  name: USDA NASS QuickStats Parameters API
  slug: open-agricultural-statistics-service-parameters-api
- collection_type: open
  name: USDA NASS QuickStats Parameters Statistics API
  slug: open-agricultural-statistics-service-statistics-api
common:
- group: commercial
  href: https://artifacts.apis.io/agricultural-statistics-service/plans/agricultural-statistics-service-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agricultural-statistics-service-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agricultural-statistics-service/rate-limits/agricultural-statistics-service-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agricultural-statistics-service-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agricultural-statistics-service/finops/agricultural-statistics-service-finops.yml
  title: ''
  type: FinOps
  url: finops/agricultural-statistics-service-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/agricultural-statistics-service/overview
- group: agent
  href: https://artifacts.apis.io/agricultural-statistics-service/agentic-access/agricultural-statistics-service-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agricultural-statistics-service-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agricultural-statistics-service/security/agricultural-statistics-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agricultural-statistics-service-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agricultural-statistics-service/authentication/agricultural-statistics-service-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agricultural-statistics-service-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nass.usda.gov/rss/news.xml
- group: company
  title: ''
  type: Website
  url: https://www.nass.usda.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.nass.usda.gov/developer/index.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usda.gov/policies-and-links
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usda.gov/privacy-policy
- group: design
  href: https://artifacts.apis.io/agricultural-statistics-service/rules/agricultural-statistics-service-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agricultural-statistics-service-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agricultural-statistics-service/vocabulary/agricultural-statistics-service-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/agricultural-statistics-service-vocabulary.yaml
created: '2024-12-03'
description: The National Agricultural Statistics Service (NASS) is an agency of the United States Department of Agriculture (USDA) whose mission is to support the United States, its agricultural sector, and rural communities by providing accurate, objective, and meaningful statistical information and services. NASS operates the QuickStats API for programmatic access to agricultural survey and census data, as well as geospatial APIs for cropland data, vegetation conditions, and crop moisture monitoring covering the continental United States.
examples:
- key_count: 1
  name: Quickstats Api Count Response Example
  slug: quickstats-api-count-response-example
- key_count: 2
  name: Quickstats Api Error Response Example
  slug: quickstats-api-error-response-example
- key_count: 1
  name: Quickstats Api Param Values Response Example
  slug: quickstats-api-param-values-response-example
- key_count: 18
  name: Quickstats Api Statistics Record Example
  slug: quickstats-api-statistics-record-example
- key_count: 1
  name: Quickstats Api Statistics Response Example
  slug: quickstats-api-statistics-response-example
features:
- description: All API access requires registration and an API key obtained by agreeing to NASS Terms of Service.
  name: API Key Authentication
- description: The QuickStats API supports JSON, XML, and CSV response formats with optional JSONP callback support.
  name: Multiple Output Formats
- description: Support for comparison operators including GE, LE, GT, LT, NE, LIKE, and NOT_LIKE for flexible data filtering.
  name: Rich Query Operators
- description: Access to the complete Census of Agriculture and annual survey estimates covering all major commodity types.
  name: Agricultural Census Data
- description: Geospatial APIs provide 30-meter and 250-meter resolution data layers covering the entire continental United States.
  name: Geospatial Data Coverage
- description: Access to historical agricultural statistics and cropland data extending back to 1997 for select states.
  name: Historical Time Series
finops:
- has_sources: false
  method: generated
  name: Agricultural Statistics Service Finops
  primary_unit: request
  service_category: API
  slug: agricultural-statistics-service-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agricultural-statistics-service.png
integrations:
- description: Open-source R package for accessing NASS QuickStats API data directly within R statistical computing environments.
  name: R Package rnassqs
- description: Python package providing programmatic access to the USDA NASS QuickStats API for data analysis workflows.
  name: Python Package usdarnass
- description: NASS Quick Stats datasets are cataloged on catalog.data.gov for broader federal data discovery.
  name: data.gov Catalog
- description: Crop CASMA integrates NASA SMAP satellite data for soil moisture monitoring.
  name: NASA SMAP
json_schemas:
- name: Count Response
  property_count: 1
  slug: quickstats-api-count-response
- name: Error Response
  property_count: 2
  slug: quickstats-api-error-response
- name: Parameter Values Response
  property_count: 1
  slug: quickstats-api-param-values-response
- name: Statistics Record
  property_count: 18
  slug: quickstats-api-statistics-record
- name: Statistics Response
  property_count: 1
  slug: quickstats-api-statistics-response
json_structures:
- name: Quickstats Api Count Response Structure
  property_count: 1
  slug: quickstats-api-count-response-structure
- name: Quickstats Api Error Response Structure
  property_count: 2
  slug: quickstats-api-error-response-structure
- name: Quickstats Api Param Values Response Structure
  property_count: 1
  slug: quickstats-api-param-values-response-structure
- name: Quickstats Api Statistics Record Structure
  property_count: 18
  slug: quickstats-api-statistics-record-structure
- name: Quickstats Api Statistics Response Structure
  property_count: 1
  slug: quickstats-api-statistics-response-structure
jsonld:
- class_count: 5
  name: Agricultural Statistics Service Quickstats Api Context
  property_count: 23
  slug: agricultural-statistics-service-quickstats-api-context
layout: provider
modified: '2026-05-19'
name: Agricultural Statistics Service
nav: Providers
network: true
overview: 'Agricultural Statistics Service is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Parameters API, Statistics API, and 3 more. Tagged areas include Agriculture, Federal Government, Statistics, Open Data, and Geospatial.


  The Agricultural Statistics Service catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Agricultural Statistics Service''s developer surface includes authentication, engineering blog, developer portal, and 12 more developer resources.'
plans:
- name: Agricultural Statistics Service Plans Pricing
  plan_count: 3
  slug: agricultural-statistics-service-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Agricultural Statistics Service Rate Limits
  slug: agricultural-statistics-service-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agricultural Statistics Service — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agricultural-statistics-service-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Agricultural Statistics Service API Rules
  rule_count: 27
  severity_counts:
    error: 11
    hint: 0
    info: 0
    warn: 16
  slug: agricultural-statistics-service-spectral-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    base: 32.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 75.0
    catalog_earned_first_party: 0.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 32.0
    developer_ergonomics: 40.7
    discoverability: 71.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agricultural-statistics-service/agricultural-statistics-service-2026-06-20T170425.png
security:
- kind: authentication
  name: Agricultural Statistics Service Authentication
  slug: agricultural-statistics-service-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agricultural Statistics Service Domain Security
  slug: agricultural-statistics-service-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: agricultural-statistics-service
tags:
- Agriculture
- Federal Government
- Statistics
- Open Data
- Geospatial
use_cases:
- description: Query crop production estimates by commodity, year, and location for market analysis and supply forecasting.
  name: Crop Production Analysis
- description: Access livestock inventory and production statistics at state and county levels for supply chain planning.
  name: Livestock Population Monitoring
- description: Use the CroplandCROS API to integrate 30-meter resolution cropland data into GIS applications and land use analysis.
  name: Geospatial Cropland Mapping
- description: Monitor crop condition and soil moisture via the Crop CASMA API to assess drought impacts on agricultural production.
  name: Agricultural Drought Monitoring
- description: Access the full Quick Stats database for academic research on agricultural trends, productivity, and policy analysis.
  name: Agricultural Research
- description: Combine crop production, livestock, and vegetation data to assess regional and national food security conditions.
  name: Food Security Assessment
website: https://www.nass.usda.gov/
---
