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
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Deliveroo Agentic Access
  operation_count: 15
  slug: deliveroo-agentic-access
  summary_line: 15 operations · 11 acting
api_count: 9
apis:
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Deliveroo Catalogue API is part of the Retail Platform Suite and manages master grocery catalogues of up to 30,000 items per merchant. Retailers use it to publish product data, variations, and ava
  name: Deliveroo Catalogue API
  phrasing_intents:
  - id: getCatalogue
    intent: Get a brand's catalogue
    question: What is the latest uploaded catalogue for a brand?
  phrasing_ops: 1
  slug: catalogue-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Deliveroo Picking API supports the Retail Platform Suite picking flow, letting grocery operators process incoming orders, remove unavailable items, propose substitutions, and accept or reject orde
  name: Deliveroo Picking API
  phrasing_intents:
  - id: getActiveOrders
    intent: List active orders at a site
    question: Which orders are currently active at my site?
  - id: acceptPickingOrder
    intent: Accept an order for picking
    question: How do I accept an order so picking can begin?
  - id: rejectPickingOrder
    intent: Reject an order
    question: Can I reject an order that is still in PLACED status?
  - id: startPicking
    intent: Start picking an order
    question: How do I tell Deliveroo picking has started?
  - id: updateOrderItems
    intent: Amend items on an order
    question: Can I remove unavailable items from an order before accepting it?
  phrasing_ops: 5
  slug: picking-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Deliveries API from Deliveroo — 1 operation(s) for deliveries.
  name: Deliveroo Deliveries API
  phrasing_intents:
  - id: scheduleDelivery
    intent: Schedule a delivery-as-a-service delivery
    question: How do I schedule a delivery for an order my app manages?
  phrasing_ops: 1
  slug: deliveroo-deliveries-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Menus API from Deliveroo — 1 operation(s) for menus.
  name: Deliveroo Menus API
  phrasing_intents:
  - id: uploadMenu
    intent: Upload a menu for a brand
    question: How do I publish a new menu so customers see my latest offerings?
  - id: getMenu
    intent: Get a menu
    question: What is the status of a menu I uploaded earlier?
  phrasing_ops: 2
  slug: deliveroo-menus-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Opening Hours API from Deliveroo — 1 operation(s) for opening hours.
  name: Deliveroo Opening Hours API
  phrasing_intents:
  - id: getSiteOpeningHours
    intent: Get a site's opening hours
    question: What hours is a restaurant open each day?
  phrasing_ops: 1
  slug: deliveroo-opening-hours-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Orders API from Deliveroo — 2 operation(s) for orders.
  name: Deliveroo Orders API
  phrasing_intents:
  - id: updateOrderStatus
    intent: Accept, reject or confirm an order
    question: How do I accept a customer's order before it is auto-rejected?
  - id: createOrder
    intent: Place a new order from a quote
    question: How do I place a new order for a customer?
  phrasing_ops: 2
  slug: deliveroo-orders-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Pricing API from Deliveroo — 1 operation(s) for pricing.
  name: Deliveroo Pricing API
  phrasing_intents:
  - id: updatePricesPerSite
    intent: Override item prices at a site
    question: Can I set different prices for the same item at one site?
  phrasing_ops: 1
  slug: deliveroo-pricing-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Quotes API from Deliveroo — 1 operation(s) for quotes.
  name: Deliveroo Quotes API
  phrasing_intents:
  - id: createQuote
    intent: Get a delivery fee quote
    question: How much would Deliveroo charge to deliver an order from my app?
  phrasing_ops: 1
  slug: deliveroo-quotes-api
- baseURL: https://api.developers.deliveroo.com
  baseurl_source: declared
  description: The Sync Status API from Deliveroo — 1 operation(s) for sync status.
  name: Deliveroo Sync Status API
  phrasing_intents:
  - id: createSyncStatus
    intent: Report whether an order synced to the in-store system
    question: Did my kitchen successfully send the order to the in-store system?
  phrasing_ops: 1
  slug: deliveroo-sync-status-api
artifact_total: 100
asyncapis:
- description: Event-driven webhook callbacks delivered by the Deliveroo Developer Portal APIs. Integrators configure HTTPS webhook URLs for Order Events, Rider Events, and Menu (upload result) events. Each delivery
  name: Deliveroo Webhooks
  slug: deliveroo-webhooks-asyncapi
collections:
- collection_type: postman
  name: Deliveroo Catalogue API
  slug: postman-deliveroo-catalogue-api
- collection_type: postman
  name: Deliveroo Catalogue Deliveries API
  slug: postman-deliveroo-deliveries-api
- collection_type: postman
  name: Deliveroo Catalogue Menus API
  slug: postman-deliveroo-menus-api
- collection_type: postman
  name: Deliveroo Catalogue Opening Hours API
  slug: postman-deliveroo-opening-hours-api
- collection_type: postman
  name: Deliveroo Catalogue Orders API
  slug: postman-deliveroo-orders-api
- collection_type: postman
  name: Deliveroo Catalogue Picking API
  slug: postman-deliveroo-picking-api
- collection_type: postman
  name: Deliveroo Catalogue Pricing API
  slug: postman-deliveroo-pricing-api
- collection_type: postman
  name: Deliveroo Catalogue Quotes API
  slug: postman-deliveroo-quotes-api
- collection_type: postman
  name: Deliveroo Catalogue Sync Status API
  slug: postman-deliveroo-sync-status-api
- collection_type: open
  name: Deliveroo Catalogue API
  slug: open-deliveroo-catalogue-api
- collection_type: open
  name: Deliveroo Catalogue Deliveries API
  slug: open-deliveroo-deliveries-api
- collection_type: open
  name: Deliveroo Menu API
  slug: open-deliveroo-menu-api
- collection_type: open
  name: Deliveroo Catalogue Menus API
  slug: open-deliveroo-menus-api
- collection_type: open
  name: Deliveroo Catalogue Opening Hours API
  slug: open-deliveroo-opening-hours-api
- collection_type: open
  name: Deliveroo Order API
  slug: open-deliveroo-order-api
- collection_type: open
  name: Deliveroo Catalogue Orders API
  slug: open-deliveroo-orders-api
- collection_type: open
  name: Deliveroo Catalogue Picking API
  slug: open-deliveroo-picking-api
- collection_type: open
  name: Deliveroo Catalogue Pricing API
  slug: open-deliveroo-pricing-api
- collection_type: open
  name: Deliveroo Catalogue Quotes API
  slug: open-deliveroo-quotes-api
- collection_type: open
  name: Deliveroo Signature API
  slug: open-deliveroo-signature-api
- collection_type: open
  name: Deliveroo Site API
  slug: open-deliveroo-site-api
- collection_type: open
  name: Deliveroo Catalogue Sync Status API
  slug: open-deliveroo-sync-status-api
common:
- group: other
  href: https://artifacts.apis.io/deliveroo/capabilities/deliveroo-capability-edges.yml
  title: Deliveroo Business Capability Map
  type: CapabilityMap
  url: capabilities/deliveroo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/deliveroo/overview
- group: agent
  href: https://artifacts.apis.io/deliveroo/agentic-access/deliveroo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deliveroo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deliveroo/security/deliveroo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deliveroo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deliveroo/security/deliveroo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deliveroo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deliveroo/authentication/deliveroo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deliveroo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deliveroo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deliveroo
- group: company
  title: ''
  type: Website
  url: https://deliveroo.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.deliveroo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.deliveroo.com/v2.0/docs
- group: start
  title: ''
  type: SignupURL
  url: https://developers.deliveroo.com/
- group: auth
  title: ''
  type: Authentication
  url: https://api-docs.deliveroo.com/v2.0/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deliveroo.co.uk/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deliveroo.co.uk/legal
- group: operate
  title: ''
  type: Support
  url: https://deliveroo.co.uk/help
- group: company
  title: ''
  type: Blog
  url: https://deliveroo.co.uk/blog
- group: design
  href: https://artifacts.apis.io/deliveroo/rules/deliveroo-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deliveroo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/deliveroo/vocabulary/deliveroo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deliveroo-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/deliveroo/plans/deliveroo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deliveroo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deliveroo/rate-limits/deliveroo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deliveroo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deliveroo/finops/deliveroo-finops.yml
  title: ''
  type: FinOps
  url: finops/deliveroo-finops.yml
- group: other
  href: https://artifacts.apis.io/deliveroo/privacy/deliveroo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deliveroo-privacy-policy.yml
created: '2026-05-05'
description: A British online food delivery company operating across the United Kingdom, Europe, Asia, and the Middle East. Deliveroo's Developer Portal exposes three API suites — Partner Platform, Retail Platform, and Signature — that restaurants, grocers, and merchants use to integrate menus, orders, sites, and on-demand courier delivery.
examples:
- key_count: 3
  name: Catalogue Api Catalogue Example
  slug: catalogue-api-catalogue-example
- key_count: 1
  name: Catalogue Api Site Price Overrides Example
  slug: catalogue-api-site-price-overrides-example
- key_count: 3
  name: Menu Api Menu Upload Example
  slug: menu-api-menu-upload-example
- key_count: 3
  name: Order Api Order Status Update Example
  slug: order-api-order-status-update-example
- key_count: 4
  name: Order Api Sync Status Example
  slug: order-api-sync-status-example
- key_count: 1
  name: Picking Api Item Amendments Example
  slug: picking-api-item-amendments-example
- key_count: 1
  name: Picking Api Reject Order Example
  slug: picking-api-reject-order-example
- key_count: 2
  name: Signature Api Delivery Request Example
  slug: signature-api-delivery-request-example
- key_count: 3
  name: Signature Api Location Example
  slug: signature-api-location-example
- key_count: 2
  name: Signature Api Order Example
  slug: signature-api-order-example
- key_count: 3
  name: Signature Api Order Request Example
  slug: signature-api-order-request-example
- key_count: 2
  name: Signature Api Quote Example
  slug: signature-api-quote-example
- key_count: 2
  name: Signature Api Quote Request Example
  slug: signature-api-quote-request-example
- key_count: 1
  name: Site Api Opening Hours Example
  slug: site-api-opening-hours-example
- key_count: 2
  name: Webhooks Menu Event Payload Example
  slug: webhooks-menu-event-payload-example
- key_count: 2
  name: Webhooks Order Event Payload Example
  slug: webhooks-order-event-payload-example
- key_count: 2
  name: Webhooks Rider Event Payload Example
  slug: webhooks-rider-event-payload-example
finops:
- has_sources: true
  method: generated
  name: Deliveroo Finops
  primary_unit: ''
  service_category: Food Delivery + Grocery Marketplace
  slug: deliveroo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deliveroo.png
json_schemas:
- name: Catalogue
  property_count: 3
  slug: catalogue-api-catalogue
- name: SitePriceOverrides
  property_count: 1
  slug: catalogue-api-site-price-overrides
- name: MenuUpload
  property_count: 3
  slug: menu-api-menu-upload
- name: OrderStatusUpdate
  property_count: 3
  slug: order-api-order-status-update
- name: SyncStatus
  property_count: 4
  slug: order-api-sync-status
- name: ItemAmendments
  property_count: 1
  slug: picking-api-item-amendments
- name: RejectOrder
  property_count: 1
  slug: picking-api-reject-order
- name: DeliveryRequest
  property_count: 2
  slug: signature-api-delivery-request
- name: Location
  property_count: 3
  slug: signature-api-location
- name: OrderRequest
  property_count: 3
  slug: signature-api-order-request
- name: Order
  property_count: 2
  slug: signature-api-order
- name: QuoteRequest
  property_count: 2
  slug: signature-api-quote-request
- name: Quote
  property_count: 2
  slug: signature-api-quote
- name: OpeningHours
  property_count: 1
  slug: site-api-opening-hours
- name: MenuEventPayload
  property_count: 2
  slug: webhooks-menu-event-payload
- name: OrderEventPayload
  property_count: 2
  slug: webhooks-order-event-payload
- name: RiderEventPayload
  property_count: 2
  slug: webhooks-rider-event-payload
json_structures:
- name: Catalogue Api Catalogue Structure
  property_count: 3
  slug: catalogue-api-catalogue-structure
- name: Catalogue Api Site Price Overrides Structure
  property_count: 1
  slug: catalogue-api-site-price-overrides-structure
- name: Menu Api Menu Upload Structure
  property_count: 3
  slug: menu-api-menu-upload-structure
- name: Order Api Order Status Update Structure
  property_count: 3
  slug: order-api-order-status-update-structure
- name: Order Api Sync Status Structure
  property_count: 4
  slug: order-api-sync-status-structure
- name: Picking Api Item Amendments Structure
  property_count: 1
  slug: picking-api-item-amendments-structure
- name: Picking Api Reject Order Structure
  property_count: 1
  slug: picking-api-reject-order-structure
- name: Signature Api Delivery Request Structure
  property_count: 2
  slug: signature-api-delivery-request-structure
- name: Signature Api Location Structure
  property_count: 3
  slug: signature-api-location-structure
- name: Signature Api Order Request Structure
  property_count: 3
  slug: signature-api-order-request-structure
- name: Signature Api Order Structure
  property_count: 2
  slug: signature-api-order-structure
- name: Signature Api Quote Request Structure
  property_count: 2
  slug: signature-api-quote-request-structure
- name: Signature Api Quote Structure
  property_count: 2
  slug: signature-api-quote-structure
- name: Site Api Opening Hours Structure
  property_count: 1
  slug: site-api-opening-hours-structure
- name: Webhooks Menu Event Payload Structure
  property_count: 2
  slug: webhooks-menu-event-payload-structure
- name: Webhooks Order Event Payload Structure
  property_count: 2
  slug: webhooks-order-event-payload-structure
- name: Webhooks Rider Event Payload Structure
  property_count: 2
  slug: webhooks-rider-event-payload-structure
jsonld:
- class_count: 2
  name: Deliveroo Catalogue Api Context
  property_count: 7
  slug: deliveroo-catalogue-api-context
- class_count: 1
  name: Deliveroo Menu Api Context
  property_count: 3
  slug: deliveroo-menu-api-context
- class_count: 2
  name: Deliveroo Order Api Context
  property_count: 5
  slug: deliveroo-order-api-context
- class_count: 2
  name: Deliveroo Picking Api Context
  property_count: 4
  slug: deliveroo-picking-api-context
- class_count: 6
  name: Deliveroo Signature Api Context
  property_count: 9
  slug: deliveroo-signature-api-context
- class_count: 1
  name: Deliveroo Site Api Context
  property_count: 5
  slug: deliveroo-site-api-context
- class_count: 3
  name: Deliveroo Webhooks Context
  property_count: 2
  slug: deliveroo-webhooks-context
layout: provider
modified: '2026-06-02'
name: Deliveroo
nav: Providers
network: true
overview: 'Deliveroo is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Catalogue API, Picking API, Deliveries API, and 6 more. Tagged areas include Food Delivery, Grocery, Marketplace, Logistics, and Restaurant.


  The Deliveroo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 7 JSON-LD contexts, and 3 Spectral governance rulesets.


  Deliveroo''s developer surface includes authentication, documentation, support, engineering blog, and 19 more developer resources.'
plans:
- name: Deliveroo Plans Pricing
  plan_count: 5
  slug: deliveroo-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: Deliveroo Rate Limits
  slug: deliveroo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Deliveroo — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 6
  slug: deliveroo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Deliveroo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: deliveroo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Deliveroo API Rules
  rule_count: 36
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 26
  slug: deliveroo-spectral-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 27.3
    contract_quality: 29.5
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 25.0
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deliveroo/deliveroo-2026-06-20T175902.png
security:
- kind: authentication
  name: Deliveroo Authentication
  slug: deliveroo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deliveroo Domain Security
  slug: deliveroo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deliveroo Vulnerability Disclosure
  slug: deliveroo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deliveroo
tags:
- Food Delivery
- Grocery
- Marketplace
- Logistics
- Restaurant
- Delivery
website: https://deliveroo.co.uk/
---
