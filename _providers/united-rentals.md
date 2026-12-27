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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: United Rentals Agentic Access
  operation_count: 13
  slug: united-rentals-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.unitedrentals.com/v1
  baseurl_source: declared
  description: Equipment catalog and availability
  name: United Rentals Equipment API
  slug: united-rentals-equipment-api
- baseURL: https://api.unitedrentals.com/v1
  baseurl_source: declared
  description: Fleet and worksite management
  name: United Rentals Fleet API
  slug: united-rentals-fleet-api
- baseURL: https://api.unitedrentals.com/v1
  baseurl_source: declared
  description: Invoice and billing management
  name: United Rentals Invoices API
  slug: united-rentals-invoices-api
- baseURL: https://api.unitedrentals.com/v1
  baseurl_source: declared
  description: Branch locations and service areas
  name: United Rentals Locations API
  slug: united-rentals-locations-api
- baseURL: https://api.unitedrentals.com/v1
  baseurl_source: declared
  description: Rental reservations and orders
  name: United Rentals API
  slug: united-rentals-rentals-api
artifact_total: 26
collections:
- collection_type: open
  name: United Rentals Total Control Equipment API
  slug: open-united-rentals-equipment-api
- collection_type: open
  name: United Rentals Total Control Equipment Fleet API
  slug: open-united-rentals-fleet-api
- collection_type: open
  name: United Rentals Total Control Equipment Invoices API
  slug: open-united-rentals-invoices-api
- collection_type: open
  name: United Rentals Total Control Equipment Locations API
  slug: open-united-rentals-locations-api
- collection_type: open
  name: United Total Control Equipment Rentals API
  slug: open-united-rentals-rentals-api
- collection_type: open
  name: United Rentals Total Control API
  slug: open-united-rentals-total-control
common:
- group: commercial
  href: https://artifacts.apis.io/united-rentals/plans/united-rentals-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-rentals-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-rentals/rate-limits/united-rentals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-rentals-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-rentals/finops/united-rentals-finops.yml
  title: ''
  type: FinOps
  url: finops/united-rentals-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.unitedrentals.com/resources/articles
- group: other
  href: https://artifacts.apis.io/united-rentals/capabilities/united-rentals-capability-edges.yml
  title: United Rentals Business Capability Map
  type: CapabilityMap
  url: capabilities/united-rentals-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/united-rentals/agentic-access/united-rentals-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-rentals-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-rentals/security/united-rentals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-rentals-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-rentals/authentication/united-rentals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-rentals-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.unitedrentals.com
- group: other
  title: ''
  type: Total Control
  url: https://www.unitedrentals.com/services/online-services/total-control
- group: build
  title: ''
  type: System Integration
  url: https://www.unitedrentals.com/services/online-services/total-control/system-integration
- group: other
  title: ''
  type: Digital Solutions
  url: https://www.unitedrentals.com/solutions/digital-solutions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-rentals
- group: other
  title: ''
  type: X
  url: https://twitter.com/UnitedRentals
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.unitedrentals.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/openapi/united-rentals-total-control-openapi.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/rules/united-rentals-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/json-schema/united-rentals-rental-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/json-schema/united-rentals-invoice-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/json-ld/united-rentals-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/united-rentals/main/vocabulary/united-rentals-vocabulary.yml
created: '2026-03-21'
description: United Rentals is the world's largest equipment rental company, headquartered in Stamford, Connecticut. The company provides a broad selection of APIs to help customers simplify the procure-to-pay lifecycle for equipment rentals. United Rentals offers system integration through its Total Control platform, supporting EDI, cXML, JSON, and flat-file formats to connect with customer procurement and ERP systems.
examples:
- key_count: 2
  name: United Rentals Total Control Createrental Example
  slug: united-rentals-total-control-createRental-example
- key_count: 2
  name: United Rentals Total Control Listequipment Example
  slug: united-rentals-total-control-listEquipment-example
- key_count: 2
  name: United Rentals Total Control Listinvoices Example
  slug: united-rentals-total-control-listInvoices-example
finops:
- has_sources: false
  method: generated
  name: United Rentals Finops
  primary_unit: request
  service_category: API
  slug: united-rentals-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-rentals.png
json_schemas:
- name: United Rentals Invoice
  property_count: 11
  slug: united-rentals-invoice
- name: United Rentals Rental Order
  property_count: 12
  slug: united-rentals-rental
json_structures:
- name: United Rentals Rental Structure
  property_count: 0
  slug: united-rentals-rental-structure
jsonld:
- class_count: 0
  name: United Rentals Context
  property_count: 32
  slug: united-rentals-context
layout: provider
modified: '2026-10-06'
name: United Rentals
nav: Providers
network: true
overview: 'United Rentals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Equipment API, Fleet API, Invoices API, and 2 more. Tagged areas include Equipment Rental, Procurement, Supply Chain, Construction, and Fortune 500.


  The United Rentals catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United Rentals'' developer surface includes engineering blog, authentication, and 19 more developer resources.'
plans:
- name: United Rentals Plans Pricing
  plan_count: 3
  slug: united-rentals-plans-pricing
press:
- date: ''
  title: Financials - Quarterly results
  url: https://investors.unitedrentals.com/financials/quarterly-results/default.aspx
- date: ''
  title: United Rentals Scales AI Applications with AWS
  url: https://investors.unitedrentals.com/press-releases/press-releases-details/2025/United-Rentals-Scales-AI-Applications-with-AWS/default.aspx
- date: ''
  title: Artificial Intelligence Is Reinventing Construction Scheduling
  url: https://www.unitedrentals.com/project-uptime/data/artificial-intelligence-reinventing-construction-scheduling
- date: ''
  title: United Rentals Introduces AI-Powered Equipment Agent
  url: https://investors.unitedrentals.com/press-releases/press-releases-details/2026/United-Rentals-Introduces-AI-Powered-Equipment-Agent/default.aspx
- date: ''
  title: United Rentals Expands Digital Customer Experience with ...
  url: https://www.businesswire.com/news/home/20260519107330/en/United-Rentals-Expands-Digital-Customer-Experience-with-Equipment-Agent-Launch-in-ChatGPT
random_paper: 15
rate_limits:
- limit_count: 5
  name: United Rentals Rate Limits
  slug: united-rentals-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United Rentals — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-rentals-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: United Rentals API Rules
  rule_count: 15
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 9
  slug: united-rentals-rules
score:
  band: thin
  composite: 30.1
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
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 61.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/united-rentals/united-rentals-2026-06-20T200042.png
security:
- kind: authentication
  name: United Rentals Authentication
  slug: united-rentals-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: United Rentals Domain Security
  slug: united-rentals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: united-rentals
tags:
- Equipment Rental
- Procurement
- Supply Chain
- Construction
- Fortune 500
website: https://www.unitedrentals.com
---
