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
    operation_distinctiveness: distinct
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Climatiq Agentic Access
  operation_count: 18
  slug: climatiq-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: AI-driven automated emissions calculation.
  name: Climatiq Autopilot API
  phrasing_intents:
  - id: autopilotEstimate
    intent: Calculate emissions from a free-text description
    question: Can I get emissions for a trip or activity described in plain text?
  phrasing_ops: 1
  slug: climatiq-autopilot-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: EU Carbon Border Adjustment Mechanism reporting.
  name: Climatiq CBAM API
  phrasing_intents:
  - id: estimateCbam
    intent: Estimate CBAM embedded emissions
    question: How do I calculate the embedded carbon of a good covered by the EU carbon border adjustment?
  phrasing_ops: 1
  slug: climatiq-cbam-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Industry classification mappings for emission factors.
  name: Climatiq Classifications API
  phrasing_intents:
  - id: listClassifications
    intent: List industry classification systems
    question: Which industry classification systems does Climatiq support?
  phrasing_ops: 1
  slug: climatiq-classifications-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Cloud computing carbon footprint.
  name: Climatiq Computing API
  phrasing_intents:
  - id: estimateCloudCpu
    intent: Estimate emissions from cloud CPU usage
    question: How much CO2e does my cloud CPU usage produce?
  - id: estimateCloudMemory
    intent: Estimate emissions from cloud RAM usage
    question: How do I estimate emissions from RAM on a cloud provider?
  - id: estimateCloudStorage
    intent: Estimate emissions from cloud storage
    question: How much CO2e does object or block storage on my cloud account emit?
  phrasing_ops: 3
  slug: climatiq-computing-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Emissions from electricity, heat, and fuel consumption.
  name: Climatiq Energy API
  phrasing_intents:
  - id: estimateElectricity
    intent: Estimate electricity emissions
    question: How do I calculate the carbon emissions from electricity I bought in a region?
  - id: estimateHeatSteam
    intent: Estimate heat and steam emissions
    question: What are the emissions from the heat or steam I purchased?
  - id: estimateFuel
    intent: Estimate fuel combustion emissions
    question: How do I calculate emissions from burning diesel or natural gas?
  phrasing_ops: 3
  slug: climatiq-energy-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Activity-based emission estimation.
  name: Climatiq Estimate API
  phrasing_intents:
  - id: estimateEmissions
    intent: Estimate CO2e emissions for an activity
    question: How do I calculate the carbon emissions of a flight or a shipment?
  phrasing_ops: 1
  slug: climatiq-estimate-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Multi-modal freight emissions using GLEC factors.
  name: Climatiq Freight API
  phrasing_intents:
  - id: estimateFreightIntermodal
    intent: Estimate intermodal freight emissions
    question: How do I calculate carbon emissions for a freight journey that uses sea, air, road and rail?
  phrasing_ops: 1
  slug: climatiq-freight-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Spend-based emissions for purchased goods and services.
  name: Climatiq Procurement API
  phrasing_intents:
  - id: estimateProcurementSpend
    intent: Estimate emissions from procurement spend
    question: How do I calculate Scope 3.1 emissions from what I spend on purchased goods and services?
  phrasing_ops: 1
  slug: climatiq-procurement-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Reference data such as regions and unit types.
  name: Climatiq Reference API
  phrasing_intents:
  - id: listRegions
    intent: List regions with emission factors
    question: Which countries and regions can I get emission factors for?
  - id: listUnitTypes
    intent: List units accepted for emissions estimation
    question: What units like kWh or kg can I use to estimate emissions?
  phrasing_ops: 2
  slug: climatiq-reference-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Discover emission factors in the Climatiq dataset.
  name: Climatiq Search API
  phrasing_intents:
  - id: searchEmissionFactors
    intent: Search emission factors
    question: What emission factor applies to a given activity in a region and year?
  phrasing_ops: 1
  slug: climatiq-search-api
- baseURL: https://api.climatiq.io
  baseurl_source: declared
  description: Emissions from passenger travel and accommodation.
  name: Climatiq Travel API
  phrasing_intents:
  - id: estimateTravelCar
    intent: Estimate emissions from car travel
    question: How many carbon emissions does a car trip produce?
  - id: estimateTravelFlight
    intent: Estimate emissions from a flight
    question: What is the carbon footprint of a flight between two airports?
  - id: estimateTravelHotel
    intent: Estimate emissions from a hotel stay
    question: How much carbon does a hotel stay generate?
  phrasing_ops: 3
  slug: climatiq-travel-api
artifact_total: 45
collections:
- collection_type: postman
  name: Climatiq Autopilot API
  slug: postman-climatiq-autopilot-api
- collection_type: postman
  name: Climatiq Autopilot CBAM API
  slug: postman-climatiq-cbam-api
- collection_type: postman
  name: Climatiq Autopilot Classifications API
  slug: postman-climatiq-classifications-api
- collection_type: postman
  name: Climatiq Autopilot Computing API
  slug: postman-climatiq-computing-api
- collection_type: postman
  name: Climatiq Autopilot Energy API
  slug: postman-climatiq-energy-api
- collection_type: postman
  name: Climatiq Autopilot Estimate API
  slug: postman-climatiq-estimate-api
- collection_type: postman
  name: Climatiq Autopilot Freight API
  slug: postman-climatiq-freight-api
- collection_type: postman
  name: Climatiq Autopilot Procurement API
  slug: postman-climatiq-procurement-api
- collection_type: postman
  name: Climatiq Autopilot Reference API
  slug: postman-climatiq-reference-api
- collection_type: postman
  name: Climatiq Autopilot Search API
  slug: postman-climatiq-search-api
- collection_type: postman
  name: Climatiq Autopilot Travel API
  slug: postman-climatiq-travel-api
- collection_type: open
  name: Climatiq Autopilot API
  slug: open-climatiq-autopilot-api
- collection_type: open
  name: Climatiq Autopilot CBAM API
  slug: open-climatiq-cbam-api
- collection_type: open
  name: Climatiq Autopilot Classifications API
  slug: open-climatiq-classifications-api
- collection_type: open
  name: Climatiq Autopilot Computing API
  slug: open-climatiq-computing-api
- collection_type: open
  name: Climatiq Autopilot Energy API
  slug: open-climatiq-energy-api
- collection_type: open
  name: Climatiq Autopilot Estimate API
  slug: open-climatiq-estimate-api
- collection_type: open
  name: Climatiq Autopilot Freight API
  slug: open-climatiq-freight-api
- collection_type: open
  name: Climatiq Autopilot Procurement API
  slug: open-climatiq-procurement-api
- collection_type: open
  name: Climatiq Autopilot Reference API
  slug: open-climatiq-reference-api
- collection_type: open
  name: Climatiq Autopilot Search API
  slug: open-climatiq-search-api
- collection_type: open
  name: Climatiq Autopilot Travel API
  slug: open-climatiq-travel-api
- collection_type: open
  name: Climatiq API
  slug: open-climatiq
common:
- group: commercial
  href: https://artifacts.apis.io/climatiq/plans/climatiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/climatiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/climatiq/rate-limits/climatiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/climatiq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/climatiq/finops/climatiq-finops.yml
  title: ''
  type: FinOps
  url: finops/climatiq-finops.yml
- group: other
  href: https://artifacts.apis.io/climatiq/capabilities/climatiq-capability-edges.yml
  title: Climatiq Business Capability Map
  type: CapabilityMap
  url: capabilities/climatiq-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/climatiq/overview
- group: agent
  href: https://artifacts.apis.io/climatiq/agentic-access/climatiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/climatiq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/climatiq/security/climatiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climatiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/climatiq/authentication/climatiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/climatiq-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/climatiq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/climatiq
- group: company
  title: ''
  type: Website
  url: https://www.climatiq.io/
- group: start
  title: ''
  type: Portal
  url: https://www.climatiq.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.climatiq.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.climatiq.io/docs/guides/tutorials/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.climatiq.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.climatiq.io/blog
- group: auth
  title: ''
  type: Trust
  url: https://trust.climatiq.io/
- group: operate
  title: ''
  type: Support
  url: https://www.climatiq.io/support
- group: other
  title: ''
  type: Customers
  url: https://www.climatiq.io/customers
- group: start
  title: ''
  type: Login
  url: https://auth.climatiq.io/login
- group: other
  title: ''
  type: Playground
  url: https://www.climatiq.io/demo
- group: company
  title: ''
  type: Partners
  url: https://www.climatiq.io/partner-with-climatiq
- group: company
  title: ''
  type: Newsletter
  url: https://www.climatiq.io/newsletter
- group: design
  title: ''
  type: Versioning
  url: https://www.climatiq.io/docs/changelogs/api-release
- group: docs
  href: https://artifacts.apis.io/climatiq/openapi/_original/climatiq-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/climatiq-openapi.yml
- group: docs
  href: https://artifacts.apis.io/climatiq/json-schema/climatiq-emission-estimate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/climatiq-emission-estimate-schema.json
- group: design
  href: https://artifacts.apis.io/climatiq/json-ld/climatiq-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/climatiq-context.jsonld
- group: design
  href: https://artifacts.apis.io/climatiq/rules/climatiq-rules.yml
  title: ''
  type: Spectral
  url: rules/climatiq-rules.yml
- group: other
  href: https://artifacts.apis.io/climatiq/compliance/climatiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/climatiq-compliance.yml
created: '2025-02-24'
description: Climatiq provides a developer-first API for carbon accounting and emissions calculations. The platform packages a curated emission-factor database together with calculation endpoints that turn activity or spend data into auditable CO2-equivalent estimates aligned with the GHG Protocol. Capabilities span search across the factor catalog, generic activity-based estimation, and purpose-built endpoints for travel, freight (GLEC), energy, cloud computing, procurement, and the EU Carbon Border Adjustment Mechanism. The API is keyed (Bearer token) and hosted at api.climatiq.io.
finops:
- has_sources: true
  method: derived
  name: Climatiq Finops
  primary_unit: single user license
  service_category: ''
  slug: climatiq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/climatiq.png
json_schemas:
- name: Climatiq Emission Estimate
  property_count: 8
  slug: climatiq-emission-estimate
jsonld:
- class_count: 9
  name: Climatiq Context
  property_count: 6
  slug: climatiq-context
layout: provider
modified: '2026-05-19'
name: Climatiq
nav: Providers
network: true
overview: 'Climatiq publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Autopilot API, CBAM API, Classifications API, and 8 more. Tagged areas include Carbon Accounting, Carbon Emissions, Climate, Energy, and Environment.


  The Climatiq catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Climatiq''s developer surface includes authentication, developer portal, documentation, getting-started guide, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Climatiq Plans Pricing
  plan_count: 5
  slug: climatiq-plans-pricing
- name: Climatiq Price Estimates
  plan_count: 0
  slug: climatiq-price-estimates
random_paper: 12
rate_limits:
- limit_count: 5
  name: Climatiq Rate Limits
  slug: climatiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Climatiq — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: climatiq-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Climatiq API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: climatiq-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.2
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.5
    catalog_earned_first_party: 12.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/climatiq/climatiq-2026-08-17T083614.png
security:
- kind: authentication
  name: Climatiq Authentication
  slug: climatiq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Climatiq Domain Security
  slug: climatiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: climatiq
tags:
- Carbon Accounting
- Carbon Emissions
- Climate
- Energy
- Environment
- GHG Protocol
- Sustainability
website: https://www.climatiq.io/
---
