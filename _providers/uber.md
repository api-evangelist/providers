---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Uber Agentic Access
  operation_count: 57
  slug: uber-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 6
apis:
- description: The Uber Guest Rides API enables businesses to allow their users to request rides from Uber without requiring an Uber account. Uses OAuth 2.0 with the guest.rides scope for authentication.
  name: Uber Guest Rides API
  slug: uber-guest-rides
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Voucher code generation and distribution
  name: Uber Codes API
  phrasing_intents:
  - id: generateVoucherCodes
    intent: Generate codes for a voucher program
    question: How do I generate a batch of redemption codes for a voucher program?
  - id: listVoucherCodes
    intent: List codes for a voucher program
    question: What codes have been issued for a voucher program?
  - id: distributeVoucherCodes
    intent: Distribute voucher codes to recipients
    question: How do I send voucher codes to a list of recipients?
  phrasing_ops: 3
  slug: uber-codes-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Delivery creation and management
  name: Uber Deliveries API
  phrasing_intents:
  - id: createDelivery
    intent: Request a courier delivery
    question: How do I send an order out with a courier?
  - id: getDelivery
    intent: Check a delivery's status
    question: Has my delivery been picked up yet?
  - id: cancelDelivery
    intent: Cancel a delivery
    question: Can I cancel a delivery that's already on its way?
  - id: getDeliveryQuote
    intent: Get a price quote for a delivery
    question: How much will a delivery cost before I place it?
  phrasing_ops: 4
  slug: uber-deliveries-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Price and time estimates for rides
  name: Uber Estimates API
  phrasing_intents:
  - id: getPriceEstimates
    intent: Get price estimates for a trip
    question: How much will an Uber ride cost from my pickup to a destination?
  - id: getTimeEstimates
    intent: Get ETAs for rides
    question: How long will it take for an Uber to reach me?
  phrasing_ops: 2
  slug: uber-estimates-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Business location management
  name: Uber Locations API
  phrasing_intents:
  - id: listBusinessLocations
    intent: List my business pickup locations
    question: Which pickup locations do I have set up for my business?
  - id: createBusinessLocation
    intent: Add a business pickup location
    question: How do I add a new pickup location for my business?
  - id: getBusinessLocation
    intent: Get a business pickup location
    question: What address and phone number are on file for one pickup location?
  - id: deleteBusinessLocation
    intent: Remove a business pickup location
    question: How do I remove a pickup location I no longer use?
  phrasing_ops: 4
  slug: uber-locations-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Menu items, modifiers, and pricing
  name: Uber Menus API
  phrasing_intents:
  - id: getStoreMenu
    intent: Get a store's menu
    question: What items are on the menu for a store right now?
  - id: updateStoreMenu
    intent: Replace a store's menu
    question: How do I replace a store's menu with a new one?
  phrasing_ops: 2
  slug: uber-menus-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Organization and account management
  name: Uber Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List my organizations
    question: Which organizations are linked to my account?
  - id: getOrganization
    intent: Get an organization
    question: What are the details of one organization?
  phrasing_ops: 2
  slug: uber-organizations-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Driver partner profile and activity data
  name: Uber Partners API
  phrasing_intents:
  - id: getDriverProfile
    intent: Get my driver profile
    question: What profile details are available for a driver who authorized my app?
  - id: getDriverPayments
    intent: Get my driver payments
    question: How much has Uber paid me over my lifetime?
  - id: getDriverTrips
    intent: Get my trip history
    question: What trips have I completed as a driver?
  phrasing_ops: 3
  slug: uber-partners-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Saved rider locations
  name: Uber Places API
  phrasing_intents:
  - id: getPlace
    intent: Get a saved place
    question: Where is my saved home address?
  - id: updatePlace
    intent: Update a saved place
    question: How do I change the address saved as home?
  phrasing_ops: 2
  slug: uber-places-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Uber product types available at a location
  name: Uber Products API
  phrasing_intents:
  - id: listProducts
    intent: List ride products available at a location
    question: Which Uber products like UberX and UberXL are offered near me?
  - id: getProduct
    intent: Get details of one ride product
    question: What are the details of a specific Uber product, like its name and price multiplier?
  phrasing_ops: 2
  slug: uber-products-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Voucher program management
  name: Uber Programs API
  phrasing_intents:
  - id: createVoucherProgram
    intent: Create a voucher program
    question: How do I create a new voucher program for rides or meals?
  - id: listVoucherPrograms
    intent: List voucher programs
    question: Which voucher programs exist for my account?
  - id: searchVoucherPrograms
    intent: Search voucher programs
    question: How do I find voucher programs by name or status?
  - id: getVoucherProgram
    intent: Get a voucher program
    question: What are the details of one voucher program?
  - id: updateVoucherProgram
    intent: Update a voucher program
    question: Can I extend the end date of an existing voucher program?
  - id: cancelVoucherProgram
    intent: Cancel a voucher program
    question: How do I deactivate a voucher program I created?
  phrasing_ops: 6
  slug: uber-programs-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Voucher code redemption
  name: Uber Redemption API
  phrasing_intents:
  - id: redeemVoucherCode
    intent: Redeem a voucher code
    question: How does a rider redeem a promo code for a ride?
  phrasing_ops: 1
  slug: uber-redemption-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Delivery refund processing
  name: Uber Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Request a refund for a delivery order
    question: How do I get a refund for a customer's delivery order?
  phrasing_ops: 1
  slug: uber-refunds-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Analytics and performance metrics
  name: Uber Reporting API
  phrasing_intents:
  - id: generateReport
    intent: Generate performance reports for stores
    question: How do I get sales and performance reports for my stores?
  phrasing_ops: 1
  slug: uber-reporting-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Ride request management
  name: Uber Requests API
  phrasing_intents:
  - id: createRideEstimate
    intent: Get a fare estimate before booking a ride
    question: What will my ride cost from one address to another?
  - id: createRideRequest
    intent: Request a ride for a rider
    question: Can I book a ride for a user once I know the fare?
  - id: getRideRequest
    intent: Get the status of an ongoing ride
    question: Where is my rider's car right now?
  - id: updateRideRequest
    intent: Change a ride request's destination
    question: Can I change where a ride is going after booking?
  - id: cancelRideRequest
    intent: Cancel an ongoing ride request
    question: How do I cancel a ride request on behalf of a rider?
  - id: getRideMap
    intent: Get a map of an ongoing ride
    question: Can I show a map of the driver's route for a ride?
  - id: getRideReceipt
    intent: Get the receipt for a completed ride
    question: How do I get the receipt for a ride that has finished?
  phrasing_ops: 7
  slug: uber-requests-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Rider profile and history
  name: Uber Riders API
  phrasing_intents:
  - id: getRiderProfile
    intent: Get my Uber account profile
    question: What account details does Uber return for a rider who authorized my app?
  - id: applyPromotion
    intent: Apply a promotional code to my account
    question: How do I redeem a promo code on my Uber account?
  - id: getRideHistory
    intent: Get my ride history
    question: What rides has my Uber account taken over time?
  phrasing_ops: 3
  slug: uber-riders-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Store management and operational status
  name: Uber Stores API
  phrasing_intents:
  - id: listStores
    intent: List my Eats stores
    question: Which Eats stores do I have access to?
  - id: getStore
    intent: Get an Eats store
    question: What are the details of one of my stores?
  - id: updateStore
    intent: Update a store's name or contact
    question: Can I change the name or contact emails of a store?
  - id: updateStoreStatus
    intent: Open or close a store
    question: How do I make a store go online or offline?
  phrasing_ops: 4
  slug: uber-stores-api
- baseURL: https://api.uber.com/v1
  baseurl_source: contract
  description: Voucher program templates
  name: Uber Templates API
  phrasing_intents:
  - id: listVoucherTemplates
    intent: List voucher program templates
    question: What voucher program templates are available to create a program from?
  - id: createVoucherTemplate
    intent: Create a reusable voucher program template
    question: How do I create a reusable template for a voucher program?
  phrasing_ops: 2
  slug: uber-templates-api
- baseURL: https://api.uber.com/v1.2
  baseurl_source: declared
  description: Business trip receipts and invoices
  name: Uber Trips API
  phrasing_intents:
  - id: getTripInvoiceUrls
    intent: Get invoice URLs for a business trip
    question: Where can I get the invoice links for a business trip?
  - id: getTripReceipt
    intent: Get a business trip's receipt details
    question: What did a business trip cost and when did it happen?
  - id: getTripReceiptPdfUrl
    intent: Get a PDF download link for a trip receipt
    question: How do I download a business trip receipt as a PDF?
  phrasing_ops: 3
  slug: uber-trips-api
- baseURL: https://api.uber.com/v1
  baseurl_source: declared
  description: Eats order receipts
  name: Uber Orders API
  phrasing_intents:
  - id: getOrder
    intent: Get an Eats order
    question: What are the details of an Uber Eats order?
  - id: acceptOrder
    intent: Accept a pending Eats order
    question: How do I accept a pending Uber Eats order?
  - id: denyOrder
    intent: Deny a pending Eats order
    question: How do I deny a pending Uber Eats order?
  - id: cancelOrder
    intent: Cancel an accepted Eats order
    question: Can I cancel an Uber Eats order I already accepted?
  - id: getOrderReceipt
    intent: Get an Eats order receipt
    question: Can I get the receipt for an Uber Eats order?
  phrasing_ops: 5
  slug: uber-orders-api
artifact_total: 141
asyncapis:
- description: ''
  name: Uber Webhooks
  slug: uber-webhooks
collections:
- collection_type: postman
  name: Uber for Business Codes API
  slug: postman-uber-codes-api
- collection_type: postman
  name: Uber for Business Codes Deliveries API
  slug: postman-uber-deliveries-api
- collection_type: postman
  name: Uber for Business Codes Estimates API
  slug: postman-uber-estimates-api
- collection_type: postman
  name: Uber for Business Codes Locations API
  slug: postman-uber-locations-api
- collection_type: postman
  name: Uber for Business Codes Menus API
  slug: postman-uber-menus-api
- collection_type: postman
  name: Uber for Business Codes Orders API
  slug: postman-uber-orders-api
- collection_type: postman
  name: Uber for Business Codes Organizations API
  slug: postman-uber-organizations-api
- collection_type: postman
  name: Uber for Business Codes Partners API
  slug: postman-uber-partners-api
- collection_type: postman
  name: Uber for Business Codes Places API
  slug: postman-uber-places-api
- collection_type: postman
  name: Uber for Business Codes Products API
  slug: postman-uber-products-api
- collection_type: postman
  name: Uber for Business Codes Programs API
  slug: postman-uber-programs-api
- collection_type: postman
  name: Uber for Business Codes Redemption API
  slug: postman-uber-redemption-api
- collection_type: postman
  name: Uber for Business Codes Refunds API
  slug: postman-uber-refunds-api
- collection_type: postman
  name: Uber for Business Codes Reporting API
  slug: postman-uber-reporting-api
- collection_type: postman
  name: Uber for Business Codes Requests API
  slug: postman-uber-requests-api
- collection_type: postman
  name: Uber for Business Codes Riders API
  slug: postman-uber-riders-api
- collection_type: postman
  name: Uber for Business Codes Stores API
  slug: postman-uber-stores-api
- collection_type: postman
  name: Uber for Business Codes Templates API
  slug: postman-uber-templates-api
- collection_type: postman
  name: Uber for Business Codes Trips API
  slug: postman-uber-trips-api
- collection_type: open
  name: Uber for Business API
  slug: open-uber-businesses
- collection_type: open
  name: Uber for Business Codes API
  slug: open-uber-codes-api
- collection_type: open
  name: Uber for Business Codes Deliveries API
  slug: open-uber-deliveries-api
- collection_type: open
  name: Uber Direct API
  slug: open-uber-direct
- collection_type: open
  name: Uber Drivers API
  slug: open-uber-drivers
- collection_type: open
  name: Uber Eats API
  slug: open-uber-eats
- collection_type: open
  name: Uber for Business Codes Estimates API
  slug: open-uber-estimates-api
- collection_type: open
  name: Uber for Business Codes Locations API
  slug: open-uber-locations-api
- collection_type: open
  name: Uber for Business Codes Menus API
  slug: open-uber-menus-api
- collection_type: open
  name: Uber for Business Codes Orders API
  slug: open-uber-orders-api
- collection_type: open
  name: Uber for Business Codes Organizations API
  slug: open-uber-organizations-api
- collection_type: open
  name: Uber for Business Codes Partners API
  slug: open-uber-partners-api
- collection_type: open
  name: Uber for Business Codes Places API
  slug: open-uber-places-api
- collection_type: open
  name: Uber for Business Codes Products API
  slug: open-uber-products-api
- collection_type: open
  name: Uber for Business Codes Programs API
  slug: open-uber-programs-api
- collection_type: open
  name: Uber for Business Codes Redemption API
  slug: open-uber-redemption-api
- collection_type: open
  name: Uber for Business Codes Refunds API
  slug: open-uber-refunds-api
- collection_type: open
  name: Uber for Business Codes Reporting API
  slug: open-uber-reporting-api
- collection_type: open
  name: Uber for Business Codes Requests API
  slug: open-uber-requests-api
- collection_type: open
  name: Uber for Business Codes Riders API
  slug: open-uber-riders-api
- collection_type: open
  name: Uber Riders API
  slug: open-uber-riders
- collection_type: open
  name: Uber for Business Codes Stores API
  slug: open-uber-stores-api
- collection_type: open
  name: Uber for Business Codes Templates API
  slug: open-uber-templates-api
- collection_type: open
  name: Uber for Business Codes Trips API
  slug: open-uber-trips-api
- collection_type: open
  name: Uber Vouchers API
  slug: open-uber-vouchers
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uber.com/us/en/marketplace/pricing/
- group: operate
  href: https://artifacts.apis.io/uber/rate-limits/uber-oauth-token-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-oauth-token-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/uber/rate-limits/uber-drivers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-drivers-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/uber/rate-limits/uber-ads-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-ads-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/uber/rules/uber-rules.yml
  title: ''
  type: Spectral
  url: rules/uber-rules.yml
- group: design
  href: https://artifacts.apis.io/uber/rules/uber-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/uber-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/uber/json-ld/uber-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uber-context.jsonld
- group: design
  href: https://artifacts.apis.io/uber/vocabulary/uber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uber-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uber/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uber/asyncapi/uber-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uber-webhooks.yml
- group: design
  href: https://artifacts.apis.io/uber/data-model/uber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uber-data-model.yml
- group: operate
  href: https://artifacts.apis.io/uber/changelog/uber-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uber-changelog.yml
- group: design
  href: https://artifacts.apis.io/uber/conventions/uber-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uber-conventions.yml
- group: design
  href: https://artifacts.apis.io/uber/conventions/uber-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uber-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.uber.com/us/en/security/
- group: auth
  href: https://artifacts.apis.io/uber/security/uber-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uber-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uber/scopes/uber-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/uber-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.uber.com/docs/eats/versioning
- group: design
  href: https://artifacts.apis.io/uber/lifecycle/uber-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uber-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uber/errors/uber-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uber-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uber/conformance/uber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uber-conformance.yml
- group: other
  href: https://artifacts.apis.io/uber/overlays/uber-codes-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uber-codes-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/uber/well-known/uber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uber-well-known.yml
- group: other
  href: https://artifacts.apis.io/uber/hosts/uber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uber-hosts.yml
- group: build
  href: https://artifacts.apis.io/uber/integrations/uber-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/uber-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uber/vendors/uber-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uber-vendors.yml
- group: build
  href: https://artifacts.apis.io/uber/packages/uber-packages.yml
  title: ''
  type: Packages
  url: packages/uber-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.uber.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://auth.uber.com/login/logout
- group: other
  title: ''
  type: Leadership
  url: https://www.uber.com/us/en/about/leadership/
- group: company
  title: ''
  type: Website
  url: https://uber.com
- group: other
  href: https://artifacts.apis.io/uber/capabilities/uber-capability-edges.yml
  title: Uber Business Capability Map
  type: CapabilityMap
  url: capabilities/uber-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/uber/uber-direct-sdk/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/uber/.github/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/uber/uber-direct-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/uber/overview
- group: agent
  href: https://artifacts.apis.io/uber/agentic-access/uber-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uber-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uber/security/uber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uber-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uber/authentication/uber-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uber-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uber-com
- group: start
  title: ''
  type: Portal
  url: https://developer.uber.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uber.com/docs
- group: start
  title: ''
  type: Console
  url: https://developer.uber.com/dashboard
- group: start
  title: ''
  type: Signup
  url: https://developer.uber.com/dashboard
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.uber.com/docs/riders/getting-started/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://developer.uber.com/docs/riders/guides/authentication/introduction
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.uber.com/docs/riders/policies/license-and-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uber.com/legal/en/document/?name=privacy-notice
- group: company
  title: ''
  type: Blog
  url: https://www.uber.com/blog/engineering/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/uber/uber-direct-sdk
- group: design
  href: https://artifacts.apis.io/uber/json-structure/uber-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/uber-structure.json
- group: commercial
  href: https://artifacts.apis.io/uber/plans/uber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uber/rate-limits/uber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uber/finops/uber-finops.yml
  title: ''
  type: FinOps
  url: finops/uber-finops.yml
- group: other
  href: https://artifacts.apis.io/uber/privacy/uber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uber-privacy-policy.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uber.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.uber.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.uber.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uber/ADR
coverage:
  checked: '2026-12-11'
  detail: Uber's developer documentation pages return 404 or require JavaScript rendering which could not be performed, yielding no accessible spec.
  evidence:
  - status: 404
    url: https://api.uber.com/openapi.json
  - status: 404
    url: https://developer.uber.com
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-06'
description: Uber is a global technology platform offering transportation, food delivery, and logistics services. Its developer platform provides APIs for integrating ride requests, food ordering, on-demand delivery, voucher programs, and business travel management into third-party applications. APIs use OAuth 2.0 authentication with scope-based access controls and support both production and sandbox environments.
examples:
- key_count: 2
  name: Uber Direct Create Delivery Example
  slug: uber-direct-create-delivery-example
- key_count: 2
  name: Uber Eats Get Order Example
  slug: uber-eats-get-order-example
- key_count: 2
  name: Uber Riders Create Ride Request Example
  slug: uber-riders-create-ride-request-example
- key_count: 2
  name: Uber Riders List Products Example
  slug: uber-riders-list-products-example
features:
- description: All Uber developer APIs authenticate with OAuth 2.0 bearer tokens using scope-based access controls for both client-credentials (server-to-server) and authorization-code (on behalf of a user) flows.
  name: OAuth 2.0 Authorization
- description: Most APIs offer a sandbox for simulating rides, deliveries, and orders without dispatching real couriers or charging real payment methods.
  name: Sandbox Environment
- description: Uber Direct and Uber Eats publish real-time event webhooks for delivery status, courier updates, shopping progress, refunds, and order lifecycle changes.
  name: Webhooks
- description: Uber Direct exposes Uber's on-demand courier network so merchants can quote, create, track, and manage last-mile deliveries from their own storefronts.
  name: Courier Delivery Network
- description: Uber Eats Marketplace APIs let restaurants and POS partners synchronize stores, menus, and orders with the Uber Eats consumer marketplace in real time.
  name: Marketplace Integration
finops:
- has_sources: true
  method: generated
  name: Uber Finops
  primary_unit: ''
  service_category: Mobility / Logistics
  slug: uber-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uber.png
integrations:
- description: Uber Eats integrates with restaurant POS platforms for automated order injection and menu management.
  name: Point Of Sale Systems
- description: Uber Direct integrates with online ordering and e-commerce checkout flows to add same-day local delivery.
  name: E-Commerce And Ordering Platforms
- description: Uber for Business integrates with expense management and corporate travel platforms via receipts and invoices.
  name: Expense And Travel Management
json_schemas:
- name: Activities
  property_count: 4
  slug: uber-activities
- name: BusinessLocation
  property_count: 4
  slug: uber-businesslocation
- name: BusinessLocationRequest
  property_count: 4
  slug: uber-businesslocationrequest
- name: Uber Direct Delivery
  property_count: 11
  slug: uber-delivery
- name: DeliveryQuote
  property_count: 6
  slug: uber-deliveryquote
- name: DeliveryRequest
  property_count: 9
  slug: uber-deliveryrequest
- name: DriverProfile
  property_count: 8
  slug: uber-driverprofile
- name: DriverTrip
  property_count: 7
  slug: uber-drivertrip
- name: LoginReq
  property_count: 4
  slug: uber-login-req
- name: LoginResp
  property_count: 4
  slug: uber-login-resp
- name: Menu
  property_count: 1
  slug: uber-menu
- name: MenuCategory
  property_count: 3
  slug: uber-menucategory
- name: MenuItem
  property_count: 6
  slug: uber-menuitem
- name: Order
  property_count: 7
  slug: uber-order
- name: OrderReceipt
  property_count: 8
  slug: uber-orderreceipt
- name: Organization
  property_count: 3
  slug: uber-organization
- name: Payment
  property_count: 7
  slug: uber-payment
- name: PaymentsResponse
  property_count: 4
  slug: uber-paymentsresponse
- name: Place
  property_count: 1
  slug: uber-place
- name: PlaceUpdate
  property_count: 1
  slug: uber-placeupdate
- name: PriceEstimate
  property_count: 9
  slug: uber-priceestimate
- name: Product
  property_count: 5
  slug: uber-product
- name: Receipt
  property_count: 8
  slug: uber-receipt
- name: Refund
  property_count: 5
  slug: uber-refund
- name: RefundRequest
  property_count: 3
  slug: uber-refundrequest
- name: ReportRequest
  property_count: 3
  slug: uber-reportrequest
- name: Uber Ride Request
  property_count: 8
  slug: uber-ride-request
- name: RideDetails
  property_count: 6
  slug: uber-ridedetails
- name: RideEstimate
  property_count: 1
  slug: uber-rideestimate
- name: RideRequest
  property_count: 8
  slug: uber-riderequest
- name: RiderProfile
  property_count: 6
  slug: uber-riderprofile
- name: Store
  property_count: 5
  slug: uber-store
- name: StoreUpdate
  property_count: 2
  slug: uber-storeupdate
- name: TimeEstimate
  property_count: 3
  slug: uber-timeestimate
- name: TripReceipt
  property_count: 12
  slug: uber-tripreceipt
- name: TripsResponse
  property_count: 4
  slug: uber-tripsresponse
- name: VoucherCode
  property_count: 3
  slug: uber-vouchercode
- name: VoucherProgram
  property_count: 8
  slug: uber-voucherprogram
- name: VoucherProgramRequest
  property_count: 6
  slug: uber-voucherprogramrequest
- name: VoucherProgramUpdate
  property_count: 2
  slug: uber-voucherprogramupdate
- name: VoucherTemplate
  property_count: 4
  slug: uber-vouchertemplate
json_structures:
- name: Uber Riders Structure
  property_count: 0
  slug: uber-riders-structure
- name: Uber Structure
  property_count: 0
  slug: uber-structure
jsonld:
- class_count: 8
  name: Uber Context
  property_count: 30
  slug: uber-context
layout: provider
modified: '2026-09-16'
name: Uber
nav: Providers
network: true
overview: 'Uber publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Codes API, Deliveries API, Estimates API, and 17 more. Tagged areas include Ride Hailing, Taxis, Transportation, Food Delivery, and Delivery.


  The Uber catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Uber''s developer surface includes pricing, changelog, authentication, developer portal, documentation, developer console, signup flow, and 53 more developer resources.'
plans:
- name: Uber Plans Pricing
  plan_count: 1
  slug: uber-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 11
  name: Uber Ads Rate Limits
  slug: uber-ads-rate-limits
- limit_count: 1
  name: Uber Drivers Rate Limits
  slug: uber-drivers-rate-limits
- limit_count: 1
  name: Uber Oauth Token Rate Limits
  slug: uber-oauth-token-rate-limits
- limit_count: 1
  name: Uber Rate Limits
  slug: uber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Uber — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: uber-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Uber API Rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 9
  slug: uber-rules
scopes:
- name: Uber Scopes
  scope_count: 14
  slug: uber-scopes
  summary_line: 14 scopes · clientCredentials
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    - against: base
      contribution: -4.8
      facet: open_source
      score: 15.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.32
  coverage:
    artifact_dirs: 44
    catalog_earned: 83.0
    catalog_earned_first_party: 12.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 36.2
    contract_governance: 45.5
    contract_quality: 74.1
    developer_ergonomics: 74.9
    discoverability: 75.0
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 15.0
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uber/uber-2026-06-20T195925.png
security:
- kind: authentication
  name: Uber Authentication
  slug: uber-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Uber Domain Security
  slug: uber-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Uber Vulnerability Disclosure
  slug: uber-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: uber-direct-onboard-organization
  slug: uber-direct-onboard-organization
  url: https://artifacts.apis.io/uber/skills/uber-direct-onboard-organization.md
- name: uber-eats-fulfil-order
  slug: uber-eats-fulfil-order
  url: https://artifacts.apis.io/uber/skills/uber-eats-fulfil-order.md
- name: uber-request-a-ride
  slug: uber-request-a-ride
  url: https://artifacts.apis.io/uber/skills/uber-request-a-ride.md
slug: uber
tags:
- Ride Hailing
- Taxis
- Transportation
- Food Delivery
- Delivery
- Logistics
- Mobility
- Grocery Delivery
- On-Demand Delivery
- Last Mile Delivery
- Consumer App
- E-Commerce
- Marketplace
- Latin America
- Chile
- Mexico
- Uber
- Uber Eats
- Retail
use_cases:
- description: Restaurants and food brands use Uber Direct to dispatch couriers for delivery of orders placed on their own websites and apps, bypassing the Uber Eats marketplace fee structure.
  name: Restaurant Delivery Fulfillment
- description: POS and online-ordering platforms integrate Uber Eats APIs to keep store hours, menus, pricing, and order status in sync between their systems and the Uber Eats marketplace.
  name: Menu And Order Synchronization
- description: Enterprises use Uber for Business and Vouchers to provision rides and meals for employees and guests with centralized billing, expense reporting, and policy controls.
  name: Corporate Travel And Meals
- description: Healthcare, hospitality, and service businesses use Guest Rides to request trips on behalf of customers who do not have an Uber account.
  name: Guest Ride Provisioning
website: https://uber.com
---
