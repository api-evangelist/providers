---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Rezdy Agentic Access
  operation_count: 29
  slug: rezdy-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 4
apis:
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Availability API from Rezdy — 2 operation(s) for availability.
  name: Rezdy Availability API
  phrasing_intents:
  - id: get_availability
    intent: Check product availability for a date range
    question: Is a product available for a given date and time range?
  - id: get_v1_availability
    intent: Check product availability (legacy v1)
    question: Is there a legacy v1 endpoint for checking product availability?
  phrasing_ops: 2
  slug: rezdy-availability-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Bookings API from Rezdy — 3 operation(s) for bookings.
  name: Rezdy Bookings API
  phrasing_intents:
  - id: delete_bookings
    intent: Cancel a booking
    question: How do I cancel a booking I no longer need?
  - id: get_bookings
    intent: Search bookings
    question: How do I find all the bookings for a product?
  - id: post_bookings
    intent: Create a booking with payment
    question: How do I book a tour and pay for it in one step?
  - id: put_bookings
    intent: Amend an existing booking
    question: How do I change the status of a booking I already made?
  - id: post_bookings_quote
    intent: Get a booking quote
    question: How do I get a price quote for a booking before paying?
  - id: delete_bookings_ordernumber
    intent: Cancel a booking by order number
    question: How do I cancel a booking when I only have its order number?
  - id: get_bookings_ordernumber
    intent: Get a booking by order number
    question: How do I look up one booking by its order number?
  - id: put_bookings_ordernumber
    intent: Update a booking by order number
    question: How do I change the status of a booking using its order number?
  phrasing_ops: 8
  slug: rezdy-bookings-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Categories API from Rezdy — 2 operation(s) for categories.
  name: Rezdy Categories API
  phrasing_intents:
  - id: get_categories
    intent: List product categories
    question: What categories are available for booking products?
  - id: get_categories_categoryid
    intent: Get a product category
    question: What is the name and description of a specific category?
  phrasing_ops: 2
  slug: rezdy-categories-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Companies API from Rezdy — 1 operation(s) for companies.
  name: Rezdy Companies API
  phrasing_intents:
  - id: get_companies_companyalias
    intent: Get a company by alias
    question: How do I look up a company's details from its alias?
  phrasing_ops: 1
  slug: rezdy-companies-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Manifest API from Rezdy — 1 operation(s) for manifest.
  name: Rezdy Manifest API
  phrasing_intents:
  - id: delete_manifest_manifestid
    intent: Remove an order item check-in
    question: How do I undo a check-in on an order item?
  - id: put_manifest_manifestid
    intent: Check in an order item
    question: How do I check a guest into an order item?
  phrasing_ops: 2
  slug: rezdy-manifest-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Products API from Rezdy — 5 operation(s) for products.
  name: Rezdy Products API
  phrasing_intents:
  - id: get_products
    intent: Search products
    question: How do I find products by name or category?
  - id: post_products
    intent: Create a product
    question: How do I create a new product with a product code?
  - id: delete_products_productcode
    intent: Delete a product
    question: How do I delete a product?
  - id: post_products_productcode
    intent: Create a product with a product code
    question: Can I create a product by specifying its product code?
  - id: put_products_productcode
    intent: Update an existing product
    question: How do I change the name or description of a product I already have?
  - id: post_products_productcode_images
    intent: Add an image to a product
    question: How do I upload an image to a product?
  - id: delete_products_productcode_images_imageid
    intent: Remove a product image
    question: How do I remove an image from a product?
  - id: get_products_productcode_pickups
    intent: List a product's pickup points
    question: Where are the pickup points for a product?
  phrasing_ops: 8
  slug: rezdy-products-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Resources API from Rezdy — 4 operation(s) for resources.
  name: Rezdy Resources API
  phrasing_intents:
  - id: get_resources
    intent: List resources
    question: What resources are available to list?
  - id: get_resources_session
    intent: Get my session resources
    question: Which resources does my current session have?
  - id: delete_resources_resourceid_session_sessionid
    intent: Remove a session from a resource
    question: How do I detach a session from a resource?
  - id: put_resources_resourceid_session_sessionid
    intent: Add a session to a resource
    question: How do I add a session to a resource?
  - id: get_resources_resourceid_sessions
    intent: List a resource's sessions
    question: What sessions are scheduled on a resource?
  phrasing_ops: 5
  slug: rezdy-resources-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Vouchers API from Rezdy — 1 operation(s) for vouchers.
  name: Rezdy Vouchers API
  phrasing_intents:
  - id: get_vouchers
    intent: Search vouchers
    question: How do I find vouchers that have been issued for a booking?
  phrasing_ops: 1
  slug: rezdy-vouchers-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Rezdy API for suppliers (tour, activity and attraction operators) - manage products, sessions and availability, rates, bookings and customers, and run day-of-tour operations including manifest che
  name: Rezdy Supplier API
  phrasing_intents:
  - id: checkAvailability
    intent: Check session availability for a date range
    question: How many seats are still available on a tour for a given date?
  - id: createAvailability
    intent: Create a session with a start time
    question: How do I add a new tour session for a product?
  - id: batchUpdateAvailability
    intent: Update availability for a time period
    question: How do I blackout a whole day by setting availability to zero?
  - id: updateAvailabilityStartingAt
    intent: Update a session starting at a local time
    question: How do I change the number of seats on a session that starts at a specific local time?
  - id: deleteSessionStartingAt
    intent: Delete a session starting at a local time
    question: How do I remove a tour session that starts at a specific local time?
  - id: searchBookings
    intent: Search bookings
    question: How do I find bookings for a specific product?
  - id: createBooking
    intent: Create a booking
    question: How do I book a customer for a tour?
  - id: quoteBooking
    intent: Get a quote for a booking
    question: How do I check the total and taxes for a booking before creating it?
  phrasing_ops: 57
  slug: rezdy-supplier-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Rezdy API for agents and resellers - search marketplace products, check availability, quote and create bookings, and manage customers, categories, rates and vouchers on behalf of the suppliers the
  name: Rezdy Agent API
  phrasing_intents:
  - id: checkAvailability
    intent: Check availability for a product
    question: How many seats are still available on a tour for a given date?
  - id: searchBookings
    intent: Search my bookings
    question: Which bookings have I made for a particular product?
  - id: createBooking
    intent: Book a tour for a customer
    question: How do I book a customer on a tour and charge them?
  - id: quoteBooking
    intent: Get a quote for a booking
    question: Can I check the total and payment options for a booking before creating it?
  - id: getBooking
    intent: Get a booking by order number
    question: What are the details of a booking I already made?
  - id: updateBooking
    intent: Update an existing booking
    question: Can I change the status of a booking I already made?
  - id: cancelBooking
    intent: Cancel a booking and refund it
    question: Does cancelling a booking also refund the customer?
  - id: searchCategories
    intent: Search my company's categories
    question: Which categories are set up for my company?
  phrasing_ops: 21
  slug: rezdy-agent-api
- baseURL: https://rc-stub.rezdy.com
  baseurl_source: declared
  description: RezdyConnect is the contract a supplier's own reservation system implements so Rezdy can read its products and availability and push reservations and cancellations into it in real time; Rezdy calls th
  name: RezdyConnect
  phrasing_intents:
  - id: getAvailability
    intent: Synchronise availability for a product
    question: How do I send availability for a product to Rezdy?
  - id: putBooking
    intent: Confirm a booking
    question: How do I confirm a booking that was reserved?
  - id: putCancellation
    intent: Cancel a booking
    question: How do I cancel a booking that was confirmed?
  - id: updateAvailabilityNotification
    intent: Notify Rezdy of an availability change
    question: How do I tell Rezdy that an event's availability changed?
  - id: updateProductNotification
    intent: Notify Rezdy of a product change
    question: How do I tell Rezdy that a product's details changed?
  - id: getProducts
    intent: Synchronise products
    question: How do I send my products to Rezdy for import?
  - id: postReservation
    intent: Reserve a booking
    question: How do I reserve a booking without confirming it yet?
  - id: syncAvailability
    intent: Update availability in real time
    question: Can I update availability for a product right now instead of waiting for a refresh?
  phrasing_ops: 9
  slug: rezdyconnect
- baseURL: https://YourConfiguredWebhookEndpoint.com
  baseurl_source: declared
  description: Webhook notifications Rezdy sends to an endpoint the operator configures in the Rezdy UI when bookings and other records are created, updated or cancelled.
  name: Rezdy Webhooks
  phrasing_intents:
  - id: newContact
    intent: Notify on a new contact created
    question: Does a new contact record fire a webhook when created by a new order?
  - id: newOrder
    intent: Create a booking from a new order
    question: How do I create a booking when a new order is placed?
  - id: newProduct
    intent: Create a product from a new product webhook
    question: How do I create a product when a new product is created?
  - id: updateOrder
    intent: Update a booking from an order update
    question: How do I update an existing booking when an order is updated?
  - id: updateProduct
    intent: Notify on a product update
    question: Does a webhook fire whenever any product is updated?
  - id: cancelOrder
    intent: Notify on a cancelled order
    question: How do I get notified when a customer cancels an order?
  - id: deleteProduct
    intent: Notify on a deleted product
    question: How do I get notified when a product is deleted?
  phrasing_ops: 7
  slug: rezdy-webhooks
artifact_total: 48
asyncapis:
- description: ''
  name: Rezdy Webhooks
  slug: rezdy-webhooks
common:
- group: design
  href: https://artifacts.apis.io/rezdy/errors/rezdy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rezdy-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/agentic-access/rezdy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rezdy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rezdy/finops/rezdy-finops.yml
  title: ''
  type: FinOps
  url: finops/rezdy-finops.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/rezdy/integrations/rezdy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rezdy-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/rezdy/well-known/rezdy-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rezdy-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/rezdy/plans/rezdy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rezdy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rezdy/rules/rezdy-rules.yml
  title: ''
  type: Spectral
  url: rules/rezdy-rules.yml
- group: design
  href: https://artifacts.apis.io/rezdy/json-ld/rezdy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rezdy-context.jsonld
- group: design
  href: https://artifacts.apis.io/rezdy/vocabulary/rezdy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rezdy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rezdy/asyncapi/rezdy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rezdy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rezdy/data-model/rezdy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rezdy-data-model.yml
- group: design
  href: https://artifacts.apis.io/rezdy/conformance/rezdy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rezdy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/llms/rezdy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezdy-llms.txt
- group: agent
  href: https://artifacts.apis.io/rezdy/well-known/rezdy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rezdy-well-known.yml
- group: other
  href: https://artifacts.apis.io/rezdy/hosts/rezdy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rezdy-hosts.yml
- group: other
  href: https://artifacts.apis.io/rezdy/vendors/rezdy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rezdy-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rezdy.com/
- group: auth
  title: ''
  type: Security
  url: https://rezdy.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://rezdy.com/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rezdy
- group: auth
  href: https://artifacts.apis.io/rezdy/security/rezdy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rezdy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rezdy/security/rezdy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezdy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezdy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rezdy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rezdy.com/rezdyapi/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rezdy.com/rezdyapi/index-agent.html
- group: start
  title: ''
  type: GettingStarted
  url: https://rezdy.com/book-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://support.rezdy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://rezdy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rezdy.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.rezdy.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezdy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezdy.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/rezdy/terms/rezdy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezdy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezdy/privacy/rezdy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezdy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezdy/eligibility/rezdy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezdy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rezdy/ai-preferences/rezdy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rezdy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rezdy/data-license/rezdy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezdy-data-license.yml
created: '2026-10-12'
description: Rezdy provides a comprehensive online booking system for tour and experience providers, offering a full-featured platform that includes automated communications, live availability, reporting and analytics, channel management, and integration tools. Their API enables developers to embed booking functionality, manage inventory, process payments, and access a large distribution network, supporting businesses of all sizes in the travel and tourism industry.
finops:
- has_sources: true
  method: derived
  name: Rezdy Finops
  primary_unit: subscription
  service_category: ''
  slug: rezdy-finops
  template: false
image: https://rezdy.com/wp-content/uploads/2017/09/rezdy-og-image.png
json_schemas:
- name: AvailabilityUpdateRequest
  property_count: 6
  slug: rezdy-availability-update-request
- name: Booking create
  property_count: 26
  slug: rezdy-booking-create
- name: BookingRequest
  property_count: 38
  slug: rezdy-booking-request
- name: Booking
  property_count: 38
  slug: rezdy-booking
- name: Booking update
  property_count: 11
  slug: rezdy-booking-update
- name: CancellationRequest
  property_count: 38
  slug: rezdy-cancellation-request
- name: Customer
  property_count: 24
  slug: rezdy-customer
- name: GetCompaniesCompanyaliasResponse
  property_count: 1
  slug: rezdy-get-companies-companyalias-response
- name: GetResourcesResourceidSessionsResponse
  property_count: 1
  slug: rezdy-get-resources-resourceid-sessions-response
- name: GetResourcesResponse
  property_count: 1
  slug: rezdy-get-resources-response
- name: GetResourcesSessionResponse
  property_count: 1
  slug: rezdy-get-resources-session-response
- name: GetVouchersResponse
  property_count: 1
  slug: rezdy-get-vouchers-response
- name: PostBookingsRequest
  property_count: 3
  slug: rezdy-post-bookings-request
- name: PostProductsProductcodeImagesRequest
  property_count: 1
  slug: rezdy-post-products-productcode-images-request
- name: PostProductsProductcodeRequest
  property_count: 3
  slug: rezdy-post-products-productcode-request
- name: ProductCreateRequest
  property_count: 27
  slug: rezdy-product-create-request
- name: Product
  property_count: 50
  slug: rezdy-product
- name: ProductUpdateRequest
  property_count: 14
  slug: rezdy-product-update-request
- name: PutBookingsOrdernumberRequest
  property_count: 3
  slug: rezdy-put-bookings-ordernumber-request
- name: PutBookingsRequest
  property_count: 5
  slug: rezdy-put-bookings-request
- name: PutProductsProductcodeRequest
  property_count: 3
  slug: rezdy-put-products-productcode-request
- name: RealTimeAvailabilityUpdateRequest
  property_count: 7
  slug: rezdy-real-time-availability-update-request
- name: RealTimeProductUpdateRequest
  property_count: 3
  slug: rezdy-real-time-product-update-request
- name: ReservationRequest
  property_count: 38
  slug: rezdy-reservation-request
- name: SessionCreateRequest
  property_count: 8
  slug: rezdy-session-create-request
jsonld:
- class_count: 13
  name: Rezdy Context
  property_count: 16
  slug: rezdy-context
layout: provider
modified: '2026-12-03'
name: Rezdy
nav: Providers
network: true
overview: 'Rezdy publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Availability API, Bookings API, Categories API, and 9 more. Tagged areas include Company, Travel, Booking, Software-as-a-Service, and Tourism.


  The Rezdy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rezdy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Rezdy Plans Pricing
  plan_count: 3
  slug: rezdy-plans-pricing
- name: Rezdy Price Estimates
  plan_count: 0
  slug: rezdy-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Rezdy API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 7
  slug: rezdy-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.94
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 43.7
    developer_ergonomics: 36.6
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 92.3
      derived: 9
      marker_coverage: 69.2
      total: 13
    mcp: derived
    skills: derived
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
    score: 11.1
screenshot: https://apis.io/screenshots/rezdy/rezdy-2026-11-03T142248.png
security:
- kind: domain-security
  name: Rezdy Domain Security
  slug: rezdy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rezdy Vulnerability Disclosure
  slug: rezdy-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: rezdy-create-product
  slug: rezdy-create-product
  url: https://artifacts.apis.io/rezdy/skills/rezdy-create-product.md
- name: rezdy-run-tour-day-operations
  slug: rezdy-run-tour-day-operations
  url: https://artifacts.apis.io/rezdy/skills/rezdy-run-tour-day-operations.md
slug: rezdy
tags:
- Company
- Travel
- Booking
- Software-as-a-Service
- Tourism
website: https://rezdy.com/
---
