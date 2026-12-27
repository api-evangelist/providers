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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Shippo Agentic Access
  operation_count: 29
  slug: shippo-agentic-access
  summary_line: 29 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Validate and manage shipping addresses
  name: Shippo Addresses API
  phrasing_intents:
  - id: listAddresses
    intent: List saved addresses
    question: Which addresses have I saved for shipping?
  - id: createAddress
    intent: Save a shipping address
    question: How do I save a new address for shipping?
  - id: getAddress
    intent: Look up a saved address
    question: What details are stored for one of my saved addresses?
  - id: validateAddress
    intent: Validate an address
    question: Is a saved address valid for carriers?
  phrasing_ops: 4
  slug: shippo-addresses-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Manage carrier account integrations
  name: Shippo Carrier Accounts API
  phrasing_intents:
  - id: listCarrierAccounts
    intent: List my carrier accounts
    question: Which carriers have I connected accounts with?
  - id: createCarrierAccount
    intent: Connect a carrier account
    question: How do I connect my UPS or FedEx account to Shippo?
  - id: getCarrierAccount
    intent: Get a carrier account
    question: What are the details of one of my carrier accounts?
  - id: updateCarrierAccount
    intent: Update a carrier account
    question: How do I change the credentials on an existing carrier account?
  phrasing_ops: 4
  slug: shippo-carrier-accounts-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Define parcel dimensions and weight
  name: Shippo Parcels API
  phrasing_intents:
  - id: listParcels
    intent: List parcels
    question: What parcels have I defined for my shipments?
  - id: createParcel
    intent: Define a parcel's dimensions and weight
    question: How do I define the size and weight of a package before getting rates?
  - id: getParcel
    intent: Get a parcel
    question: What are the dimensions and weight of a specific parcel?
  phrasing_ops: 3
  slug: shippo-parcels-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Retrieve shipping rates from carriers
  name: Shippo Rates API
  phrasing_intents:
  - id: getShipmentRates
    intent: Get shipping rates for a shipment
    question: What carriers and prices can I offer for a shipment?
  - id: getRate
    intent: Get one shipping rate
    question: How do I look up a single rate by its ID?
  phrasing_ops: 2
  slug: shippo-rates-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Request label refunds
  name: Shippo Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been processed for my labels?
  - id: createRefund
    intent: Refund a purchased label
    question: How do I refund a customer's purchased shipping label?
  - id: getRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  phrasing_ops: 3
  slug: shippo-refunds-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Create and manage shipments
  name: Shippo Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which shipments have I created?
  - id: createShipment
    intent: Create a shipment
    question: How do I create a new shipment to ship a package?
  - id: getShipment
    intent: Get a shipment
    question: What are the details of a specific shipment?
  - id: getShipmentRates
    intent: Get rates for a shipment
    question: What carrier rates are available for a shipment?
  phrasing_ops: 4
  slug: shippo-shipments-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Track shipments across carriers
  name: Shippo Tracking API
  phrasing_intents:
  - id: getTrackingStatus
    intent: Get a shipment's tracking status
    question: Where is my package right now, with its tracking number?
  - id: registerTrackingWebhook
    intent: Register a tracking webhook
    question: How do I get real-time tracking updates for a shipment?
  phrasing_ops: 2
  slug: shippo-tracking-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Purchase shipping labels
  name: Shippo Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List purchased shipping labels
    question: Which shipping labels have I already purchased?
  - id: createTransaction
    intent: Buy a shipping label from a rate
    question: How do I buy a shipping label once I have a rate?
  - id: getTransaction
    intent: Get a purchased shipping label
    question: What are the details of one purchased label?
  phrasing_ops: 3
  slug: shippo-transactions-api
- baseURL: https://api.goshippo.com
  baseurl_source: spec
  description: Manage webhook subscriptions
  name: Shippo Webhooks API
  phrasing_intents:
  - id: registerTrackingWebhook
    intent: Subscribe a shipment to tracking updates
    question: How do I get real-time tracking updates for a shipment?
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions do I have?
  - id: createWebhook
    intent: Subscribe a URL to Shippo events
    question: How do I receive Shippo events at my own URL?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What URL and event does a given webhook subscribe to?
  - id: updateWebhook
    intent: Change a webhook subscription
    question: How do I point an existing webhook at a different URL?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop receiving events at a URL?
  phrasing_ops: 6
  slug: shippo-webhooks-api
artifact_total: 77
asyncapis:
- description: AsyncAPI 2.6 description of the Shippo Webhooks surface. Shippo delivers webhook events over HTTPS as POST requests to a subscriber-registered URL. Each delivery carries a JSON body with an envelope o
  name: Shippo Webhooks
  slug: shippo-webhooks-asyncapi
collections:
- collection_type: open
  name: Shippo Addresses API
  slug: open-shippo-addresses-api
- collection_type: open
  name: Shippo Addresses Carrier Accounts API
  slug: open-shippo-carrier-accounts-api
- collection_type: open
  name: Shippo Addresses Parcels API
  slug: open-shippo-parcels-api
- collection_type: open
  name: Shippo Addresses Rates API
  slug: open-shippo-rates-api
- collection_type: open
  name: Shippo Addresses Refunds API
  slug: open-shippo-refunds-api
- collection_type: open
  name: Shippo Addresses Shipments API
  slug: open-shippo-shipments-api
- collection_type: open
  name: Shippo Addresses Tracking API
  slug: open-shippo-tracking-api
- collection_type: open
  name: Shippo Addresses Transactions API
  slug: open-shippo-transactions-api
- collection_type: open
  name: Shippo Addresses Webhooks API
  slug: open-shippo-webhooks-api
- collection_type: open
  name: Shippo API
  slug: open-shippo
common:
- group: commercial
  href: https://artifacts.apis.io/shippo/plans/shippo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shippo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shippo/rate-limits/shippo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shippo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shippo/finops/shippo-finops.yml
  title: ''
  type: FinOps
  url: finops/shippo-finops.yml
- group: other
  href: https://artifacts.apis.io/shippo/capabilities/shippo-capability-edges.yml
  title: Shippo Business Capability Map
  type: CapabilityMap
  url: capabilities/shippo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shippo/agentic-access/shippo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shippo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shippo/security/shippo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shippo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shippo/security/shippo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shippo/authentication/shippo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shippo
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goshippo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.goshippo.com/shippoapi/public-api
- group: build
  title: ''
  type: SDKs
  url: https://docs.goshippo.com/docs/guides_general/clientlibraries
- group: start
  title: ''
  type: GettingStarted
  url: https://support.goshippo.com/hc/en-us/articles/4404415886491-Shippo-API-Quick-Start-Guide
- group: commercial
  title: ''
  type: Pricing
  url: https://goshippo.com/pricing/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goshippo
- group: start
  title: ''
  type: DeveloperPortal
  url: https://goshippo.com/products/api
- group: company
  title: ''
  type: Website
  url: https://goshippo.com
- group: build
  title: ''
  type: Integrations
  url: https://goshippo.com/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goshippo/shippo-clawhub-skill
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.goshippo.com/llms.txt
- group: other
  href: https://artifacts.apis.io/shippo/compliance/shippo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shippo-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goshippo/ai
created: '2025-03-01'
description: Shippo provides a robust shipping API architecture that helps developers drive efficiency at scale. The Shippo API covers the complete shipping lifecycle from pre-purchase rate shopping across 80+ carriers to label generation, package tracking, and returns management. SDKs are available for Python, JavaScript, PHP, Java, Ruby, and Node.js.
examples:
- key_count: 4
  name: Shippo Create Shipment Example
  slug: shippo-create-shipment-example
- key_count: 4
  name: Shippo Purchase Label Example
  slug: shippo-purchase-label-example
features:
- 'API Starter: 30 free labels/mo + 7¢/label'
- 'API Premier: custom volume discounts, 24/7 monitoring optional'
- 40+ shipping carriers (USPS, FedEx, UPS, DHL, Royal Mail, Canada Post, etc.)
- 'Address validation (US: included; non-US: $0.09 Starter, $0.06 Premier)'
- Tracking webhooks
- Returns labels
- Insurance
- Rating across carriers
- REST API at api.goshippo.com
- Default 250 req/min/token
- Bearer token auth
- Webhooks for shipment, transaction, batch events
- Carrier accounts management API
- Customs documents API
- Batch label creation
- API calls not associated with labels billed at API Starter rates
finops:
- has_sources: true
  method: derived
  name: Shippo Finops
  primary_unit: validation
  service_category: ''
  slug: shippo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippo.png
json_schemas:
- name: Address
  property_count: 16
  slug: shippo-address
- name: AddressCreateRequest
  property_count: 12
  slug: shippo-addresscreaterequest
- name: AddressPaginatedList
  property_count: 4
  slug: shippo-addresspaginatedlist
- name: CarrierAccount
  property_count: 8
  slug: shippo-carrieraccount
- name: CarrierAccountCreateRequest
  property_count: 4
  slug: shippo-carrieraccountcreaterequest
- name: CarrierAccountPaginatedList
  property_count: 4
  slug: shippo-carrieraccountpaginatedlist
- name: Parcel
  property_count: 10
  slug: shippo-parcel
- name: ParcelCreateRequest
  property_count: 7
  slug: shippo-parcelcreaterequest
- name: ParcelPaginatedList
  property_count: 4
  slug: shippo-parcelpaginatedlist
- name: Rate
  property_count: 14
  slug: shippo-rate
- name: RatePaginatedList
  property_count: 2
  slug: shippo-ratepaginatedlist
- name: Refund
  property_count: 5
  slug: shippo-refund
- name: RefundCreateRequest
  property_count: 2
  slug: shippo-refundcreaterequest
- name: RefundPaginatedList
  property_count: 4
  slug: shippo-refundpaginatedlist
- name: Shippo Shipment
  property_count: 11
  slug: shippo-shipment
- name: ShipmentCreateRequest
  property_count: 7
  slug: shippo-shipmentcreaterequest
- name: ShipmentPaginatedList
  property_count: 4
  slug: shippo-shipmentpaginatedlist
- name: TrackingStatus
  property_count: 10
  slug: shippo-trackingstatus
- name: TrackingWebhookRequest
  property_count: 3
  slug: shippo-trackingwebhookrequest
- name: Shippo Transaction
  property_count: 11
  slug: shippo-transaction
- name: TransactionCreateRequest
  property_count: 4
  slug: shippo-transactioncreaterequest
- name: TransactionPaginatedList
  property_count: 4
  slug: shippo-transactionpaginatedlist
- name: Webhook
  property_count: 7
  slug: shippo-webhook
- name: WebhookCreateRequest
  property_count: 3
  slug: shippo-webhookcreaterequest
json_structures:
- name: Shippo Shipment Structure
  property_count: 0
  slug: shippo-shipment-structure
- name: Shippo Structure
  property_count: 0
  slug: shippo-structure
jsonld:
- class_count: 41
  name: Shippo Context
  property_count: 18
  slug: shippo-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.goshippo.com over HTTP.
  name: Shippo MCP Server
  slug: shippo
modified: '2026-05-30'
name: Shippo
nav: Providers
network: true
overview: 'Shippo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Addresses API, Carrier Accounts API, Parcels API, and 6 more. Tagged areas include E-Commerce, Labels, Logistics, Returns, and Shipping.


  The Shippo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Shippo''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: Shippo Plans Pricing
  plan_count: 9
  slug: shippo-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Shippo Rate Limits
  slug: shippo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Shippo — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: shippo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shippo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: shippo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Shippo API Rules
  rule_count: 14
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 7
  slug: shippo-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.59
  coverage:
    artifact_dirs: 32
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 73.3
    developer_ergonomics: 71.4
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shippo/shippo-2026-06-20T193822.png
security:
- kind: authentication
  name: Shippo Authentication
  slug: shippo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shippo Domain Security
  slug: shippo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shippo Trust Center
  slug: shippo-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 1
skills:
- name: shippo-official
  slug: shippo-official
slug: shippo
tags:
- E-Commerce
- Labels
- Logistics
- Returns
- Shipping
- Tracking
website: https://goshippo.com
---
