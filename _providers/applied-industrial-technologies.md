---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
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
- acting_count: 1
  human_in_the_loop: 0
  name: Applied Industrial Technologies Agentic Access
  operation_count: 4
  slug: applied-industrial-technologies-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.applied-industrial-technologies.com/v1
  baseurl_source: spec
  description: Purchase order management
  name: Applied Industrial Technologies Orders API
  slug: applied-industrial-technologies-orders-api
- baseURL: https://api.applied-industrial-technologies.com/v1
  baseurl_source: spec
  description: Industrial product catalog operations
  name: Applied Industrial Technologies Products API
  slug: applied-industrial-technologies-products-api
artifact_total: 19
collections:
- collection_type: open
  name: Applied Industrial Technologies Product Catalog Orders API
  slug: open-applied-industrial-technologies-orders-api
- collection_type: open
  name: Applied Industrial Technologies Product Catalog Orders Products API
  slug: open-applied-industrial-technologies-products-api
common:
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/rules/applied-industrial-technologies-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-industrial-technologies-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/rules/applied-industrial-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-industrial-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/rules/applied-industrial-technologies-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/applied-industrial-technologies-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/vocabulary/applied-industrial-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/applied-industrial-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/data-model/applied-industrial-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/applied-industrial-technologies-data-model.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/errors/applied-industrial-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/applied-industrial-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/applied-industrial-technologies/conformance/applied-industrial-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/applied-industrial-technologies-conformance.yml
- group: other
  href: https://artifacts.apis.io/applied-industrial-technologies/hosts/applied-industrial-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-industrial-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/applied-industrial-technologies/vendors/applied-industrial-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applied-industrial-technologies-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/applied-industrial-technologies/plans/applied-industrial-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/applied-industrial-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/applied-industrial-technologies/rate-limits/applied-industrial-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/applied-industrial-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/applied-industrial-technologies/finops/applied-industrial-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/applied-industrial-technologies-finops.yml
- group: auth
  href: https://artifacts.apis.io/applied-industrial-technologies/security/applied-industrial-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-industrial-technologies-domain-security.yml
- group: other
  href: https://artifacts.apis.io/applied-industrial-technologies/capabilities/applied-industrial-technologies-capability-edges.yml
  title: Applied Industrial Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/applied-industrial-technologies-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/applied-industrial-technologies/agentic-access/applied-industrial-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/applied-industrial-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/applied-industrial-technologies/authentication/applied-industrial-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/applied-industrial-technologies-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appliedindustrialtechnologies-
- group: company
  title: ''
  type: Website
  url: https://www.applied.com
coverage:
  checked: '2026-12-07'
  detail: Applied Industrial Technologies provides industrial distribution services and does not expose a public API or developer program.
  evidence:
  - status: 404
    url: https://api.applied.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-05-03'
description: 'Applied Industrial Technologies, Inc. (NYSE: AIT) is a Cleveland, Ohio industrial distributor and technical solutions provider, founded in 1923, serving MRO and OEM customers across North America, Australia, New Zealand and Singapore. It distributes bearings, power transmission products, fluid power components, industrial rubber products, linear motion components, specialty flow control, tools and related supplies, and operates engineered fluid power and automation businesses alongside its distribution network. Its customer-facing storefront is applied.com, an SAP Commerce site; the company runs an Azure API Management gateway at api.applied.com but publishes no public developer program, API reference or machine-readable contract.'
examples:
- key_count: 9
  name: Product Example
  slug: product-example
finops:
- has_sources: false
  method: generated
  name: Applied Industrial Technologies Finops
  primary_unit: request
  service_category: API
  slug: applied-industrial-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/applied-industrial-technologies.png
json_schemas:
- name: OrderRequest
  property_count: 2
  slug: applied-industrial-technologies-order-request
- name: Order
  property_count: 4
  slug: applied-industrial-technologies-order
- name: Product
  property_count: 9
  slug: product
json_structures:
- name: Product Structure
  property_count: 0
  slug: product-structure
jsonld:
- class_count: 13
  name: Applied Industrial Technologies Context
  property_count: 0
  slug: applied-industrial-technologies-context
layout: provider
modified: '2026-04-19'
name: Applied Industrial Technologies
nav: Providers
network: true
overview: 'Applied Industrial Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Orders API and Products API. Tagged areas include Industrial Distribution, Bearings, Power Transmission, Fluid Power, and Supply Chain.


  The Applied Industrial Technologies catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Applied Industrial Technologies'' developer surface includes authentication and 17 more developer resources.'
plans:
- name: Applied Industrial Technologies Plans Pricing
  plan_count: 0
  slug: applied-industrial-technologies-plans-pricing
press:
- date: ''
  title: Applied Industrial Technologies Q3 Earnings Call Highlights
  url: https://www.marketbeat.com/instant-alerts/applied-industrial-technologies-q3-earnings-call-highlights-2026-04-28/
- date: ''
  title: Applied Industrial emphasizes AI as sales show early ...
  url: https://www.digitalcommerce360.com/2026/01/28/applied-industrial-ai-sales-q2-fy26/
- date: ''
  title: Section Applied Industrial Technologies
  url: https://www.mdpi.com/journal/applsci/sections/applied_industrial_technologies
- date: ''
  title: A Look At Applied Industrial Technologies (AIT) Valuation ...
  url: https://finance.yahoo.com/news/look-applied-industrial-technologies-ait-151001894.html
- date: ''
  title: AIT Applied Industrial Technologies, Inc. Stock Price & ...
  url: https://seekingalpha.com/symbol/AIT
random_paper: 36
rate_limits:
- limit_count: 0
  name: Applied Industrial Technologies Rate Limits
  slug: applied-industrial-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Applied Industrial Technologies — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: applied-industrial-technologies-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Applied Industrial Technologies API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: applied-industrial-technologies-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Applied Industrial Technologies API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 14
  slug: applied-industrial-technologies-spectral-rules
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.39
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 30.6
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Applied Industrial Technologies Authentication
  slug: applied-industrial-technologies-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Applied Industrial Technologies Domain Security
  slug: applied-industrial-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: applied-industrial-technologies
tags:
- Industrial Distribution
- Bearings
- Power Transmission
- Fluid Power
- Supply Chain
- Fortune 1000
website: https://www.applied.com
---
