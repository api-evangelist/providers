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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: WeTravel Agentic Access
  operation_count: 77
  slug: wetravel-agentic-access
  summary_line: 77 operations · 44 acting
api_count: 1
apis:
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Access token API from WeTravel — 1 operation(s) for access token.
  name: WeTravel Access token API
  phrasing_intents:
  - id: issueAccessToken
    intent: Issue a new access token
    question: How do I get a fresh access token for the WeTravel API?
  phrasing_ops: 1
  slug: wetravel-access-token-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Add-ons API from WeTravel — 2 operation(s) for add-ons.
  name: WeTravel Add-ons API
  phrasing_intents:
  - id: createOption
    intent: Add an add-on to a draft trip
    question: How do I add an add-on to a draft trip?
  - id: getOptions
    intent: List add-ons on a draft trip
    question: What add-ons are available for a draft trip?
  - id: deleteOption
    intent: Remove an add-on from a draft trip
    question: How do I remove an add-on option from a draft trip?
  - id: getOptionById
    intent: Get one add-on on a draft trip
    question: Can I fetch a single add-on option on a draft trip?
  - id: updateOption
    intent: Update an add-on on a draft trip
    question: Can I change an add-on option on a draft trip?
  phrasing_ops: 5
  slug: wetravel-add-ons-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Discounts API from WeTravel — 2 operation(s) for discounts.
  name: WeTravel Discounts API
  phrasing_intents:
  - id: createDiscount
    intent: Add a discount to a draft trip
    question: How do I add a discount code to a draft trip?
  - id: getDiscounts
    intent: List discounts on a draft trip
    question: What discounts are applied to a draft trip?
  - id: deleteV1DiscountsId
    intent: Remove a discount from a draft trip
    question: How do I remove a discount from a draft trip?
  - id: getDiscountById
    intent: Get a discount on a draft trip
    question: What is the amount and code of a discount on a draft trip?
  - id: updateDiscount
    intent: Change a discount on a draft trip
    question: Can I change the amount of a discount on a draft trip?
  phrasing_ops: 5
  slug: wetravel-discounts-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Images API from WeTravel — 2 operation(s) for images.
  name: WeTravel Images API
  phrasing_intents:
  - id: createImage
    intent: Add an image to a draft trip
    question: How do I add a photo to a draft trip?
  - id: getImages
    intent: List images on a draft trip
    question: What images are attached to a draft trip?
  - id: deleteImage
    intent: Remove an image from a draft trip
    question: How do I remove a photo from a draft trip?
  - id: getImageById
    intent: Get one image on a draft trip
    question: How do I fetch a single image from a draft trip?
  - id: updateImage
    intent: Update an image on a draft trip
    question: Can I change an image already on a draft trip?
  phrasing_ops: 5
  slug: wetravel-images-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Included items API from WeTravel — 2 operation(s) for included items.
  name: WeTravel Included items API
  phrasing_intents:
  - id: createIncludedItem
    intent: Add an included item to a draft trip
    question: How do I add an included item to a draft trip?
  - id: getIncludedItems
    intent: List items included in a draft trip
    question: What is included in a draft trip?
  - id: deleteV1IncludesId
    intent: Remove an included item from a draft trip
    question: How do I remove an included item from a draft trip?
  - id: getIncludedItemById
    intent: Get one included item on a draft trip
    question: How do I view a single included item on a draft trip?
  - id: updateIncludedItem
    intent: Update an included item on a draft trip
    question: How do I change an included item on a draft trip?
  phrasing_ops: 5
  slug: wetravel-included-items-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Leads API from WeTravel — 2 operation(s) for leads.
  name: WeTravel Leads API
  phrasing_intents:
  - id: getLead
    intent: Get one lead
    question: How do I look up a single lead by ID?
  - id: getLeads
    intent: List leads
    question: Which leads have I received for a trip?
  phrasing_ops: 2
  slug: wetravel-leads-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Not Included items API from WeTravel — 2 operation(s) for not included items.
  name: WeTravel Not Included items API
  phrasing_intents:
  - id: createNotIncludedItem
    intent: Add an item not included in a trip
    question: How do I add an item a guest must pay for separately on a trip?
  - id: getNotIncludedItems
    intent: List items not included in a trip
    question: What items are marked as not included on a trip?
  - id: deleteV1NotIncludesId
    intent: Remove an item not included in a trip
    question: How do I remove an item marked not included from a trip?
  - id: getNotIncludedItemById
    intent: Get one item not included in a trip
    question: What are the details of a specific not included item?
  - id: updateNotIncludedItem
    intent: Update an item not included in a trip
    question: Can I change the details of an item marked not included?
  phrasing_ops: 5
  slug: wetravel-not-included-items-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Orders API from WeTravel — 7 operation(s) for orders.
  name: WeTravel Orders API
  phrasing_intents:
  - id: editPaymentPlanByOrderId
    intent: Edit the payment plan of one order
    question: Can I change the payment plan on a single booking?
  - id: editPaymentPlanByOrderIds
    intent: Edit payment plans for several orders
    question: Can I update the payment plans of many bookings in one request?
  - id: getOrderById
    intent: Get one order on a trip
    question: What are the details of a specific booking on a trip?
  - id: getOrders
    intent: List all orders on a trip
    question: Which bookings have been made on a trip?
  - id: getOrdersByBuyer
    intent: List a buyer's orders on a trip
    question: Which bookings has a particular traveler made on a trip?
  - id: setCustomPriceByOrderId
    intent: Set a custom price on one order
    question: Can I override the price of a single booking?
  - id: setCustomPriceByOrderIds
    intent: Set custom prices on several orders
    question: Can I change the prices of many bookings at once?
  phrasing_ops: 7
  slug: wetravel-orders-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Packages API from WeTravel — 2 operation(s) for packages.
  name: WeTravel Packages API
  phrasing_intents:
  - id: createPackage
    intent: Add a package to a draft trip
    question: How do I add a package to a draft trip?
  - id: getPackages
    intent: List packages in a draft trip
    question: What packages are in a draft trip?
  - id: deletePackage
    intent: Delete a package from a draft trip
    question: How do I remove a package from a draft trip?
  - id: getPackageById
    intent: Get one package in a draft trip
    question: How do I view a single package on a draft trip?
  - id: updatePackage
    intent: Update a package in a draft trip
    question: How do I change a package on a draft trip?
  phrasing_ops: 5
  slug: wetravel-packages-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Paragraphs API from WeTravel — 2 operation(s) for paragraphs.
  name: WeTravel Paragraphs API
  phrasing_intents:
  - id: createParagraph
    intent: Add a paragraph to a draft trip
    question: How do I add a new paragraph to a trip draft?
  - id: getParagraphs
    intent: List paragraphs in a draft trip
    question: What paragraphs make up a draft trip?
  - id: deleteParagraph
    intent: Delete a paragraph from a draft trip
    question: How do I remove a paragraph from a trip draft?
  - id: getParagraphById
    intent: Get one paragraph in a draft trip
    question: How do I read a single paragraph in a trip draft?
  - id: updateParagraph
    intent: Update a paragraph in a draft trip
    question: How do I edit an existing paragraph in a trip draft?
  phrasing_ops: 5
  slug: wetravel-paragraphs-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Participant Information API from WeTravel — 2 operation(s) for participant information.
  name: WeTravel Participant Information API
  phrasing_intents:
  - id: createSurvey
    intent: Add a participant question to a draft trip
    question: How do I ask participants a question on a trip draft?
  - id: getSurveys
    intent: List participant questions on a draft trip
    question: What participant questions are on a draft trip?
  - id: deleteSurvey
    intent: Delete a participant question
    question: How do I remove a participant question from a draft trip?
  - id: getSurveyById
    intent: Get one participant question
    question: What text and type does a specific participant question have?
  - id: updateSurvey
    intent: Update a participant question
    question: Can I change the text of a participant question?
  phrasing_ops: 5
  slug: wetravel-participant-information-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Payment Links API from WeTravel — 3 operation(s) for payment links.
  name: WeTravel Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I create a payment link for a trip?
  - id: getPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: deletePaymentLink
    intent: Delete a payment link
    question: How do I delete a payment link?
  - id: getPaymentLinkById
    intent: Get a payment link
    question: What are the details of one payment link?
  - id: updatePaymentLink
    intent: Update a payment link
    question: How do I change the details of an existing payment link?
  - id: publishPaymentLink
    intent: Publish a payment link
    question: How do I publish a payment link so customers can pay?
  phrasing_ops: 6
  slug: wetravel-payment-links-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Payment Plans API from WeTravel — 2 operation(s) for payment plans.
  name: WeTravel Payment Plans API
  phrasing_intents:
  - id: createOptionPaymentPlan
    intent: Set or update an add-on's payment plan
    question: How do I set a payment plan for an add-on on a draft trip?
  - id: deleteOptionPaymentPlan
    intent: Delete an add-on's payment plan
    question: Can I remove the payment plan from an add-on?
  - id: getOptionPaymentPlans
    intent: Get the payment plan for an add-on
    question: What are the payment installments for an add-on on a draft trip?
  - id: createPackagePaymentPlan
    intent: Set or update a package's payment plan
    question: How do I set a payment plan for a package on a draft trip?
  - id: deletePackagePaymentPlan
    intent: Delete a package's payment plan
    question: Can I remove the payment plan from a package?
  - id: getPackagePaymentPlans
    intent: Get the payment plan for a package
    question: What are the payment installments for a package on a draft trip?
  phrasing_ops: 6
  slug: wetravel-payment-plans-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Suppliers API from WeTravel — 2 operation(s) for suppliers.
  name: WeTravel Suppliers API
  phrasing_intents:
  - id: getSupplierById
    intent: Get a supplier
    question: How do I look up one travel supplier's details by ID?
  - id: getSuppliers
    intent: List travel suppliers
    question: Which travel suppliers are available to partner with?
  phrasing_ops: 2
  slug: wetravel-suppliers-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Transactions API from WeTravel — 2 operation(s) for transactions.
  name: WeTravel Transactions API
  phrasing_intents:
  - id: getTransaction
    intent: Get one transaction
    question: How do I look up a single transaction by its ID?
  - id: getTransactions
    intent: List transactions
    question: Which transactions have been processed for my bookings?
  phrasing_ops: 2
  slug: wetravel-transactions-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Trip Overview API from WeTravel — 2 operation(s) for trip overview.
  name: WeTravel Trip Overview API
  phrasing_intents:
  - id: createItinerary
    intent: Add an event to a trip overview
    question: How do I add an event to a trip overview?
  - id: getItineraries
    intent: List events on a trip overview
    question: What events are on a trip's overview?
  - id: deleteV1ItinerariesId
    intent: Delete an event from a trip overview
    question: How do I remove an event from a trip overview?
  - id: getItineraryById
    intent: Get one event on a trip overview
    question: What does one event on a trip overview say?
  - id: updateItinerary
    intent: Update an event on a trip overview
    question: Can I edit an event on a trip overview?
  phrasing_ops: 5
  slug: wetravel-trip-overview-api
- baseURL: https://api.wetravel.com/v2
  baseurl_source: declared
  description: The Trips API from WeTravel — 3 operation(s) for trips.
  name: WeTravel Trips API
  phrasing_intents:
  - id: createTrip
    intent: Create a draft trip
    question: How do I start a new trip as a draft?
  - id: getTrips
    intent: List draft trips
    question: Which draft trips have I created?
  - id: deleteTrip
    intent: Delete a draft trip
    question: How do I delete a draft trip I no longer need?
  - id: getTripById
    intent: Get a draft trip
    question: What are the details of one draft trip?
  - id: updateTrip
    intent: Update a draft trip
    question: Can I change the name or dates of a draft trip?
  - id: publishTrip
    intent: Publish a draft trip
    question: How do I publish a draft trip so customers can book it?
  phrasing_ops: 6
  slug: wetravel-trips-api
artifact_total: 48
asyncapis:
- description: ''
  name: Wetravel Webhooks
  slug: wetravel-webhooks
collections:
- collection_type: open
  name: WeTravel Partner Access token API
  slug: open-wetravel-access-token-api
- collection_type: open
  name: WeTravel Partner Access token Add-ons API
  slug: open-wetravel-add-ons-api
- collection_type: open
  name: WeTravel Partner Access token Discounts API
  slug: open-wetravel-discounts-api
- collection_type: open
  name: WeTravel Partner Access token Images API
  slug: open-wetravel-images-api
- collection_type: open
  name: WeTravel Partner Access token Included items API
  slug: open-wetravel-included-items-api
- collection_type: open
  name: WeTravel Partner Access token Leads API
  slug: open-wetravel-leads-api
- collection_type: open
  name: WeTravel Partner Access token Not Included items API
  slug: open-wetravel-not-included-items-api
- collection_type: open
  name: WeTravel Partner Access token Orders API
  slug: open-wetravel-orders-api
- collection_type: open
  name: WeTravel Partner Access token Packages API
  slug: open-wetravel-packages-api
- collection_type: open
  name: WeTravel Partner Access token Paragraphs API
  slug: open-wetravel-paragraphs-api
- collection_type: open
  name: WeTravel Partner Access token Participant Information API
  slug: open-wetravel-participant-information-api
- collection_type: open
  name: WeTravel Partner Access token Payment Links API
  slug: open-wetravel-payment-links-api
- collection_type: open
  name: WeTravel Partner Access token Payment Plans API
  slug: open-wetravel-payment-plans-api
- collection_type: open
  name: WeTravel Partner Access token Suppliers API
  slug: open-wetravel-suppliers-api
- collection_type: open
  name: WeTravel Partner Access token Transactions API
  slug: open-wetravel-transactions-api
- collection_type: open
  name: WeTravel Partner Access token Trip Overview API
  slug: open-wetravel-trip-overview-api
- collection_type: open
  name: WeTravel Partner Access token Trips API
  slug: open-wetravel-trips-api
common:
- group: commercial
  href: https://artifacts.apis.io/wetravel/plans/wetravel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wetravel-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://academy.wetravel.com/rss.xml
- group: other
  href: https://artifacts.apis.io/wetravel/capabilities/wetravel-capability-edges.yml
  title: WeTravel Business Capability Map
  type: CapabilityMap
  url: capabilities/wetravel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/wetravel/overlays/wetravel-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wetravel-partner-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wetravel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wetravel.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wetravel.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wetravel.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.wetravel.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wetravel.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wetravel-com
- group: operate
  href: https://artifacts.apis.io/wetravel/changelog/wetravel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wetravel-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.wetravel.com/reference/migration-v2-to-v3
- group: design
  href: https://artifacts.apis.io/wetravel/lifecycle/wetravel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wetravel-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/wetravel/authentication/wetravel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wetravel-authentication.yml
- group: design
  href: https://artifacts.apis.io/wetravel/conventions/wetravel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wetravel-conventions.yml
- group: design
  href: https://artifacts.apis.io/wetravel/errors/wetravel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wetravel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wetravel/data-model/wetravel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wetravel-data-model.yml
- group: design
  href: https://artifacts.apis.io/wetravel/conformance/wetravel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wetravel-conformance.yml
- group: operate
  href: https://artifacts.apis.io/wetravel/rate-limits/wetravel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wetravel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wetravel/asyncapi/wetravel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wetravel-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/wetravel/mcp/wetravel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wetravel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wetravel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/wetravel/agentic-access/wetravel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wetravel-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/wetravel/llms/wetravel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wetravel-llms.txt
- group: start
  href: https://artifacts.apis.io/wetravel/sandbox/wetravel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wetravel-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.wetravel.com/disclosure
- group: auth
  href: https://artifacts.apis.io/wetravel/security/wetravel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wetravel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wetravel/security/wetravel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wetravel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wetravel.com/
created: '2026-07-17'
description: WeTravel is a booking and payments platform for the multi-day and group travel industry - tour operators, retreat and adventure-travel organizers, and travel agencies. Its Partner API (Trip Builder, Bookings, Payments/Payment Links, Transactions, Suppliers and Leads) lets travel companies programmatically create WeTravel trip and booking pages from their own IT systems and sync customer, order, payment and transaction data, while WeTravel handles the customer-facing booking experience, automated payment plans and low-cost payment processing. A Zapier integration extends the same data to 8000+ services, and a documented webhook catalog streams booking, payment, transaction, trip and lead events. Backed by Index Ventures and Sapphire Ventures.
finops:
- has_sources: true
  method: derived
  name: WeTravel Finops
  primary_unit: organization
  service_category: ''
  slug: wetravel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wetravel.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.wetravel.com over HTTP; 7 tools listed.
  name: WeTravel MCP Server
  slug: wetravel
modified: '2026-10-06'
name: WeTravel
nav: Providers
network: true
overview: 'WeTravel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access token API, Add-ons API, Discounts API, and 14 more. Tagged areas include Company, Business Applications, Travel, Booking, and Payments.


  The WeTravel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WeTravel''s developer surface includes documentation, API reference, getting-started guide, support, changelog, authentication, sandbox, and 23 more developer resources.'
plans:
- name: WeTravel Plans Pricing
  plan_count: 3
  slug: wetravel-plans-pricing
- name: WeTravel Price Estimates
  plan_count: 0
  slug: wetravel-price-estimates
random_paper: 34
rate_limits:
- limit_count: 1
  name: WeTravel Rate Limits
  slug: wetravel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: WeTravel API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 13
  slug: wetravel-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 19.5
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.02
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 77.4
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/wetravel/wetravel-2026-08-17T082914.png
security:
- kind: authentication
  name: WeTravel Authentication
  slug: wetravel-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: WeTravel Domain Security
  slug: wetravel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WeTravel Vulnerability Disclosure
  slug: wetravel-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: Create and publish a WeTravel trip
  slug: wetravel-create-and-publish-trip
  url: https://artifacts.apis.io/wetravel/skills/wetravel-create-and-publish-trip.md
- name: Create and publish a WeTravel payment link
  slug: wetravel-create-payment-link
  url: https://artifacts.apis.io/wetravel/skills/wetravel-create-payment-link.md
- name: Sync WeTravel bookings and transactions
  slug: wetravel-sync-bookings-transactions
  url: https://artifacts.apis.io/wetravel/skills/wetravel-sync-bookings-transactions.md
slug: wetravel
tags:
- Company
- Business Applications
- Travel
- Booking
- Payments
- Trip Management
- Tour Operators
- Travel Technology
website: https://www.wetravel.com/
---
