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
  name: US Department of Defense Agentic Access
  operation_count: 16
  slug: us-department-of-defense-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: The USACE Lock Performance Monitoring System (LPMS) API provides data on inland waterway lock operations across the US Army Corps of Engineers lock system. Endpoints return XML data for lock queue rep
  name: USACE Lock Performance Monitoring System API
  slug: lpms-api
- description: The Department of Defense Data Portal features APIs enabling access to DoD open data across military branches, agencies, and programs. The portal surfaces selected APIs from the DoD's data strategy in
  name: DoD Data Portal
  slug: defense-data-gov
- description: The Department of Defense Open Data Platform (data.mil) provides access to unclassified DoD datasets and data services supporting defense research, policy analysis, and public accountability.
  name: DoD Open Data Platform
  slug: dod-open-data
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: Data catalog and discovery
  name: US Department of Defense Catalog API
  slug: us-department-of-defense-catalog-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: Location levels and pool data
  name: US Department of Defense Levels API
  slug: us-department-of-defense-levels-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: CWMS monitoring locations and metadata
  name: US Department of Defense Locations API
  slug: us-department-of-defense-locations-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: Field measurements and observations
  name: US Department of Defense Measurements API
  slug: us-department-of-defense-measurements-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: USACE district offices
  name: US Department of Defense Offices API
  slug: us-department-of-defense-offices-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: USACE projects and reservoirs
  name: US Department of Defense Projects API
  slug: us-department-of-defense-projects-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: Rating curves and tables
  name: US Department of Defense Ratings API
  slug: us-department-of-defense-ratings-api
- baseURL: https://cwms-data.usace.army.mil/cwms-data/api/latest
  baseurl_source: spec
  description: Time series data retrieval and management
  name: US Department of Defense Time Series API
  slug: us-department-of-defense-time-series-api
artifact_total: 31
collections:
- collection_type: open
  name: USACE Corps Water Management System Data Catalog API
  slug: open-us-department-of-defense-catalog-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Levels API
  slug: open-us-department-of-defense-levels-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Locations API
  slug: open-us-department-of-defense-locations-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Measurements API
  slug: open-us-department-of-defense-measurements-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Offices API
  slug: open-us-department-of-defense-offices-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Projects API
  slug: open-us-department-of-defense-projects-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Ratings API
  slug: open-us-department-of-defense-ratings-api
- collection_type: open
  name: USACE Corps Water Management System Data Catalog Time Series API
  slug: open-us-department-of-defense-time-series-api
- collection_type: open
  name: USACE Corps Water Management System Data API
  slug: open-usace-cwms-data-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-department-of-defense/plans/us-department-of-defense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-department-of-defense-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-department-of-defense/rate-limits/us-department-of-defense-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-department-of-defense-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-department-of-defense/finops/us-department-of-defense-finops.yml
  title: ''
  type: FinOps
  url: finops/us-department-of-defense-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-department-of-defense/agentic-access/us-department-of-defense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-department-of-defense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-department-of-defense/security/us-department-of-defense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-department-of-defense-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-states-department-of-defense
created: '2024-12-03'
description: The US Department of Defense is responsible for providing the military forces needed to deter war and protect the security of the United States. This includes overseeing the Army, Navy, Marine Corps, and Air Force, as well as coordinating with other defense agencies and organizations. The Department of Defense also plays a critical role in developing military strategies, acquiring and maintaining weapons and equipment, and ensuring the readiness and effectiveness of the armed forces. The DoD's data strategy initiatives have led to the publication of multiple public APIs including the USACE Corps Water Management System API, Lock Performance Monitoring System, and the DoD open data portal.
examples:
- key_count: 3
  name: Usace Cwms Get Timeseries Example
  slug: usace-cwms-get-timeseries-example
finops:
- has_sources: false
  method: generated
  name: US Department of Defense Finops
  primary_unit: request
  service_category: API
  slug: us-department-of-defense-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-department-of-defense.png
json_schemas:
- name: USACE CWMS Time Series Response
  property_count: 10
  slug: usace-cwms-timeseries
json_structures:
- name: Usace Cwms Timeseries Structure
  property_count: 0
  slug: usace-cwms-timeseries-structure
jsonld:
- class_count: 22
  name: Us Department Of Defense Context
  property_count: 2
  slug: us-department-of-defense-context
layout: provider
modified: '2026-05-19'
name: US Department of Defense
nav: Providers
network: true
overview: 'US Department of Defense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Catalog API, Levels API, Locations API, and 8 more. Tagged areas include Federal Government, Defense, Military, Water Management, and Waterways.


  The US Department of Defense catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: US Department of Defense Plans Pricing
  plan_count: 3
  slug: us-department-of-defense-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: US Department of Defense Rate Limits
  slug: us-department-of-defense-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Department of Defense — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-department-of-defense-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: US Department of Defense — usace cwms data api rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 6
  slug: usace-cwms-data-api-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 27.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.57
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.9
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
screenshot: https://apis.io/screenshots/us-department-of-defense/us-department-of-defense-2026-06-20T200627.png
security:
- kind: domain-security
  name: US Department of Defense Domain Security
  slug: us-department-of-defense-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: us-department-of-defense
tags:
- Federal Government
- Defense
- Military
- Water Management
- Waterways
- Open Data
---
