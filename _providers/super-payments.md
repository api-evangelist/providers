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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Super Payments Agentic Access
  operation_count: 31
  slug: super-payments-agentic-access
  summary_line: 31 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Checkout Session management
  name: Super Payments Checkout Sessions API
  phrasing_intents:
  - id: create-checkout-session
    intent: Start a checkout session
    question: How do I open a new checkout session for a payment initiator?
  - id: get-checkout-session
    intent: Retrieve a checkout session
    question: What's the current state of an existing checkout session?
  - id: proceed-payment-via-checkout-session
    intent: Take payment through a checkout session
    question: How do I actually charge the customer once a checkout session exists?
  - id: upsert-order-details
    intent: Set order details on a checkout session
    question: How do I add a shipping address to a checkout session before payment?
  phrasing_ops: 4
  slug: super-payments-checkout-sessions-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: The Customer API from Super Payments — 2 operation(s) for customer.
  name: Super Payments Customer API
  phrasing_intents:
  - id: create-customer
    intent: Create a customer
    question: How do I create a customer record with my own identifier?
  - id: list-customers
    intent: List customers
    question: How do I page through all the customers I've created?
  - id: get-customer
    intent: Retrieve a customer
    question: Can I look up one customer using the Super customer ID?
  - id: patch-customer
    intent: Update a customer's details
    question: How do I change a customer's email or phone number after creation?
  phrasing_ops: 4
  slug: super-payments-customer-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Manage payment links for one-time payments
  name: Super Payments Payment Links API
  phrasing_intents:
  - id: create-link
    intent: Create a payment link
    question: How do I make a shareable link to collect a payment?
  - id: list-links
    intent: List payment links
    question: How do I see all the payment links I've created?
  - id: delete-link
    intent: Delete a payment link
    question: How do I remove a payment link so it can't be used?
  - id: get-link
    intent: Retrieve a payment link
    question: Can I look up a single payment link by its id?
  - id: update-link
    intent: Update an existing payment link
    question: How do I change the amount on a payment link I already sent?
  phrasing_ops: 5
  slug: super-payments-payment-links-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: The Payment Methods API from Super Payments — 4 operation(s) for payment methods.
  name: Super Payments Payment Methods API
  phrasing_intents:
  - id: create-payment-method
    intent: Create a payment method for a customer
    question: How do I save a payment method so I can charge a customer off-session later?
  - id: list-payment-methods
    intent: List saved payment methods
    question: Which payment methods does a given customer have on file?
  - id: create-setup-intent
    intent: Start setup for a payment method
    question: How does a customer finish setting up a debit payment method?
  - id: get-payment-method
    intent: Retrieve a payment method and its status
    question: Is a customer's payment method fully set up and active yet?
  - id: list-setup-intents
    intent: List setup intents
    question: What setup intents exist across my payment methods?
  phrasing_ops: 5
  slug: super-payments-payment-methods-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Payment processing and management
  name: Super Payments API
  phrasing_intents:
  - id: create-payment-intent
    intent: Create an e-commerce payment intent
    question: How do I create a payment intent for an online order?
  - id: get-payment-transaction-2025-11-01
    intent: Check a payment transaction's status
    question: Has a specific payment gone through yet?
  - id: search-payment-transactions-2025-11-01
    intent: Search payment transactions
    question: Which payments failed between two dates?
  phrasing_ops: 3
  slug: super-payments-payments-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Refund management
  name: Super Payments Refunds API
  phrasing_intents:
  - id: create-payout-refund
    intent: Send a payout refund to a payment method
    question: Can I refund money straight to a saved payment method without a transaction?
  - id: create-refund
    intent: Refund a payment transaction
    question: How do I refund a customer for a payment they made?
  - id: get-refund-transaction-2025-11-01
    intent: Check a refund's status
    question: Has my refund been processed yet?
  - id: search-refund-transactions-2025-11-01
    intent: Search refund transactions
    question: Which refunds were issued against a particular payment?
  phrasing_ops: 4
  slug: super-payments-refunds-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Rewards configuration and calculation and management
  name: Super Payments Rewards API
  phrasing_intents:
  - id: generate-reward-calculation
    intent: Calculate rewards for a purchase amount
    question: How much reward would a customer earn on a given basket?
  - id: get-reward-configuration
    intent: View a brand's reward configuration
    question: What reward percentage and minimum spend is my brand set to?
  - id: upsert-brand-reward-configuration
    intent: Set a brand's reward configuration
    question: How do I change the reward percentage my brand offers?
  phrasing_ops: 3
  slug: super-payments-rewards-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: Settlement batches, details, and reconciliation
  name: Super Payments Settlements API
  phrasing_intents:
  - id: get-settlement-detail-2025-11-01
    intent: Retrieve a settlement and its payments
    question: Which payments were included in a particular settlement?
  - id: get-settlement-reconciliation-2025-11-01
    intent: Get reconciliation rows for a settlement
    question: How do I reconcile a settlement against my ledger?
  - id: list-settlements-2025-11-01
    intent: List settlement batches
    question: What settlements have been paid out to my merchant account?
  phrasing_ops: 3
  slug: super-payments-settlements-api
- baseURL: https://api.superpayments.com/2026-04-01
  baseurl_source: declared
  description: The Webhooks API from Super Payments — 0 operation(s) for webhooks.
  name: Super Payments Webhooks API
  slug: super-payments-webhooks-api
artifact_total: 77
asyncapis:
- description: Super Payments delivers real-time event notifications to merchant-configured endpoints. Webhooks are configured per Integration in the Business Portal. Every request carries a super-signature header (
  name: Super Payments Webhooks
  slug: super-payments-webhooks-asyncapi
collections:
- collection_type: postman
  name: Super Payments Checkout Sessions API
  slug: postman-super-payments-checkout-sessions-api
- collection_type: postman
  name: Super Payments Checkout Sessions Customer API
  slug: postman-super-payments-customer-api
- collection_type: postman
  name: Super Payments Checkout Sessions Payment Links API
  slug: postman-super-payments-payment-links-api
- collection_type: postman
  name: Super Payments Checkout Sessions Payment Methods API
  slug: postman-super-payments-payment-methods-api
- collection_type: postman
  name: Super Checkout Sessions Payments API
  slug: postman-super-payments-payments-api
- collection_type: postman
  name: Super Payments Checkout Sessions Refunds API
  slug: postman-super-payments-refunds-api
- collection_type: postman
  name: Super Payments Checkout Sessions Rewards API
  slug: postman-super-payments-rewards-api
- collection_type: postman
  name: Super Payments Checkout Sessions Settlements API
  slug: postman-super-payments-settlements-api
- collection_type: open
  name: Super Payments Checkout Sessions API
  slug: open-super-payments-checkout-sessions-api
- collection_type: open
  name: Super Payments Checkout Sessions Customer API
  slug: open-super-payments-customer-api
- collection_type: open
  name: Super Payments Checkout Sessions Payment Links API
  slug: open-super-payments-payment-links-api
- collection_type: open
  name: Super Payments Checkout Sessions Payment Methods API
  slug: open-super-payments-payment-methods-api
- collection_type: open
  name: Super Checkout Sessions Payments API
  slug: open-super-payments-payments-api
- collection_type: open
  name: Super Payments Checkout Sessions Refunds API
  slug: open-super-payments-refunds-api
- collection_type: open
  name: Super Payments Checkout Sessions Rewards API
  slug: open-super-payments-rewards-api
- collection_type: open
  name: Super Payments Checkout Sessions Settlements API
  slug: open-super-payments-settlements-api
common:
- group: agent
  href: https://artifacts.apis.io/super-payments/agentic-access/super-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/super-payments-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/super-payments/rules/super-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/super-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/super-payments/json-ld/super-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/super-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/super-payments/vocabulary/super-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/super-payments-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/super-payments/mcp/super-payments-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/super-payments-mcp.yml
- group: build
  href: https://artifacts.apis.io/super-payments/integrations/super-payments-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/super-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/super-payments/vendors/super-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/super-payments-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/super-payments/plans/super-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/super-payments-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/super-payments/capabilities/super-payments-capability-edges.yml
  title: Super Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/super-payments-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/super-payments/overlays/super-payments-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/super-payments-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/super-payments/overview
- group: auth
  href: https://artifacts.apis.io/super-payments/security/super-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superpayments.com/for-business
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superpayments.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superpayments.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.superpayments.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superpayments.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.superpayments.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.superpayments.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superpayments
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superpayments.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://business.superpayments.com
- group: start
  title: ''
  type: Login
  url: https://business.superpayments.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superpayments.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superpayments.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superpayments.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.superpayments.com/changelog
- group: operate
  href: https://artifacts.apis.io/super-payments/changelog/super-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/super-payments-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.superpayments.com/reference/upgrading
- group: design
  href: https://artifacts.apis.io/super-payments/lifecycle/super-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/super-payments-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/super-payments/authentication/super-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super-payments-authentication.yml
- group: design
  href: https://artifacts.apis.io/super-payments/asyncapi/super-payments-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/super-payments-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/super-payments/asyncapi/super-payments-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/super-payments-webhooks-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/super-payments/rate-limits/super-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/super-payments-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/super-payments/errors/super-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/super-payments-problem-types.yml
- group: build
  href: https://artifacts.apis.io/super-payments/errors/super-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/super-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/super-payments/conventions/super-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super-payments-conventions.yml
- group: start
  href: https://artifacts.apis.io/super-payments/sandbox/super-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/super-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/super-payments/components/super-payments-components.yml
  title: ''
  type: Components
  url: components/super-payments-components.yml
- group: design
  href: https://artifacts.apis.io/super-payments/data-model/super-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/super-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/super-payments/conformance/super-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super-payments-conformance.yml
- group: build
  href: https://artifacts.apis.io/super-payments/packages/super-payments-packages.yml
  title: ''
  type: Packages
  url: packages/super-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/super-payments/packages/super-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/super-payments-packages.yml
- group: agent
  href: https://artifacts.apis.io/super-payments/mcp/super-payments-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/super-payments-mcp.yml
- group: agent
  href: https://artifacts.apis.io/super-payments/llms/super-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-payments-llms.txt
- group: agent
  href: https://artifacts.apis.io/super-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/super-payments/deprecation/super-payments-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/super-payments-deprecation-policy.yml
created: '2026-07-17'
description: Super Payments is a UK payments provider offering free card and open-banking (pay-by-bank) payment processing for businesses, funded by a customer-acquisition and cash-rewards model rather than per-transaction fees. Its REST API lets merchants create payments and checkout sessions, issue refunds, manage customers and reusable payment methods, run settlements and reconciliation, create no-code payment links, and configure cash rewards. The API uses date-based URL versioning, static API-key authentication, RFC 9457 problem+json errors, cursor pagination, HMAC-signed webhooks, an embedded super-card web component and hosted payment page, and a React Native SDK. Backed by Accel and Union Square Ventures.
finops:
- has_sources: true
  method: derived
  name: Super Payments Finops
  primary_unit: payment processor fee
  service_category: ''
  slug: super-payments-finops
  template: false
image: https://framerusercontent.com/images/eAdDRGD6sLo1NlXEu8bPS71k.png
json_schemas:
- name: CreateCheckoutSessionRequestDto
  property_count: 2
  slug: super-payments-create-checkout-session-request-dto
- name: CreateCheckoutSessionResponseDto
  property_count: 2
  slug: super-payments-create-checkout-session-response-dto
- name: CreateCustomer20260401RequestDto
  property_count: 7
  slug: super-payments-create-customer20260401-request-dto
- name: CreateOffSessionPaymentIntentOutput
  property_count: 7
  slug: super-payments-create-off-session-payment-intent-output
- name: CreateOnSessionPaymentIntentOutput
  property_count: 7
  slug: super-payments-create-on-session-payment-intent-output
- name: CreatePaymentIntentInput
  property_count: 0
  slug: super-payments-create-payment-intent-input
- name: CreatePaymentMethodRequestDto
  property_count: 4
  slug: super-payments-create-payment-method-request-dto
- name: Customer20260401ResponseDto
  property_count: 11
  slug: super-payments-customer20260401-response-dto
- name: GenerateRewardCalculationInput
  property_count: 4
  slug: super-payments-generate-reward-calculation-input
- name: GenerateRewardCalculationOutputDto
  property_count: 3
  slug: super-payments-generate-reward-calculation-output-dto
- name: GetPaymentTransactionOutput
  property_count: 9
  slug: super-payments-get-payment-transaction-output
- name: GetPaymentsListOutput
  property_count: 4
  slug: super-payments-get-payments-list-output
- name: GetRefundTransactionOutput
  property_count: 6
  slug: super-payments-get-refund-transaction-output
- name: GetRefundsListOutput
  property_count: 4
  slug: super-payments-get-refunds-list-output
- name: InitiatePayoutRefundInputDto
  property_count: 4
  slug: super-payments-initiate-payout-refund-input-dto
- name: InitiatePayoutRefundOutputDto
  property_count: 2
  slug: super-payments-initiate-payout-refund-output-dto
- name: InitiateRefundInputDto
  property_count: 5
  slug: super-payments-initiate-refund-input-dto
- name: InitiateRefundOutputDto
  property_count: 3
  slug: super-payments-initiate-refund-output-dto
- name: LinkInputDto
  property_count: 12
  slug: super-payments-link-input-dto
- name: LinkResponseDto
  property_count: 18
  slug: super-payments-link-response-dto
- name: PaginatedCustomer20260401ListResponse
  property_count: 3
  slug: super-payments-paginated-customer20260401-list-response
- name: PaginatedLinksOutput
  property_count: 3
  slug: super-payments-paginated-links-output
- name: PaginatedPaymentMethodListOutput
  property_count: 3
  slug: super-payments-paginated-payment-method-list-output
- name: PaymentMethodResponseDto
  property_count: 8
  slug: super-payments-payment-method-response-dto
- name: ProceedPaymentViaCheckoutSessionRequestDto
  property_count: 11
  slug: super-payments-proceed-payment-via-checkout-session-request-dto
- name: ProceedPaymentViaCheckoutSessionResponseDto
  property_count: 6
  slug: super-payments-proceed-payment-via-checkout-session-response-dto
- name: PutRewardConfigurationInputBody
  property_count: 3
  slug: super-payments-put-reward-configuration-input-body
- name: RewardConfigurationOutputDto
  property_count: 3
  slug: super-payments-reward-configuration-output-dto
- name: SettlementDetailResponse
  property_count: 9
  slug: super-payments-settlement-detail-response
- name: SettlementListResponse
  property_count: 4
  slug: super-payments-settlement-list-response
- name: SettlementReconciliationResponse
  property_count: 4
  slug: super-payments-settlement-reconciliation-response
- name: SetupIntentSessionInputDto
  property_count: 1
  slug: super-payments-setup-intent-session-input-dto
- name: SetupIntentSessionListOutputDto
  property_count: 1
  slug: super-payments-setup-intent-session-list-output-dto
- name: SetupIntentSessionOutputDto
  property_count: 3
  slug: super-payments-setup-intent-session-output-dto
- name: UpdateCustomer20260401RequestDto
  property_count: 5
  slug: super-payments-update-customer20260401-request-dto
- name: UpsertOrderDetailsRequestDto
  property_count: 3
  slug: super-payments-upsert-order-details-request-dto
- name: UpsertOrderDetailsResponseDto
  property_count: 4
  slug: super-payments-upsert-order-details-response-dto
jsonld:
- class_count: 86
  name: Super Payments Context
  property_count: 161
  slug: super-payments-context
layout: provider
mcp_servers:
- description: No official hosted/remote MCP server was found for Super Payments (no mcp.superpayments.com, no @superpayments MCP package in npm, not in the MCP registry). This is a CANDIDATE tool surface derived on
  name: Super Payments MCP Server
  slug: super-payments
modified: '2026-09-16'
name: Super Payments
nav: Providers
network: true
overview: 'Super Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Checkout Sessions API, Customer API, Payment Links API, and 6 more. Tagged areas include Company, Payments, Open Banking, Cash Rewards, and Checkout.


  The Super Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Super Payments'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Super Payments Plans Pricing
  plan_count: 11
  slug: super-payments-plans-pricing
- name: Super Payments Price Estimates
  plan_count: 0
  slug: super-payments-price-estimates
random_paper: 5
rate_limits:
- limit_count: 2
  name: Super Payments Rate Limits
  slug: super-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Super Payments API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: super-payments-rules
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.37
  coverage:
    artifact_dirs: 42
    catalog_earned: 85.0
    catalog_earned_first_party: 20.0
    catalog_gap: 30.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 33.3
    contract_quality: 78.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 68.4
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/super-payments/super-payments-2026-08-17T082158.png
security:
- kind: authentication
  name: Super Payments Authentication
  slug: super-payments-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Super Payments Domain Security
  slug: super-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: accept-a-payment
  slug: super-payments-accept-a-payment
  url: https://artifacts.apis.io/super-payments/skills/super-payments-accept-a-payment.md
- name: reconcile-settlements
  slug: super-payments-reconcile-settlements
  url: https://artifacts.apis.io/super-payments/skills/super-payments-reconcile-settlements.md
- name: refund-a-payment
  slug: super-payments-refund-a-payment
  url: https://artifacts.apis.io/super-payments/skills/super-payments-refund-a-payment.md
- name: save-and-charge-card
  slug: super-payments-save-and-charge-card
  url: https://artifacts.apis.io/super-payments/skills/super-payments-save-and-charge-card.md
slug: super-payments
tags:
- Company
- Payments
- Open Banking
- Cash Rewards
- Checkout
- Fintech
- United Kingdom
- Pay by Bank
website: https://www.superpayments.com/for-business
---
