---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: shipcloud Agentic Access
  operation_count: 33
  slug: shipcloud-agentic-access
  summary_line: 33 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Addresses API from shipcloud — 2 operation(s) for addresses.
  name: shipcloud Addresses API
  phrasing_intents:
  - id: getAddresses
    intent: List saved addresses
    question: Which addresses have I saved for shipping?
  - id: postAddresses
    intent: Create an address
    question: How do I add a new address for a recipient?
  - id: getAddressesById
    intent: Get a saved address
    question: What does a specific saved address contain?
  phrasing_ops: 3
  slug: shipcloud-addresses-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Carriers API from shipcloud — 1 operation(s) for carriers.
  name: shipcloud Carriers API
  phrasing_intents:
  - id: getCarriers
    intent: List carriers available to me
    question: Which carriers can I use with my shipcloud account?
  phrasing_ops: 1
  slug: shipcloud-carriers-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Default Returns Address API from shipcloud — 1 operation(s) for default returns address.
  name: shipcloud Default Returns Address API
  phrasing_intents:
  - id: getDefaultReturnsAddress
    intent: Get the default return address
    question: What is my default return address?
  phrasing_ops: 1
  slug: shipcloud-default-returns-address-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Default Shipping Address API from shipcloud — 1 operation(s) for default shipping address.
  name: shipcloud Default Shipping Address API
  phrasing_intents:
  - id: getDefaultShippingAddress
    intent: Get the default shipping address
    question: What is my default shipping address?
  phrasing_ops: 1
  slug: shipcloud-default-shipping-address-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Invoice Address API from shipcloud — 1 operation(s) for invoice address.
  name: shipcloud Invoice Address API
  phrasing_intents:
  - id: getInvoiceAddress
    intent: Get my invoice address
    question: What is my company's invoice address?
  phrasing_ops: 1
  slug: shipcloud-invoice-address-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Manifests API from shipcloud — 2 operation(s) for manifests.
  name: shipcloud Manifests API
  phrasing_intents:
  - id: postManifests
    intent: Create a shipping manifest
    question: How do I create a manifest for a carrier?
  - id: getManifestsById
    intent: Get a shipping manifest
    question: What shipments are on a given manifest?
  phrasing_ops: 2
  slug: shipcloud-manifests-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Me API from shipcloud — 1 operation(s) for me.
  name: shipcloud Me API
  phrasing_intents:
  - id: getMe
    intent: Get my own user account
    question: Which user account am I authenticated as?
  phrasing_ops: 1
  slug: shipcloud-me-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Orders API from shipcloud — 2 operation(s) for orders.
  name: shipcloud Orders API
  phrasing_intents:
  - id: getOrders
    intent: List orders
    question: Which orders have been created for a customer?
  - id: postOrders
    intent: Create an order
    question: How do I create a new order with items and a total price?
  - id: getOrdersById
    intent: Get an order
    question: What are the details of a specific order?
  phrasing_ops: 3
  slug: shipcloud-orders-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Pickup Dropoff Locations API from shipcloud — 1 operation(s) for pickup dropoff locations.
  name: shipcloud Pickup Dropoff Locations API
  phrasing_intents:
  - id: getPickupDropoffLocations
    intent: Find pickup and dropoff locations for carriers
    question: Which pickup and dropoff locations can I use for a carrier?
  phrasing_ops: 1
  slug: shipcloud-pickup-dropoff-locations-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Pickup Requests API from shipcloud — 2 operation(s) for pickup requests.
  name: shipcloud Pickup Requests API
  phrasing_intents:
  - id: getPickupRequests
    intent: List my pickup requests
    question: Which pickup requests have I created?
  - id: postPickupRequests
    intent: Request a carrier pickup
    question: How do I ask a carrier to come and pick up my parcels?
  - id: getPickupRequestsById
    intent: Get one pickup request
    question: What are the details of a specific pickup request?
  phrasing_ops: 3
  slug: shipcloud-pickup-requests-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Shipment Quotes API from shipcloud — 1 operation(s) for shipment quotes.
  name: shipcloud Shipment Quotes API
  phrasing_intents:
  - id: postShipmentQuotes
    intent: Get a quote for a shipment
    question: How much will a specific shipment cost with a given carrier and service?
  phrasing_ops: 1
  slug: shipcloud-shipment-quotes-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Shipments API from shipcloud — 4 operation(s) for shipments.
  name: shipcloud Shipments API
  phrasing_intents:
  - id: getShipments
    intent: List shipments
    question: Which shipments have I created?
  - id: postShipments
    intent: Create a shipment
    question: How do I create a new shipment with a carrier and recipient?
  - id: getShipmentsById
    intent: Get a shipment
    question: What carrier and recipient does a specific shipment have?
  - id: putShipmentsById
    intent: Update a shipment
    question: How do I change the recipient or carrier of an existing shipment?
  - id: deleteShipmentsById
    intent: Delete a shipment
    question: Can I delete a shipment before its label is created?
  - id: getShipmentsByShipmentIdShipmentDocuments
    intent: List a shipment's documents
    question: What documents are attached to a shipment?
  - id: postShipmentsByShipmentIdShipmentDocuments
    intent: Add documents to a shipment
    question: How do I attach documents to an existing shipment?
  - id: getShipmentsByShipmentIdShipmentDocumentsByShipmentDocumentId
    intent: Get a shipment document
    question: What does one document attached to a shipment contain?
  phrasing_ops: 8
  slug: shipcloud-shipments-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Trackers API from shipcloud — 2 operation(s) for trackers.
  name: shipcloud Trackers API
  phrasing_intents:
  - id: getTrackers
    intent: List tracking links
    question: Which tracking links have I created?
  - id: postTrackers
    intent: Create a tracking link
    question: How do I start tracking a shipment by its tracking number?
  - id: getTrackersById
    intent: Get a tracking link
    question: What carrier and recipient does a tracking link have?
  phrasing_ops: 3
  slug: shipcloud-trackers-api
- baseURL: https://api.shipcloud.io/v1
  baseurl_source: declared
  description: The Webhooks API from shipcloud — 2 operation(s) for webhooks.
  name: shipcloud Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my shipcloud account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I get shipcloud to call my server when an event happens?
  - id: getWebhooksById
    intent: Get a webhook
    question: What URL and events does one webhook listen to?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from calling my server?
  phrasing_ops: 4
  slug: shipcloud-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Shipcloud Webhooks
  slug: shipcloud-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/shipcloud/well-known/shipcloud-web-2025-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipcloud-web-2025-security.txt
- group: auth
  href: https://artifacts.apis.io/shipcloud/well-known/shipcloud-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipcloud-status-security.txt
- group: build
  href: https://artifacts.apis.io/shipcloud/integrations/shipcloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shipcloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shipcloud/capabilities/shipcloud-capability-edges.yml
  title: shipcloud Business Capability Map
  type: CapabilityMap
  url: capabilities/shipcloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipcloud/agentic-access/shipcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipcloud-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shipcloud/rate-limits/shipcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipcloud-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/rules/shipcloud-shipcloud-developer-portal-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shipcloud-shipcloud-developer-portal-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/rules/shipcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/shipcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/json-ld/shipcloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shipcloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/shipcloud/vocabulary/shipcloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipcloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/asyncapi/shipcloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipcloud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/data-model/shipcloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipcloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shipcloud/changelog/shipcloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipcloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/conventions/shipcloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipcloud-conventions.yml
- group: start
  href: https://artifacts.apis.io/shipcloud/sandbox/shipcloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipcloud-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/shipcloud/lifecycle/shipcloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/shipcloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/lifecycle/shipcloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shipcloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/errors/shipcloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipcloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipcloud/conformance/shipcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipcloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipcloud/overlays/shipcloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipcloud-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shipcloud/llms/shipcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipcloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/shipcloud/well-known/shipcloud-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipcloud-support-security.txt
- group: agent
  href: https://artifacts.apis.io/shipcloud/well-known/shipcloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipcloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipcloud/hosts/shipcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipcloud/vendors/shipcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipcloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/shipcloud/packages/shipcloud-packages.yml
  title: ''
  type: SDKs
  url: packages/shipcloud-packages.yml
- group: build
  href: https://artifacts.apis.io/shipcloud/packages/shipcloud-packages.yml
  title: ''
  type: Packages
  url: packages/shipcloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/shipcloud/authentication/shipcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipcloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shipcloud/security/shipcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipcloud.io/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/shipcloud/shipcloud-developer-portal/blob/bc60ff1dbb31cede3a2b512127f1bc195dcc41c4/.spectral.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shipcloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shipcloud.io/concepts/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.shipcloud.io/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.shipcloud.io/
- group: operate
  title: ''
  type: Support
  url: https://developers.shipcloud.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.shipcloud.io/de/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipcloud.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipcloud
- group: start
  title: ''
  type: SignUp
  url: https://app.shipcloud.io/de/users/sign_up?plan=developer
- group: start
  title: ''
  type: Login
  url: https://app.shipcloud.io/users/sign_in/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/shipcloud_devs
created: '2026-10-09'
description: shipcloud (shipcloud GmbH) is a German multi-carrier shipping platform that lets online shops, apps and services create shipments, print labels, request pickups and track parcels across many carriers through a single REST API. Its developer portal at developers.shipcloud.io offers concepts, carrier-specific guides, integration tools, examples, an API reference and an OpenAPI spec, with a free developer plan for testing.
image: https://developers.shipcloud.io/assets/images/logos/shipcloud_logo.png
json_schemas:
- name: address
  property_count: 10
  slug: shipcloud-address
- name: address_with_id
  property_count: 11
  slug: shipcloud-address-with-id
- name: carrier_shipping
  property_count: 0
  slug: shipcloud-carrier-shipping
- name: carrier_tracking_only
  property_count: 0
  slug: shipcloud-carrier-tracking-only
- name: current_user
  property_count: 7
  slug: shipcloud-current-user
- name: manifest_response
  property_count: 8
  slug: shipcloud-manifest-response
- name: manifest
  property_count: 4
  slug: shipcloud-manifest
- name: Order
  property_count: 12
  slug: shipcloud-order
- name: package_minimal
  property_count: 4
  slug: shipcloud-package-minimal
- name: pickup_dropoff_location
  property_count: 16
  slug: shipcloud-pickup-dropoff-location
- name: pickup_request_object
  property_count: 6
  slug: shipcloud-pickup-request-object
- name: pickup
  property_count: 2
  slug: shipcloud-pickup
- name: service
  property_count: 0
  slug: shipcloud-service
- name: shipment_put
  property_count: 13
  slug: shipcloud-shipment-put
- name: shipment_response_object
  property_count: 27
  slug: shipcloud-shipment-response-object
- name: shipment
  property_count: 18
  slug: shipcloud-shipment
- name: tracker_object_with_id
  property_count: 12
  slug: shipcloud-tracker-object-with-id
- name: webhook_create_with_basic_auth
  property_count: 3
  slug: shipcloud-webhook-create-with-basic-auth
- name: webhook_object_with_id
  property_count: 5
  slug: shipcloud-webhook-object-with-id
jsonld:
- class_count: 26
  name: Shipcloud Context
  property_count: 111
  slug: shipcloud-context
layout: provider
modified: '2026-10-09'
name: shipcloud
nav: Providers
network: true
overview: 'shipcloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Addresses API, Carriers API, Default Returns Address API, and 11 more. Tagged areas include Company, Shipping, Logistics, Carrier, and Labels.


  The shipcloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  shipcloud''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: shipcloud Rate Limits
  slug: shipcloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: shipcloud API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: shipcloud-rules
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: shipcloud — shipcloud developer portal rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: shipcloud-shipcloud-developer-portal-spectral-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 20.4
      score: 14.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.57
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.3
    catalog_earned_first_party: 8.0
    catalog_gap: 46.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 14.4
    contract_quality: 78.2
    developer_ergonomics: 67.4
    discoverability: 83.9
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shipcloud/shipcloud-2026-10-11T125804.png
security:
- kind: authentication
  name: shipcloud Authentication
  slug: shipcloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: shipcloud Domain Security
  slug: shipcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipcloud
tags:
- Company
- Shipping
- Logistics
- Carrier
- Labels
- Tracking
- E-Commerce
website: https://www.shipcloud.io/
---
