---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ParcelOne Agentic Access
  operation_count: 21
  slug: parcelone-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 2
apis:
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The closing API from ParcelOne — 4 operation(s) for closing.
  name: ParcelOne Closing API
  phrasing_intents:
  - id: getClosable
    intent: Get shipments available for closing
    question: Which shipments are ready to be closed for carrier closing?
  - id: getClosedStamps
    intent: Get carrier closing stamps
    question: What closing stamps were issued for my shipments?
  - id: reprintClosingList
    intent: Reprint a closing list
    question: Can I reprint a closing list as a PDF?
  - id: closeShipments
    intent: Close shipments and get closing lists
    question: How do I close shipments for a carrier and get the closing lists?
  phrasing_ops: 4
  slug: parcelone-closing-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The customer API from ParcelOne — 1 operation(s) for customer.
  name: ParcelOne Customer API
  phrasing_intents:
  - id: getCustomerStatus
    intent: Get my customer status and default entities
    question: Is my customer account active, blocked or annulled?
  phrasing_ops: 1
  slug: parcelone-customer-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The customs API from ParcelOne — 3 operation(s) for customs.
  name: ParcelOne Customs API
  phrasing_intents:
  - id: reprintCustomsDocumentsForShipment
    intent: Reprint a shipment's customs documents
    question: How do I reprint the customs forms for a shipment?
  - id: reprintCustomsDocumentsShipmentPackageID
    intent: Reprint customs documents for one package
    question: Can I reprint customs forms for a single package inside a shipment?
  - id: registerCustomsData
    intent: Register customs data for a shipment
    question: How do I add customs details to a shipment after it's created?
  phrasing_ops: 3
  slug: parcelone-customs-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The datetime API from ParcelOne — 1 operation(s) for datetime.
  name: ParcelOne Datetime API
  phrasing_intents:
  - id: getDateTime
    intent: Get the server's current time
    question: What is the current server time in UTC and CET?
  phrasing_ops: 1
  slug: parcelone-datetime-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The mandator API from ParcelOne — 1 operation(s) for mandator.
  name: ParcelOne Mandator API
  phrasing_intents:
  - id: getmandatorStatus
    intent: Get my mandator status and default entities
    question: Is my mandator active, blocked or annulled?
  phrasing_ops: 1
  slug: parcelone-mandator-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The mobilereturn API from ParcelOne — 1 operation(s) for mobilereturn.
  name: ParcelOne Mobilereturn API
  phrasing_intents:
  - id: getMobileReturnStatus
    intent: Get mobile return status and last-mile carrier info
    question: Which last-mile carrier delivered a mobile return?
  phrasing_ops: 1
  slug: parcelone-mobilereturn-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The profile API from ParcelOne — 4 operation(s) for profile.
  name: ParcelOne Profile API
  phrasing_intents:
  - id: getAllCustomerProfiles
    intent: Get a customer's shipping profiles
    question: Which consigners, CEPs and products are available to my customer?
  - id: getCEPSbyMandator
    intent: List CEPs for a mandator
    question: What CEPs can a particular mandator ship from?
  - id: getProductsbyMandatorandCep
    intent: List products a CEP can ship
    question: Which products can a CEP ship for a given weight and dimensions?
  - id: getProfileByMandatorByCepByProduct
    intent: Get services for a product at a CEP
    question: What services are offered for a specific product at a CEP?
  phrasing_ops: 4
  slug: parcelone-profile-api
- baseURL: https://sandbox.parcelone.io/shippingapi/v1
  baseurl_source: declared
  description: The shipment API from ParcelOne — 5 operation(s) for shipment.
  name: ParcelOne Shipment API
  phrasing_intents:
  - id: getShipmentStatus
    intent: Get a shipment's status and last-mile carrier
    question: Has my Parcel.One shipment been delivered yet?
  - id: cancelShipment
    intent: Cancel a shipment
    question: Can I cancel a shipment that has already been processed?
  - id: reprintShipmentLabel
    intent: Reprint a shipment label
    question: Can I reprint a shipping label for a shipment?
  - id: reprintShipmentDocuments
    intent: Reprint a shipment's documents
    question: Can I reprint customs documents for a shipment?
  - id: registerShipment
    intent: Register a new shipment
    question: How do I register a new parcel shipment with Parcel.One?
  - id: getTrackings
    intent: Get tracking data for a shipment
    question: Where is my parcel right now?
  phrasing_ops: 6
  slug: parcelone-shipment-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/parcelone/capabilities/parcelone-capability-edges.yml
  title: ParcelOne Business Capability Map
  type: CapabilityMap
  url: capabilities/parcelone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parcelone/agentic-access/parcelone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parcelone-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/parcelone/rules/parcelone-rules.yml
  title: ''
  type: Spectral
  url: rules/parcelone-rules.yml
- group: design
  href: https://artifacts.apis.io/parcelone/json-ld/parcelone-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parcelone-context.jsonld
- group: design
  href: https://artifacts.apis.io/parcelone/vocabulary/parcelone-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parcelone-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parcelone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parcelone/data-model/parcelone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parcelone-data-model.yml
- group: design
  href: https://artifacts.apis.io/parcelone/conventions/parcelone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parcelone-conventions.yml
- group: design
  href: https://artifacts.apis.io/parcelone/errors/parcelone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parcelone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parcelone/conformance/parcelone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parcelone-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parcelone/llms/parcelone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcelone-llms.txt
- group: other
  href: https://artifacts.apis.io/parcelone/hosts/parcelone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcelone-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcel.one/en/legal-notice/
- group: auth
  href: https://artifacts.apis.io/parcelone/authentication/parcelone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parcelone-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parcelone/security/parcelone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcelone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcel.one/
- group: docs
  title: ''
  type: Documentation
  url: https://sandbox.parcelone.io/apidoc/
- group: docs
  title: ''
  type: APIReference
  url: https://sandbox.parcelone.io/apidoc/
- group: operate
  title: ''
  type: Support
  url: https://parcel.one/en/contact/
- group: company
  title: ''
  type: Blog
  url: https://parcel.one/de/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sandbox.parcelone.io/apidoc/
- group: commercial
  href: https://artifacts.apis.io/parcelone/terms/parcelone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parcelone-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/parcelone/data-license/parcelone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parcelone-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://parcel.one/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: ParcelOne provides international shipping, fulfillment, tracking, customs, and local delivery solutions for e‑commerce businesses, operating a centrally located logistics hub in Germany with AI‑driven high‑speed sorting to enable cross‑border commerce and optimized local deliveries worldwide.
image: https://parcel.one/wp-content/uploads/2026/07/Captura-de-pantalla-2026-07-30-185545.png
json_schemas:
- name: Customer
  property_count: 7
  slug: parcelone-customer
- name: Format
  property_count: 6
  slug: parcelone-format
- name: MobileReturnsResult
  property_count: 2
  slug: parcelone-mobile-returns-result
- name: Profile
  property_count: 5
  slug: parcelone-profile
- name: ResultSuccess
  property_count: 6
  slug: parcelone-result-success
- name: ShipmentDocumentsResult
  property_count: 11
  slug: parcelone-shipment-documents-result
- name: ShipmentResult
  property_count: 12
  slug: parcelone-shipment-result
jsonld:
- class_count: 38
  name: Parcelone Context
  property_count: 183
  slug: parcelone-context
layout: provider
modified: '2026-10-28'
name: ParcelOne
nav: Providers
network: true
overview: 'ParcelOne publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Closing API, Customer API, Customs API, and 5 more. Tagged areas include Logistics, Shipping, E-Commerce, Fulfillment, and International.


  The ParcelOne catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ParcelOne''s developer surface includes authentication, documentation, API reference, support, engineering blog, and 18 more developer resources.'
plans:
- name: ParcelOne Plans Pricing
  plan_count: 0
  slug: parcelone-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: ParcelOne Rate Limits
  slug: parcelone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: ParcelOne API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: parcelone-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.91
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parcelone/parcelone-2026-11-03T140939.png
security:
- kind: authentication
  name: ParcelOne Authentication
  slug: parcelone-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ParcelOne Domain Security
  slug: parcelone-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: create-shipment
  slug: parcelone-create-shipment
  url: https://artifacts.apis.io/parcelone/skills/parcelone-create-shipment.md
- name: parcelone-shipping
  slug: parcelone-shipping
  url: https://artifacts.apis.io/parcelone/skills/parcelone-shipping.md
- name: parcelone-tracklmc
  slug: parcelone-tracklmc
  url: https://artifacts.apis.io/parcelone/skills/parcelone-tracklmc.md
slug: parcelone
tags:
- Logistics
- Shipping
- E-Commerce
- Fulfillment
- International
website: https://parcel.one/
---
