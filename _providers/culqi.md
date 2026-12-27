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
  band_gated_from: agent-native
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Culqi Agentic Access
  operation_count: 46
  slug: culqi-agentic-access
  summary_line: 46 operations · 25 acting
api_count: 1
apis:
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Cards saved against a customer for recurring or one-click charges.
  name: Culqi Cards API
  phrasing_intents:
  - id: createCard
    intent: Save a card to a customer
    question: How do I store a card token so I can charge the card later?
  - id: listCards
    intent: List stored cards
    question: Which cards have I stored for my customers?
  - id: getCard
    intent: Retrieve a saved card
    question: What card details are stored for a customer?
  - id: updateCard
    intent: Replace a saved card's token
    question: Can I swap the card token on a saved card?
  - id: deleteCard
    intent: Remove a saved card
    question: How do I remove a card from a customer's saved cards?
  phrasing_ops: 5
  slug: culqi-cards-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: One-time charges (cargos) against a token or saved card.
  name: Culqi Charges API
  phrasing_intents:
  - id: createCharge
    intent: Charge a card or Yape
    question: How do I charge a customer's card or Yape payment?
  - id: listCharges
    intent: List charges
    question: Which charges have been processed on my account?
  - id: getCharge
    intent: Retrieve a charge
    question: What are the details of a specific charge?
  - id: updateCharge
    intent: Update a charge's metadata
    question: Can I attach extra metadata to a charge?
  - id: captureCharge
    intent: Capture a pre-authorized charge
    question: How do I capture a charge that was authorized but not yet captured?
  phrasing_ops: 5
  slug: culqi-charges-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Stored customer (cliente) profiles.
  name: Culqi Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: listCustomers
    intent: List customers
    question: How do I see all my customers?
  - id: getCustomer
    intent: Retrieve a customer
    question: How do I look up a customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's address or phone number?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my store?
  phrasing_ops: 5
  slug: culqi-customers-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Webhook event objects representing account activity.
  name: Culqi Events API
  phrasing_intents:
  - id: listEvents
    intent: List account events
    question: Which events like charge creation or order status changes have been delivered to my webhooks?
  - id: getEvent
    intent: Retrieve a webhook event
    question: What happened in a specific event that was delivered to my webhook?
  phrasing_ops: 2
  slug: culqi-events-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Card BIN / IIN metadata lookup.
  name: Culqi Iins API
  phrasing_intents:
  - id: getIin
    intent: Look up card IIN metadata
    question: Which card brand, type and country does a BIN belong to?
  phrasing_ops: 1
  slug: culqi-iins-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Payment orders for PagoEfectivo (CIP) and bank-transfer / cash-agent flows.
  name: Culqi Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a payment order
    question: How do I create an order for a customer to pay later by bank transfer?
  - id: listOrders
    intent: List payment orders
    question: Which payment orders have I created?
  - id: getOrder
    intent: Retrieve a payment order
    question: What are the details of one of my payment orders?
  - id: updateOrder
    intent: Update an order's metadata
    question: Can I attach extra metadata to an order?
  - id: deleteOrder
    intent: Delete a payment order
    question: How do I cancel a payment order before it is paid?
  - id: confirmOrder
    intent: Confirm an order and generate its payment instrument
    question: How do I generate a PagoEfectivo CIP for an order?
  phrasing_ops: 6
  slug: culqi-orders-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Recurring-billing plan definitions.
  name: Culqi Plans API
  phrasing_intents:
  - id: createPlan
    intent: Create a billing plan
    question: How do I set up a monthly subscription plan?
  - id: listPlans
    intent: List billing plans
    question: Which billing plans have I defined?
  - id: getPlan
    intent: Retrieve a billing plan
    question: What interval and amount does a plan charge?
  - id: updatePlan
    intent: Update a billing plan
    question: Can I change the amount or interval of an existing plan?
  - id: deletePlan
    intent: Delete a billing plan
    question: How do I remove a billing plan?
  phrasing_ops: 5
  slug: culqi-plans-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Full or partial refunds (devoluciones) of a charge.
  name: Culqi Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a charge
    question: How do I refund part of a customer's charge?
  - id: listRefunds
    intent: List refunds
    question: Which refunds have I issued?
  - id: getRefund
    intent: Get a refund
    question: What is the status of a refund I issued?
  - id: updateRefund
    intent: Update a refund's metadata
    question: Can I add notes to a refund after issuing it?
  phrasing_ops: 4
  slug: culqi-refunds-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Subscriptions linking a saved card to a plan.
  name: Culqi Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe a card to a plan
    question: How do I charge a customer's saved card on a recurring plan?
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active on my account?
  - id: getSubscription
    intent: Retrieve a subscription
    question: What are the details of one subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change metadata on an existing subscription?
  - id: deleteSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 5
  slug: culqi-subscriptions-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Client-side tokenization of card and Yape credentials on the secure host.
  name: Culqi Tokens API
  phrasing_intents:
  - id: createToken
    intent: Tokenize a card
    question: How do I turn a card number into a token for charging?
  - id: listTokens
    intent: List stored tokens
    question: Which card and Yape tokens have I stored?
  - id: createYapeToken
    intent: Tokenize a Yape payment
    question: Can I tokenize a Yape approval code for a charge?
  - id: getToken
    intent: Retrieve a token
    question: What card or Yape token is this?
  - id: updateToken
    intent: Update a token's metadata
    question: Can I attach metadata to an existing token?
  phrasing_ops: 5
  slug: culqi-tokens-api
- baseURL: https://secure.culqi.com/v2
  baseurl_source: declared
  description: Settlement transfers (abonos) paid out to the merchant.
  name: Culqi Transfers API
  phrasing_intents:
  - id: listTransfers
    intent: List settlement transfers
    question: Which settlement transfers have been paid out to my bank account?
  - id: getTransfer
    intent: Retrieve a settlement transfer
    question: What are the details of one settlement transfer?
  phrasing_ops: 2
  slug: culqi-transfers-api
- baseURL: https://api.culqi.com/v2
  baseurl_source: declared
  description: 3-D Secure charge confirmation on the secure host.
  name: Culqi 3 DS API
  phrasing_intents:
  - id: confirmCharge
    intent: Confirm a 3D Secure charge
    question: How do I confirm a cardholder's 3D Secure authentication?
  phrasing_ops: 1
  slug: culqi-3-ds-api
artifact_total: 87
asyncapis:
- description: ''
  name: Culqi Events Webhooks
  slug: culqi-events-webhooks
collections:
- collection_type: postman
  name: Culqi API v2 3DS API
  slug: postman-culqi-3ds-api
- collection_type: postman
  name: Culqi API v2 3DS Cards API
  slug: postman-culqi-cards-api
- collection_type: postman
  name: Culqi API v2 3DS Charges API
  slug: postman-culqi-charges-api
- collection_type: postman
  name: Culqi API v2 3DS Customers API
  slug: postman-culqi-customers-api
- collection_type: postman
  name: Culqi API v2 3DS Events API
  slug: postman-culqi-events-api
- collection_type: postman
  name: Culqi API v2 3DS Iins API
  slug: postman-culqi-iins-api
- collection_type: postman
  name: Culqi API v2 3DS Orders API
  slug: postman-culqi-orders-api
- collection_type: postman
  name: Culqi API v2 3DS Plans API
  slug: postman-culqi-plans-api
- collection_type: postman
  name: Culqi API v2 3DS Refunds API
  slug: postman-culqi-refunds-api
- collection_type: postman
  name: Culqi API v2 3DS Subscriptions API
  slug: postman-culqi-subscriptions-api
- collection_type: postman
  name: Culqi API v2 3DS Tokens API
  slug: postman-culqi-tokens-api
- collection_type: postman
  name: Culqi API v2 3DS Transfers API
  slug: postman-culqi-transfers-api
- collection_type: open
  name: Culqi API v2 3DS API
  slug: open-culqi-3ds-api
- collection_type: open
  name: Culqi API v2 3DS Cards API
  slug: open-culqi-cards-api
- collection_type: open
  name: Culqi API v2 3DS Charges API
  slug: open-culqi-charges-api
- collection_type: open
  name: Culqi API v2 3DS Customers API
  slug: open-culqi-customers-api
- collection_type: open
  name: Culqi API v2 3DS Events API
  slug: open-culqi-events-api
- collection_type: open
  name: Culqi API v2 3DS Iins API
  slug: open-culqi-iins-api
- collection_type: open
  name: Culqi API v2 3DS Orders API
  slug: open-culqi-orders-api
- collection_type: open
  name: Culqi API v2 3DS Plans API
  slug: open-culqi-plans-api
- collection_type: open
  name: Culqi API v2 3DS Refunds API
  slug: open-culqi-refunds-api
- collection_type: open
  name: Culqi API v2 3DS Subscriptions API
  slug: open-culqi-subscriptions-api
- collection_type: open
  name: Culqi API v2 3DS Tokens API
  slug: open-culqi-tokens-api
- collection_type: open
  name: Culqi API v2 3DS Transfers API
  slug: open-culqi-transfers-api
common:
- group: design
  href: https://artifacts.apis.io/culqi/rules/culqi-rules.yml
  title: ''
  type: Spectral
  url: rules/culqi-rules.yml
- group: design
  href: https://artifacts.apis.io/culqi/json-ld/culqi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/culqi-context.jsonld
- group: design
  href: https://artifacts.apis.io/culqi/vocabulary/culqi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/culqi-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/culqi/hosts/culqi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/culqi-hosts.yml
- group: build
  href: https://artifacts.apis.io/culqi/integrations/culqi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/culqi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/culqi/vendors/culqi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/culqi-vendors.yml
- group: other
  href: https://artifacts.apis.io/culqi/capabilities/culqi-capability-edges.yml
  title: Culqi Business Capability Map
  type: CapabilityMap
  url: capabilities/culqi-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/culqi/overview
- group: agent
  href: https://artifacts.apis.io/culqi/agentic-access/culqi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/culqi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/culqi/security/culqi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/culqi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/culqi/security/culqi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/culqi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/culqi/security/culqi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/culqi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/culqi/authentication/culqi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/culqi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/culqi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/culqi
- group: company
  title: ''
  type: Website
  url: https://culqi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.culqi.com/
- group: commercial
  href: https://artifacts.apis.io/culqi/plans/culqi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/culqi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/culqi/rate-limits/culqi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/culqi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/culqi/finops/culqi-finops.yml
  title: ''
  type: FinOps
  url: finops/culqi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/team-culqi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.culqi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.culqi.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.culqi.com/es/documentacion/primeros-pasos/introduccion/
- group: operate
  title: ''
  type: Support
  url: https://culqi.com/centro-de-ayuda/
- group: commercial
  title: ''
  type: Pricing
  url: https://culqi.com/precios/
- group: start
  title: ''
  type: SignUp
  url: https://afiliate.culqi.com/
- group: start
  title: ''
  type: Login
  url: https://culqipanel.culqi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://culqi.com/terminos_y_condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://culqi.com/politicas-de-privacidad/
- group: build
  href: https://artifacts.apis.io/culqi/collections/culqi.postman_collection.json
  title: ''
  type: Postman
  url: collections/culqi.postman_collection.json
- group: build
  href: https://artifacts.apis.io/culqi/packages/culqi-packages.yml
  title: ''
  type: Packages
  url: packages/culqi-packages.yml
- group: build
  href: https://artifacts.apis.io/culqi/packages/culqi-packages.yml
  title: ''
  type: SDKs
  url: packages/culqi-packages.yml
- group: start
  href: https://artifacts.apis.io/culqi/sandbox/culqi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/culqi-sandbox.yml
- group: build
  href: https://artifacts.apis.io/culqi/errors/culqi-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/culqi-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/culqi/errors/culqi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/culqi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/culqi/asyncapi/culqi-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/culqi-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/culqi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/culqi/mcp/culqi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/culqi-mcp.yml
- group: other
  href: https://artifacts.apis.io/culqi/overlays/culqi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/culqi-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/culqi/conventions/culqi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/culqi-conventions.yml
- group: design
  href: https://artifacts.apis.io/culqi/data-model/culqi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/culqi-data-model.yml
- group: design
  href: https://artifacts.apis.io/culqi/conformance/culqi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/culqi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/culqi/security/culqi-trust-center.yml
  title: ''
  type: Compliance
  url: security/culqi-trust-center.yml
- group: design
  href: https://artifacts.apis.io/culqi/lifecycle/culqi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/culqi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/culqi/lifecycle/culqi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/culqi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/culqi/components/culqi-components.yml
  title: ''
  type: Components
  url: components/culqi-components.yml
- group: auth
  href: https://artifacts.apis.io/culqi/security/culqi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/culqi-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/culqi/terms/culqi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/culqi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/culqi/privacy/culqi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/culqi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/culqi/eligibility/culqi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/culqi-eligibility.yml
created: '2026-07-17'
description: Culqi is a Peruvian online payments platform and a Grupo Credicorp / Krealo company. Its REST API v2 lets businesses accept card, Yape, PagoEfectivo, mobile wallet and Cuotealo (installment) payments in PEN and USD, with card data tokenized client-side against a PCI-scoped secure host and all money movement, subscriptions and webhooks driven from a server-side secret key.
finops:
- has_sources: true
  method: derived
  name: Culqi Finops
  primary_unit: transacción
  service_category: ''
  slug: culqi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/culqi.png
json_schemas:
- name: CardList
  property_count: 3
  slug: culqi-card-list
- name: Card
  property_count: 6
  slug: culqi-card
- name: ChargeList
  property_count: 3
  slug: culqi-charge-list
- name: Charge
  property_count: 12
  slug: culqi-charge
- name: ConfirmOrderRequest
  property_count: 1
  slug: culqi-confirm-order-request
- name: ConfirmRequest
  property_count: 2
  slug: culqi-confirm-request
- name: CreateCardRequest
  property_count: 4
  slug: culqi-create-card-request
- name: CreateChargeRequest
  property_count: 9
  slug: culqi-create-charge-request
- name: CreateCustomerRequest
  property_count: 8
  slug: culqi-create-customer-request
- name: CreateOrderRequest
  property_count: 8
  slug: culqi-create-order-request
- name: CreatePlanRequest
  property_count: 7
  slug: culqi-create-plan-request
- name: CreateRefundRequest
  property_count: 4
  slug: culqi-create-refund-request
- name: CreateSubscriptionRequest
  property_count: 4
  slug: culqi-create-subscription-request
- name: CreateTokenRequest
  property_count: 6
  slug: culqi-create-token-request
- name: CreateYapeTokenRequest
  property_count: 4
  slug: culqi-create-yape-token-request
- name: CustomerList
  property_count: 3
  slug: culqi-customer-list
- name: Customer
  property_count: 8
  slug: culqi-customer
- name: Deleted
  property_count: 3
  slug: culqi-deleted
- name: EventList
  property_count: 3
  slug: culqi-event-list
- name: Event
  property_count: 5
  slug: culqi-event
- name: Iin
  property_count: 7
  slug: culqi-iin
- name: MetadataUpdate
  property_count: 1
  slug: culqi-metadata-update
- name: OrderList
  property_count: 3
  slug: culqi-order-list
- name: Order
  property_count: 10
  slug: culqi-order
- name: PlanList
  property_count: 3
  slug: culqi-plan-list
- name: Plan
  property_count: 9
  slug: culqi-plan
- name: RefundList
  property_count: 3
  slug: culqi-refund-list
- name: Refund
  property_count: 7
  slug: culqi-refund
- name: SubscriptionList
  property_count: 3
  slug: culqi-subscription-list
- name: Subscription
  property_count: 8
  slug: culqi-subscription
- name: TokenList
  property_count: 3
  slug: culqi-token-list
- name: Token
  property_count: 11
  slug: culqi-token
- name: TransferList
  property_count: 3
  slug: culqi-transfer-list
- name: Transfer
  property_count: 6
  slug: culqi-transfer
- name: UpdateCardRequest
  property_count: 2
  slug: culqi-update-card-request
jsonld:
- class_count: 28
  name: Culqi Context
  property_count: 68
  slug: culqi-context
layout: provider
modified: '2026-07-17'
name: Culqi
nav: Providers
network: true
overview: 'Culqi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cards API, Charges API, Customers API, and 9 more. Tagged areas include Payments, Payment Gateway, Fintech, Peru, and Latin America.


  The Culqi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Culqi''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, support, pricing, and 44 more developer resources.'
plans:
- name: Culqi Plans Pricing
  plan_count: 11
  slug: culqi-plans-pricing
- name: Culqi Price Estimates
  plan_count: 0
  slug: culqi-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Culqi Rate Limits
  slug: culqi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Culqi API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: culqi-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.91
  coverage:
    artifact_dirs: 46
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 44.7
    discoverability: 66.1
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/culqi/culqi-2026-07-25T210916.png
security:
- kind: authentication
  name: Culqi Authentication
  slug: culqi-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Culqi Domain Security
  slug: culqi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Culqi Vulnerability Disclosure
  slug: culqi-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Culqi Trust Center
  slug: culqi-trust-center
  summary_line: PCI DSS Level 1
skill_count: 4
skills:
- name: create-and-confirm-a-pagoefectivo-order
  slug: culqi-pagoefectivo-order
  url: https://artifacts.apis.io/culqi/skills/culqi-pagoefectivo-order.md
- name: refund-a-charge
  slug: culqi-refund-a-charge
  url: https://artifacts.apis.io/culqi/skills/culqi-refund-a-charge.md
- name: save-a-card-to-a-customer-and-subscribe-to-a-plan
  slug: culqi-save-card-and-subscribe
  url: https://artifacts.apis.io/culqi/skills/culqi-save-card-and-subscribe.md
- name: tokenize-a-card-and-create-a-charge
  slug: culqi-tokenize-and-charge
  url: https://artifacts.apis.io/culqi/skills/culqi-tokenize-and-charge.md
slug: culqi
tags:
- Payments
- Payment Gateway
- Fintech
- Peru
- Latin America
- Cards
- Yape
website: https://culqi.com/
---
