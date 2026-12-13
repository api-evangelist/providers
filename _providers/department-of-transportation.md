---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Department of Transportation Agentic Access
  operation_count: 64
  slug: department-of-transportation-agentic-access
  summary_line: 64 operations · 1 acting
api_count: 6
apis:
- description: Public datasets and downloadable data products published by BTS.
  name: Bureau of Transportation Statistics Data Portal
  slug: bts-data-portal
- description: FRA Office of Safety Analysis - rail incident, accident, and inspection data.
  name: Federal Railroad Administration Safety Data
  slug: fra-safety-data
- description: Public-transportation operating, financial, and asset data submitted by transit agencies under the National Transit Database.
  name: Federal Transit Administration National Transit Database
  slug: fta-ntd-api
- description: Pipeline and Hazardous Materials Safety Administration incident, mileage, and operator data for U.S. pipelines.
  name: PHMSA Pipeline Safety Data
  slug: phmsa-pipeline-data
- baseURL: https://soa.smext.faa.gov/asws/api/airport/status
  baseurl_source: contract
  description: The Airport Status API from Department of Transportation — 1 operation(s) for airport status.
  name: Department of Transportation Airport Status API
  slug: department-of-transportation-airport-status-api
- baseURL: https://mobile.fmcsa.dot.gov/qc/services
  baseurl_source: contract
  description: Operating authority records
  name: Department of Transportation Authority API
  slug: department-of-transportation-authority-api
- baseURL: https://mobile.fmcsa.dot.gov/qc/services
  baseurl_source: contract
  description: Motor carrier lookups
  name: Department of Transportation Carriers API
  slug: department-of-transportation-carriers-api
- baseURL: https://api.nhtsa.gov
  baseurl_source: contract
  description: Consumer complaint data
  name: Department of Transportation Complaints API
  slug: department-of-transportation-complaints-api
- baseURL: https://mobile.fmcsa.dot.gov/qc/services
  baseurl_source: contract
  description: Crash data
  name: Department of Transportation Crashes API
  slug: department-of-transportation-crashes-api
- baseURL: https://mobile.fmcsa.dot.gov/qc/services
  baseurl_source: contract
  description: Roadside inspection data
  name: Department of Transportation Inspections API
  slug: department-of-transportation-inspections-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Vehicle makes
  name: Department of Transportation Makes API
  slug: department-of-transportation-makes-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Vehicle manufacturers
  name: Department of Transportation Manufacturers API
  slug: department-of-transportation-manufacturers-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Vehicle models
  name: Department of Transportation Models API
  slug: department-of-transportation-models-api
- baseURL: https://api.nhtsa.gov
  baseurl_source: contract
  description: 5-Star Safety Ratings
  name: Department of Transportation Ratings API
  slug: department-of-transportation-ratings-api
- baseURL: https://api.nhtsa.gov
  baseurl_source: contract
  description: Vehicle, equipment, child seat, and tire recalls
  name: Department of Transportation Recalls API
  slug: department-of-transportation-recalls-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Vehicle variable definitions
  name: Department of Transportation Vehicle Variables API
  slug: department-of-transportation-vehicle-variables-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Decode VINs into structured vehicle data
  name: Department of Transportation VIN Decode API
  slug: department-of-transportation-vin-decode-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: World Manufacturer Identifier (WMI) decoding
  name: Department of Transportation WMI API
  slug: department-of-transportation-wmi-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Child Seat search and list endpoints
  name: Department of Transportation Child Seats API
  slug: department-of-transportation-childseats-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Equipment search and list endpoints
  name: Department of Transportation Equipment API
  slug: department-of-transportation-equipment-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Early Warning Report endpoints
  name: Department of Transportation Ewr API
  slug: department-of-transportation-ewr-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Foreign Campaign search and list endpoints
  name: Department of Transportation Foreign Campaigns API
  slug: department-of-transportation-foreigncampaigns-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Recalls, Investigations, Complaints, and Manufacturer Communications
  name: Department of Transportation Safety Issues API
  slug: department-of-transportation-safetyissues-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Tire search and list endpoints
  name: Department of Transportation Tires API
  slug: department-of-transportation-tires-api
- baseURL: https://vpic.nhtsa.dot.gov/api
  baseurl_source: declared
  description: Vehicle search and list endpoints
  name: Department of Transportation Vehicles API
  slug: department-of-transportation-vehicles-api
artifact_total: 77
collections:
- collection_type: open
  name: FAA Airport Status API
  slug: open-department-of-transportation-airport-status-api
- collection_type: open
  name: FAA Airport Status Authority API
  slug: open-department-of-transportation-authority-api
- collection_type: open
  name: FAA Airport Status Carriers API
  slug: open-department-of-transportation-carriers-api
- collection_type: open
  name: FAA Airport Status Complaints API
  slug: open-department-of-transportation-complaints-api
- collection_type: open
  name: FAA Airport Status Crashes API
  slug: open-department-of-transportation-crashes-api
- collection_type: open
  name: FAA Airport Status Inspections API
  slug: open-department-of-transportation-inspections-api
- collection_type: open
  name: FAA Airport Status Makes API
  slug: open-department-of-transportation-makes-api
- collection_type: open
  name: FAA Airport Status Manufacturers API
  slug: open-department-of-transportation-manufacturers-api
- collection_type: open
  name: FAA Airport Status Models API
  slug: open-department-of-transportation-models-api
- collection_type: open
  name: FAA Airport Status Ratings API
  slug: open-department-of-transportation-ratings-api
- collection_type: open
  name: FAA Airport Status Recalls API
  slug: open-department-of-transportation-recalls-api
- collection_type: open
  name: FAA Airport Status Vehicle Variables API
  slug: open-department-of-transportation-vehicle-variables-api
- collection_type: open
  name: FAA Airport Status VIN Decode API
  slug: open-department-of-transportation-vin-decode-api
- collection_type: open
  name: FAA Airport Status WMI API
  slug: open-department-of-transportation-wmi-api
- collection_type: open
  name: FAA Airport Status API
  slug: open-faa-system-status-api
- collection_type: open
  name: FMCSA QCMobile API
  slug: open-fmcsa-qcmobile-api
- collection_type: open
  name: NHTSA Vehicle Safety API
  slug: open-nhtsa-recalls-api
- collection_type: open
  name: NHTSA vPIC (Vehicle Product Information Catalog) API
  slug: open-nhtsa-vpic-api
common:
- group: design
  href: https://artifacts.apis.io/department-of-transportation/rules/dot-rules.yml
  title: ''
  type: Spectral
  url: rules/dot-rules.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/rules/department-of-transportation-rules.yml
  title: ''
  type: Spectral
  url: rules/department-of-transportation-rules.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/rules/department-of-transportation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/department-of-transportation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/json-ld/dot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dot-context.jsonld
- group: design
  href: https://artifacts.apis.io/department-of-transportation/json-ld/department-of-transportation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/department-of-transportation-context.jsonld
- group: design
  href: https://artifacts.apis.io/department-of-transportation/vocabulary/dot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/vocabulary/department-of-transportation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/department-of-transportation-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/department-of-transportation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/data-model/department-of-transportation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/department-of-transportation-data-model.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/errors/department-of-transportation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/department-of-transportation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/department-of-transportation/conformance/department-of-transportation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/department-of-transportation-conformance.yml
- group: other
  href: https://artifacts.apis.io/department-of-transportation/hosts/department-of-transportation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/department-of-transportation-hosts.yml
- group: other
  href: https://artifacts.apis.io/department-of-transportation/vendors/department-of-transportation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/department-of-transportation-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/department-of-transportation/plans/department-of-transportation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/department-of-transportation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/department-of-transportation/rate-limits/department-of-transportation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/department-of-transportation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/department-of-transportation/finops/department-of-transportation-finops.yml
  title: ''
  type: FinOps
  url: finops/department-of-transportation-finops.yml
- group: other
  href: https://artifacts.apis.io/department-of-transportation/capabilities/department-of-transportation-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/department-of-transportation-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/department-of-transportation/agentic-access/department-of-transportation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/department-of-transportation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/department-of-transportation/security/department-of-transportation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/department-of-transportation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/department-of-transportation/authentication/department-of-transportation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/department-of-transportation-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usdot
- group: start
  title: ''
  type: Portal
  url: https://www.transportation.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.transportation.gov/digitalstrategy/developer
- group: company
  title: ''
  type: Website
  url: https://www.transportation.gov/
created: '2024-12-03'
description: The United States Department of Transportation (DOT) is a federal agency responsible for ensuring a fast, safe, efficient, accessible and convenient transportation system that meets our national interests and enhances the quality of life of the American people. It oversees multiple administrations—including the National Highway Traffic Safety Administration (NHTSA), Federal Motor Carrier Safety Administration (FMCSA), Federal Aviation Administration (FAA), Federal Railroad Administration (FRA), Federal Transit Administration (FTA), Maritime Administration (MARAD), Pipeline and Hazardous Materials Safety Administration (PHMSA), and the Bureau of Transportation Statistics (BTS)—which together provide a broad suite of public APIs delivering data on vehicle safety, carrier compliance, aviation operations, rail incidents, transit performance, maritime logistics, pipeline safety, and transportation statistics.
examples:
- key_count: 3
  name: Recall Example
  slug: recall-example
- key_count: 4
  name: Vin Decode Example
  slug: vin-decode-example
finops:
- has_sources: true
  method: generated
  name: Department of Transportation Finops
  primary_unit: request
  service_category: Federal Government / Public Open Data
  slug: department-of-transportation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/department-of-transportation.png
json_schemas:
- name: Motor Carrier (FMCSA)
  property_count: 14
  slug: carrier
- name: ChildseatWrapped
  property_count: 2
  slug: department-of-transportation-childseat-wrapped
- name: EquipmentWrapped
  property_count: 2
  slug: department-of-transportation-equipment-wrapped
- name: EWRInjuryWrapped
  property_count: 2
  slug: department-of-transportation-ewrinjury-wrapped
- name: EWRManufacturerDetailWrapped
  property_count: 2
  slug: department-of-transportation-ewrmanufacturer-detail-wrapped
- name: EWRManufacturersWrapped
  property_count: 2
  slug: department-of-transportation-ewrmanufacturers-wrapped
- name: EWRProductionWrapped
  property_count: 2
  slug: department-of-transportation-ewrproduction-wrapped
- name: EWRPropertyDamageWrapped
  property_count: 2
  slug: department-of-transportation-ewrproperty-damage-wrapped
- name: ForeignCampaignWrapped
  property_count: 2
  slug: department-of-transportation-foreign-campaign-wrapped
- name: InspectionStationDetailsWrapped
  property_count: 2
  slug: department-of-transportation-inspection-station-details-wrapped
- name: PartialChildSeatWrapped
  property_count: 2
  slug: department-of-transportation-partial-child-seat-wrapped
- name: PartialVehicleWrapped
  property_count: 2
  slug: department-of-transportation-partial-vehicle-wrapped
- name: SafetyIssueAggregateWrapped
  property_count: 2
  slug: department-of-transportation-safety-issue-aggregate-wrapped
- name: SafetyIssue
  property_count: 7
  slug: department-of-transportation-safety-issue
- name: TireBrandWrapped
  property_count: 2
  slug: department-of-transportation-tire-brand-wrapped
- name: TireWrapped
  property_count: 2
  slug: department-of-transportation-tire-wrapped
- name: VehicleBasicWrapped
  property_count: 2
  slug: department-of-transportation-vehicle-basic-wrapped
- name: VehicleDetailsWrapped
  property_count: 2
  slug: department-of-transportation-vehicle-details-wrapped
- name: NHTSA Vehicle Recall
  property_count: 12
  slug: recall
- name: Vehicle (NHTSA vPIC)
  property_count: 21
  slug: vehicle
jsonld:
- class_count: 70
  name: Department Of Transportation Context
  property_count: 237
  slug: department-of-transportation-context
- class_count: 0
  name: Dot Context
  property_count: 4
  slug: dot-context
layout: provider
modified: '2026-05-19'
name: Department of Transportation
nav: Providers
network: true
overview: 'Department of Transportation publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Airport Status API, Authority API, Carriers API, and 22 more. Tagged areas include Federal Government, Transportation, Vehicles, Aviation, and Motor Carriers.


  The Department of Transportation catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Department of Transportation''s developer surface includes authentication, developer portal, documentation, and 21 more developer resources.'
plans:
- name: Department of Transportation Plans Pricing
  plan_count: 1
  slug: department-of-transportation-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Department of Transportation Rate Limits
  slug: department-of-transportation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Department of Transportation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: department-of-transportation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Department of Transportation API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 16
  slug: department-of-transportation-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Department of Transportation — dot rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: dot-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 13.3
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.36
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.8
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 24.9
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 61.9
      derived: 0
      marker_coverage: 33.3
      total: 21
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/department-of-transportation/department-of-transportation-2026-06-20T175923.png
security:
- kind: authentication
  name: Department of Transportation Authentication
  slug: department-of-transportation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Department of Transportation Domain Security
  slug: department-of-transportation-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: department-of-transportation-vin-decode
  slug: department-of-transportation-vin-decode
slug: department-of-transportation
tags:
- Federal Government
- Transportation
- Vehicles
- Aviation
- Motor Carriers
website: https://www.transportation.gov/
---
