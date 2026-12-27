---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: UPS Agentic Access
  operation_count: 11
  slug: ups-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 1
apis:
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Address validation and standardization
  name: UPS Address Validation API
  phrasing_intents:
  - id: validateAddressStreetLevel
    intent: Validate and standardize a street-level address
    question: Is this street address valid and standardized?
  phrasing_ops: 1
  slug: ups-address-validation-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: International paperless document management
  name: UPS Paperless Documents API
  phrasing_intents:
  - id: uploadPaperlessDocument
    intent: Upload a paperless trade document
    question: How do I upload a commercial invoice for paperless trade?
  phrasing_ops: 1
  slug: ups-paperless-documents-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Pickup scheduling and management
  name: UPS Pickup API
  phrasing_intents:
  - id: schedulePickup
    intent: Schedule a pickup for shipments
    question: How do I schedule a pickup for several shipments at one address?
  - id: cancelPickup
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled earlier?
  phrasing_ops: 2
  slug: ups-pickup-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Shipping rates and service comparison
  name: UPS Rating API
  phrasing_intents:
  - id: shopRates
    intent: Compare UPS rates across all services
    question: How do I compare prices and transit times across every UPS service for a shipment?
  - id: getRate
    intent: Get one UPS service rate for a shipment
    question: What does a specific UPS service cost for my shipment?
  phrasing_ops: 2
  slug: ups-rating-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Shipment creation and label generation
  name: UPS Shipping API
  phrasing_intents:
  - id: createShipment
    intent: Create a shipment and get a label
    question: How do I create a shipment and get a shipping label back?
  - id: voidShipment
    intent: Void a shipment before it ships
    question: How do I cancel a shipment before UPS picks it up?
  phrasing_ops: 2
  slug: ups-shipping-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Transit time and service schedules
  name: UPS Time In Transit API
  phrasing_intents:
  - id: getTimeInTransit
    intent: Estimate how long a shipment takes
    question: How many days will it take to ship a package from my warehouse to a customer?
  phrasing_ops: 1
  slug: ups-time-in-transit-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: Package tracking and status
  name: UPS Tracking API
  phrasing_intents:
  - id: trackShipment
    intent: Track a package by tracking number
    question: Where is my package right now?
  phrasing_ops: 1
  slug: ups-tracking-api
- baseURL: https://onlinetools.ups.com/api
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: UPS O Auth API
  phrasing_intents:
  - id: getOAuthToken
    intent: Get an access token for the UPS shipping API
    question: How do I get an access token to call the UPS shipping API?
  phrasing_ops: 1
  slug: ups-oauth-api
artifact_total: 76
collections:
- collection_type: open
  name: UPS Shipping Address Validation API
  slug: open-ups-address-validation-api
- collection_type: open
  name: UPS Shipping Address Validation OAuth API
  slug: open-ups-oauth-api
- collection_type: open
  name: UPS Shipping Address Validation Paperless Documents API
  slug: open-ups-paperless-documents-api
- collection_type: open
  name: UPS Shipping Address Validation Pickup API
  slug: open-ups-pickup-api
- collection_type: open
  name: UPS Shipping Address Validation Rating API
  slug: open-ups-rating-api
- collection_type: open
  name: UPS Address Validation Shipping API
  slug: open-ups-shipping-api
- collection_type: open
  name: UPS Shipping API
  slug: open-ups-shipping
- collection_type: open
  name: UPS Shipping Address Validation Time In Transit API
  slug: open-ups-time-in-transit-api
- collection_type: open
  name: UPS Shipping Address Validation Tracking API
  slug: open-ups-tracking-api
common:
- group: agent
  href: https://artifacts.apis.io/ups/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ups/rules/ups-rules.yml
  title: ''
  type: Spectral
  url: rules/ups-rules.yml
- group: design
  href: https://artifacts.apis.io/ups/rules/ups-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ups-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ups/json-ld/ups-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ups-context.jsonld
- group: design
  href: https://artifacts.apis.io/ups/vocabulary/ups-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ups-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ups/data-model/ups-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ups-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ups/security/ups-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ups-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ups/errors/ups-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ups-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ups/conformance/ups-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ups-conformance.yml
- group: other
  href: https://artifacts.apis.io/ups/overlays/ups-address-validation-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ups-address-validation-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ups/hosts/ups-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ups-hosts.yml
- group: build
  href: https://artifacts.apis.io/ups/integrations/ups-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ups-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ups/vendors/ups-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ups-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ups/security/ups-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ups-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ups/plans/ups-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ups-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ups/rate-limits/ups-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ups-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ups/finops/ups-finops.yml
  title: ''
  type: FinOps
  url: finops/ups-finops.yml
- group: other
  href: https://artifacts.apis.io/ups/capabilities/ups-capability-edges.yml
  title: UPS Business Capability Map
  type: CapabilityMap
  url: capabilities/ups-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ups/agentic-access/ups-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ups-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ups/security/ups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ups-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ups/authentication/ups-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ups-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ups
- group: company
  title: ''
  type: Website
  url: https://www.ups.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ups.com
- group: other
  title: ''
  type: API Catalog
  url: https://developer.ups.com/catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ups.com/get-started
coverage:
  checked: '2026-12-11'
  detail: Developer portal at https://www.ups.com serves only a JavaScript shell, preventing extraction of OpenAPI or other specs.
  evidence:
  - status: 200
    url: https://www.ups.com
  reason: js-rendered-docs
  state: unreadable
created: '2025-03-01'
description: United Parcel Service (UPS) is a multinational package delivery and supply chain management company headquartered in the United States. Founded in 1907, UPS operates a worldwide logistics network that handles millions of shipments daily, offering services such as parcel delivery, freight forwarding, customs brokerage, and e‑commerce solutions. The UPS API suite provides developers with programmatic access to shipping, tracking, rating, address validation, pickup scheduling, paperless international documentation, and time‑in‑transit estimation, all secured via OAuth 2.0 authentication.
examples:
- key_count: 2
  name: UPS Shop Rates Example
  slug: ups-shop-rates-example
- key_count: 2
  name: UPS Track Shipment Example
  slug: ups-track-shipment-example
features:
- 'UPS: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- UPS Developer Kit APIs (Shipping, Tracking, Rating, Address Validation) require account; shipping rates per package/zone.
finops:
- has_sources: true
  method: generated
  name: UPS Finops
  primary_unit: ''
  service_category: Logistics / Shipping
  slug: ups-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ups.png
json_schemas:
- name: Address
  property_count: 6
  slug: ups-address
- name: AddressValidationRequest
  property_count: 1
  slug: ups-address-validation-request
- name: AddressValidationResponse
  property_count: 1
  slug: ups-address-validation-response
- name: AddressValidationRequest
  property_count: 1
  slug: ups-addressvalidationrequest
- name: AddressValidationResponse
  property_count: 1
  slug: ups-addressvalidationresponse
- name: CancelPickupResponse
  property_count: 1
  slug: ups-cancel-pickup-response
- name: CancelPickupResponse
  property_count: 1
  slug: ups-cancelpickupresponse
- name: ErrorResponse
  property_count: 1
  slug: ups-errorresponse
- name: OAuthTokenResponse
  property_count: 6
  slug: ups-oauth-token-response
- name: OAuthTokenResponse
  property_count: 6
  slug: ups-oauthtokenresponse
- name: PackageInfo
  property_count: 3
  slug: ups-packageinfo
- name: PaperlessDocumentRequest
  property_count: 1
  slug: ups-paperless-document-request
- name: PaperlessDocumentResponse
  property_count: 1
  slug: ups-paperless-document-response
- name: PaperlessDocumentRequest
  property_count: 1
  slug: ups-paperlessdocumentrequest
- name: PaperlessDocumentResponse
  property_count: 1
  slug: ups-paperlessdocumentresponse
- name: PickupRequest
  property_count: 1
  slug: ups-pickup-request
- name: PickupResponse
  property_count: 1
  slug: ups-pickup-response
- name: PickupRequest
  property_count: 1
  slug: ups-pickuprequest
- name: PickupResponse
  property_count: 1
  slug: ups-pickupresponse
- name: RateRequest
  property_count: 1
  slug: ups-rate-request
- name: RateResponse
  property_count: 1
  slug: ups-rate-response
- name: RateRequest
  property_count: 1
  slug: ups-raterequest
- name: RateResponse
  property_count: 1
  slug: ups-rateresponse
- name: ServiceCode
  property_count: 2
  slug: ups-servicecode
- name: ShipmentRequest
  property_count: 1
  slug: ups-shipment-request
- name: ShipmentResponse
  property_count: 1
  slug: ups-shipment-response
- name: UPS Shipment
  property_count: 7
  slug: ups-shipment
- name: ShipmentRequest
  property_count: 1
  slug: ups-shipmentrequest
- name: ShipmentResponse
  property_count: 1
  slug: ups-shipmentresponse
- name: ShipperInfo
  property_count: 5
  slug: ups-shipperinfo
- name: TimeInTransitRequest
  property_count: 13
  slug: ups-time-in-transit-request
- name: TimeInTransitResponse
  property_count: 3
  slug: ups-time-in-transit-response
- name: TimeInTransitRequest
  property_count: 13
  slug: ups-timeintransitrequest
- name: TimeInTransitResponse
  property_count: 3
  slug: ups-timeintransitresponse
- name: TrackResponse
  property_count: 1
  slug: ups-track-response
- name: TrackResponse
  property_count: 1
  slug: ups-trackresponse
- name: VoidResponse
  property_count: 1
  slug: ups-void-response
- name: VoidResponse
  property_count: 1
  slug: ups-voidresponse
json_structures:
- name: UPS Shipment Structure
  property_count: 0
  slug: ups-shipment-structure
- name: UPS Structure
  property_count: 0
  slug: ups-structure
jsonld:
- class_count: 4
  name: Ups Context
  property_count: 17
  slug: ups-context
layout: provider
modified: '2026-05-19'
name: UPS
nav: Providers
network: true
overview: 'UPS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Address Validation API, Paperless Documents API, Pickup API, and 5 more. Tagged areas include Logistics, Shipping, Supply Chain, Package Delivery, and Freight.


  The UPS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  UPS''s developer surface includes authentication, getting-started guide, and 24 more developer resources.'
plans:
- name: UPS Plans Pricing
  plan_count: 1
  slug: ups-plans-pricing
press:
- date: ''
  title: The Brilliant Ways UPS Uses Artificial Intelligence ...
  url: https://www.cbcommerce.eu/blog/2018/07/20/the-brilliant-ways-ups-uses-artificial-intelligence-machine-learning-and-big-data/?srsltid=AfmBOorrQQp7X1xM0zzx_HDJ98Vlb7BOUbH4JecNh0VQSBdOodiJ7iSI
- date: ''
  title: UPS Uses Artificial Intelligence For Pricing
  url: https://www.forbes.com/sites/stevebanker/2025/04/21/ups-uses-artificial-intelligence-for-pricing/
- date: ''
  title: UPS is improving careers and access to opportunity with ...
  url: https://about.ups.com/us/en/our-stories/innovation-driven/ups-is-improving-careers-and-access-to-opportunity-with-the-help.html
- date: ''
  title: UPS is teaming up with artificial intelligence to try and ...
  url: https://www.facebook.com/12news/posts/ups-is-teaming-up-with-artificial-intelligence-to-try-and-reduce-delivery-theft-/717383273756399/
- date: ''
  title: How UPS is using AI, from shipper pricing to customs ...
  url: https://www.supplychaindive.com/news/ups-ai-employee-upskilling-network-changes/816412/
random_paper: 24
rate_limits:
- limit_count: 1
  name: UPS Rate Limits
  slug: ups-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UPS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ups-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: UPS API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: ups-rules
scopes:
- name: UPS Scopes
  scope_count: 0
  slug: ups-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.62
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 65.9
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 40.6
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
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ups/ups-2026-06-20T200507.png
security:
- kind: authentication
  name: UPS Authentication
  slug: ups-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: UPS Domain Security
  slug: ups-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UPS Vulnerability Disclosure
  slug: ups-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: ups-create-and-void-shipment
  slug: ups-create-and-void-shipment
  url: https://artifacts.apis.io/ups/skills/ups-create-and-void-shipment.md
- name: ups-pickup-schedule-and-cancel
  slug: ups-pickup-schedule-and-cancel
  url: https://artifacts.apis.io/ups/skills/ups-pickup-schedule-and-cancel.md
- name: ups-rating-get-shop-rate
  slug: ups-rating-get-shop-rate
  url: https://artifacts.apis.io/ups/skills/ups-rating-get-shop-rate.md
slug: ups
tags:
- Logistics
- Shipping
- Supply Chain
- Package Delivery
- Freight
website: https://www.ups.com
---
