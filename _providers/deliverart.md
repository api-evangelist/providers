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
    event_surface_described: false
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 3
  name: Deliverart Agentic Access
  operation_count: 130
  slug: deliverart-agentic-access
  summary_line: 130 operations · 93 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Addresses API from Deliverart — 3 operation(s) for addresses.
  name: Deliverart Addresses API
  phrasing_intents:
  - id: addressesDetail
    intent: Look up an address by ID
    question: Can I get the full details of an address when I only have its ID?
  - id: addressesCreateFromCoordinates
    intent: Create an address from coordinates
    question: Can I add a new address using latitude and longitude?
  - id: addressesCreateFromGooglePlaceId
    intent: Create a store address from a Google Place ID
    question: How do I add a new restaurant or shop location by its Google Place ID?
  phrasing_ops: 3
  slug: deliverart-addresses-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Companies API from Deliverart — 2 operation(s) for companies.
  name: Deliverart Companies API
  phrasing_intents:
  - id: companiesDetail
    intent: Get a company's details
    question: What are the details of a restaurant or delivery company in Deliverart?
  - id: companiesPosList
    intent: List a company's POS integrations
    question: Which point-of-sale systems is a company connected to?
  phrasing_ops: 2
  slug: deliverart-companies-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Customer addresses API from Deliverart — 5 operation(s) for customer addresses.
  name: Deliverart Customer addresses API
  phrasing_intents:
  - id: customerAddressesDetail
    intent: Get a customer's addresses
    question: What addresses are on file for a customer?
  - id: customerAddressesCreate
    intent: Add an address to a customer
    question: How do I add a new address to a customer?
  - id: customerAddressesUpdate
    intent: Update a customer address
    question: Can I edit an existing address on a customer?
  - id: customerAddressesSetAsDefault
    intent: Make an address the customer's default
    question: How do I make an address the customer's default?
  - id: customerAddressesDelete
    intent: Delete a customer address
    question: How do I remove an address from a customer?
  phrasing_ops: 5
  slug: deliverart-customer-addresses-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Customer business profiles API from Deliverart — 5 operation(s) for customer business profiles.
  name: Deliverart Customer business profiles API
  phrasing_intents:
  - id: customerBusinessProfilesDetail
    intent: Get a customer's business profile
    question: What details are stored on a customer's business profile?
  - id: customerBusinessProfilesCreate
    intent: Add a business profile to a customer
    question: How do I add a new business profile to a customer?
  - id: customerBusinessProfilesUpdate
    intent: Update a customer's business profile
    question: Can I edit the details of a customer's business profile?
  - id: customerBusinessProfilesSetAsDefault
    intent: Make a business profile the customer's default
    question: How do I make one business profile the default for a customer?
  - id: customerBusinessProfilesDelete
    intent: Delete a customer's business profile
    question: Can I delete a business profile from a customer?
  phrasing_ops: 5
  slug: deliverart-customer-business-profiles-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Customers API from Deliverart — 5 operation(s) for customers.
  name: Deliverart Customers API
  phrasing_intents:
  - id: customersDetail
    intent: Get a customer's profile
    question: What details are stored for a customer?
  - id: customersCreate
    intent: Add a customer to a point of sale
    question: How do I add a new customer to a POS?
  - id: customersUpdate
    intent: Update a customer
    question: Can I edit an existing customer's details?
  - id: customersDelete
    intent: Delete a customer
    question: Can I remove a customer from Deliverart?
  - id: customersOrderList
    intent: List a customer's orders
    question: Which orders has a customer placed?
  phrasing_ops: 5
  slug: deliverart-customers-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Deliveries API from Deliverart — 6 operation(s) for deliveries.
  name: Deliverart Deliveries API
  phrasing_intents:
  - id: deliveriesCreate
    intent: Create a delivery
    question: How do I create a new delivery order in Deliverart?
  - id: deliveriesDetail
    intent: Get a delivery's details
    question: What are the details of a specific delivery?
  - id: deliveriesTakeCharge
    intent: Take a delivery
    question: How do I claim a delivery as my own?
  - id: deliveriesStart
    intent: Start a delivery
    question: How do I mark a delivery as started?
  - id: deliveriesOrderDelivered
    intent: Mark an order as delivered
    question: How do I mark a customer's order as delivered?
  - id: deliveriesEnd
    intent: End a delivery
    question: How do I end a delivery once it's finished?
  phrasing_ops: 6
  slug: deliverart-deliveries-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Delivery fee API from Deliverart — 3 operation(s) for delivery fee.
  name: Deliverart Delivery fee API
  phrasing_intents:
  - id: deliveryFeeDetail
    intent: Get a delivery fee
    question: What is the delivery fee for a given area?
  - id: deliveryFeeCreate
    intent: Create a delivery fee
    question: How do I set a new delivery fee for an area?
  - id: deliveryFeeDelete
    intent: Delete a delivery fee
    question: How do I remove a delivery fee?
  phrasing_ops: 3
  slug: deliverart-delivery-fee-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Me API from Deliverart — 16 operation(s) for me.
  name: Deliverart Me API
  phrasing_intents:
  - id: meInfo
    intent: Get my Deliverart account details
    question: What account details does Deliverart show me?
  - id: meUpdate
    intent: Update my account details
    question: How do I change my name or other account details?
  - id: meUpdatePassword
    intent: Change my password
    question: How do I reset my account password?
  - id: meUpdateMobilePhoneNumber
    intent: Update my mobile phone number
    question: How do I change the phone number on my account?
  - id: meVerificationMobilePhoneNumberRequest2faCode
    intent: Request a 2FA code for my phone
    question: How do I get a 2FA code to verify my phone number?
  - id: meVerificationMobilePhoneNumberValidate2faCode
    intent: Verify a 2FA code for my phone
    question: How do I confirm the code I received on my phone?
  - id: meUpdateEmail
    intent: Update my email address
    question: How do I change the email on my account?
  - id: meVerificationEmailRequest2faCode
    intent: Request a 2FA code for my email
    question: How do I get a 2FA code to verify my email?
  phrasing_ops: 16
  slug: deliverart-me-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  conformant_ops: 0
  description: The Menu API from Deliverart — 35 operation(s) for menu.
  name: Deliverart Menu API
  phrasing_intents:
  - id: menuDetail
    intent: Get a menu
    question: What does a menu contain?
  - id: menuCreate
    intent: Create a menu
    question: How do I create a new menu?
  - id: menuUpdate
    intent: Update a menu
    question: Can I edit an existing menu?
  - id: menuCategories
    intent: List menu categories
    question: What categories are in my menu?
  - id: menuCategoriesDetail
    intent: Get a menu category
    question: What does a menu category contain?
  - id: menuCategoriesCreate
    intent: Create a menu category
    question: How do I add a category to my menu?
  - id: menuCategoriesUpdate
    intent: Update a menu category
    question: Can I edit an existing menu category?
  - id: menuCategoriesUpdateMetadata
    intent: Update a menu category's allergen metadata
    question: Can I change the allergen metadata on a menu category?
  phrasing_ops: 35
  slug: deliverart-menu-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Orders API from Deliverart — 17 operation(s) for orders.
  name: Deliverart Orders API
  phrasing_intents:
  - id: ordersDetail
    intent: Get an order's full details
    question: What does a delivered order contain, including its items and totals?
  - id: ordersDetailDelivery
    intent: Get a delivery order's delivery details
    question: Where is a delivery order being delivered to and who is the rider?
  - id: ordersDetailTakeAway
    intent: Get a takeaway order
    question: Can I see the details of a takeaway order?
  - id: ordersInit
    intent: Initialize an order from a POS
    question: How do I create a new order from my point-of-sale system?
  - id: ordersAbort
    intent: Abort an order
    question: How do I cancel an order that hasn't been paid yet?
  - id: ordersUpdateNote
    intent: Update an order's note
    question: Can I add a note to an order for the kitchen or rider?
  - id: ordersUpdatePayment
    intent: Update an order's payment
    question: Can I change the payment method on an order?
  - id: ordersUpdateCustomer
    intent: Update an order's customer
    question: Can I change the customer on an order?
  phrasing_ops: 17
  slug: deliverart-orders-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Password reset API from Deliverart — 3 operation(s) for password reset.
  name: Deliverart Password reset API
  phrasing_intents:
  - id: passwordResetRequestCode
    intent: Request a password reset code
    question: How do I start a password reset for my Deliverart account?
  - id: passwordResetCheckValidCode
    intent: Check a password reset code
    question: Is the code I received valid for a password reset?
  - id: passwordResetResetPassword
    intent: Set a new password
    question: How do I set a new password after receiving the reset code?
  phrasing_ops: 3
  slug: deliverart-password-reset-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Points of sale API from Deliverart — 10 operation(s) for points of sale.
  name: Deliverart Points of sale API
  phrasing_intents:
  - id: pointsOfSaleDetail
    intent: Get a point of sale's details
    question: What are the details of a specific point of sale?
  - id: pointsOfSaleCustomersList
    intent: List a point of sale's customers
    question: Who are the customers associated with a point of sale?
  - id: pointsOfSaleWorkshiftsList
    intent: List a point of sale's work shifts
    question: What work shifts are scheduled at a point of sale?
  - id: pointsOfSaleDeliveryFeesList
    intent: List a point of sale's delivery fees
    question: What delivery fees are set on a point of sale?
  - id: pointsOfSaleDeliveriesList
    intent: List deliveries for a point of sale
    question: Which deliveries have been handled by a point of sale?
  - id: pointsOfSaleCustomersFindByPhoneNumber
    intent: Find a point of sale customer by phone number
    question: How do I find a customer at a point of sale by their phone number?
  - id: pointsOfSaleInvitationAccept
    intent: Accept a point of sale invitation
    question: How do I accept an invitation to a point of sale?
  - id: pointsOfSaleInvitationReject
    intent: Reject a point of sale invitation
    question: How do I decline an invitation to a point of sale?
  phrasing_ops: 10
  slug: deliverart-points-of-sale-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Registration API from Deliverart — 3 operation(s) for registration.
  name: Deliverart Registration API
  phrasing_intents:
  - id: registrationRegisterCustomer
    intent: Register a new customer
    question: How do I register a new customer with Deliverart?
  - id: registrationRegisterCourier
    intent: Register a new courier
    question: How do I register a new delivery courier?
  - id: registrationActivate
    intent: Activate a registration
    question: How do I activate a customer or courier registration?
  phrasing_ops: 3
  slug: deliverart-registration-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Reservation API from Deliverart — 10 operation(s) for reservation.
  name: Deliverart Reservation API
  phrasing_intents:
  - id: reservationReserveDeliveryTime
    intent: Reserve a delivery time on a workshift
    question: How do I reserve a delivery time for a workshift?
  - id: reservationReserveTakeAwayTime
    intent: Reserve a take-away time on a workshift
    question: How do I reserve a take-away time on a workshift?
  - id: reservationDeliveryTimeDetailByOrder
    intent: Get a reserved delivery time for an order
    question: What delivery time is reserved for an order?
  - id: reservationDeliveryTimeDetailByIdentifier
    intent: Get a reserved delivery time by identifier
    question: Can I look up a reserved delivery time using its identifier?
  - id: reservationDeliveryTimeDeleteByOrder
    intent: Remove a reserved delivery time from an order
    question: How do I remove a reserved delivery time from an order?
  - id: reservationDeliveryTimeDeleteByIdentifier
    intent: Remove a reserved delivery time by identifier
    question: Can I remove a reserved delivery time using its identifier?
  - id: reservationTakeAwayTimeDetailByOrder
    intent: Get a reserved take-away time for an order
    question: What takeaway time is reserved for an order?
  - id: reservationTakeAwayTimeDetailByIdentifier
    intent: Get a reserved take-away time by identifier
    question: Can I look up a reserved take-away time using its identifier?
  phrasing_ops: 10
  slug: deliverart-reservation-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Take away API from Deliverart — 2 operation(s) for take away.
  name: Deliverart Take away API
  phrasing_intents:
  - id: takeAwayCreate
    intent: Create a take-away order
    question: How do I create a take-away order through Deliverart?
  - id: takeAwayDetail
    intent: Get a take-away order
    question: What are the details of a takeaway order?
  phrasing_ops: 2
  slug: deliverart-take-away-api
- baseURL: https://pubapi.deliverart.it
  baseurl_source: declared
  description: The Work Shifts API from Deliverart — 5 operation(s) for work shifts.
  name: Deliverart Work Shifts API
  phrasing_intents:
  - id: workshiftsDetail
    intent: Get a workshift's details
    question: What are the details of a specific workshift?
  - id: workshiftsDeliveryTimes
    intent: Get delivery times for an address in a shift
    question: When can deliveries be made to a particular address during a shift?
  - id: workshiftsTakeAwayTimes
    intent: Get take-away times for a shift
    question: What times can customers place take-away orders during a shift?
  - id: workshiftsInvitationAccept
    intent: Accept a workshift invitation
    question: How do I accept a shift invitation?
  - id: workshiftsInvitationReject
    intent: Reject a workshift invitation
    question: How do I turn down a shift invitation?
  phrasing_ops: 5
  slug: deliverart-work-shifts-api
artifact_total: 42
collections:
- collection_type: open
  name: Deliverart Addresses API
  slug: open-deliverart-addresses-api
- collection_type: open
  name: Deliverart Addresses Companies API
  slug: open-deliverart-companies-api
- collection_type: open
  name: Deliverart Addresses Customer addresses API
  slug: open-deliverart-customer-addresses-api
- collection_type: open
  name: Deliverart Addresses Customer business profiles API
  slug: open-deliverart-customer-business-profiles-api
- collection_type: open
  name: Deliverart Addresses Customers API
  slug: open-deliverart-customers-api
- collection_type: open
  name: Deliverart Addresses Deliveries API
  slug: open-deliverart-deliveries-api
- collection_type: open
  name: Deliverart Addresses Delivery fee API
  slug: open-deliverart-delivery-fee-api
- collection_type: open
  name: Deliverart Addresses Me API
  slug: open-deliverart-me-api
- collection_type: open
  name: Deliverart Addresses Menu API
  slug: open-deliverart-menu-api
- collection_type: open
  name: Deliverart Addresses Orders API
  slug: open-deliverart-orders-api
- collection_type: open
  name: Deliverart Addresses Password reset API
  slug: open-deliverart-password-reset-api
- collection_type: open
  name: Deliverart Addresses Points of sale API
  slug: open-deliverart-points-of-sale-api
- collection_type: open
  name: Deliverart Addresses Registration API
  slug: open-deliverart-registration-api
- collection_type: open
  name: Deliverart Addresses Reservation API
  slug: open-deliverart-reservation-api
- collection_type: open
  name: Deliverart Addresses Take away API
  slug: open-deliverart-take-away-api
- collection_type: open
  name: Deliverart Addresses Workshifts API
  slug: open-deliverart-workshifts-api
common:
- group: commercial
  href: https://artifacts.apis.io/deliverart/plans/deliverart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deliverart-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deliverart/capabilities/deliverart-capability-edges.yml
  title: Deliverart Business Capability Map
  type: CapabilityMap
  url: capabilities/deliverart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deliverart/mcp/deliverart-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/deliverart-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deliverart/authentication/deliverart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deliverart-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deliverart/scopes/deliverart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deliverart-scopes.yml
- group: design
  href: https://artifacts.apis.io/deliverart/conventions/deliverart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deliverart-conventions.yml
- group: design
  href: https://artifacts.apis.io/deliverart/errors/deliverart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deliverart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deliverart/lifecycle/deliverart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deliverart-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/deliverart/changelog/deliverart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deliverart-changelog.yml
- group: design
  href: https://artifacts.apis.io/deliverart/data-model/deliverart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deliverart-data-model.yml
- group: design
  href: https://artifacts.apis.io/deliverart/conformance/deliverart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deliverart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deliverart/agentic-access/deliverart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deliverart-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/deliverart/overlays/deliverart-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deliverart-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deliverart/llms/deliverart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deliverart-llms.txt
- group: build
  href: https://artifacts.apis.io/deliverart/packages/deliverart-packages.yml
  title: ''
  type: Packages
  url: packages/deliverart-packages.yml
- group: build
  href: https://artifacts.apis.io/deliverart/packages/deliverart-packages.yml
  title: ''
  type: SDKs
  url: packages/deliverart-packages.yml
- group: agent
  href: https://artifacts.apis.io/deliverart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/deliverart/security/deliverart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deliverart-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidoc.deliverart.it/
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.deliverart.it/
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.deliverart.it/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidoc.deliverart.it/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deliverart.it/prezzi/
- group: start
  title: ''
  type: SignUp
  url: https://www.deliverart.it/richiedi-la-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.deliverart.it/chi-siamo/contatti/
- group: company
  title: ''
  type: Blog
  url: https://www.deliverart.it/risorse/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/8283529
- group: company
  title: ''
  type: Website
  url: https://www.deliverart.it/
- group: other
  href: https://artifacts.apis.io/deliverart/privacy/deliverart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deliverart-privacy-policy.yml
created: '2026-07-17'
description: Deliverart is food-delivery management software for restaurants and delivery businesses, founded in Italy and backed by Techstars. It centralizes orders from Just Eat, Glovo, Deliveroo, a restaurant's own website and phone into a single interface; synchronizes menus across sales channels; and manages riders, delivery routing, take-away, the Delivery Order Display System (DODS) and live tracking. The public Deliverart API is an RPC-style HTTPS API (GET for reads, POST for writes) covering orders, menu, customers, points of sale, workshifts, deliveries and reservations, with API key and OAuth2 authentication. Deliverart also ships a modular first-party JavaScript SDK suite on npm.
finops:
- has_sources: true
  method: derived
  name: Deliverart Finops
  primary_unit: fino a 5 punti vendita
  service_category: ''
  slug: deliverart-finops
  template: false
image: https://www.deliverart.it/wp-content/uploads/2023/02/LinkedIn-Cover.jpg
layout: provider
modified: '2026-07-18'
name: Deliverart
nav: Providers
network: true
overview: 'Deliverart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Addresses API, Companies API, Customer addresses API, and 13 more. Tagged areas include Company, Food Delivery, Restaurant, Order Management, and Logistics.


  The Deliverart catalog on APIs.io includes 1 Spectral governance ruleset.


  Deliverart''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Deliverart Plans Pricing
  plan_count: 3
  slug: deliverart-plans-pricing
- name: Deliverart Price Estimates
  plan_count: 0
  slug: deliverart-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Deliverart API Rules
  rule_count: 70
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 2
  slug: deliverart-rules
scopes:
- name: Deliverart Scopes
  scope_count: 44
  slug: deliverart-scopes
  summary_line: 44 scopes · password
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.52
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deliverart/deliverart-2026-07-25T211654.png
security:
- kind: authentication
  name: Deliverart Authentication
  slug: deliverart-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Deliverart Domain Security
  slug: deliverart-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Create and fulfil a delivery order
  slug: deliverart-create-and-fulfil-order
  url: https://artifacts.apis.io/deliverart/skills/deliverart-create-and-fulfil-order.md
- name: Build and maintain a menu
  slug: deliverart-manage-menu
  url: https://artifacts.apis.io/deliverart/skills/deliverart-manage-menu.md
slug: deliverart
tags:
- Company
- Food Delivery
- Restaurant
- Order Management
- Logistics
- Delivery
- Menu Management
- Point-of-Sale
website: https://www.deliverart.it/
---
