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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: paginated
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: MarketSDK Agentic Access
  operation_count: 85
  slug: marketsdk-agentic-access
  summary_line: 85 operations · 46 acting
api_count: 1
apis:
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Buyers API from MarketSDK — 2 operation(s) for buyers.
  name: MarketSDK Buyers API
  phrasing_intents:
  - id: createBuyer
    intent: Create a buyer
    question: How do I add a new buyer to my marketplace?
  - id: listBuyers
    intent: List buyers
    question: Who are the buyers on my marketplace?
  - id: getBuyer
    intent: Retrieve a buyer
    question: What details are stored for a buyer?
  - id: updateBuyer
    intent: Update a buyer
    question: Can I change a buyer's display name?
  - id: eraseBuyer
    intent: Erase a buyer's personal data
    question: Can I delete a buyer's personal data?
  phrasing_ops: 5
  slug: marketsdk-buyers-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Categories API from MarketSDK — 3 operation(s) for categories.
  name: MarketSDK Categories API
  phrasing_intents:
  - id: createCategory
    intent: Create a category
    question: How do I add a new category to my marketplace?
  - id: listCategories
    intent: List marketplace categories
    question: What categories exist in my marketplace?
  - id: getCategory
    intent: Retrieve a category
    question: What are the details of one category?
  - id: updateCategory
    intent: Update a category
    question: How do I rename a category or change its parent?
  - id: getAttributeSchema
    intent: Get a category's attribute schema
    question: What attributes does a category expect for listings?
  - id: putAttributeSchema
    intent: Replace a category's attribute schema
    question: How do I change the attributes a category accepts?
  phrasing_ops: 6
  slug: marketsdk-categories-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Listings API from MarketSDK — 9 operation(s) for listings.
  name: MarketSDK Listings API
  phrasing_intents:
  - id: createListing
    intent: Create a draft listing
    question: How do I create a new listing as a draft?
  - id: listListings
    intent: List a seller's listings
    question: Which listings does a seller have on the marketplace?
  - id: createListings
    intent: Create up to 100 listings at once
    question: Can I create many listings in one request?
  - id: getListing
    intent: Retrieve a listing
    question: How do I fetch one listing by ID?
  - id: updateListing
    intent: Update a listing
    question: Can I change a listing's price or quantity?
  - id: publishListing
    intent: Publish a listing
    question: How do I make a draft listing live?
  - id: unpublishListing
    intent: Unpublish a listing
    question: Can I take a published listing back to draft?
  - id: removeListing
    intent: Take a listing down
    question: How do I take a listing down with a reason?
  phrasing_ops: 12
  slug: marketsdk-listings-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Marketplace API from MarketSDK — 1 operation(s) for marketplace.
  name: MarketSDK Marketplace API
  phrasing_intents:
  - id: getMarketplace
    intent: Get the marketplace settings
    question: Which marketplace does my API key belong to?
  phrasing_ops: 1
  slug: marketsdk-marketplace-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Moderation API from MarketSDK — 4 operation(s) for moderation.
  name: MarketSDK Moderation API
  phrasing_intents:
  - id: createFlag
    intent: Report a listing, seller or review
    question: How do I report a listing or review as inappropriate?
  - id: listFlags
    intent: List flags on listings, sellers or reviews
    question: Which listings, sellers or reviews have flags on them?
  - id: getFlag
    intent: Retrieve a flag
    question: What is the status of a specific flag?
  - id: getModerationQueue
    intent: View the moderation queue
    question: What is waiting to be moderated right now?
  - id: createModerationAction
    intent: Act on a flagged listing, seller or review
    question: How do I remove a flagged listing or review?
  - id: listModerationActions
    intent: List moderation actions
    question: Who has acted on flagged content and what did they do?
  phrasing_ops: 6
  slug: marketsdk-moderation-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Orders API from MarketSDK — 10 operation(s) for orders.
  name: MarketSDK Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place an order for a listing
    question: How do I buy an item from a seller on my marketplace?
  - id: listOrders
    intent: List orders
    question: What orders have been placed on my marketplace?
  - id: getOrder
    intent: Retrieve an order
    question: What are the details of one order?
  - id: listOrderEvents
    intent: List an order's transitions
    question: What has happened to an order over time?
  - id: claimOrder
    intent: Claim the deal is done
    question: How does a buyer or seller mark an order as claimed?
  - id: confirmOrder
    intent: Confirm a claim
    question: How does the other party confirm a claim?
  - id: backOutOfOrder
    intent: Back out of an order
    question: How do I back out of an order I committed to?
  - id: proposeCancel
    intent: Propose cancelling an order by agreement
    question: Can I suggest cancelling an order with the other party?
  phrasing_ops: 12
  slug: marketsdk-orders-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Payments API from MarketSDK — 5 operation(s) for payments.
  name: MarketSDK Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been processed in my account?
  - id: getPayment
    intent: Retrieve a payment
    question: What's the status of a specific payment?
  - id: updatePayment
    intent: Replace a payment's metadata
    question: Can I update the metadata on a payment?
  - id: retryPaymentRelease
    intent: Retry a failed seller share release
    question: My seller's share release failed, can I try again?
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been issued?
  - id: getRefund
    intent: Retrieve a refund
    question: What's the status of a refund?
  - id: updateRefund
    intent: Replace a refund's metadata
    question: Can I update the metadata on a refund?
  phrasing_ops: 8
  slug: marketsdk-payments-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Reputation API from MarketSDK — 2 operation(s) for reputation.
  name: MarketSDK Reputation API
  phrasing_intents:
  - id: listReputationEvents
    intent: List a buyer's or seller's reputation events
    question: What reputation events has a buyer or seller received?
  - id: voidReputationEvent
    intent: Void a reputation event
    question: How do I void a reputation event a customer received?
  phrasing_ops: 2
  slug: marketsdk-reputation-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Reviews API from MarketSDK — 2 operation(s) for reviews.
  name: MarketSDK Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List reviews about a buyer or seller
    question: What reviews have been left about a particular buyer?
  - id: getReview
    intent: Retrieve a review
    question: How do I read one review by its ID?
  phrasing_ops: 2
  slug: marketsdk-reviews-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Search API from MarketSDK — 1 operation(s) for search.
  name: MarketSDK Search API
  phrasing_intents:
  - id: searchListings
    intent: Search published listings
    question: How do I find published listings matching a keyword?
  phrasing_ops: 1
  slug: marketsdk-search-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Sellers API from MarketSDK — 5 operation(s) for sellers.
  name: MarketSDK Sellers API
  phrasing_intents:
  - id: createSeller
    intent: Create a seller
    question: How do I add a new seller to my marketplace?
  - id: listSellers
    intent: List sellers
    question: Which sellers are registered on my marketplace?
  - id: getSeller
    intent: Retrieve a seller
    question: What details are stored for a particular seller?
  - id: updateSeller
    intent: Update a seller
    question: Can I change a seller's display name?
  - id: eraseSeller
    intent: Erase a seller's personal data
    question: How do I remove a seller's name and external ID from my marketplace?
  - id: putStorefront
    intent: Create or replace a seller's storefront
    question: How do I set up a storefront for a seller?
  - id: createOnboardingLink
    intent: Create a Stripe onboarding link for a seller
    question: How does a new seller connect their Stripe account?
  - id: getSellerProfile
    intent: Get a seller's public profile
    question: What does a buyer see about a seller?
  phrasing_ops: 8
  slug: marketsdk-sellers-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Trust API from MarketSDK — 10 operation(s) for trust.
  name: MarketSDK Trust API
  phrasing_intents:
  - id: createVerification
    intent: Start a seller's identity verification
    question: How do I start a Stripe Identity session for a seller?
  - id: listVerifications
    intent: List identity verifications
    question: Which sellers have started identity verification?
  - id: getVerification
    intent: Retrieve an identity verification
    question: What is the status of a particular verification?
  - id: cancelVerification
    intent: Cancel a pending verification
    question: Can I cancel a verification a seller hasn't submitted yet?
  - id: listDisputes
    intent: List charge disputes
    question: What charge disputes are currently in a dispute stage?
  - id: getDispute
    intent: Retrieve a dispute
    question: What is the current stage of a dispute?
  - id: addDisputeEvidence
    intent: Submit evidence in a dispute
    question: How do I submit proof to a dispute?
  - id: listDisputeEvidence
    intent: List a dispute's evidence
    question: What evidence has been submitted for a dispute?
  phrasing_ops: 11
  slug: marketsdk-trust-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Webhooks API from MarketSDK — 8 operation(s) for webhooks.
  name: MarketSDK Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get notified when a payment succeeds or fails?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: getWebhookEndpoint
    intent: Retrieve a webhook endpoint
    question: What URL and events does a given webhook endpoint send to?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook endpoint posts to?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint and its deliveries
    question: How do I stop all deliveries to a webhook endpoint?
  - id: rotateWebhookSecret
    intent: Replace a webhook endpoint's signing secret
    question: How do I rotate the signing secret on a webhook endpoint?
  - id: listWebhookDeliveries
    intent: List recent webhook deliveries
    question: Which webhook deliveries failed recently?
  - id: getWebhookDelivery
    intent: Retrieve a webhook delivery
    question: What did my webhook endpoint receive in a specific delivery?
  phrasing_ops: 11
  slug: marketsdk-webhooks-api
artifact_total: 67
common:
- group: other
  href: https://artifacts.apis.io/marketsdk/capabilities/marketsdk-capability-edges.yml
  title: MarketSDK Business Capability Map
  type: CapabilityMap
  url: capabilities/marketsdk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marketsdk/agentic-access/marketsdk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketsdk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marketsdk/plans/marketsdk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketsdk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/rules/marketsdk-rules.yml
  title: ''
  type: Spectral
  url: rules/marketsdk-rules.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/json-ld/marketsdk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketsdk-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketsdk/vocabulary/marketsdk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketsdk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketsdk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/data-model/marketsdk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketsdk-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/conventions/marketsdk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketsdk-conventions.yml
- group: start
  href: https://artifacts.apis.io/marketsdk/sandbox/marketsdk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/marketsdk-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marketsdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/authentication/marketsdk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketsdk-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/lifecycle/marketsdk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketsdk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/errors/marketsdk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketsdk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/conformance/marketsdk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketsdk-conformance.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/hosts/marketsdk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketsdk-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/vendors/marketsdk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketsdk-vendors.yml
- group: build
  href: https://artifacts.apis.io/marketsdk/packages/marketsdk-packages.yml
  title: ''
  type: SDKs
  url: packages/marketsdk-packages.yml
- group: build
  href: https://artifacts.apis.io/marketsdk/packages/marketsdk-packages.yml
  title: ''
  type: Packages
  url: packages/marketsdk-packages.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketsdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketsdk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketsdk.com
- group: docs
  title: ''
  type: Documentation
  url: https://marketsdk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://marketsdk.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://marketsdk.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://marketsdk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://marketsdk.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketsdk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketsdk.com/privacy
- group: commercial
  href: https://artifacts.apis.io/marketsdk/terms/marketsdk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marketsdk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/privacy/marketsdk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketsdk-privacy-policy.yml
created: '2026-10-30'
description: MarketSDK is a headless API for high‑trust peer‑to‑peer marketplaces. It enables SaaS platforms to add a marketplace where users can sell templates, plugins, and extensions to each other without building payments, trust, or moderation infrastructure. Developers can start free in a sandbox, go live instantly, and retain 100 % of sales revenue.
finops:
- has_sources: true
  method: derived
  name: MarketSDK Finops
  primary_unit: subscription
  service_category: ''
  slug: marketsdk-finops
  template: false
image: https://marketsdk.com/opengraph-image?89c1a0a068026426
json_schemas:
- name: AttributeSchemaObject
  property_count: 1
  slug: marketsdk-attribute-schema-object
- name: BuyerList
  property_count: 4
  slug: marketsdk-buyer-list
- name: BuyerObject
  property_count: 9
  slug: marketsdk-buyer-object
- name: CategoryList
  property_count: 4
  slug: marketsdk-category-list
- name: CategoryObject
  property_count: 11
  slug: marketsdk-category-object
- name: CreateCategoryDto
  property_count: 7
  slug: marketsdk-create-category-dto
- name: CreateFlagDto
  property_count: 4
  slug: marketsdk-create-flag-dto
- name: CreateListingDto
  property_count: 9
  slug: marketsdk-create-listing-dto
- name: CreateModerationActionDto
  property_count: 4
  slug: marketsdk-create-moderation-action-dto
- name: CreatePartyDto
  property_count: 3
  slug: marketsdk-create-party-dto
- name: CreateWebhookEndpointDto
  property_count: 4
  slug: marketsdk-create-webhook-endpoint-dto
- name: DecideDisputeDto
  property_count: 4
  slug: marketsdk-decide-dispute-dto
- name: DisputeEvidenceList
  property_count: 4
  slug: marketsdk-dispute-evidence-list
- name: DisputeEvidenceObject
  property_count: 8
  slug: marketsdk-dispute-evidence-object
- name: DisputeObject
  property_count: 17
  slug: marketsdk-dispute-object
- name: EventObject
  property_count: 7
  slug: marketsdk-event-object
- name: FlagList
  property_count: 4
  slug: marketsdk-flag-list
- name: FlagObject
  property_count: 12
  slug: marketsdk-flag-object
- name: ListingList
  property_count: 4
  slug: marketsdk-listing-list
- name: ListingObject
  property_count: 18
  slug: marketsdk-listing-object
- name: MarketplaceObject
  property_count: 15
  slug: marketsdk-marketplace-object
- name: MediaList
  property_count: 4
  slug: marketsdk-media-list
- name: MediaObject
  property_count: 10
  slug: marketsdk-media-object
- name: ModerationActionList
  property_count: 4
  slug: marketsdk-moderation-action-list
- name: ModerationActionObject
  property_count: 9
  slug: marketsdk-moderation-action-object
- name: OnboardingLinkDto
  property_count: 3
  slug: marketsdk-onboarding-link-dto
- name: OnboardingLinkObject
  property_count: 5
  slug: marketsdk-onboarding-link-object
- name: OrderObject
  property_count: 21
  slug: marketsdk-order-object
- name: PaymentObject
  property_count: 19
  slug: marketsdk-payment-object
- name: RefundObject
  property_count: 15
  slug: marketsdk-refund-object
- name: ReputationEventList
  property_count: 4
  slug: marketsdk-reputation-event-list
- name: ReputationEventObject
  property_count: 11
  slug: marketsdk-reputation-event-object
- name: ReviewList
  property_count: 4
  slug: marketsdk-review-list
- name: ReviewObject
  property_count: 11
  slug: marketsdk-review-object
- name: SellerList
  property_count: 4
  slug: marketsdk-seller-list
- name: SellerObject
  property_count: 14
  slug: marketsdk-seller-object
- name: SellerProfileObject
  property_count: 6
  slug: marketsdk-seller-profile-object
- name: StorefrontObject
  property_count: 6
  slug: marketsdk-storefront-object
- name: UpdateCategoryDto
  property_count: 5
  slug: marketsdk-update-category-dto
- name: UpdateListingDto
  property_count: 8
  slug: marketsdk-update-listing-dto
- name: UpdatePartyDto
  property_count: 2
  slug: marketsdk-update-party-dto
- name: UpdateWebhookEndpointDto
  property_count: 5
  slug: marketsdk-update-webhook-endpoint-dto
- name: VerificationList
  property_count: 4
  slug: marketsdk-verification-list
- name: VerificationObject
  property_count: 10
  slug: marketsdk-verification-object
- name: VoidDto
  property_count: 1
  slug: marketsdk-void-dto
jsonld:
- class_count: 101
  name: Marketsdk Context
  property_count: 211
  slug: marketsdk-context
layout: provider
modified: '2026-10-30'
name: MarketSDK
nav: Providers
network: true
overview: 'MarketSDK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Buyers API, Categories API, Listings API, and 10 more. Tagged areas include Marketplace, Software-as-a-Service, Payments, and Trust.


  The MarketSDK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketSDK''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, support, and 24 more developer resources.'
plans:
- name: MarketSDK Plans Pricing
  plan_count: 4
  slug: marketsdk-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: MarketSDK Rate Limits
  slug: marketsdk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: MarketSDK API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: marketsdk-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 19.5
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.63
  coverage:
    artifact_dirs: 39
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 74.6
    developer_ergonomics: 64.4
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/marketsdk/marketsdk-2026-11-03T135333.png
security:
- kind: authentication
  name: MarketSDK Authentication
  slug: marketsdk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarketSDK Domain Security
  slug: marketsdk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MarketSDK Vulnerability Disclosure
  slug: marketsdk-vulnerability-disclosure
  summary_line: no policy recorded
slug: marketsdk
tags:
- Marketplace
- Software-as-a-Service
- Payments
- Trust
website: https://marketsdk.com
---
