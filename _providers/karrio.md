---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Karrio Agentic Access
  operation_count: 80
  slug: karrio-agentic-access
  summary_line: 80 operations · 47 acting
api_count: 1
apis:
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipping address. You can retrieve all addresses related to your Karrio account. Address objects are linked to your shipment history, and can be used for rec
  name: Karrio Addresses API
  phrasing_intents:
  - id: listAddresses
    intent: List saved addresses
    question: Which addresses have I saved for shipping?
  - id: createAddress
    intent: Save a new address
    question: How do I save a new shipping address?
  - id: retrieveAddress
    intent: Get one saved address
    question: Can I look up a single saved address by its ID?
  - id: updateAddress
    intent: Change a saved address
    question: Can I correct the street number on an existing address?
  - id: discardAddress
    intent: Delete a saved address
    question: How do I remove an address I no longer ship to?
  phrasing_ops: 5
  slug: karrio-addresses-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: API authentication resources.
  name: Karrio Auth API
  phrasing_intents:
  - id: '&&authenticate'
    intent: Get an access and refresh token
    question: How do I log in to Karrio and get a token pair?
  - id: '&&refresh_token'
    intent: Refresh an access token
    question: How do I swap a refresh token for a new access token?
  - id: '&&get_verified_token'
    intent: Complete two-factor login with an OTP
    question: How do I finish logging in after entering my two-factor code?
  - id: '&&verify_token'
    intent: Verify an authentication token
    question: Is my existing access token still valid?
  phrasing_ops: 4
  slug: karrio-auth-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio batch operation. You can retrieve all batch operations historically for your Karrio account.
  name: Karrio Batches API
  phrasing_intents:
  - id: '&&&&$import_file'
    intent: Import data files for tracking, orders, shipments or billing
    question: How do I import a CSV of tracking numbers for my shipments?
  - id: listBatchOperations
    intent: List all batch import operations
    question: Which data import batches have I started?
  - id: retrieveBatchOperation
    intent: Check a batch operation's progress
    question: Has my data import finished?
  - id: '&&&&$create_orders'
    intent: Create orders in bulk
    question: Can I create many orders in one request?
  - id: '&&&&$create_shipments'
    intent: Create shipments in bulk
    question: Can I create a large number of shipments at once?
  - id: '&&&&$create_trackers'
    intent: Create tracking records in bulk
    question: Can I bulk-add tracking numbers for a batch of shipments?
  phrasing_ops: 6
  slug: karrio-batches-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio carrier extension. You can retrieve all supported carrier extensions available.
  name: Karrio Carriers API
  phrasing_intents:
  - id: listCarriers
    intent: List configured carriers
    question: Which carriers are configured in my account?
  - id: getServices
    intent: List a carrier's services
    question: What services does a specific carrier offer?
  phrasing_ops: 2
  slug: karrio-carriers-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio carrier connections. You can retrieve all carrier connections available to your account. The `carrier_id` is a friendly name you assign to your connection.
  name: Karrio Connections API
  phrasing_intents:
  - id: listCarrierConnections
    intent: List my carrier connections
    question: Which carriers have I connected to Karrio?
  - id: addCarrierConnection
    intent: Connect a carrier account
    question: How do I connect my Amazon Shipping account to Karrio?
  - id: retrieveCarrierConnection
    intent: Get a carrier connection
    question: What credentials are stored for one of my carrier connections?
  - id: updateCarrierConnection
    intent: Update a carrier connection
    question: Can I change the credentials on an existing carrier connection?
  - id: removeCarrierConnection
    intent: Remove a carrier connection
    question: How do I disconnect a carrier account I no longer use?
  phrasing_ops: 5
  slug: karrio-connections-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio document upload record. A Document upload record keep traces of shipping trade documents uploaded to carriers to fast track customs and border processing.
  name: Karrio Documents API
  phrasing_intents:
  - id: '&&&&$$generateDocument'
    intent: Generate a shipping document from a template
    question: How do I generate a GS1 label or invoice from a template?
  - id: listDocumentTemplates
    intent: List document templates
    question: Which document templates are available for building labels and manifests?
  - id: createDocumentTemplate
    intent: Create a document template
    question: How do I create a reusable template for customs or waybill documents?
  - id: retrieveDocumentTemplate
    intent: Retrieve a shipping document upload record
    question: How do I check the status of one uploaded document?
  - id: updateDocumentTemplate
    intent: Update a document template
    question: How do I change the content of an existing template?
  - id: discardDocumentTemplate
    intent: Delete a document template
    question: How do I delete a template I no longer use?
  - id: $$$$$&uploads
    intent: List shipping document upload records
    question: Which shipping documents have been uploaded for a given shipment?
  - id: $$$$$&upload
    intent: Upload shipping documents to a shipment
    question: How do I attach customs or other shipping documents to a shipment?
  phrasing_ops: 9
  slug: karrio-documents-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: 'This is an object representing your Karrio manifest details. Some carriers require manifests to be created after labels are generated. A manifest is a summary of all the shipments that are being sent '
  name: Karrio Manifests API
  phrasing_intents:
  - id: listManifests
    intent: List shipping manifests
    question: Which manifests have I created for a particular carrier?
  - id: createManifest
    intent: Create a shipping manifest
    question: How do I group several purchased labels into one carrier manifest?
  - id: retrieveManifest
    intent: Retrieve a shipping manifest
    question: What details are in a specific manifest?
  phrasing_ops: 3
  slug: karrio-manifests-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio order. You can create Karrio orders to organize your shipments and ship line items separately.
  name: Karrio Orders API
  phrasing_intents:
  - id: listOrders
    intent: List all orders
    question: Which orders have I created in Karrio?
  - id: createOrder
    intent: Create an order
    question: How do I create an order with line items and a recipient address?
  - id: retrieveOrder
    intent: Get an order
    question: What are the details of one order?
  - id: updateOrder
    intent: Update an order's options or metadata
    question: Can I change the currency or payment account on an order?
  - id: dismissOrder
    intent: Dismiss an order from fulfillment
    question: How do I remove an order from fulfillment?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order?
  phrasing_ops: 6
  slug: karrio-orders-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipping parcel. Parcel objects are linked to your shipment history, and can be used for recurring shipping using the same packaging.
  name: Karrio Parcels API
  phrasing_intents:
  - id: listParcels
    intent: List stored parcels
    question: Which parcels have I stored in Karrio?
  - id: createParcel
    intent: Create a parcel
    question: How do I add a new parcel with its dimensions and weight?
  - id: retrieveParcel
    intent: Retrieve a parcel
    question: What are the details of one parcel?
  - id: updateParcel
    intent: Update a parcel
    question: Can I change the dimensions of an existing parcel?
  - id: discardParcel
    intent: Remove a parcel
    question: How do I delete a parcel I no longer need?
  phrasing_ops: 5
  slug: karrio-parcels-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio pickup booking. You can retrieve all pickup booked historically for your Karrio account shipments.
  name: Karrio Pickups API
  phrasing_intents:
  - id: listPickups
    intent: List scheduled pickups
    question: Which shipments have pickups scheduled?
  - id: schedulePickup
    intent: Schedule a pickup for purchased labels
    question: How do I schedule a carrier pickup for shipments I already bought labels for?
  - id: retrievePickup
    intent: Retrieve a scheduled pickup
    question: What are the details of a scheduled pickup?
  - id: updatePickup
    intent: Update a scheduled pickup
    question: Can I reschedule a pickup I already scheduled?
  - id: cancelPickup
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled?
  phrasing_ops: 5
  slug: karrio-pickups-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: In some scenarios, all we need is to send request to a carrier using the Karrio unified API. The Proxy API comes handy for that as it turn Karrio into a simple middleware that converts and validate yo
  name: Karrio Proxy API
  phrasing_intents:
  - id: generateManifest
    intent: Create a shipment manifest
    question: How do I create a manifest for a batch of shipments?
  - id: pickupSchedule
    intent: Schedule a carrier pickup
    question: How do I schedule a pickup for my parcels?
  - id: pickupCancel
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled earlier?
  - id: pickupUpdate
    intent: Update a scheduled pickup
    question: How do I change the date or time of a pickup I already scheduled?
  - id: fetchRates
    intent: Get shipping rates for a shipment
    question: What are the shipping rates for my package to a destination?
  - id: buyLabel
    intent: Buy a shipping label with a selected rate
    question: How do I buy a carrier label for a package I already compared rates for?
  - id: voidLabel
    intent: Void a shipped label
    question: How do I cancel a shipment and its label?
  - id: getTracking
    intent: Track a shipment by tracking number
    question: How do I track a package by its tracking number?
  phrasing_ops: 9
  slug: karrio-proxy-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipment. A Shipment guides you through process of preparing and purchasing a label for an order. A Shipment transitions through multiple statuses throughout
  name: Karrio Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which shipments have I created?
  - id: createShipment
    intent: Create a shipment
    question: How do I create a new shipment to a recipient address?
  - id: retrieveShipment
    intent: Get a shipment
    question: What are the details of one shipment?
  - id: updateShipment
    intent: Update a shipment's label, reference or payment
    question: Can I change the label type of an existing shipment?
  - id: cancelShipment
    intent: Void a shipment with its label
    question: How do I void a shipment label I no longer need?
  - id: $$$$$purchase
    intent: Buy a shipping label for a shipment
    question: How do I buy a label for a shipment I already created?
  - id: $$$$$rates
    intent: Get fresh shipping rates for a shipment
    question: How do I refresh the shipping rates available for a shipment?
  phrasing_ops: 7
  slug: karrio-shipments-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio shipment tracker. A shipment tracker is an object attached to a shipment by it's tracking number. The tracker provide the latest tracking status and events a
  name: Karrio Trackers API
  phrasing_intents:
  - id: listTrackers
    intent: List package trackers
    question: Which shipments am I tracking across carriers?
  - id: addTracker
    intent: Track a package by tracking number
    question: How do I start tracking a package with its tracking number?
  - id: createTracker
    intent: Create a tracker from a tracking number
    question: Can I create a tracker directly from a tracking number and carrier?
  - id: retrieveTracker
    intent: Get a package tracker
    question: What is the current status of a tracked package?
  - id: updateTracker
    intent: Update a package tracker
    question: Can I add custom metadata to an existing tracker?
  - id: removeTracker
    intent: Discard a package tracker
    question: How do I stop tracking a package I no longer care about?
  phrasing_ops: 6
  slug: karrio-trackers-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: This is an object representing your Karrio webhook. You can configure webhook endpoints via the API to be notified about events happen in your Karrio account.
  name: Karrio Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when shipments are delivered by posting a webhook?
  - id: retrieveWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: removeWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: Can I send a test payload to a webhook to check it works?
  phrasing_ops: 6
  slug: karrio-webhooks-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: The Karrio API API from Karrio — 1 operation(s) for karrio api.
  name: Karrio Karrio API
  phrasing_intents:
  - id: '&&ping'
    intent: Check the instance is reachable
    question: Is the Karrio API up and reachable right now?
  phrasing_ops: 1
  slug: karrio-karrio-api-api
- baseURL: https://{karrio-instance-host}/
  baseurl_source: declared
  description: The References API from Karrio — 1 operation(s) for references.
  name: Karrio References API
  phrasing_intents:
  - id: '&&data'
    intent: List data references
    question: What data references are available?
  phrasing_ops: 1
  slug: karrio-references-api
artifact_total: 32
asyncapis:
- description: ''
  name: Karrio Webhooks
  slug: karrio-webhooks
common:
- group: other
  href: https://artifacts.apis.io/karrio/capabilities/karrio-capability-edges.yml
  title: Karrio Business Capability Map
  type: CapabilityMap
  url: capabilities/karrio-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/karrio/scopes/karrio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/karrio-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://karrio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://karrio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://karrio.io/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://karrio.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karrioapi
- group: operate
  title: ''
  type: Support
  url: https://github.com/orgs/karrioapi/discussions
- group: commercial
  title: ''
  type: Pricing
  url: https://karrio.io/platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karrio.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karrio.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/karrioapi
- group: docs
  href: https://artifacts.apis.io/karrio/graphql/karrio-graphql-schema.json
  title: ''
  type: GraphQL
  url: graphql/karrio-graphql-schema.json
- group: other
  href: https://artifacts.apis.io/karrio/overlays/karrio-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/karrio-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/karrio/packages/karrio-packages.yml
  title: ''
  type: Packages
  url: packages/karrio-packages.yml
- group: build
  href: https://artifacts.apis.io/karrio/packages/karrio-packages.yml
  title: ''
  type: SDKs
  url: packages/karrio-packages.yml
- group: build
  href: https://artifacts.apis.io/karrio/cli/karrio-cli.yml
  title: ''
  type: CLI
  url: cli/karrio-cli.yml
- group: design
  href: https://artifacts.apis.io/karrio/components/karrio-components.yml
  title: ''
  type: Components
  url: components/karrio-components.yml
- group: agent
  href: https://artifacts.apis.io/karrio/mcp/karrio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/karrio-mcp.yml
- group: build
  href: https://artifacts.apis.io/karrio/mcp/karrio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/karrio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/karrio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/karrio/llms/karrio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karrio-llms.txt
- group: design
  href: https://artifacts.apis.io/karrio/asyncapi/karrio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/karrio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/karrio/conventions/karrio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karrio-conventions.yml
- group: design
  href: https://artifacts.apis.io/karrio/data-model/karrio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karrio-data-model.yml
- group: design
  href: https://artifacts.apis.io/karrio/errors/karrio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karrio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karrio/lifecycle/karrio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/karrio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/karrio/changelog/karrio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/karrio-changelog.yml
- group: start
  href: https://artifacts.apis.io/karrio/sandbox/karrio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/karrio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/karrio/conformance/karrio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karrio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/karrio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/karrio-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/plans/karrio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karrio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/karrio/rate-limits/karrio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karrio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/finops/karrio-finops.yml
  title: ''
  type: FinOps
  url: finops/karrio-finops.yml
- group: agent
  href: https://artifacts.apis.io/karrio/agentic-access/karrio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karrio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/karrio/security/karrio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karrio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/karrio/authentication/karrio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karrio-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/terms/karrio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karrio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karrio/privacy/karrio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karrio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karrio/eligibility/karrio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karrio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/karrio/data-license/karrio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karrio-data-license.yml
created: '2024-03-30'
description: Karrio is an open-source, headless multi-carrier shipping platform for developers and logistics teams. Its unified REST API and GraphQL management API abstract more than thirty carrier integrations behind one resource-oriented interface covering live rating, label generation and purchase, package tracking, pickups, manifests, orders, customs documents and webhooks. Karrio can be self-hosted from the Apache-2.0 source, run as the managed Karrio Platform, or embedded and white-labelled under a commercial license.
finops:
- has_sources: true
  method: derived
  name: Karrio Finops
  primary_unit: subscription
  service_category: ''
  slug: karrio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karrio.png
layout: provider
mcp_servers:
- description: 'Karrio ships a first-party MCP server, @karrio/mcp, that exposes its multi-carrier shipping surface to MCP clients. It is a local server: it runs on the operator''s machine (stdio) or as a self-run Str'
  name: Karrio MCP Server
  slug: karrio-mcp-server
modified: '2026-09-16'
name: Karrio
nav: Providers
network: true
overview: 'Karrio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Addresses API, Auth API, Batches API, and 13 more. Tagged areas include Shipping, Logistics, Label Generation, Package Tracking, and Carrier.


  The Karrio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Karrio''s developer surface includes documentation, API reference, engineering blog, support, pricing, CLI, changelog, and 35 more developer resources.'
plans:
- name: Karrio Plans Pricing
  plan_count: 3
  slug: karrio-plans-pricing
- name: Karrio Price Estimates
  plan_count: 0
  slug: karrio-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Karrio Rate Limits
  slug: karrio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Karrio API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 12
  slug: karrio-rules
scopes:
- name: Karrio Scopes
  scope_count: 3
  slug: karrio-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 20.4
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 60.1
    developer_ergonomics: 41.3
    discoverability: 65.0
    operational_transparency: 35.7
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/karrio/karrio-2026-06-20T183922.png
security:
- kind: authentication
  name: Karrio Authentication
  slug: karrio-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Karrio Domain Security
  slug: karrio-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Karrio Vulnerability Disclosure
  slug: karrio-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: karrio-quote-and-buy-a-label
  slug: karrio-quote-and-buy-a-label
  url: https://artifacts.apis.io/karrio/skills/karrio-quote-and-buy-a-label.md
- name: karrio-schedule-pickup-and-close-the-day
  slug: karrio-schedule-pickup-and-close-the-day
  url: https://artifacts.apis.io/karrio/skills/karrio-schedule-pickup-and-close-the-day.md
- name: karrio-subscribe-to-shipping-events
  slug: karrio-subscribe-to-shipping-events
  url: https://artifacts.apis.io/karrio/skills/karrio-subscribe-to-shipping-events.md
- name: karrio-track-a-package
  slug: karrio-track-a-package
  url: https://artifacts.apis.io/karrio/skills/karrio-track-a-package.md
slug: karrio
tags:
- Shipping
- Logistics
- Label Generation
- Package Tracking
- Carrier
- Fulfillment
- Open Source
- Multi-Carrier
- Ratings
- Webhook
website: https://karrio.io/
---
