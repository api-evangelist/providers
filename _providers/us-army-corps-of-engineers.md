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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US Army Corps of Engineers Agentic Access
  operation_count: 9
  slug: us-army-corps-of-engineers-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: The National Inventory of Dams (NID) API provides access to the comprehensive database of US dams maintained by the US Army Corps of Engineers. The database contains information on over 70 data fields
  name: USACE National Inventory of Dams API
  slug: usace-national-inventory-of-dams
- description: 'The USACE Open Data program provides public access to geospatial data, regulatory permit information, and other datasets maintained by the US Army Corps of Engineers. Data is available through ArcGIS '
  name: USACE Open Data
  slug: usace-open-data
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Catalog API from US Army Corps of Engineers — 1 operation(s) for catalog.
  name: US Army Corps of Engineers Catalog API
  slug: us-army-corps-of-engineers-catalog-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Levels API from US Army Corps of Engineers — 1 operation(s) for levels.
  name: US Army Corps of Engineers Levels API
  slug: us-army-corps-of-engineers-levels-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Locations API from US Army Corps of Engineers — 2 operation(s) for locations.
  name: US Army Corps of Engineers Locations API
  slug: us-army-corps-of-engineers-locations-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  conformant_ops: 0
  description: The Offices API from US Army Corps of Engineers — 1 operation(s) for offices.
  name: US Army Corps of Engineers Offices API
  slug: us-army-corps-of-engineers-offices-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Ratings API from US Army Corps of Engineers — 1 operation(s) for ratings.
  name: US Army Corps of Engineers Ratings API
  slug: us-army-corps-of-engineers-ratings-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Reservoirs API from US Army Corps of Engineers — 1 operation(s) for reservoirs.
  name: US Army Corps of Engineers Reservoirs API
  slug: us-army-corps-of-engineers-reservoirs-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data
  baseurl_source: declared
  description: The Time Series API from US Army Corps of Engineers — 2 operation(s) for time series.
  name: US Army Corps of Engineers Time Series API
  slug: us-army-corps-of-engineers-time-series-api
artifact_total: 30
collections:
- collection_type: open
  name: USACE CWMS Data Catalog API
  slug: open-us-army-corps-of-engineers-catalog-api
- collection_type: open
  name: USACE CWMS Data Catalog Levels API
  slug: open-us-army-corps-of-engineers-levels-api
- collection_type: open
  name: USACE CWMS Data Catalog Locations API
  slug: open-us-army-corps-of-engineers-locations-api
- collection_type: open
  name: USACE CWMS Data Catalog Offices API
  slug: open-us-army-corps-of-engineers-offices-api
- collection_type: open
  name: USACE CWMS Data Catalog Ratings API
  slug: open-us-army-corps-of-engineers-ratings-api
- collection_type: open
  name: USACE CWMS Data Catalog Reservoirs API
  slug: open-us-army-corps-of-engineers-reservoirs-api
- collection_type: open
  name: USACE CWMS Data Catalog Timeseries API
  slug: open-us-army-corps-of-engineers-timeseries-api
- collection_type: open
  name: USACE CWMS Data API
  slug: open-usace-cwms-data
common:
- group: commercial
  href: https://artifacts.apis.io/us-army-corps-of-engineers/plans/us-army-corps-of-engineers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-army-corps-of-engineers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-army-corps-of-engineers/rate-limits/us-army-corps-of-engineers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-army-corps-of-engineers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-army-corps-of-engineers/finops/us-army-corps-of-engineers-finops.yml
  title: ''
  type: FinOps
  url: finops/us-army-corps-of-engineers-finops.yml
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
  href: https://artifacts.apis.io/us-army-corps-of-engineers/agentic-access/us-army-corps-of-engineers-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-army-corps-of-engineers-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-army-corps-of-engineers/security/us-army-corps-of-engineers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-army-corps-of-engineers-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-army-corps-of-engineers
created: '2024-11-21'
description: The US Army Corps of Engineers is a federal agency that plays a critical role in managing the nation's water resources and infrastructure. They are responsible for building and maintaining dams, levees, and flood control systems, overseeing construction of ports, harbors, and waterways, and providing engineering support to military operations. USACE publishes open APIs including the CWMS Data API for water management timeseries data, the National Inventory of Dams API, and open geospatial datasets.
examples:
- key_count: 2
  name: Usace Cwms Data Get Locations Example
  slug: usace-cwms-data-get-locations-example
- key_count: 2
  name: Usace Cwms Data Get Timeseries Example
  slug: usace-cwms-data-get-timeseries-example
finops:
- has_sources: false
  method: generated
  name: US Army Corps of Engineers Finops
  primary_unit: request
  service_category: API
  slug: us-army-corps-of-engineers-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-army-corps-of-engineers.png
json_schemas:
- name: USACE CWMS Location
  property_count: 16
  slug: usace-location
- name: USACE CWMS Timeseries
  property_count: 8
  slug: usace-timeseries
json_structures:
- name: Usace Timeseries Structure
  property_count: 0
  slug: usace-timeseries-structure
jsonld:
- class_count: 30
  name: Us Army Corps Of Engineers Context
  property_count: 3
  slug: us-army-corps-of-engineers-context
layout: provider
modified: '2026-05-19'
name: US Army Corps of Engineers
nav: Providers
network: true
overview: 'US Army Corps of Engineers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Catalog API, Levels API, Locations API, and 6 more. Tagged areas include Water Resources, Federal Government, Military Engineering, Infrastructure, and Open Data.


  The US Army Corps of Engineers catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: US Army Corps of Engineers Plans Pricing
  plan_count: 3
  slug: us-army-corps-of-engineers-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: US Army Corps of Engineers Rate Limits
  slug: us-army-corps-of-engineers-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Army Corps of Engineers — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-army-corps-of-engineers-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: US Army Corps of Engineers — usace cwms data rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: usace-cwms-data-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    - against: base
      contribution: 2.02
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 29.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 50.0
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-army-corps-of-engineers/us-army-corps-of-engineers-2026-06-20T200546.png
security:
- kind: domain-security
  name: US Army Corps of Engineers Domain Security
  slug: us-army-corps-of-engineers-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-army-corps-of-engineers
tags:
- Water Resources
- Federal Government
- Military Engineering
- Infrastructure
- Open Data
- Geospatial Data
---
