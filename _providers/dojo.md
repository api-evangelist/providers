---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Dojo Agentic Access
  operation_count: 75
  slug: dojo-agentic-access
  summary_line: 75 operations · 45 acting
api_count: 5
apis:
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Areas API from Dojo — 1 operation(s) for areas.
  name: Dojo Areas API
  phrasing_intents:
  - id: v1-list-areas
    intent: List areas
    question: Which areas are being served?
  phrasing_ops: 1
  slug: dojo-areas-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Register your REST and WebSockets endpoints.
  name: Dojo Capabilities API
  phrasing_intents:
  - id: getEposIntegrations
    intent: List all EPOS integrations
    question: Which EPOS integrations are registered?
  - id: getEposIntegrationsRest
    intent: List REST EPOS integrations
    question: Which EPOS integrations use the REST protocol?
  - id: putEposIntegrationsRest
    intent: Register a REST EPOS integration
    question: How do I register a new EPOS integration that talks to my REST endpoint?
  - id: getEposIntegrationsWs
    intent: List WebSocket EPOS integrations
    question: Which EPOS integrations use WebSocket?
  - id: putEposIntegrationsWs
    intent: Register a WebSocket EPOS integration
    question: How do I register an EPOS integration that connects over WebSocket?
  - id: getEposIntegrationsDojo
    intent: List EPOS integrations for the Dojo platform
    question: Which EPOS integrations are available to the Dojo platform?
  phrasing_ops: 6
  slug: dojo-capabilities-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to capture the full payment amount or part of the amount. **Documentation**: [Captures](../../payments/manage-payments/capture)'
  name: Dojo Captures API
  phrasing_intents:
  - id: Captures_Create
    intent: Capture a payment intent
    question: How do I capture a payment intent that is still pending?
  phrasing_ops: 1
  slug: dojo-captures-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows to create and manage a customer of your business.
  name: Dojo Customers API
  phrasing_intents:
  - id: Customers_Create
    intent: Create a customer
    question: How do I add a new customer to Dojo?
  - id: Customers_Delete
    intent: Delete a customer
    question: How do I delete a customer?
  - id: Customers_Update
    intent: Update a customer's details
    question: How do I change a customer's email or phone number?
  - id: Customers_Get
    intent: Get a customer
    question: What are the details of one customer?
  - id: Customers_CreateCustomerSecret
    intent: Create a customer secret key
    question: How do I generate a short-lived secret key for a customer?
  - id: Customers_GetPaymentMethods
    intent: List a customer's payment methods
    question: Which payment methods are saved for a customer?
  - id: Customers_DeletePaymentMethod
    intent: Remove a customer's payment method
    question: How do I remove a saved card from a customer?
  - id: Customers_Search
    intent: List all customers
    question: How do I list every customer in the system?
  phrasing_ops: 8
  slug: dojo-customers-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Events API from Dojo — 1 operation(s) for events.
  name: Dojo Events API
  phrasing_intents:
  - id: postEposEvents
    intent: Submit an ePOS event
    question: How do I send an order update from my tills to Dojo?
  phrasing_ops: 1
  slug: dojo-events-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Flows API from Dojo — 2 operation(s) for flows.
  name: Dojo Flows API
  phrasing_intents:
  - id: getFlows
    intent: List the flows available for testing
    question: Which test flows are available to run?
  - id: postFlows
    intent: Create a test flow
    question: How do I add a new flow for testing?
  - id: getFlowsByFlowId
    intent: Get a test flow by ID
    question: What does a specific test flow contain?
  phrasing_ops: 3
  slug: dojo-flows-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Orders API from Dojo — 7 operation(s) for orders.
  name: Dojo Orders API
  phrasing_intents:
  - id: v1-post-orders
    intent: Create an order on the EPOS
    question: How do I create a new order on the EPOS from my POS?
  - id: v1-get-orders-orderId
    intent: Get an EPOS order
    question: What items and totals are on a specific EPOS order?
  - id: v1-delete-orders-orderId
    intent: Cancel an EPOS order
    question: How do I cancel an order on the EPOS?
  - id: postV1OrdersSearch
    intent: Search EPOS orders
    question: Which orders on the EPOS are still payable?
  - id: v1-post-order-lock
    intent: Lock an EPOS order
    question: How do I lock an EPOS order so no one else edits it?
  - id: v1-delete-order-lock
    intent: Unlock an EPOS order
    question: How do I release the lock on an EPOS order?
  - id: v1-put-extend-order-lock
    intent: Extend an EPOS order lock
    question: Can I extend the expiry of an EPOS order lock?
  - id: v1-get-orders-bill
    intent: Get a printable bill for an order
    question: Can I print a bill for an EPOS order?
  phrasing_ops: 9
  slug: dojo-orders-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Parties API from Dojo — 3 operation(s) for parties.
  name: Dojo Parties API
  phrasing_intents:
  - id: v1-post-parties
    intent: Create a party
    question: How do I record a new party sitting at a table?
  - id: v1-get-parties-partyId
    intent: Get a party
    question: What tables is a party currently sat at?
  - id: v1-put-parties-partyId
    intent: Update a party
    question: How do I move a party to a different table?
  - id: v1-delete-parties-partyId
    intent: Delete a party
    question: How do I remove a party that never arrived?
  - id: v1-search-parties
    intent: Search parties
    question: Which parties are still seated at a table?
  phrasing_ops: 5
  slug: dojo-parties-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to take and manage payments. **Documentation**: [Payment intents](../../payments/manage-payments/payment-intent)'
  name: Dojo Payment intents API
  phrasing_intents:
  - id: PaymentIntents_CreatePaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent to collect a set amount from a customer?
  - id: PaymentIntents_Get
    intent: Retrieve a payment intent
    question: What are the details of a payment intent I created?
  - id: PaymentIntents_Delete
    intent: Cancel a payment intent
    question: How do I cancel a payment intent that hasn't been charged yet?
  - id: PaymentIntents_ChargePaymentIntent
    intent: Charge a card later
    question: How do I charge a card after creating a payment intent?
  - id: PaymentIntents_RefreshClientSessionSecret
    intent: Refresh a payment intent's client secret
    question: My payment intent's client session secret was used — how do I get a new one?
  - id: PaymentIntents_Search
    intent: Search payment intents
    question: Which payment intents were created between two dates?
  - id: PaymentIntents_SetTipsAmount
    intent: Change the tip amount on a payment intent
    question: How do I increase the tip amount on a payment intent?
  - id: PaymentIntents_SetCustomAmount
    intent: Change a payment intent's amount
    question: How do I change the amount a payment intent collects?
  phrasing_ops: 9
  slug: dojo-payment-intents-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to create a refund for a captured payment. **Documentation**: [Refunds](/payments/manage-payments/cancelling-payments/refund)'
  name: Dojo Refunds API
  phrasing_intents:
  - id: Refunds_Create
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: PaymentIntents_GetRefundById
    intent: Look up a refund
    question: What are the details of a refund I already issued?
  phrasing_ops: 2
  slug: dojo-refunds-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Reservations API from Dojo — 3 operation(s) for reservations.
  name: Dojo Reservations API
  phrasing_intents:
  - id: v1-post-reservations
    intent: Create a reservation
    question: How do I book a table for a party through the EPOS?
  - id: v1-get-reservations-reservationId
    intent: Get a reservation
    question: What are the details of a specific reservation?
  - id: v1-put-reservations-reservationId
    intent: Update a reservation
    question: How do I change the time or tables of an existing reservation?
  - id: v1-delete-reservations-reservationId
    intent: Delete a reservation
    question: How do I cancel a reservation?
  - id: v1-search-reservations
    intent: Search reservations
    question: Which reservations are booked at a particular table?
  phrasing_ops: 5
  slug: dojo-reservations-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to create a reversal for payments. **Documentation**: [Reversal](../../payments/manage-payments/cancelling-payments/reversal)'
  name: Dojo Reversal API
  phrasing_intents:
  - id: Reversal_Create
    intent: Reverse a payment intent
    question: Can I reverse a payment intent that was already reversed?
  phrasing_ops: 1
  slug: dojo-reversal-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to setup a card for future payments. **Documentation**: [Setup intent](../payments/manage-payments/setup-intent)'
  name: Dojo Setup intents API
  phrasing_intents:
  - id: SetupIntents_Create
    intent: Create a card setup intent
    question: How do I let a customer save a card for future payments?
  - id: SetupIntents_GetById
    intent: Get a setup intent
    question: What is the status of a setup intent I created?
  - id: SetupIntents_Delete
    intent: Cancel a setup intent
    question: How do I cancel a setup intent that is no longer needed?
  - id: SetupIntents_GetPublicById
    intent: Get a setup intent without auth
    question: Can a public page fetch a setup intent without a session?
  - id: SetupIntents_RefreshPaymentIntentToken
    intent: Rotate a setup intent's client secret
    question: How do I rotate the client session secret of a setup intent?
  - id: SetupIntents_RefreshSetupIntentTokenPublic
    intent: Refresh a setup intent's client session secret
    question: How do I let a browser refresh a setup intent's session secret without logging in?
  phrasing_ops: 6
  slug: dojo-setup-intents-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: The Tables API from Dojo — 1 operation(s) for tables.
  name: Dojo Tables API
  phrasing_intents:
  - id: v1-search-tables
    intent: Search tables
    question: Which tables are free in an area?
  phrasing_ops: 1
  slug: dojo-tables-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to create a terminal secret value.
  name: Dojo Tap to Pay on iPhone API
  phrasing_intents:
  - id: CreateTerminalSecret
    intent: Create a Tap to Pay terminal secret
    question: How do I get a terminal secret to initialize the Tap to Pay on iPhone SDK?
  phrasing_ops: 1
  slug: dojo-tap-to-pay-on-iphone-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to manage sessions on the terminal.
  name: Dojo Terminal sessions API
  phrasing_intents:
  - id: TerminalSession_Create
    intent: Open a session on a terminal
    question: How do I start a new session on a terminal?
  - id: TerminalSession_Get
    intent: Get a terminal session
    question: What are the details of a terminal session?
  - id: TerminalSession_Cancel
    intent: Cancel a terminal session
    question: How do I cancel a terminal session?
  - id: TerminalSession_Signature
    intent: Respond to a terminal signature request
    question: How do I accept or reject a signature verification request?
  phrasing_ops: 4
  slug: dojo-terminal-sessions-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Allows you to manage payments on the terminal. **Documentation**: [Terminals](../payments/accept-payments/in-person-payments/pay-at-counter/terminals)'
  name: Dojo Terminals API
  phrasing_intents:
  - id: Terminals_ListTerminals
    intent: List terminals
    question: Which terminals are registered in my EPOS?
  - id: Terminals_GetTerminal
    intent: Get a terminal
    question: What are the details of one terminal?
  phrasing_ops: 2
  slug: dojo-terminals-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: Allows you to take and manage payments.
  name: Dojo Transactions API
  phrasing_intents:
  - id: Transactions_Search
    intent: List transactions between two dates
    question: How do I pull all transactions between two dates?
  phrasing_ops: 1
  slug: dojo-transactions-api
- baseURL: https://api.dojo.tech
  baseurl_source: declared
  description: 'Webhooks notify you when a specific event has occurred. **Documentation**: [Webhooks](../../development-resources/webhooks)'
  name: Dojo Webhooks API
  phrasing_intents:
  - id: Webhooks_GetAllWebhooks
    intent: List all webhook event types
    question: What events has Dojo fired to webhooks recently?
  - id: Webhooks_GetAlSubscriptions
    intent: List all webhook subscriptions
    question: Which webhook endpoints am I subscribed to?
  - id: Webhooks_Subscribe
    intent: Subscribe to webhook events
    question: How do I receive webhook events for certain events?
  - id: Webhooks_GetSecrets
    intent: List a webhook subscription's secrets
    question: What secrets are stored for a webhook subscription?
  - id: Webhooks_GenerateSecret
    intent: Generate a webhook secret
    question: How do I rotate the signing secret on a webhook subscription?
  - id: Webhooks_ActivateSecret
    intent: Activate a webhook secret
    question: How do I make a generated webhook secret active?
  - id: Webhooks_DeleteSecret
    intent: Delete a webhook secret
    question: How do I remove an old webhook secret?
  - id: Webhooks_SubscribeUpdate
    intent: Update a webhook subscription
    question: How do I change the URL of an existing webhook subscription?
  phrasing_ops: 9
  slug: dojo-webhooks-api
artifact_total: 33
asyncapis:
- description: 'The Async Websocket API to enable Dojo integrated products. Core modules: - Tables - Areas - Orders - Parties - Reservations API modules can generally be implemented independently, with a small number'
  name: EPOS Data API (WebSockets)
  slug: dojo-epos-data-asyncapi
collections:
- collection_type: open
  name: Dojo API
  slug: open-dojo-api
- collection_type: open
  name: EPOS Data API (REST)
  slug: open-dojo-epos-data-api
- collection_type: open
  name: EPOS Tester
  slug: open-dojo-epos-tester-tool-api
- collection_type: open
  name: Tap to Pay on iPhone
  slug: open-dojo-tap-to-pay-on-iphone-api
- collection_type: open
  name: Transaction API
  slug: open-dojo-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dojo/overview
- group: other
  href: https://artifacts.apis.io/dojo/capabilities/dojo-capability-edges.yml
  title: Dojo Business Capability Map
  type: CapabilityMap
  url: capabilities/dojo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dojo/agentic-access/dojo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dojo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dojo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dojo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dojo/authentication/dojo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dojo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://dojo.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dojo.tech
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dojo.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dojo.tech/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dojo.tech/get-started
- group: build
  title: ''
  type: Postman
  url: https://docs.dojo.tech/development-resources/postman
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dojo.tech/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dojo.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dojo-engineering
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dojo-tech
- group: build
  href: https://artifacts.apis.io/dojo/packages/dojo-packages.yml
  title: ''
  type: SDKs
  url: packages/dojo-packages.yml
- group: build
  href: https://artifacts.apis.io/dojo/packages/dojo-packages.yml
  title: ''
  type: Packages
  url: packages/dojo-packages.yml
- group: design
  href: https://artifacts.apis.io/dojo/conventions/dojo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dojo-conventions.yml
- group: design
  href: https://artifacts.apis.io/dojo/conventions/dojo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dojo-conventions.yml
- group: design
  href: https://artifacts.apis.io/dojo/errors/dojo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dojo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dojo/lifecycle/dojo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dojo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dojo/mcp/dojo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dojo-mcp.yml
- group: other
  href: https://artifacts.apis.io/dojo/overlays/dojo-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dojo-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dojo/conformance/dojo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dojo-conformance.yml
- group: start
  href: https://artifacts.apis.io/dojo/sandbox/dojo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dojo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dojo/data-model/dojo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dojo-data-model.yml
- group: design
  href: https://artifacts.apis.io/dojo/components/dojo-components.yml
  title: ''
  type: Components
  url: components/dojo-components.yml
- group: agent
  href: https://artifacts.apis.io/dojo/llms/dojo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dojo-llms.txt
- group: agent
  href: https://artifacts.apis.io/dojo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/dojo/asyncapi/dojo-epos-data-asyncapi.yml
  title: Dojo EPOS Data WebSocket API (AsyncAPI)
  type: AsyncAPI
  url: asyncapi/dojo-epos-data-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/dojo/security/dojo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dojo-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/dojo/changelog/dojo-changelog.yml
  title: Dojo API changelog (structured)
  type: ChangeLog
  url: changelog/dojo-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://dojo.tech/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.dojo.tech/hc/en-gb
- group: start
  title: ''
  type: SignUp
  url: https://developer.dojo.tech/signup
- group: start
  title: ''
  type: Login
  url: https://developer.dojo.tech/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.dojo.tech/development-resources/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dojo.tech/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://dojo.tech/pricing/
- group: commercial
  href: https://artifacts.apis.io/dojo/terms/dojo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dojo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dojo/eligibility/dojo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dojo-eligibility.yml
created: '2026-07-24'
description: Dojo is a United Kingdom payments company (Paymentsense trading as Dojo, headquartered in London) that provides card acquiring and payment processing for in-person, online, and omnichannel merchants. It combines Dojo card machines and terminals, a payment gateway, and merchant tooling (bookings, EPOS integrations, business banking-style accounts) into a single acquirer-processor stack aimed at UK small and mid-market businesses and hospitality. Dojo is genuinely API-native and publishes a public developer portal at docs.dojo.tech with a REST API for payment intents, customers, refunds, captures, terminals, and webhooks, alongside separate specs for transactions, EPOS data ingestion, and Tap to Pay on iPhone. Authentication is a secret API key sent in the Authorization header (sandbox sk_sandbox_ and production sk_prod_ prefixes), and the platform supports webhook event subscriptions. Positioned within the UK's dense card-acquiring and PSP cluster alongside players like Checkout.com
  and SumUp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Dojo
nav: Providers
network: true
overview: 'Dojo publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Areas API, Capabilities API, Captures API, and 16 more. Tagged areas include Payments, United Kingdom, Payment Gateway, Payment Processing, and Acquiring.


  The Dojo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dojo''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, sandbox, engineering blog, and 35 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Dojo API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 11
  slug: dojo-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.99
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 68.4
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dojo/dojo-2026-07-25T212236.png
security:
- kind: authentication
  name: Dojo Authentication
  slug: dojo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dojo Domain Security
  slug: dojo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dojo Vulnerability Disclosure
  slug: dojo-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: Create and charge a Dojo payment
  slug: dojo-create-and-charge-payment
  url: https://artifacts.apis.io/dojo/skills/dojo-create-and-charge-payment.md
- name: Refund a Dojo payment
  slug: dojo-refund-a-payment
  url: https://artifacts.apis.io/dojo/skills/dojo-refund-a-payment.md
- name: Subscribe to Dojo webhooks
  slug: dojo-subscribe-to-webhooks
  url: https://artifacts.apis.io/dojo/skills/dojo-subscribe-to-webhooks.md
slug: dojo
tags:
- Payments
- United Kingdom
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- In-Person Payments
- Point-of-Sale
- Webhook
- Real-Time
- Payment Terminals
website: https://dojo.tech/
---
