---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: xavio-in Agentic Access
  operation_count: 43
  slug: xavio-in-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 1
apis:
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Bookable services (listings), open slots, and the bookings on them. Customer contact only with customers:pii.
  name: xavio-in Bookings API
  phrasing_intents:
  - id: getApiV1BookingListings
    intent: List my bookable services
    question: Which services can customers book on my storefront?
  - id: postApiV1BookingListings
    intent: Create a bookable service
    question: How do I add a new service people can book?
  - id: getApiV1BookingListingsById
    intent: Get one of my services
    question: What are the details of a specific service?
  - id: patchApiV1BookingListingsById
    intent: Change a service
    question: How do I rename a service or change its hours?
  - id: getApiV1BookingListingsByIdSlots
    intent: See open slots on a service
    question: When are slots free on a service for a given date?
  - id: getApiV1Bookings
    intent: List my bookings
    question: Who has booked my services this week?
  - id: getApiV1BookingsById
    intent: Get one booking
    question: What are the details of a single booking?
  - id: patchApiV1BookingsById
    intent: Confirm, cancel or complete a booking
    question: How do I confirm a booking or mark a no-show?
  phrasing_ops: 8
  slug: xavio-in-bookings-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public endpoints — no auth. Discover components, categories, audiences.
  name: xavio-in Discovery API
  phrasing_intents:
  - id: getApiV1PublicComponents
    intent: List story overlay components and their schemas
    question: Which overlay components can I use in stories and what config does each expect?
  - id: getApiV1PublicCategories
    intent: List active story categories
    question: Which story categories are currently active?
  - id: getApiV1PublicAudiences
    intent: List audience kinds and companion id requirements
    question: Which audience kinds exist and which ones need a companion id?
  phrasing_ops: 3
  slug: xavio-in-discovery-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Lead inbox + ingestion.
  name: xavio-in Leads API
  phrasing_intents:
  - id: getApiV1Leads
    intent: List leads for my host
    question: Which leads have come in for my host?
  - id: postApiV1Leads
    intent: Submit a lead to a lead form
    question: How do I send a new lead into one of my lead forms?
  - id: postApiV1LeadsOutcome
    intent: Report a lead's outcome
    question: How do I mark a lead as won and record its value?
  phrasing_ops: 3
  slug: xavio-in-leads-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Model Context Protocol — JSON-RPC 2.0 over HTTP.
  name: xavio-in MCP API
  phrasing_intents:
  - id: postApiMcp
    intent: Call the MCP JSON-RPC 2.0 endpoint
    question: How do I call the MCP JSON-RPC 2.0 endpoint over HTTP?
  phrasing_ops: 1
  slug: xavio-in-mcp-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: List and read orders, move them through fulfilment, add tracking, confirm cash-on-delivery and issue refunds (refunds:write). Contact details only with customers:pii.
  name: xavio-in Orders API
  phrasing_intents:
  - id: getApiV1Orders
    intent: List orders
    question: Which orders have I received?
  - id: getApiV1OrdersById
    intent: Get an order
    question: What's in a particular order?
  - id: postApiV1OrdersByIdStatus
    intent: Move an order through fulfilment
    question: How do I mark an order as shipped?
  - id: postApiV1OrdersByIdTracking
    intent: Add or correct tracking on an order
    question: How do I update a shipment's tracking number?
  - id: getApiV1OrdersByIdRefunds
    intent: List refunds on an order
    question: Has a customer been refunded for an order?
  - id: postApiV1OrdersByIdRefunds
    intent: Refund an order
    question: How do I refund a customer's order?
  - id: postApiV1OrdersByIdCod
    intent: Confirm or cancel a cash-on-delivery order
    question: How do I confirm a cash-on-delivery order?
  phrasing_ops: 7
  slug: xavio-in-orders-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Catalog management.
  name: xavio-in Products API
  phrasing_intents:
  - id: getApiV1Products
    intent: List my products
    question: Which products have I published?
  - id: postApiV1Products
    intent: Create a product with variants
    question: How do I create a product and its variants in one request?
  - id: getApiV1ProductsById
    intent: Get a product and its variants
    question: What are the variants of a product?
  - id: patchApiV1ProductsById
    intent: Update a product
    question: How do I change a product's price or stock?
  - id: deleteApiV1ProductsById
    intent: Soft delete a product
    question: How do I deactivate a product?
  - id: getApiV1ProductsByIdVariants
    intent: List a product's variants
    question: Which variants does a product have?
  - id: postApiV1ProductsByIdVariants
    intent: Create or update a product's variants
    question: How do I add variants to a product?
  - id: putApiV1ProductsByIdStock
    intent: Set or adjust a product's stock
    question: How do I sync a product's inventory stock in bulk?
  phrasing_ops: 10
  slug: xavio-in-products-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Publish + manage stories.
  name: xavio-in Stories API
  phrasing_intents:
  - id: postApiV1Stories
    intent: Publish a story or slide cluster
    question: How do I publish a story to a specific audience?
  - id: getApiV1StoriesById
    intent: Fetch a story cluster
    question: Can I read one story cluster by its ID?
  - id: patchApiV1StoriesById
    intent: Update a story's caption or audience
    question: How do I change a story's caption?
  - id: deleteApiV1StoriesById
    intent: Soft-delete a story cluster
    question: Can I remove a story cluster without deleting its slides?
  - id: postApiV1StoriesByIdComponents
    intent: Attach an overlay component to a story
    question: Can I add a button or text overlay to an existing story?
  - id: getApiV1Components
    intent: List story components available to my tier
    question: Which story components can I use at my account tier?
  phrasing_ops: 6
  slug: xavio-in-stories-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: Presigned URLs for direct media upload.
  name: xavio-in Uploads API
  phrasing_intents:
  - id: postApiV1UploadsSign
    intent: Mint a presigned upload URL
    question: How do I upload a file from the browser to Supabase Storage without sending it through my server?
  phrasing_ops: 1
  slug: xavio-in-uploads-api
- baseURL: https://nafafy.com
  baseurl_source: declared
  description: 'Signed (X-Nafafy-Signature) event deliveries. Event names: components.schemas.WebhookEvent; payloads: GET /api/v1/public/webhook-events.'
  name: xavio-in Webhooks API
  phrasing_intents:
  - id: getApiV1Webhooks
    intent: List webhook endpoints
    question: Which webhook URLs are registered on my shop?
  - id: postApiV1Webhooks
    intent: Register a webhook endpoint
    question: How do I get webhook notifications sent to my own URL?
  - id: getApiV1WebhooksDeliveries
    intent: List webhook deliveries
    question: Did my webhook endpoint receive a notification?
  - id: postApiV1WebhooksDeliveriesByIdRedeliver
    intent: Redeliver a webhook delivery
    question: My webhook failed to receive a notification; can I send it again?
  phrasing_ops: 4
  slug: xavio-in-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Xavio In Webhooks
  slug: xavio-in-webhooks
common:
- group: other
  href: https://artifacts.apis.io/xavio-in/capabilities/xavio-in-capability-edges.yml
  title: xavio-in Business Capability Map
  type: CapabilityMap
  url: capabilities/xavio-in-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/xavio-in/well-known/xavio-in-nafafy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xavio-in-nafafy-security.txt
- group: agent
  href: https://artifacts.apis.io/xavio-in/agentic-access/xavio-in-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xavio-in-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/rules/xavio-in-rules.yml
  title: ''
  type: Spectral
  url: rules/xavio-in-rules.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/json-ld/xavio-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xavio-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/xavio-in/vocabulary/xavio-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xavio-in-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xavio-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/asyncapi/xavio-in-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xavio-in-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/data-model/xavio-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xavio-in-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://nafafy.com/guide/developers
- group: auth
  href: https://artifacts.apis.io/xavio-in/authentication/xavio-in-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xavio-in-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xavio-in/scopes/xavio-in-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xavio-in-scopes.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/errors/xavio-in-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xavio-in-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xavio-in/conformance/xavio-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xavio-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xavio-in/llms/xavio-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xavio-in-llms.txt
- group: other
  href: https://artifacts.apis.io/xavio-in/a2a/xavio-in-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xavio-in-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xavio-in/mcp/xavio-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xavio-in-mcp.yml
- group: auth
  href: https://artifacts.apis.io/xavio-in/well-known/xavio-in-xavio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xavio-in-xavio-security.txt
- group: auth
  href: https://artifacts.apis.io/xavio-in/well-known/xavio-in-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xavio-in-security.txt
- group: agent
  href: https://artifacts.apis.io/xavio-in/well-known/xavio-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xavio-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/xavio-in/hosts/xavio-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xavio-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/xavio-in/vendors/xavio-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xavio-in-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nafafy.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nafafy.com/terms
- group: operate
  title: ''
  type: Support
  url: https://nafafy.com/help
- group: start
  title: ''
  type: SignUp
  url: https://nafafy.com/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nafafy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nafafy.com/plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://nafafy.com/developers/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://nafafy.com/developers
- group: company
  title: ''
  type: Website
  url: https://xavio.in/
- group: auth
  href: https://artifacts.apis.io/xavio-in/security/xavio-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xavio-in-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xavio-in/security/xavio-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xavio-in-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://xavio.in/openapi.json
  - status: null
    url: https://nafafy.com/openapi.json
  - status: 401
    url: https://xavio.in/api/mcp
  - status: 401
    url: https://nafafy.com/api/mcp
  - status: 200
    url: https://xavio.in/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Xavio-in is currently listed as a stub company in the API Evangelist catalog. No verifiable corporate website or official documentation could be located despite attempts to resolve the listed domain (xavio.in) which redirects to an unrelated commercial site. Consequently, the company's public identity, branding, and API offerings remain unknown. This entry reflects the lack of publicly available information and serves as a placeholder for future enrichment when reliable sources become available.
image: https://nafafy.com/og/default.png
json_schemas:
- name: AddComponentRequest
  property_count: 4
  slug: xavio-in-add-component-request
- name: BookingListingCreateRequest
  property_count: 17
  slug: xavio-in-booking-listing-create-request
- name: BookingListing
  property_count: 22
  slug: xavio-in-booking-listing
- name: BookingListingUpdateRequest
  property_count: 16
  slug: xavio-in-booking-listing-update-request
- name: Booking
  property_count: 12
  slug: xavio-in-booking
- name: BookingSlots
  property_count: 7
  slug: xavio-in-booking-slots
- name: BookingTransition
  property_count: 7
  slug: xavio-in-booking-transition
- name: CreateStoryRequest
  property_count: 8
  slug: xavio-in-create-story-request
- name: OrderListItem
  property_count: 17
  slug: xavio-in-order-list-item
- name: Order
  property_count: 29
  slug: xavio-in-order
- name: ProductCreateRequest
  property_count: 54
  slug: xavio-in-product-create-request
- name: ProductUpdateRequest
  property_count: 52
  slug: xavio-in-product-update-request
- name: ProductVariantsWriteRequest
  property_count: 2
  slug: xavio-in-product-variants-write-request
- name: WebhookEvent
  property_count: 0
  slug: xavio-in-webhook-event
jsonld:
- class_count: 63
  name: Xavio In Context
  property_count: 266
  slug: xavio-in-context
layout: provider
mcp_servers:
- description: Remote MCP server at xavio.in requiring an API key.
  name: xavio-in MCP Server
  slug: xavio-in-mcp-yml
modified: '2026-10-30'
name: xavio-in
nav: Providers
network: true
overview: 'xavio-in publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bookings API, Discovery API, Leads API, and 6 more. Tagged areas include Company and Placeholder.


  The xavio-in catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  xavio-in''s developer surface includes authentication, support, signup flow, pricing, changelog, API reference, and 27 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: xavio-in API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 1
  slug: xavio-in-rules
scopes:
- name: xavio-in Scopes
  scope_count: 19
  slug: xavio-in-scopes
  summary_line: 19 scopes
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 47.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 29.5
    discoverability: 76.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/xavio-in/xavio-in-2026-11-03T150301.png
security:
- kind: authentication
  name: xavio-in Authentication
  slug: xavio-in-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: xavio-in Domain Security
  slug: xavio-in-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: xavio-in Vulnerability Disclosure
  slug: xavio-in-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agents
  slug: xavio-in-agents
  url: https://artifacts.apis.io/xavio-in/skills/xavio-in-agents.md
slug: xavio-in
tags:
- Company
- Placeholder
website: https://xavio.in/
---
