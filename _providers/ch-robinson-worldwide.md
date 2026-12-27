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
    operation_distinctiveness: mostly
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: C.H. Robinson Agentic Access
  operation_count: 35
  slug: ch-robinson-worldwide-agentic-access
  summary_line: 35 operations · 24 acting
api_count: 2
apis:
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson uses OAuth v2.0 to secure connections to its APIs. oAuth v2 works by delegating user authentication to the service that hosts the user account and authorizing third-party applications to
  name: C.H. Robinson Authentication API
  phrasing_intents:
  - id: GenerateToken
    intent: Get an access token for the API
    question: How do I get an access token to call the C.H. Robinson API?
  phrasing_ops: 1
  slug: ch-robinson-worldwide-authentication-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson's Documents product allows our partners to generate, post, and retrieve documents. C.H. Robinson currently offers customers the ability to generate blank BOLs and retrieve signed BOLs, P
  name: C.H. Robinson Documents API
  phrasing_intents:
  - id: GENERATEDBOLRETRIEVAL-OrderLevel
    intent: Generate an order-level BOL
    question: Can I generate a BOL for a single order on a load?
  - id: GENERATEDBOLRETRIEVAL-LoadLevel
    intent: Generate a load-level BOL
    question: Can I generate a BOL that covers the whole load?
  - id: InvoiceDocumentRetrieval
    intent: Download an invoice PDF
    question: How do I download an invoice as a PDF?
  - id: LoadDocumentIDRetrieval
    intent: List document IDs for a load
    question: Which documents are available for a load?
  - id: LoadDocumentRetrieval
    intent: Download a BOL, POD or lumper receipt
    question: How do I download a BOL or proof of delivery?
  - id: LoadDocumentsCallback
    intent: Push load documents to C.H. Robinson
    question: Can I push carrier documents to C.H. Robinson?
  - id: CarrierDocumentUpload
    intent: Upload a carrier document to a load
    question: How do I upload a carrier's bill or POD to a load?
  phrasing_ops: 7
  slug: ch-robinson-worldwide-documents-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson's Events product gives complete, near real-time order and shipment information, including all transportation updates. Integrating with C.H. Robinson's Events API give partners near visib
  name: C.H. Robinson Events API
  phrasing_intents:
  - id: EventsCallback
    intent: Receive real-time shipment and booking events
    question: Can my TMS receive shipment events in real time when orders change?
  - id: EventRetrieval
    intent: Retrieve shipment and order events
    question: Can I pull shipment events for a past date range?
  phrasing_ops: 2
  slug: ch-robinson-worldwide-events-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson's financial product provides customers and carriers insight into their invoicing. Currently, customers can retrieve their invoice information from the Financials product. C.H. Robinson g
  name: C.H. Robinson Financials API
  phrasing_intents:
  - id: PaymentStatusRetrieval
    intent: Check an invoice's payment status
    question: Has the carrier paid the invoice for a given shipment?
  - id: InvoiceSummaryRetrieval
    intent: List invoice summaries
    question: What invoices have I received for a customer?
  - id: InvoiceRetrieval
    intent: Get an invoice's details
    question: What are the details of a specific invoice?
  phrasing_ops: 3
  slug: ch-robinson-worldwide-financials-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: 'A service for generating small parcel shipping labels. An associated C.H. Robinson order is also created to track the package updates through Navisphere®. Note: Configuration of your company’s parcel '
  name: C.H. Robinson Labels API
  phrasing_intents:
  - id: GenerateLabel
    intent: Generate a shipping label
    question: How do I generate a shipping label for a package?
  phrasing_ops: 1
  slug: ch-robinson-worldwide-labels-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson’s Orders and Bookings products are the starting point for all freight execution in Navisphere®. They provide a unified gateway for customers to submit and manage shipment and booking det
  name: C.H. Robinson Orders and Booking API
  phrasing_intents:
  - id: OrderCreate
    intent: Create an order
    question: How do I create a new order in Navisphere from my system?
  - id: OrderUpdate
    intent: Update an existing order
    question: How do I change the bill-to or services on an order I already created?
  - id: OrderCreateWithQuoteID
    intent: Convert a quote into an order
    question: How do I turn a C.H. Robinson freight quote into an order without re-entering the shipment details?
  - id: OrderDelete
    intent: Delete an order
    question: How do I cancel an order I no longer need?
  - id: BookingCreate
    intent: Create a global forwarding booking
    question: How do I book a shipment with C.H. Robinson for a customer?
  - id: BookingUpdate
    intent: Update a global forwarding booking
    question: How do I change the shipper-ready date on a forwarding booking?
  - id: BookingDelete
    intent: Delete a global forwarding booking
    question: How do I cancel a forwarding booking?
  phrasing_ops: 7
  slug: ch-robinson-worldwide-orders-and-booking-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson's rating product allows our customers to retrieve contractual or transactional quotes. Customers can generate quotes with nothing more than weights and zip codes! However, the more detai
  name: C.H. Robinson Rating API
  phrasing_intents:
  - id: RatingRequest
    intent: Request a freight quote
    question: How do I get a freight quote for a shipment?
  - id: EstimatingFreightClass
    intent: Estimate a freight class from density
    question: What freight class does my shipment get based on its density?
  phrasing_ops: 2
  slug: ch-robinson-worldwide-rating-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: C.H. Robinson's Shipments product allows our partner base to access C.H. Robinson's available shipments, send offers on those shipments, and book those shipments. Additionally, our partners can update
  name: C.H. Robinson Shipments API
  phrasing_intents:
  - id: AvailableShipmentSearch
    intent: Find available freight loads
    question: Which freight loads are available to haul in a region?
  - id: LoadOffer
    intent: Submit a carrier offer on a load
    question: Can a carrier bid on a load through the API?
  - id: OfferResponseCallback
    intent: Report a load offer response
    question: What happens when a shipper accepts or counters my load offer?
  - id: LoadBook
    intent: Book a load
    question: How do I book a load I found?
  - id: ShipmentDetailsCallback
    intent: Send shipment details for a booked load
    question: Where do I send shipment details for a load I booked?
  - id: MilestoneUpdates
    intent: Report a shipment milestone
    question: How do I report a load arrived at destination?
  phrasing_ops: 6
  slug: ch-robinson-worldwide-shipments-api
- baseURL: https://api.navisphere.com
  baseurl_source: declared
  description: Navisphere® Vision and Visibility tool is a global visibility technology that allows select customers to view and proactively manage their supply chain movements from a single platform. The tool combi
  name: C.H. Robinson Visibility API
  phrasing_intents:
  - id: VisibilityShipmentCreate
    intent: Post a shipment to Vision
    question: How do I post a shipment into Navisphere Vision or Analytics?
  - id: VisibilityGETShipments
    intent: List shipments
    question: How do I pull back shipments I posted to Navisphere Vision?
  - id: VisibilityShipmentDelete
    intent: Delete a shipment from Vision
    question: How do I remove a shipment from Navisphere Vision?
  - id: VisibilityInvoiceCreate
    intent: Post an invoice to Vision
    question: How do I post an invoice into Navisphere Vision?
  - id: VisibilityOrderCreate
    intent: Post an order to Vision
    question: How do I post an order into Navisphere Vision?
  - id: VisibilityGETMilestone
    intent: List order and shipment events
    question: How do I see events like pickup and delivery for an order or shipment?
  phrasing_ops: 6
  slug: ch-robinson-worldwide-visibility-api
artifact_total: 96
asyncapis:
- description: ''
  name: Ch Robinson Worldwide Webhooks
  slug: ch-robinson-worldwide-webhooks
collections:
- collection_type: postman
  name: Customer API Onboarding Collection - Public
  slug: postman-ch-robinson-worldwide-customer-api-onboarding
common:
- group: operate
  href: https://artifacts.apis.io/ch-robinson-worldwide/rate-limits/ch-robinson-worldwide-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ch-robinson-worldwide-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/rules/ch-robinson-worldwide-rules.yml
  title: ''
  type: Spectral
  url: rules/ch-robinson-worldwide-rules.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/json-ld/ch-robinson-worldwide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ch-robinson-worldwide-context.jsonld
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/vocabulary/ch-robinson-worldwide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ch-robinson-worldwide-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/ch-robinson-worldwide/hosts/ch-robinson-worldwide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ch-robinson-worldwide-hosts.yml
- group: build
  href: https://artifacts.apis.io/ch-robinson-worldwide/integrations/ch-robinson-worldwide-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ch-robinson-worldwide-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ch-robinson-worldwide/vendors/ch-robinson-worldwide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ch-robinson-worldwide-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chrobinson.com/en-us/shippers/lean-ai-supply-chains/pricing-booking/
- group: start
  title: ''
  type: Login
  url: https://www.chrobinson.com/en-us/lp/canada/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.chrobinson.com/en-us/about-us/leadership/
- group: commercial
  href: https://artifacts.apis.io/ch-robinson-worldwide/finops/ch-robinson-worldwide-finops.yml
  title: ''
  type: FinOps
  url: finops/ch-robinson-worldwide-finops.yml
- group: other
  href: https://artifacts.apis.io/ch-robinson-worldwide/capabilities/ch-robinson-worldwide-capability-edges.yml
  title: C.H. Robinson Business Capability Map
  type: CapabilityMap
  url: capabilities/ch-robinson-worldwide-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ch-robinson-worldwide/agentic-access/ch-robinson-worldwide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ch-robinson-worldwide-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ch-robinson-worldwide/authentication/ch-robinson-worldwide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ch-robinson-worldwide-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ch-robinson-worldwide/security/ch-robinson-worldwide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ch-robinson-worldwide-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ch-robinson
- group: company
  title: ''
  type: Website
  url: https://www.chrobinson.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.chrobinson.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chrobinson.com/en-us/shippers/lean-ai-supply-chains/connectivity-integrations/
- group: other
  title: ''
  type: Technology
  url: https://www.chrobinson.com/en-us/technology/
- group: other
  title: ''
  type: Navisphere
  url: https://www.chrobinson.com/en-us/technology/shipper-technology/navisphere/
- group: start
  title: ''
  type: CarrierPortal
  url: https://www.chrobinson.com/en-us/carriers/api-connectivity/
- group: company
  title: ''
  type: About
  url: https://www.chrobinson.com/en-us/about-us/
- group: company
  title: ''
  type: Careers
  url: https://jobs.chrobinson.com/
- group: company
  title: ''
  type: News
  url: https://www.chrobinson.com/en-us/about-us/newsroom/
- group: company
  title: ''
  type: Investors
  url: https://investor.chrobinson.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chrobinson.com/en-us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chrobinson.com/en-us/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/c-h-robinson/
- group: other
  title: ''
  type: X
  url: https://x.com/CHRobinsonInc
- group: other
  title: Services
  type: Services
  url: ''
- group: docs
  href: https://artifacts.apis.io/ch-robinson-worldwide/openapi/_original/ch-robinson-worldwide-rest-apis-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ch-robinson-worldwide-rest-apis-openapi.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.chrobinson.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.chrobinson.com/carrier
- group: operate
  title: ''
  type: Support
  url: https://developer.chrobinson.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.chrobinson.com/en-us/resources/blog/
- group: build
  title: ''
  type: Postman
  url: https://api.navisphere.com/api/B2B/Portal/v1/documents/customerApiOnboardingCollectionPublic.json
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.chrobinson.com/status
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/lifecycle/ch-robinson-worldwide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ch-robinson-worldwide-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/conventions/ch-robinson-worldwide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ch-robinson-worldwide-conventions.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/errors/ch-robinson-worldwide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ch-robinson-worldwide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/conformance/ch-robinson-worldwide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ch-robinson-worldwide-conformance.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/data-model/ch-robinson-worldwide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ch-robinson-worldwide-data-model.yml
- group: start
  href: https://artifacts.apis.io/ch-robinson-worldwide/sandbox/ch-robinson-worldwide-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ch-robinson-worldwide-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ch-robinson-worldwide/asyncapi/ch-robinson-worldwide-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ch-robinson-worldwide-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ch-robinson-worldwide/mcp/ch-robinson-worldwide-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ch-robinson-worldwide-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ch-robinson-worldwide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ch-robinson-worldwide/overlays/ch-robinson-worldwide-rest-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ch-robinson-worldwide-rest-apis-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ch-robinson-worldwide/plans/ch-robinson-worldwide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ch-robinson-worldwide-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/ch-robinson-worldwide/terms/ch-robinson-worldwide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ch-robinson-worldwide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ch-robinson-worldwide/eligibility/ch-robinson-worldwide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ch-robinson-worldwide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ch-robinson-worldwide/ai-preferences/ch-robinson-worldwide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ch-robinson-worldwide-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ch-robinson-worldwide/data-license/ch-robinson-worldwide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ch-robinson-worldwide-data-license.yml
created: '2025-01-01'
description: C.H. Robinson is one of the world's largest third-party logistics (3PL) providers, offering global freight transportation, supply chain management, customs brokerage, and sourcing of fresh produce. Its Navisphere transportation management system provides end-to-end supply chain planning, purchase order management, execution, freight payment, and business intelligence. C.H. Robinson exposes APIs that allow shippers and carriers to integrate quoting, booking, tracking, documents, and payment workflows directly into their own TMS or ERP platforms.
features:
- name: Rate Quoting
- name: Load Booking
- name: Load Tendering
- name: Shipment Tracking
- name: Real-Time Visibility
- name: Document Exchange
- name: Payment Status
- name: Freight Audit
- name: Freight Payment
- name: Business Intelligence
- name: EDI
- name: XML
- name: API Connectivity
- name: Carrier Onboarding
- name: Load Matching
- name: Capacity Search
- name: Automated Booking
- name: Tracking Webhooks
- name: Proof of Delivery
- name: Invoice Upload
finops:
- has_sources: true
  method: derived
  name: C.H. Robinson Finops
  primary_unit: ''
  service_category: ''
  slug: ch-robinson-worldwide-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ch-robinson-worldwide.png
integrations:
- name: Navisphere
- name: Axele
- name: Beyond Trucks
- name: SmartHop
- name: Geotab
- name: SOS Trucking
- name: SAP
- name: Oracle
- name: NetSuite
- name: Microsoft Dynamics
- name: Manhattan Associates
- name: Blue Yonder
- name: MercuryGate
- name: Kuebix
json_schemas:
- name: availableShipmentsSearchV2
  property_count: 22
  slug: ch-robinson-worldwide-available-shipments-search-v2
- name: docTypeEnum
  property_count: 0
  slug: ch-robinson-worldwide-doc-type-enum
- name: documentIdResults
  property_count: 0
  slug: ch-robinson-worldwide-document-id-results
- name: eventResponse
  property_count: 6
  slug: ch-robinson-worldwide-event-response
- name: eventResponses
  property_count: 2
  slug: ch-robinson-worldwide-event-responses
- name: freightClassEstimateResponse
  property_count: 1
  slug: ch-robinson-worldwide-freight-class-estimate-response
- name: freightClassEstimate
  property_count: 12
  slug: ch-robinson-worldwide-freight-class-estimate
- name: gfBooking
  property_count: 14
  slug: ch-robinson-worldwide-gf-booking
- name: invoice
  property_count: 12
  slug: ch-robinson-worldwide-invoice
- name: invoiceSummaries
  property_count: 0
  slug: ch-robinson-worldwide-invoice-summaries
- name: invoiceSummary
  property_count: 11
  slug: ch-robinson-worldwide-invoice-summary
- name: label
  property_count: 25
  slug: ch-robinson-worldwide-label
- name: loadBookV2
  property_count: 6
  slug: ch-robinson-worldwide-load-book-v2
- name: loadDocumentCallback
  property_count: 6
  slug: ch-robinson-worldwide-load-document-callback
- name: loadOffer
  property_count: 4
  slug: ch-robinson-worldwide-load-offer
- name: milestone
  property_count: 8
  slug: ch-robinson-worldwide-milestone
- name: offerResponse
  property_count: 8
  slug: ch-robinson-worldwide-offer-response
- name: orderResponse
  property_count: 1
  slug: ch-robinson-worldwide-order-response
- name: order
  property_count: 14
  slug: ch-robinson-worldwide-order
- name: payments
  property_count: 0
  slug: ch-robinson-worldwide-payments
- name: quoteOrderResponse
  property_count: 3
  slug: ch-robinson-worldwide-quote-order-response
- name: quoteSummaries
  property_count: 1
  slug: ch-robinson-worldwide-quote-summaries
- name: quotes
  property_count: 0
  slug: ch-robinson-worldwide-quotes
- name: ratingPost
  property_count: 12
  slug: ch-robinson-worldwide-rating-post
- name: shipmentDetail
  property_count: 7
  slug: ch-robinson-worldwide-shipment-detail
- name: shipments
  property_count: 27
  slug: ch-robinson-worldwide-shipments
- name: successLabelCreate
  property_count: 12
  slug: ch-robinson-worldwide-success-label-create
- name: tokenRequest
  property_count: 4
  slug: ch-robinson-worldwide-token-request
- name: tokenSuccessResponse
  property_count: 4
  slug: ch-robinson-worldwide-token-success-response
- name: visibilityOrder
  property_count: 21
  slug: ch-robinson-worldwide-visibility-order
jsonld:
- class_count: 120
  name: Ch Robinson Worldwide Context
  property_count: 341
  slug: ch-robinson-worldwide-context
layout: provider
modified: '2026-09-16'
name: C.H. Robinson
nav: Providers
network: true
overview: 'C.H. Robinson publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authentication API, Documents API, Events API, and 6 more. Tagged areas include Freight, Logistics, Shipping, Supply Chain, and Transportation.


  The C.H. Robinson catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  C.H. Robinson''s developer surface includes pricing, authentication, documentation, product news, API reference, getting-started guide, support, and 45 more developer resources.'
plans:
- name: C.H. Robinson Plans Pricing
  plan_count: 2
  slug: ch-robinson-worldwide-plans-pricing
press:
- date: ''
  title: More than 100 trillion data points fuel ...
  url: https://www.chrobinson.com/en-us/about-us/newsroom/press-releases/2026/100-trillion-data-points-fuel-chrobinson-agentic-supply-chains/
- date: ''
  title: C.H. Robinson Worldwide, Inc. - Search Results
  url: https://investor.chrobinson.com/Search-Results/default.aspx?SearchTerm=&PageNumber=4
- date: ''
  title: Artificial Intelligence
  url: https://www.chrobinson.com/en-us/about-us/newsroom/tags/artificial-intelligence/
- date: ''
  title: C.H. Robinson Launches AI Agents to Combat ...
  url: https://investor.chrobinson.com/News-and-Events/Press-Releases/press-release-details/2026/C-H--Robinson-Launches-AI-Agents-to-Combat-Industrywide-Problem-of-Missed-LTL-Pickups/default.aspx
- date: ''
  title: In-House Tech and AI Agents Expand Impact
  url: https://www.chrobinson.com/en-us/about-us/newsroom/news/2026/lean-ai-growing-shipper-impact/
random_paper: 24
rate_limits:
- limit_count: 1
  name: C.H. Robinson Rate Limits
  slug: ch-robinson-worldwide-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: C.H. Robinson API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 4
  slug: ch-robinson-worldwide-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 44
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 36.6
    discoverability: 76.8
    operational_transparency: 31.0
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ch-robinson-worldwide/ch-robinson-worldwide-2026-06-20T174153.png
security:
- kind: authentication
  name: C.H. Robinson Authentication
  slug: ch-robinson-worldwide-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: C.H. Robinson Domain Security
  slug: ch-robinson-worldwide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ch-robinson-worldwide-carrier-find-and-book
  slug: ch-robinson-worldwide-carrier-find-and-book
  url: https://artifacts.apis.io/ch-robinson-worldwide/skills/ch-robinson-worldwide-carrier-find-and-book.md
- name: ch-robinson-worldwide-quote-to-order
  slug: ch-robinson-worldwide-quote-to-order
  url: https://artifacts.apis.io/ch-robinson-worldwide/skills/ch-robinson-worldwide-quote-to-order.md
- name: ch-robinson-worldwide-track-and-reconcile
  slug: ch-robinson-worldwide-track-and-reconcile
  url: https://artifacts.apis.io/ch-robinson-worldwide/skills/ch-robinson-worldwide-track-and-reconcile.md
slug: ch-robinson-worldwide
tags:
- Freight
- Logistics
- Shipping
- Supply Chain
- Transportation
- Transportation Management
- Fortune 500
use_cases:
- name: TMS Integration
- name: Carrier Load Booking
- name: Shipper Rate Shopping
- name: Multi-Modal Transportation
- name: Customs Brokerage
- name: Global Forwarding
- name: Produce Sourcing
- name: Managed Transportation
- name: Supply Chain Consulting
- name: Fresh Produce Logistics
website: https://www.chrobinson.com
---
