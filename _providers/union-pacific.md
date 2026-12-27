---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Union Pacific Agentic Access
  operation_count: 14
  slug: union-pacific-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 8
apis:
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Access company account information
  name: Union Pacific Account API
  slug: union-pacific-account-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Manage exception cases for shipments that are off course
  name: Union Pacific Cases API
  slug: union-pacific-cases-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Search and identify rail equipment by specifications
  name: Union Pacific Equipment API
  slug: union-pacific-equipment-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Manage intermodal planning, reservations, and driver services
  name: Union Pacific Intermodal API
  slug: union-pacific-intermodal-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: View Union Pacific network facility and location details
  name: Union Pacific Location API
  slug: union-pacific-location-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Perform actions on shipments — order equipment, release, or cancel
  name: Union Pacific Shipment Actions API
  slug: union-pacific-shipment-actions-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Track and manage rail shipments with location and ETA data
  name: Union Pacific Shipment API
  slug: union-pacific-shipment-api
- baseURL: https://api.up.com
  baseurl_source: declared
  description: Look up waybill details for shipments
  name: Union Pacific Waybill API
  slug: union-pacific-waybill-api
artifact_total: 46
collections:
- collection_type: open
  name: Union Pacific Account API
  slug: open-union-pacific-account-api
- collection_type: open
  name: Union Pacific Account Cases API
  slug: open-union-pacific-cases-api
- collection_type: open
  name: Union Pacific Account Equipment API
  slug: open-union-pacific-equipment-api
- collection_type: open
  name: Union Pacific Account Intermodal API
  slug: open-union-pacific-intermodal-api
- collection_type: open
  name: Union Pacific Account Location API
  slug: open-union-pacific-location-api
- collection_type: open
  name: Union Pacific Account Shipment Actions API
  slug: open-union-pacific-shipment-actions-api
- collection_type: open
  name: Union Pacific Account Shipment API
  slug: open-union-pacific-shipment-api
- collection_type: open
  name: Union Pacific Account Waybill API
  slug: open-union-pacific-waybill-api
common:
- group: commercial
  href: https://artifacts.apis.io/union-pacific/plans/union-pacific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/union-pacific-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/union-pacific/rate-limits/union-pacific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/union-pacific-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/union-pacific/finops/union-pacific-finops.yml
  title: ''
  type: FinOps
  url: finops/union-pacific-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.up.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.up.com/news/rss.xml
- group: agent
  href: https://artifacts.apis.io/union-pacific/agentic-access/union-pacific-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/union-pacific-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/union-pacific/security/union-pacific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/union-pacific-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unionpacific
created: '2025-02-06'
description: Union Pacific is one of the largest freight railroad networks in the United States, operating across 23 states in the western two-thirds of the country. The company transports a diverse range of commodities including agricultural products, automotive goods, chemicals, energy resources, and industrial materials. Union Pacific's API platform gives businesses programmatic access to real-time shipment tracking, equipment management, intermodal planning, and supply chain exception handling, enabling seamless integration with logistics and supply chain management systems.
examples:
- key_count: 2
  name: Union Pacific Create Intermodal Reservation Example
  slug: union-pacific-create-intermodal-reservation-example
- key_count: 2
  name: Union Pacific List Shipments Example
  slug: union-pacific-list-shipments-example
finops:
- has_sources: true
  method: generated
  name: Union Pacific Finops
  primary_unit: ''
  service_category: Freight Rail
  slug: union-pacific-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/union-pacific.png
json_schemas:
- name: Account
  property_count: 4
  slug: union-pacific-account
- name: ActionResponse
  property_count: 4
  slug: union-pacific-action-response
- name: CancelRequest
  property_count: 2
  slug: union-pacific-cancel-request
- name: Case
  property_count: 8
  slug: union-pacific-case
- name: Equipment
  property_count: 5
  slug: union-pacific-equipment
- name: IntermodalDeparture
  property_count: 6
  slug: union-pacific-intermodal-departure
- name: IntermodalLane
  property_count: 6
  slug: union-pacific-intermodal-lane
- name: IntermodalReservationRequest
  property_count: 6
  slug: union-pacific-intermodal-reservation-request
- name: IntermodalReservation
  property_count: 7
  slug: union-pacific-intermodal-reservation
- name: Location
  property_count: 7
  slug: union-pacific-location
- name: OrderEquipmentRequest
  property_count: 6
  slug: union-pacific-order-equipment-request
- name: ReleaseShipmentRequest
  property_count: 3
  slug: union-pacific-release-shipment-request
- name: Shipment
  property_count: 11
  slug: union-pacific-shipment
- name: Waybill
  property_count: 8
  slug: union-pacific-waybill
json_structures:
- name: Union Pacific Case Structure
  property_count: 0
  slug: union-pacific-case-structure
- name: Union Pacific Equipment Structure
  property_count: 0
  slug: union-pacific-equipment-structure
- name: Union Pacific Intermodal Reservation Structure
  property_count: 0
  slug: union-pacific-intermodal-reservation-structure
- name: Union Pacific Location Structure
  property_count: 0
  slug: union-pacific-location-structure
- name: Union Pacific Shipment Structure
  property_count: 0
  slug: union-pacific-shipment-structure
- name: Union Pacific Waybill Structure
  property_count: 0
  slug: union-pacific-waybill-structure
jsonld:
- class_count: 0
  name: Union Pacific Context
  property_count: 18
  slug: union-pacific-context
layout: provider
modified: '2026-10-06'
name: Union Pacific
nav: Providers
network: true
overview: 'Union Pacific is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Account API, Cases API, Equipment API, and 5 more. Tagged areas include Fortune 500, Freight, Railroads, Shipping, and Trains.


  The Union Pacific catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Union Pacific''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Union Pacific Plans Pricing
  plan_count: 1
  slug: union-pacific-plans-pricing
press:
- date: ''
  title: UNP Union Pacific Corporation Latest Press Releases
  url: https://seekingalpha.com/symbol/UNP/press-releases
- date: ''
  title: 'Union Pacific''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/union-pacific-ai-strategy-analysis-of-dominance-in-railroad/
- date: ''
  title: QScreen AI Appoints Former Union Pacific Vice President ...
  url: https://www.newsfilecorp.com/release/294734/QScreen-AI-Appoints-Former-Union-Pacific-Vice-President-as-Strategic-Advisor-to-Drive-Expansion-into-North-American-Rail-and-Transportation-Markets
- date: ''
  title: AI is Enhancing How Union Pacific Inspects Track
  url: https://www.up.com/news/safety/ai-powered-vision-inspects-track-260522
- date: ''
  title: Our track inspectors are getting a high-tech assist. With AI ...
  url: https://www.facebook.com/unionpacific/posts/our-track-inspectors-are-getting-a-high-tech-assistwith-ai-powered-machine-visio/1400107518819198/
- date: ''
  title: Union Pacific's AI Chat Gives Employees Tool to Save ...
  url: https://www.up.com/news/service/ai-chatgpt-tool-it-240205
random_paper: 37
rate_limits:
- limit_count: 1
  name: Union Pacific Rate Limits
  slug: union-pacific-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Union Pacific — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: union-pacific-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Union Pacific API Rules
  rule_count: 36
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 18
  slug: union-pacific-spectral-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 31.1
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 20.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/union-pacific/union-pacific-2026-09-02T164906.png
security:
- kind: domain-security
  name: Union Pacific Domain Security
  slug: union-pacific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: union-pacific
tags:
- Fortune 500
- Freight
- Railroads
- Shipping
- Trains
- Supply Chain
- Logistics
---
