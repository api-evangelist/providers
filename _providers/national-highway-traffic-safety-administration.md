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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 17.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: National Highway Traffic Safety Administration Agentic Access
  operation_count: 24
  slug: national-highway-traffic-safety-administration-agentic-access
  summary_line: 24 operations · 1 acting
api_count: 1
apis:
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Equipment, parts, and Canadian vehicle specifications
  name: National Highway Traffic Safety Administration Equipment API
  slug: national-highway-traffic-safety-administration-equipment-api
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Endpoints for vehicle make and model information
  name: National Highway Traffic Safety Administration Makes and Models API
  slug: national-highway-traffic-safety-administration-makes-and-models-api
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Endpoints for manufacturer and World Manufacturer Identifier (WMI) data
  name: National Highway Traffic Safety Administration Manufacturers API
  slug: national-highway-traffic-safety-administration-manufacturers-api
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Reference variables and value lists
  name: National Highway Traffic Safety Administration Reference API
  slug: national-highway-traffic-safety-administration-reference-api
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Endpoints related to vehicle types
  name: National Highway Traffic Safety Administration Vehicle Types API
  slug: national-highway-traffic-safety-administration-vehicle-types-api
- baseURL: https://vpic.nhtsa.dot.gov/api/vehicles
  baseurl_source: declared
  description: Endpoints for decoding Vehicle Identification Numbers
  name: National Highway Traffic Safety Administration VIN Decoding API
  slug: national-highway-traffic-safety-administration-vin-decoding-api
artifact_total: 19
collections:
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment API
  slug: open-national-highway-traffic-safety-administration-equipment-api
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment Makes and Models API
  slug: open-national-highway-traffic-safety-administration-makes-and-models-api
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment Manufacturers API
  slug: open-national-highway-traffic-safety-administration-manufacturers-api
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment Reference API
  slug: open-national-highway-traffic-safety-administration-reference-api
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment Vehicle Types API
  slug: open-national-highway-traffic-safety-administration-vehicle-types-api
- collection_type: open
  name: NHTSA vPIC Vehicle Equipment VIN Decoding API
  slug: open-national-highway-traffic-safety-administration-vin-decoding-api
- collection_type: open
  name: NHTSA vPIC Vehicle API
  slug: open-national-highway-traffic-safety-administration
common:
- group: commercial
  href: https://artifacts.apis.io/national-highway-traffic-safety-administration/plans/national-highway-traffic-safety-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-highway-traffic-safety-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-highway-traffic-safety-administration/rate-limits/national-highway-traffic-safety-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-highway-traffic-safety-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-highway-traffic-safety-administration/finops/national-highway-traffic-safety-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/national-highway-traffic-safety-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/national-highway-traffic-safety-administration/agentic-access/national-highway-traffic-safety-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-highway-traffic-safety-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-highway-traffic-safety-administration/security/national-highway-traffic-safety-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-highway-traffic-safety-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-highway-traffic-safety-administration-nhtsa
- group: company
  title: ''
  type: Website
  url: https://www.nhtsa.gov/
- group: start
  title: ''
  type: Portal
  url: https://vpic.nhtsa.dot.gov/api/
created: '2024-03-30'
description: The National Highway Traffic Safety Administration (NHTSA) provides APIs for vehicle safety information including vehicle recall data and the Product Information Catalog Vehicle Listing (vPIC) for decoding Vehicle Identification Numbers (VINs) and accessing vehicle specifications submitted by manufacturers.
finops:
- has_sources: false
  method: generated
  name: National Highway Traffic Safety Administration Finops
  primary_unit: request
  service_category: API
  slug: national-highway-traffic-safety-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-highway-traffic-safety-administration.png
layout: provider
modified: '2026-05-19'
name: National Highway Traffic Safety Administration
nav: Providers
network: true
overview: 'National Highway Traffic Safety Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Equipment API, Makes and Models API, Manufacturers API, and 3 more. Tagged areas include Federal Government, Safety, Transportation, and Vehicles.


  The National Highway Traffic Safety Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  National Highway Traffic Safety Administration''s developer surface includes developer portal and 7 more developer resources.'
plans:
- name: National Highway Traffic Safety Administration Plans Pricing
  plan_count: 3
  slug: national-highway-traffic-safety-administration-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: National Highway Traffic Safety Administration Rate Limits
  slug: national-highway-traffic-safety-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: National Highway Traffic Safety Administration API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: national-highway-traffic-safety-administration-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.4
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/national-highway-traffic-safety-administration/national-highway-traffic-safety-administration-2026-06-20T190021.png
security:
- kind: domain-security
  name: National Highway Traffic Safety Administration Domain Security
  slug: national-highway-traffic-safety-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-highway-traffic-safety-administration
tags:
- Federal Government
- Safety
- Transportation
- Vehicles
website: https://www.nhtsa.gov/
---
