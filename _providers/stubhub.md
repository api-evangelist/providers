---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: StubHub Agentic Access
  operation_count: 81
  slug: stubhub-agentic-access
  summary_line: 81 operations · 35 acting
api_count: 5
apis:
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Addressess API from StubHub — 2 operation(s) for addressess.
  name: StubHub Addressess API
  phrasing_intents:
  - id: Addressess_GetUserAddresses
    intent: List my addresses
    question: What addresses are on file for my account?
  - id: Addressess_Post
    intent: Add an address
    question: How do I add a new shipping address?
  - id: Addressess_Get
    intent: Get one address
    question: How do I look up a single address by ID?
  - id: Addressess_Patch
    intent: Update an address
    question: How do I correct a typo in an existing address?
  - id: Addressess_Delete
    intent: Delete an address
    question: How do I remove an address from my account?
  phrasing_ops: 5
  slug: stubhub-addressess-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Categories API from StubHub — 1 operation(s) for categories.
  name: StubHub Categories API
  phrasing_intents:
  - id: Categories_MapCategory
    intent: Search the category map
    question: How do I find the category ID for a given event type?
  phrasing_ops: 1
  slug: stubhub-categories-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The E-Tickets API from StubHub — 12 operation(s) for e-tickets.
  name: StubHub E-Tickets API
  phrasing_intents:
  - id: ETicket_UploadListingETicket
    intent: Upload e-ticket files for a seller listing
    question: How do I upload e-tickets for a seller listing?
  - id: ETicket_GetListingETicketUploads
    intent: List e-ticket uploads for a seller listing
    question: Which e-ticket uploads have been sent for a seller listing?
  - id: ETicket_UploadEventETicket
    intent: Upload e-ticket files for an event
    question: How do I upload tickets for an event?
  - id: ETicket_GetEventETicketUploads
    intent: List e-ticket uploads for an event
    question: What e-ticket uploads exist for an event?
  - id: ETicket_GetListingETickets
    intent: List e-tickets on a seller listing
    question: Which e-tickets are on a seller listing?
  - id: ETicket_MarkBackETickets
    intent: Mark tickets back on a seller listing
    question: How do I mark tickets back on a seller listing?
  - id: ETicket_PostListingETickets
    intent: Upload e-tickets for a seller listing
    question: How do I attach e-tickets to a seller listing?
  - id: ETicket_DeleteListingETicket
    intent: Delete an e-ticket from a seller listing
    question: How do I remove a ticket from a seller listing?
  phrasing_ops: 18
  slug: stubhub-e-tickets-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Events API from StubHub — 7 operation(s) for events.
  name: StubHub Events API
  phrasing_intents:
  - id: Events_GetEvents
    intent: List events in the catalog
    question: What events are in the StubHub catalog?
  - id: Events_GetEventsByEventIds
    intent: Look up events by their IDs
    question: How do I fetch several events from the catalog by their IDs?
  - id: Events_GetEventsByCategoryId
    intent: List events in a category
    question: What events are in a particular category?
  - id: Events_GetEventByExternalEventId
    intent: Find a StubHub event from an external ID
    question: How do I find the StubHub event for an event on another platform?
  - id: Events_GetEvent
    intent: Get one event
    question: What are the details of a single event?
  - id: Events_SearchEvents
    intent: Search events
    question: How do I search the event catalog for concerts?
  - id: Events_GetAllEventsByCategoryId
    intent: List all events under a category
    question: How do I get every event under a category, not just the first page?
  - id: Events_MapEvent
    intent: Map an external event to StubHub
    question: How do I map an external event ID to a StubHub event, venue and category?
  phrasing_ops: 8
  slug: stubhub-events-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The ListingConstraints API from StubHub — 3 operation(s) for listingconstraints.
  name: StubHub ListingConstraints API
  phrasing_intents:
  - id: ListingConstraints_GetEventListingConstraints
    intent: List listing constraints for an event
    question: What are the listing constraints for a given event?
  - id: ListingConstraints_GetListingConstraints
    intent: Get listing constraints for a seller listing
    question: What are the constraints on a specific seller listing?
  - id: ListingConstraints_PutRequestedEventListingConstraints
    intent: Get listing constraints for a requested event
    question: What listing constraints apply to an event I'm requesting to list?
  phrasing_ops: 3
  slug: stubhub-listingconstraints-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Payments API from StubHub — 3 operation(s) for payments.
  name: StubHub Payments API
  phrasing_intents:
  - id: Payments_GetPayments
    intent: List payments
    question: Which payments have been made on my account?
  - id: Payments_Get
    intent: Get a payment
    question: How do I look up one payment by its ID?
  - id: Payments_GetNextPayment
    intent: Preview the next payment
    question: What will the next payment on my account be?
  phrasing_ops: 3
  slug: stubhub-payments-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Sales API from StubHub — 3 operation(s) for sales.
  name: StubHub Sales API
  phrasing_intents:
  - id: Sales_GetSalesRecentUpdates
    intent: List recent sales updates
    question: What has changed on my sales recently?
  - id: Sales_GetSales
    intent: List my sales
    question: Which sales have I made?
  - id: Sales_Get
    intent: Get a sale
    question: How do I look up one sale by its ID?
  - id: Sales_Patch
    intent: Update a sale
    question: Can I change a sale after it's created?
  - id: Sales_Delete
    intent: Reject a sale
    question: How do I reject a sale I no longer want?
  phrasing_ops: 5
  slug: stubhub-sales-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The SellerEvents API from StubHub — 2 operation(s) for sellerevents.
  name: StubHub SellerEvents API
  phrasing_intents:
  - id: SellerEvents_GetSellerEvents
    intent: List my seller events
    question: Which events have I requested to sell tickets for?
  - id: SellerEvents_PutSellerRequestedEvent
    intent: Request to sell tickets for an event
    question: How do I request to sell tickets for an event?
  - id: SellerEvents_GetSellerEvent
    intent: Get a seller event
    question: What's the status of a seller event I requested?
  phrasing_ops: 3
  slug: stubhub-sellerevents-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The SellerListings API from StubHub — 9 operation(s) for sellerlistings.
  name: StubHub SellerListings API
  phrasing_intents:
  - id: SellerListings_Patch
    intent: Update a seller listing
    question: Can I change the price or quantity of a listing?
  - id: SellerListings_Get
    intent: Get a seller listing
    question: What are the details of a seller listing?
  - id: SellerListings_DeleteListing
    intent: Delete a seller listing
    question: How do I remove a seller listing?
  - id: SellerListings_GetSellerListingsRecentUpdates
    intent: List recent seller listing updates
    question: Which of my listings have been updated recently?
  - id: SellerListings_GetSellerListings
    intent: List my seller listings
    question: What listings do I have on sale?
  - id: SellerListings_CreateListingForRequestedEvent
    intent: Create a listing for a requested event
    question: How do I list tickets for an event I don't have yet?
  - id: SellerListings_CreateListing
    intent: Create a listing for an event
    question: How do I list tickets for an event I already have?
  - id: SellerListings_GetByExternalListingId
    intent: Get a listing by external ID
    question: Can I look up a seller listing using my own ID?
  phrasing_ops: 13
  slug: stubhub-sellerlistings-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Shipments API from StubHub — 6 operation(s) for shipments.
  name: StubHub Shipments API
  phrasing_intents:
  - id: Shipments_GetListingShippingLabel
    intent: Get a shipping label for a seller listing
    question: How do I print the shipping label for a ticket seller listing?
  - id: Shipments_GetListingShipments
    intent: List shipments for a seller listing
    question: Which shipments are set up for a ticket seller listing?
  - id: Shipments_PutOrGetListingShipmentLabel
    intent: Print a shipping label
    question: How do I print a shipping label for an order?
  - id: Shipments_PatchListingShipment
    intent: Update a shipment for a seller listing
    question: How do I change the shipping address on a seller listing shipment?
  - id: Shipments_GetSaleShippingLabel
    intent: Get a shipping label for a sale
    question: How do I get the shipping label for a ticket sale?
  - id: Shipments_GetSaleShipments
    intent: List shipments for a sale
    question: Which shipments are set up for a ticket sale?
  - id: Shipments_PutOrGetSaleShipmentLabel
    intent: Print a shipping label for a sale
    question: How do I print a shipping label for a ticket sale?
  - id: Shipments_PatchSaleShipment
    intent: Update a shipment for a sale
    question: How do I change the shipping address on a sale shipment?
  phrasing_ops: 8
  slug: stubhub-shipments-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The TicketHolders API from StubHub — 1 operation(s) for ticketholders.
  name: StubHub TicketHolders API
  phrasing_intents:
  - id: TicketHolders_GetSaleTicketHolderDetails
    intent: List ticket holder details for a sale
    question: Who are the ticket holders on a sale and what seats do they have?
  phrasing_ops: 1
  slug: stubhub-ticketholders-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The User API from StubHub — 1 operation(s) for user.
  name: StubHub User API
  phrasing_intents:
  - id: User_Get
    intent: Get the signed-in user
    question: Who am I signed in as on StubHub?
  - id: User_Patch
    intent: Update the signed-in user
    question: Can I change my own name or email?
  phrasing_ops: 2
  slug: stubhub-user-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Venues API from StubHub — 2 operation(s) for venues.
  name: StubHub Venues API
  phrasing_intents:
  - id: Venues_GetVenues
    intent: List venues
    question: Which venues are in the StubHub catalog?
  - id: Venues_GetVenue
    intent: Get a venue
    question: What are the details of one venue?
  phrasing_ops: 2
  slug: stubhub-venues-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Webhooks API from StubHub — 3 operation(s) for webhooks.
  name: StubHub Webhooks API
  phrasing_intents:
  - id: Webhooks_Get
    intent: List my webhooks
    question: Which webhooks have I registered to receive event notifications?
  - id: Webhooks_Post
    intent: Create a webhook
    question: How do I register a webhook to get notified when tickets sell?
  - id: Webhooks_Get2
    intent: Get one webhook
    question: What URL and status does a specific webhook have?
  - id: Webhooks_Patch
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: Webhooks_Delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: Webhooks_PingWebhook
    intent: Ping a webhook
    question: How do I test that a webhook URL is reachable?
  phrasing_ops: 6
  slug: stubhub-webhooks-api
- baseURL: https://api.stubhub.net
  baseurl_source: declared
  description: The Payment Methods API from StubHub — 3 operation(s) for payment methods.
  name: StubHub Payment Methods API
  phrasing_intents:
  - id: PaymentMethods_GetPaymentMethods
    intent: List my saved payment methods
    question: Which cards and accounts do I have saved for payments?
  - id: PaymentMethods_GetPaymentMethod
    intent: Get one saved payment method
    question: How do I look up a single saved card or bank account?
  - id: PaymentMethods_GetListingPaymentMethods
    intent: List payment methods for a listing
    question: Which payment methods can a buyer use for a specific listing?
  phrasing_ops: 3
  slug: stubhub-payment-methods-api
artifact_total: 40
asyncapis:
- description: ''
  name: Stubhub Webhooks
  slug: stubhub-webhooks
collections:
- collection_type: open
  name: StubHub Account Addressess API
  slug: open-stubhub-addressess-api
- collection_type: open
  name: StubHub Account Addressess Categories API
  slug: open-stubhub-categories-api
- collection_type: open
  name: StubHub Account Addressess E-Tickets API
  slug: open-stubhub-e-tickets-api
- collection_type: open
  name: StubHub Account Addressess Events API
  slug: open-stubhub-events-api
- collection_type: open
  name: StubHub Account Addressess ListingConstraints API
  slug: open-stubhub-listingconstraints-api
- collection_type: open
  name: StubHub Account Addressess PaymentMethods API
  slug: open-stubhub-paymentmethods-api
- collection_type: open
  name: StubHub Account Addressess Payments API
  slug: open-stubhub-payments-api
- collection_type: open
  name: StubHub Account Addressess Sales API
  slug: open-stubhub-sales-api
- collection_type: open
  name: StubHub Account Addressess SellerEvents API
  slug: open-stubhub-sellerevents-api
- collection_type: open
  name: StubHub Account Addressess SellerListings API
  slug: open-stubhub-sellerlistings-api
- collection_type: open
  name: StubHub Account Addressess Shipments API
  slug: open-stubhub-shipments-api
- collection_type: open
  name: StubHub Account Addressess TicketHolders API
  slug: open-stubhub-ticketholders-api
- collection_type: open
  name: StubHub Account Addressess User API
  slug: open-stubhub-user-api
- collection_type: open
  name: StubHub Account Addressess Venues API
  slug: open-stubhub-venues-api
- collection_type: open
  name: StubHub Account Addressess Webhooks API
  slug: open-stubhub-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/stubhub/capabilities/stubhub-capability-edges.yml
  title: StubHub Business Capability Map
  type: CapabilityMap
  url: capabilities/stubhub-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stubhub/overlays/stubhub-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stubhub-account-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/stubhub/security/stubhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stubhub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/stubhub/agentic-access/stubhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stubhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stubhub/scopes/stubhub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stubhub-scopes.yml
- group: auth
  href: https://artifacts.apis.io/stubhub/authentication/stubhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stubhub-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.stubhub.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.stubhub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stubhub.com/docs/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.stubhub.com/api-reference/account
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.stubhub.com/docs/authentication/basic-steps
- group: company
  title: ''
  type: Blog
  url: https://developer.stubhub.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:api.support@stubhub.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viagogo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stubhub.com/legal/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stubhub.com/
- group: build
  href: https://artifacts.apis.io/stubhub/packages/stubhub-packages.yml
  title: ''
  type: Packages
  url: packages/stubhub-packages.yml
- group: build
  href: https://artifacts.apis.io/stubhub/packages/stubhub-packages.yml
  title: ''
  type: SDKs
  url: packages/stubhub-packages.yml
- group: agent
  href: https://artifacts.apis.io/stubhub/mcp/stubhub-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stubhub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stubhub/llms/stubhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stubhub-llms.txt
- group: design
  href: https://artifacts.apis.io/stubhub/conventions/stubhub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stubhub-conventions.yml
- group: design
  href: https://artifacts.apis.io/stubhub/errors/stubhub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stubhub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stubhub/lifecycle/stubhub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stubhub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stubhub/conformance/stubhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stubhub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stubhub/well-known/stubhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stubhub-well-known.yml
- group: start
  href: https://artifacts.apis.io/stubhub/sandbox/stubhub-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stubhub-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stubhub/data-model/stubhub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stubhub-data-model.yml
- group: design
  href: https://artifacts.apis.io/stubhub/asyncapi/stubhub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stubhub-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/stubhub/changelog/stubhub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stubhub-changelog.yml
- group: agent
  href: https://artifacts.apis.io/stubhub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/stubhub/terms/stubhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stubhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stubhub/eligibility/stubhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stubhub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stubhub/ai-preferences/stubhub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stubhub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stubhub/data-license/stubhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stubhub-data-license.yml
created: '2026-07-17'
description: StubHub is the world's largest secondary-market ticket marketplace, connecting buyers and sellers of tickets to sports, concerts, theater, and live events. Its official developer platform (developer.stubhub.com, migrated to a v2 API in 2022 on api.stubhub.net) exposes five partner-gated REST APIs — Account, Catalog, Inventory, Sales, and Webhooks — that let approved affiliate and seller-integration partners search events, create and manage seller listings, upload e-tickets, fulfill sales and shipments, view payments, and subscribe to event webhooks. All resources use the application/hal+json (HAL) media type and OAuth2 (client-credentials and authorization-code flows). StubHub is a viagogo company and its official GogoKit SDKs (.NET, Ruby) target the shared HAL API.
image: https://www.stubhub.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: StubHub
nav: Providers
network: true
overview: 'StubHub publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Addressess API, Categories API, E-Tickets API, and 12 more. Tagged areas include Company, Marketplace, Ticketing, Event, and Live Events.


  The StubHub catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  StubHub''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 27 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: StubHub API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: stubhub-rules
scopes:
- name: StubHub Scopes
  scope_count: 9
  slug: stubhub-scopes
  summary_line: 9 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/stubhub/stubhub-2026-08-17T082143.png
security:
- kind: authentication
  name: StubHub Authentication
  slug: stubhub-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: StubHub Domain Security
  slug: stubhub-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Fulfill a StubHub sale
  slug: stubhub-fulfill-a-sale
  url: https://artifacts.apis.io/stubhub/skills/stubhub-fulfill-a-sale.md
- name: List a ticket for sale on StubHub
  slug: stubhub-list-a-ticket
  url: https://artifacts.apis.io/stubhub/skills/stubhub-list-a-ticket.md
- name: Manage StubHub webhooks
  slug: stubhub-manage-webhooks
  url: https://artifacts.apis.io/stubhub/skills/stubhub-manage-webhooks.md
- name: Search the StubHub event catalog
  slug: stubhub-search-events
  url: https://artifacts.apis.io/stubhub/skills/stubhub-search-events.md
slug: stubhub
tags:
- Company
- Marketplace
- Ticketing
- Event
- Live Events
- Secondary Market
- E-Commerce
- Sports
- Concerts
website: https://www.stubhub.com/
---
