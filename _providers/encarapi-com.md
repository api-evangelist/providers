---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: encarapi-com Agentic Access
  operation_count: 29
  slug: encarapi-com-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Business/Scale; trials get a daily preview of 100 lookups. Removed listings with their last known data, earlier versions of inspection reports and insurance records, and 6 months of change events.
  name: encarapi-com Archive API
  phrasing_intents:
  - id: getApiInspectionByIdVersions
    intent: List inspection report versions
    question: Which earlier inspection reports did we hold for a listing?
  - id: getApiRecordByIdVersions
    intent: List insurance record versions
    question: What insurance history versions exist for a listing?
  phrasing_ops: 2
  slug: encarapi-com-archive-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Search & list vehicles
  name: encarapi-com Catalog API
  phrasing_intents:
  - id: getApiCatalog
    intent: Search and list used cars
    question: What is the newest used car listing in the Encar catalog?
  phrasing_ops: 1
  slug: encarapi-com-catalog-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Filter facets & valid values
  name: encarapi-com Discovery API
  phrasing_intents:
  - id: getApiEnums
    intent: List valid filter values with counts
    question: Which values are valid for each car filter field?
  - id: getApiNav
    intent: Get filter facets for a selection
    question: What car makes are available in a city?
  - id: getApiModelSearch
    intent: Autocomplete car model suggestions
    question: What car models match a partial name like 's63' or 'm3 coupe'?
  phrasing_ops: 3
  slug: encarapi-com-discovery-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: 'Business/Scale (and trials). Used excavators from 굴삭기나라 (direct-nara.co.kr), Korea''s dedicated construction-equipment marketplace: crawler and wheeled excavators, with maker, model, year, operating ho'
  name: encarapi-com Equipment API
  phrasing_intents:
  - id: getApiCatalogEquipment
    intent: List used excavators and construction equipment
    question: What crawler excavators under 200 hours are for sale in Korea?
  - id: getApiCatalogEquipmentEnums
    intent: Get filter values for equipment listings
    question: What weight class codes are valid for excavators?
  - id: getApiCatalogEquipmentExport
    intent: Download the full equipment inventory as CSV
    question: Can I download all active excavators as a CSV?
  phrasing_ops: 3
  slug: encarapi-com-equipment-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Lease-takeover (리스) and rental (렌트) listings - same shape and filters as /api/catalog, kept separate because these price by monthly payment, not a purchase price.
  name: encarapi-com Leasing API
  phrasing_intents:
  - id: getApiCatalogLeasing
    intent: List lease-takeover and rental listings
    question: Which used cars can I lease or rent instead of buy?
  phrasing_ops: 1
  slug: encarapi-com-leasing-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: 'Business/Scale. Trials can test the change feed (last 7 days) and bulk lookups (1,000 ids per day), but not the full export. Hold a local copy of the catalog: one bulk export for the baseline, then in'
  name: encarapi-com Sync API
  phrasing_intents:
  - id: getApiCatalogExport
    intent: Download the full active car catalog as CSV
    question: How do I get a complete copy of the active car catalog to keep locally?
  - id: getApiCatalogChanges
    intent: Get incremental catalog changes
    question: How do I sync only the cars that were added, updated or removed since my last sync?
  - id: postApiVehicleBulk
    intent: Bulk fetch vehicle detail for up to 500 IDs
    question: How do I backfill detailed vehicle data for a large batch of car IDs at once?
  - id: postApiInspectionBulk
    intent: Bulk fetch inspection reports for up to 500 IDs
    question: How do I get inspection reports for a batch of car IDs in one request?
  - id: postApiRecordBulk
    intent: Bulk fetch insurance records for up to 500 IDs
    question: How do I bulk fetch insurance history records for a list of car IDs?
  phrasing_ops: 5
  slug: encarapi-com-sync-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Downloadable make/model/badge lists (CSV). Fetch once, cache for a day, and drive your dropdowns from these - no offline mapping, no per-click facet calls.
  name: encarapi-com Taxonomy API
  phrasing_intents:
  - id: getApiTaxonomyMakesCsv
    intent: Download the makes list as CSV
    question: How do I get every car make with its active listing count in a CSV?
  - id: getApiTaxonomyModelsCsv
    intent: Download the models list as CSV
    question: How do I get every model with its active listing count in a CSV?
  - id: getApiTaxonomyBadgesCsv
    intent: Download the badges list as CSV
    question: How do I get every badge with its active listing count in a CSV?
  - id: getApiTaxonomyOptionPackages
    intent: Look up option codes and packages
    question: What do the option codes and packages mean on a car listing?
  phrasing_ops: 4
  slug: encarapi-com-taxonomy-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: 'Business/Scale (and trials). Encar''s truck, bus and special-vehicle marketplace (화물·특장·버스): cargo trucks (Porter, Bongo, Mighty, Xcient ...), wing bodies, dump and construction trucks, cranes, tankers'
  name: encarapi-com Trucks API
  phrasing_intents:
  - id: getApiCatalogTrucks
    intent: List trucks, buses and special vehicles
    question: What cargo trucks and buses are for sale in Korea?
  - id: getApiCatalogTrucksById
    intent: Get one truck listing with inspection report
    question: What are the dimensions and inspection report of a specific truck?
  - id: getApiCatalogTrucksEnums
    intent: List valid truck filter values
    question: Which body types and fuels can I filter trucks by?
  - id: getApiCatalogTrucksExport
    intent: Download the full truck inventory as CSV
    question: Can I download every active truck listing as a CSV?
  phrasing_ops: 4
  slug: encarapi-com-trucks-api
- baseURL: https://api.encarapi.com
  baseurl_source: declared
  description: Per-vehicle detail, history & inspection
  name: encarapi-com Vehicle API
  phrasing_intents:
  - id: postApiVehicleByIdRefresh
    intent: Request a refresh of a listing's detail bundle
    question: How do I get the latest vehicle, insurance and inspection detail for a listing?
  - id: getApiVehicleByVinByVin
    intent: Look up a vehicle by VIN
    question: What is the VIN history of a car, including every listing it has had?
  - id: getApiVehicleById
    intent: Get full vehicle detail and photos
    question: What are the full specifications, photos and equipment of a listing?
  - id: getApiRecordById
    intent: Get a vehicle's accident and ownership record
    question: How many accidents and repairs has a car had?
  - id: getApiPriceCheckById
    intent: Check a listing's price against the market
    question: Is this car priced below, in line with or above market?
  - id: getApiInspectionById
    intent: Get a vehicle's inspection report
    question: What does the official inspection report say about a car?
  phrasing_ops: 6
  slug: encarapi-com-vehicle-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/encarapi-com/agentic-access/encarapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/encarapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/encarapi-com/plans/encarapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/encarapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/encarapi-com/rules/encarapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/encarapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/encarapi-com/json-ld/encarapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/encarapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/encarapi-com/vocabulary/encarapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/encarapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/encarapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/encarapi-com/data-model/encarapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/encarapi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/encarapi-com/authentication/encarapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/encarapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/encarapi-com/errors/encarapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/encarapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/encarapi-com/conformance/encarapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/encarapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/encarapi-com/llms/encarapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/encarapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/encarapi-com/mcp/encarapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/encarapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/encarapi-com/well-known/encarapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/encarapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/encarapi-com/hosts/encarapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encarapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/encarapi-com/vendors/encarapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/encarapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/encarapi-com/packages/encarapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/encarapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/encarapi-com/packages/encarapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/encarapi-com-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.encarapi.com</code
- group: auth
  href: https://artifacts.apis.io/encarapi-com/security/encarapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encarapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://encarapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.encarapi.com/reference
- group: docs
  title: ''
  type: APIReference
  url: https://api.encarapi.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://encarapi.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://t.me/innqtech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThatMojo
created: '2026-10-30'
description: EnCarAPI provides a REST API delivering Korean used-car market data from Encar, KB Chachacha, and K Car. Over 300,000 deduplicated vehicle listings, inspection reports, accident history, dealer information, and price history are available in real-time JSON responses. Plans start at €149/month with unlimited access to listings, photos, specifications, and market statistics, plus optional add‑ons for Chinese market data.
finops:
- has_sources: true
  method: derived
  name: encarapi-com Finops
  primary_unit: subscription
  service_category: ''
  slug: encarapi-com-finops
  template: false
image: https://encarapi.com/en/opengraph-image?71c9c589b900c073
json_schemas:
- name: CatalogResponse
  property_count: 4
  slug: encarapi-com-catalog-response
- name: EnumsResponse
  property_count: 7
  slug: encarapi-com-enums-response
- name: InspectionResponse
  property_count: 10
  slug: encarapi-com-inspection-response
- name: ModelSearchResponse
  property_count: 2
  slug: encarapi-com-model-search-response
- name: RecordResponse
  property_count: 20
  slug: encarapi-com-record-response
jsonld:
- class_count: 11
  name: Encarapi Com Context
  property_count: 91
  slug: encarapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.encarapi.com.
  name: encarapi-com MCP Server
  slug: encarapi-com-mcp-yml
modified: '2026-10-30'
name: encarapi-com
nav: Providers
network: true
overview: 'encarapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Archive API, Catalog API, Discovery API, and 6 more. Tagged areas include Automotive, Data, Korean, and Cars.


  The encarapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  encarapi-com''s developer surface includes authentication, documentation, API reference, pricing, support, and 20 more developer resources.'
plans:
- name: encarapi-com Plans Pricing
  plan_count: 3
  slug: encarapi-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: encarapi-com API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: encarapi-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.01
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.0
    catalog_earned_first_party: 12.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 19.7
    contract_quality: 72.5
    developer_ergonomics: 50.5
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/encarapi-com/encarapi-com-2026-11-03T131518.png
security:
- kind: authentication
  name: encarapi-com Authentication
  slug: encarapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: encarapi-com Domain Security
  slug: encarapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: encarapi-com
tags:
- Automotive
- Data
- Korean
- Cars
website: https://encarapi.com/
---
