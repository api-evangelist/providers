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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The Addresses API from viagogo — 2 operation(s) for addresses.
  name: viagogo Addresses API
  phrasing_intents:
  - id: Addressess_GetUserAddresses
    intent: List my saved addresses
    question: Which addresses have I saved for tickets?
  - id: Addressess_Post
    intent: Add a new address
    question: How do I add a new shipping address?
  - id: Addressess_Get
    intent: Get one address
    question: What does one of my addresses look like?
  - id: Addressess_Patch
    intent: Update an address
    question: How do I correct the city on an existing address?
  - id: Addressess_Delete
    intent: Delete an address
    question: How do I remove an address I no longer use?
  phrasing_ops: 5
  slug: viagogo-addresses-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: View categories on the viagogo platform
  name: viagogo Categories API
  phrasing_intents:
  - id: Categories_MapCategory
    intent: Search categories by keyword
    question: How do I find a category by its name?
  phrasing_ops: 1
  slug: viagogo-categories-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The E-Tickets API from viagogo — 13 operation(s) for e-tickets.
  name: viagogo E Tickets API
  phrasing_intents:
  - id: ETicket_UploadListingETicket
    intent: Upload e-tickets to a seller listing
    question: How do I upload e-tickets for a seller listing?
  - id: ETicket_GetListingETicketUploads
    intent: List e-ticket uploads for a seller listing
    question: What e-ticket uploads have been made for a seller listing?
  - id: ETicket_UploadEventETicket
    intent: Upload e-tickets to an event
    question: How do I upload e-tickets for an event?
  - id: ETicket_GetEventETicketUploads
    intent: List e-ticket uploads for an event
    question: Which e-ticket uploads exist for an event?
  - id: ETicket_GetListingETickets
    intent: List e-tickets on a seller listing
    question: Which e-tickets are saved on a seller listing?
  - id: ETicket_MarkBackETickets
    intent: Mark back tickets from a seller listing
    question: How do I remove tickets I no longer want to sell from a listing?
  - id: ETicket_PostListingETickets
    intent: Save uploaded e-tickets on a seller listing
    question: How do I save the e-tickets I uploaded to a listing?
  - id: ETicket_DeleteListingETicket
    intent: Delete an e-ticket from a seller listing
    question: How do I delete a single e-ticket from a seller listing?
  phrasing_ops: 19
  slug: viagogo-e-tickets-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: View events on the viagogo platform
  name: viagogo Events API
  phrasing_intents:
  - id: Events_GetEvents
    intent: List all events on the platform
    question: How do I sync the entire viagogo event catalog with my app?
  - id: Events_GetEventsByEventIds
    intent: Look up events by their IDs
    question: Can I fetch several events at once by their event IDs?
  - id: Events_GetEventsByCategoryId
    intent: List events in a category
    question: How do I list every event in one category?
  - id: Events_GetEventByExternalEventId
    intent: Find a platform event by its external ID
    question: How do I find a StubHub event on viagogo using its external event ID?
  - id: Events_GetEvent
    intent: Look up an event
    question: Has this event been merged into another event?
  - id: Events_SearchEvents
    intent: Search the event catalog
    question: How do I search the viagogo event catalog by keyword?
  - id: Events_GetAllEventsByCategoryId
    intent: List all events under a category and its subcategories
    question: How do I get every event under a category and all its child categories?
  - id: Events_MapEvent
    intent: Map an event to StubHub's event, venue and category
    question: How do I find the StubHub event, venue and category that match an event I have?
  phrasing_ops: 8
  slug: viagogo-events-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: Manage instant liquidity offers (buyer bids) on the viagogo platform
  name: viagogo Listing Offers API
  phrasing_intents:
  - id: ListingOffers_CreateOffer
    intent: Place a buyer bid on an event
    question: How do I bid a buyer price on tickets for an event?
  - id: ListingOffers_ListOffers
    intent: List live offers for an event
    question: Which of my offers on an event are still live?
  - id: ListingOffers_GetAllOffers
    intent: List all offers for an event
    question: What offers have I made on an event, including fulfilled ones?
  - id: ListingOffers_GetOffer
    intent: Get one offer
    question: What price and quantity does one offer have?
  - id: ListingOffers_DeleteOffer
    intent: Delete an offer
    question: How do I remove an offer I no longer want?
  - id: ListingOffers_UpdateOffer
    intent: Change an offer's price or quantity
    question: Can I lower the price of an offer I already placed?
  - id: ListingOffers_SetOfferState
    intent: Pause or resume an offer
    question: How do I pause an offer so it stops competing?
  - id: ListingOffers_GetBidderBalance
    intent: Check my bidder balance
    question: How much of my bidder balance is still redeemable?
  phrasing_ops: 8
  slug: viagogo-listing-offers-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The ListingConstraints API from viagogo — 3 operation(s) for listingconstraints.
  name: viagogo Listing Constraints API
  phrasing_intents:
  - id: ListingConstraints_GetEventListingConstraints
    intent: List listing constraints for an event
    question: What are the listing constraints for an event I'm planning to sell tickets on?
  - id: ListingConstraints_GetListingConstraints
    intent: Get listing constraints for a seller listing
    question: What are the listing constraints for a specific seller listing?
  - id: ListingConstraints_PutRequestedEventListingConstraints
    intent: Get listing constraints for an event I requested
    question: What listing constraints apply to an event I requested to list?
  phrasing_ops: 3
  slug: viagogo-listingconstraints-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The Payments API from viagogo — 3 operation(s) for payments.
  name: viagogo Payments API
  phrasing_intents:
  - id: Payments_GetPayments
    intent: List payments
    question: Which payments have I made?
  - id: Payments_Get
    intent: Get a payment
    question: What are the details of one payment?
  - id: Payments_GetNextPayment
    intent: Preview the next payment
    question: What will my next payment be?
  phrasing_ops: 3
  slug: viagogo-payments-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: View your sales details and fulfill your sales.
  name: viagogo Sales API
  phrasing_intents:
  - id: Sales_GetSalesRecentUpdates
    intent: List sales updated recently
    question: Which of my sales were created or updated in the last week?
  - id: Sales_GetSales
    intent: List my sales
    question: What sales have I listed on viagogo?
  - id: Sales_Get
    intent: Get one sale
    question: How do I look up a single sale by its ID?
  - id: Sales_Patch
    intent: Update a sale
    question: How do I confirm a sale and assign e-tickets to it?
  - id: Sales_Delete
    intent: Reject a sale
    question: How do I report a problem with a sale of tickets?
  phrasing_ops: 5
  slug: viagogo-sales-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The SellerEvents API from viagogo — 2 operation(s) for sellerevents.
  name: viagogo Seller Events API
  phrasing_intents:
  - id: SellerEvents_GetSellerEvents
    intent: List events with my listings
    question: Which events have listings that belong to me?
  - id: SellerEvents_PutSellerRequestedEvent
    intent: Request an event on the marketplace
    question: How do I request a new event to be created on viagogo?
  - id: SellerEvents_GetSellerEvent
    intent: Get an event with my listings
    question: What are the details of one event with my listings?
  phrasing_ops: 3
  slug: viagogo-sellerevents-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: List tickets, update your listings and search your inventory.
  name: viagogo Seller Listings API
  phrasing_intents:
  - id: SellerListings_Patch
    intent: Update a seller listing
    question: How do I change the price or seating of a listing?
  - id: SellerListings_Get
    intent: Get one of my seller listings
    question: How do I look up a single ticket listing by its ID?
  - id: SellerListings_DeleteListing
    intent: Delete a seller listing
    question: How do I remove a ticket listing I no longer sell?
  - id: SellerListings_GetSellerListingsRecentUpdates
    intent: List my listings updated recently
    question: Which of my listings were created or updated recently?
  - id: SellerListings_GetSellerListings
    intent: List my seller listings
    question: What ticket listings do I have in my inventory?
  - id: SellerListings_CreateListingForRequestedEvent
    intent: List a ticket for an event I requested
    question: How do I list tickets for an event I requested through the API?
  - id: SellerListings_CreateListing
    intent: List tickets for an event
    question: How do I list tickets for an event by its ID?
  phrasing_ops: 7
  slug: viagogo-sellerlistings-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: Manage your inventory using identifiers from an external inventory management system.
  name: viagogo SellerListings (External Id) API
  phrasing_intents:
  - id: SellerListings_GetByExternalListingId
    intent: Look up a seller listing by external ID
    question: How do I find a seller listing using the external ID from my inventory system?
  - id: SellerListings_PatchByExternalListingId
    intent: Update a seller listing by external ID
    question: How do I change the price or number of tickets in a listing using its external ID?
  - id: SellerListings_DeleteListingByExternalListingId
    intent: Delete a seller listing by external ID
    question: How do I remove a listing from viagogo using the external ID from my system?
  phrasing_ops: 3
  slug: viagogo-sellerlistings-external-id-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: Preview the changes you want to make to your inventory.
  name: viagogo SellerListings (Preview) API
  phrasing_intents:
  - id: SellerListings_CreateListingPreview
    intent: Preview a listing for an event I already have
    question: How do I preview a seller listing for an event I already know the ID of?
  - id: SellerListings_UpdateListingPreview
    intent: Preview changes to an existing listing
    question: Can I preview what a change to an existing listing would look like before applying it?
  - id: SellerListings_CreateListingPreviewForRequestedEvent
    intent: Preview a listing before creating it
    question: Can I preview a listing for an event I'm about to create?
  phrasing_ops: 3
  slug: viagogo-sellerlistings-preview-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The Shipments API from viagogo — 6 operation(s) for shipments.
  name: viagogo Shipments API
  phrasing_intents:
  - id: Shipments_GetListingShippingLabel
    intent: Get a shipping label for a seller listing
    question: Where do I get the shipping label for tickets sold on a seller listing?
  - id: Shipments_GetListingShipments
    intent: List shipments for a seller listing
    question: Which shipments have been sent for a seller listing?
  - id: Shipments_PutOrGetListingShipmentLabel
    intent: Print a shipping label for a seller listing
    question: How do I print a shipping label for tickets sold on a listing?
  - id: Shipments_PatchListingShipment
    intent: Update a shipment on a seller listing
    question: How do I add a tracking number to a shipment on a seller listing?
  - id: Shipments_GetSaleShippingLabel
    intent: Get a shipping label for a sale
    question: Where do I get the shipping label for tickets sold in a sale?
  - id: Shipments_GetSaleShipments
    intent: List shipments for a sale
    question: Which shipments have been sent for a sale?
  - id: Shipments_PutOrGetSaleShipmentLabel
    intent: Print a shipping label for a sale
    question: How do I print a shipping label for tickets sold in a sale?
  - id: Shipments_PatchSaleShipment
    intent: Update a shipment on a sale
    question: How do I add a tracking number to a shipment on a sale?
  phrasing_ops: 8
  slug: viagogo-shipments-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The TicketHolders API from viagogo — 1 operation(s) for ticketholders.
  name: viagogo Ticket Holders API
  phrasing_intents:
  - id: TicketHolders_GetSaleTicketHolderDetails
    intent: List ticket holder details for a sale
    question: Who holds the tickets for a ticketed sale?
  phrasing_ops: 1
  slug: viagogo-ticketholders-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The TransferStatusProof API from viagogo — 1 operation(s) for transferstatusproof.
  name: viagogo Transfer Status Proof API
  phrasing_intents:
  - id: Sales_UploadTransferStatusProof
    intent: Upload a transfer status proof for a sale
    question: How do I prove a ticket transfer was accepted?
  phrasing_ops: 1
  slug: viagogo-transferstatusproof-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The User API from viagogo — 1 operation(s) for user.
  name: viagogo User API
  phrasing_intents:
  - id: User_Get
    intent: Get the logged-in user
    question: Who am I logged in as on viagogo?
  - id: User_Patch
    intent: Update my user profile
    question: How do I change my name on viagogo?
  phrasing_ops: 2
  slug: viagogo-user-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: View venue configurations on the viagogo platform
  name: viagogo Venue Configurations API
  phrasing_intents:
  - id: VenueConfigurations_GetVenueConfiguration
    intent: Get a venue configuration
    question: How do I look up a venue configuration by its ID?
  phrasing_ops: 1
  slug: viagogo-venue-configurations-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: View venues on the viagogo platform
  name: viagogo Venues API
  phrasing_intents:
  - id: Venues_GetVenues
    intent: List all venues
    question: Which stadiums and arenas are on the viagogo platform?
  - id: Venues_GetVenue
    intent: Get one venue
    question: What are the details of a specific venue?
  phrasing_ops: 2
  slug: viagogo-venues-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The Webhooks API from viagogo — 3 operation(s) for webhooks.
  name: viagogo Webhooks API
  phrasing_intents:
  - id: Webhooks_Get
    intent: List my webhooks
    question: Which webhooks have I set up for my account?
  - id: Webhooks_Post
    intent: Create a webhook
    question: How do I get notified when tickets are sold or refunded?
  - id: Webhooks_Get2
    intent: Get one webhook
    question: What URL and topics does a specific webhook use?
  - id: Webhooks_Patch
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: Webhooks_Delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: Webhooks_PingWebhook
    intent: Ping a webhook to test it
    question: How do I test that my webhook URL is receiving requests?
  phrasing_ops: 6
  slug: viagogo-webhooks-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: When configuring a webhook, you can choose the topics you would like to receive payloads for. You should only subscribe to the specific topics that you plan on handling so that you can limit the numbe
  name: viagogo Topics API
  slug: viagogo-topics-api
- baseURL: https://api.viagogo.net
  baseurl_source: declared
  description: The Payment Methods API from viagogo — 1 operation(s) for payment methods.
  name: viagogo Payment Methods API
  phrasing_intents:
  - id: PaymentMethods_GetListingPaymentMethods
    intent: List payment methods for a listing
    question: Which payment methods can a buyer use for a listing?
  phrasing_ops: 1
  slug: viagogo-payment-methods-api
artifact_total: 50
asyncapis:
- description: ''
  name: Viagogo Webhooks
  slug: viagogo-webhooks
collections:
- collection_type: open
  name: viagogo Account Addresses API
  slug: open-viagogo-addresses-api
- collection_type: open
  name: viagogo Catalog Categories API
  slug: open-viagogo-categories-api
- collection_type: open
  name: Viagogo E Tickets API
  slug: open-viagogo-e-tickets-api
- collection_type: open
  name: viagogo Catalog Events API
  slug: open-viagogo-events-api
- collection_type: open
  name: viagogo Catalog Listing Offers API
  slug: open-viagogo-listing-offers-api
- collection_type: open
  name: viagogo Inventory Listing Constraints API
  slug: open-viagogo-listingconstraints-api
- collection_type: open
  name: viagogo Account Payment Methods API
  slug: open-viagogo-paymentmethods-api
- collection_type: open
  name: viagogo Sales Payments API
  slug: open-viagogo-payments-api
- collection_type: open
  name: viagogo Sales API
  slug: open-viagogo-sales-api
- collection_type: open
  name: viagogo Inventory Seller Events API
  slug: open-viagogo-sellerevents-api
- collection_type: open
  name: viagogo Inventory Seller Listings API
  slug: open-viagogo-sellerlistings-api
- collection_type: open
  name: viagogo Inventory SellerListings (External Id) API
  slug: open-viagogo-sellerlistings-external-id-api
- collection_type: open
  name: Viagogo Shipments API
  slug: open-viagogo-shipments-api
- collection_type: open
  name: viagogo Sales Ticket Holders API
  slug: open-viagogo-ticketholders-api
- collection_type: open
  name: viagogo Webhooks Topics API
  slug: open-viagogo-topics-api
- collection_type: open
  name: viagogo Sales Transfer Status Proof API
  slug: open-viagogo-transferstatusproof-api
- collection_type: open
  name: viagogo Account User API
  slug: open-viagogo-user-api
- collection_type: open
  name: viagogo Catalog Venue Configurations API
  slug: open-viagogo-venue-configurations-api
- collection_type: open
  name: viagogo Catalog Venues API
  slug: open-viagogo-venues-api
- collection_type: open
  name: viagogo Webhooks API
  slug: open-viagogo-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/viagogo/capabilities/viagogo-capability-edges.yml
  title: viagogo Business Capability Map
  type: CapabilityMap
  url: capabilities/viagogo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viagogo/mcp/viagogo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/viagogo-mcp.yml
- group: other
  href: https://artifacts.apis.io/viagogo/overlays/viagogo-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viagogo-account-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.viagogo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.viagogo.net/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.viagogo.net/docs/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.viagogo.net/api-reference/inventory
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.viagogo.net/docs/authentication/basic-steps
- group: operate
  title: ''
  type: Support
  url: https://support.viagogo.com/
- group: company
  title: ''
  type: Blog
  url: https://developer.viagogo.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viagogo
- group: start
  title: ''
  type: Login
  url: https://my.viagogo.com/secure/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viagogo.com/secure/help/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viagogo.com/secure/help/privacy
- group: auth
  href: https://artifacts.apis.io/viagogo/authentication/viagogo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viagogo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/viagogo/scopes/viagogo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/viagogo-scopes.yml
- group: build
  href: https://artifacts.apis.io/viagogo/packages/viagogo-packages.yml
  title: ''
  type: Packages
  url: packages/viagogo-packages.yml
- group: build
  href: https://artifacts.apis.io/viagogo/packages/viagogo-packages.yml
  title: ''
  type: SDKs
  url: packages/viagogo-packages.yml
- group: agent
  href: https://artifacts.apis.io/viagogo/well-known/viagogo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viagogo-well-known.yml
- group: other
  href: https://artifacts.apis.io/viagogo/well-known/viagogo-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/viagogo-openid-configuration.json
- group: start
  href: https://artifacts.apis.io/viagogo/sandbox/viagogo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/viagogo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/viagogo/conventions/viagogo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viagogo-conventions.yml
- group: design
  href: https://artifacts.apis.io/viagogo/errors/viagogo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viagogo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viagogo/lifecycle/viagogo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viagogo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/viagogo/changelog/viagogo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viagogo-changelog.yml
- group: design
  href: https://artifacts.apis.io/viagogo/conformance/viagogo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viagogo-conformance.yml
- group: design
  href: https://artifacts.apis.io/viagogo/data-model/viagogo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viagogo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/viagogo/security/viagogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viagogo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/viagogo/asyncapi/viagogo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/viagogo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/viagogo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/viagogo/llms/viagogo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viagogo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/viagogo/terms/viagogo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viagogo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viagogo/privacy/viagogo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viagogo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viagogo/eligibility/viagogo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viagogo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viagogo/ai-preferences/viagogo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viagogo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/viagogo/data-license/viagogo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viagogo-data-license.yml
created: '2026-08-05'
description: viagogo is a global online ticket marketplace for live events — concerts, sport and theatre — operating in more than 90 countries and, since the 2020 acquisition of StubHub, part of StubHub Holdings. viagogo publishes a public developer program at developer.viagogo.net covering five OAuth2-secured HTTP APIs — Catalog (events, venues, categories and instant-liquidity listing offers), Account (users, addresses, payment methods), Inventory (seller listings, listing constraints, e-tickets and shipments), Sales (sales, payments, ticket holders, transfer proof) and Webhooks (topic subscriptions) — all served from api.viagogo.net over application/hal+json with a matching sandbox.api.viagogo.net environment, official GogoKit client libraries for .NET, Python, Ruby and PHP, and machine-readable OpenAPI 3.0 definitions synced nightly from the API host into the public docs repository.
image: https://img.vggcdn.net/img/assets/logo/viagogo_logo_apidocs.png
layout: provider
modified: '2026-08-05'
name: viagogo
nav: Providers
network: true
overview: 'viagogo publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Addresses API, Categories API, E Tickets API, and 18 more. Tagged areas include Company, Ticketing, Event, Marketplace, and Entertainment.


  The viagogo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  viagogo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 29 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: viagogo API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 12
  slug: viagogo-rules
scopes:
- name: viagogo Scopes
  scope_count: 17
  slug: viagogo-scopes
  summary_line: 17 scopes
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.62
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 53.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 61.9
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/viagogo/viagogo-2026-08-17T082740.png
security:
- kind: authentication
  name: viagogo Authentication
  slug: viagogo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: viagogo Domain Security
  slug: viagogo-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: viagogo-create-a-listing
  slug: viagogo-create-a-listing
  url: https://artifacts.apis.io/viagogo/skills/viagogo-create-a-listing.md
- name: viagogo-fulfill-a-sale
  slug: viagogo-fulfill-a-sale
  url: https://artifacts.apis.io/viagogo/skills/viagogo-fulfill-a-sale.md
- name: viagogo-subscribe-to-webhooks
  slug: viagogo-subscribe-to-webhooks
  url: https://artifacts.apis.io/viagogo/skills/viagogo-subscribe-to-webhooks.md
- name: viagogo-sync-the-event-catalog
  slug: viagogo-sync-the-event-catalog
  url: https://artifacts.apis.io/viagogo/skills/viagogo-sync-the-event-catalog.md
slug: viagogo
tags:
- Company
- Ticketing
- Event
- Marketplace
- Entertainment
- Secondary Market
- Commerce
- Travel And Leisure
website: https://www.viagogo.com/
---
