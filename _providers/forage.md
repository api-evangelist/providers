---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Forage Agentic Access
  operation_count: 43
  slug: forage-agentic-access
  summary_line: 43 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: REST API to tokenize EBT cards, run PIN-secured balance inquiries, and create, capture, void, and refund EBT SNAP, EBT Cash, and HSA/FSA payments and orders for online and in-store checkout.
  name: Forage EBT SNAP Payments API
  phrasing_intents:
  - id: PATCHUpdateAnOrderPayment
    intent: Update a payment within an order
    question: Can I change the amount of a payment attached to an order?
  - id: CreateAPayment(customCheckout)
    intent: Create a payment
    question: How do I charge an EBT SNAP card from my server?
  - id: GetPaymentDetailsByMerchantId.
    intent: Find payments by my own order ID
    question: How do I find payments using my store's order number?
  - id: GetPaymentDetails
    intent: Retrieve a payment
    question: Has a payment been captured yet?
  - id: UpdateAPayment
    intent: Update a standalone payment
    question: Can I change a payment's amount before it is captured?
  - id: AuthorizeAPayment
    intent: Authorize an HSA/FSA payment
    question: How do I place an authorization hold on an HSA/FSA card?
  - id: CancelAPayment(customCheckout)
    intent: Cancel a payment before capture
    question: How do I stop a payment from being captured?
  - id: VoidAPayment(customCheckout)
    intent: Void a POS or HSA/FSA payment
    question: Can I void a captured POS terminal payment?
  phrasing_ops: 8
  slug: forage-ebt-snap-payments-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Bearer Tokens API from Forage — 4 operation(s) for bearer tokens.
  name: Forage Bearer Tokens API
  phrasing_intents:
  - id: forage_oauth:forage_session_token
    intent: Create a short-lived session token
    question: How do I get a token that's safe to use in my client-side checkout?
  - id: forage_oauth:forage_bulk_revoke_token
    intent: Revoke many authentication tokens at once
    question: Can I revoke a batch of my API tokens in one call?
  - id: forage_oauth:forage_revoke_token
    intent: Revoke a single authentication token
    question: How do I invalidate one specific token?
  - id: forage_oauth:forage_token
    intent: Create a long-lived server authentication token
    question: How do I get a bearer token for server-side Forage requests?
  phrasing_ops: 4
  slug: forage-bearer-tokens-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Card Details API from Forage — 1 operation(s) for card details.
  name: Forage Card Details API
  phrasing_intents:
  - id: RetrieveStateCardDetails
    intent: Get EBT card BINs and PAN lengths by state
    question: Which EBT card BINs does each US state issue?
  phrasing_ops: 1
  slug: forage-card-details-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Custom Sessions API from Forage — 3 operation(s) for custom sessions.
  name: Forage Custom Sessions API
  phrasing_intents:
  - id: CreateBalanceSession
    intent: Start a custom EBT balance check session
    question: How do I let a shopper check their EBT balance in a hosted UI?
  - id: ViewBalanceSession
    intent: Retrieve a balance check session
    question: What state is a balance check session in?
  - id: CreateCaptureSession
    intent: Start a custom payment capture session
    question: How do I launch the hosted payment capture UI?
  phrasing_ops: 3
  slug: forage-custom-sessions-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Deferred Capture API from Forage — 1 operation(s) for deferred capture.
  name: Forage Deferred Capture API
  phrasing_intents:
  - id: CaptureAPayment-DeferredCapture
    intent: Capture a deferred EBT or HSA/FSA payment
    question: How do I capture an HSA/FSA payment from my server?
  phrasing_ops: 1
  slug: forage-deferred-capture-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Fully Hosted Sessions API from Forage — 1 operation(s) for fully hosted sessions.
  name: Forage Fully Hosted Sessions API
  phrasing_intents:
  - id: CreateSession
    intent: Start a fully hosted checkout session
    question: How do I send a shopper to a fully hosted EBT checkout?
  phrasing_ops: 1
  slug: forage-fully-hosted-sessions-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Order Payments API from Forage — 3 operation(s) for order payments.
  name: Forage Order Payments API
  phrasing_intents:
  - id: GetAllPayments
    intent: List the payments on an order
    question: What payments are attached to an order?
  - id: GetAPayment
    intent: Get one payment on an order
    question: What is the status of a specific payment within an order?
  - id: CancelAPayment
    intent: Cancel a payment on an order
    question: How do I cancel one payment that belongs to an order?
  phrasing_ops: 3
  slug: forage-order-payments-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Order Refunds API from Forage — 4 operation(s) for order refunds.
  name: Forage Order Refunds API
  phrasing_intents:
  - id: RefundOrder
    intent: Refund an entire order
    question: How do I refund a whole order in one step?
  - id: CreateRefundsByProduct
    intent: Refund specific products in an order
    question: Can I refund only certain items from an order?
  - id: CreateARefund
    intent: Refund an amount of one payment in an order
    question: Can I refund part of an order against a specific payment?
  - id: GetAllOrderRefunds
    intent: List refunds on an order
    question: What refunds have been issued against an order?
  - id: GetAnOrderRefund
    intent: Get one refund on an order
    question: Did a specific order refund succeed?
  phrasing_ops: 5
  slug: forage-order-refunds-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Orders API from Forage — 2 operation(s) for orders.
  name: Forage Orders API
  phrasing_intents:
  - id: GetOrder
    intent: Retrieve an order
    question: What is the current status of an order?
  - id: UpdateOrder
    intent: Update an order
    question: Can I change an order's product list before checkout?
  - id: CancelOrder
    intent: Cancel a draft order
    question: Which orders can be canceled?
  phrasing_ops: 3
  slug: forage-orders-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Payment Methods API from Forage — 2 operation(s) for payment methods.
  name: Forage Payment Methods API
  phrasing_intents:
  - id: CreatePaymentMethod
    intent: Save a customer's payment method
    question: How do I store a shopper's EBT card for reuse?
  - id: GetPaymentMethod
    intent: Retrieve a payment method
    question: What card details are stored on a payment method?
  - id: UpdateAPaymentMethod
    intent: Update a payment method
    question: Can I attach a customer ID to an existing payment method?
  - id: DeletePaymentMethod
    intent: Delete a payment method
    question: How do I remove a customer's saved card?
  phrasing_ops: 4
  slug: forage-payment-methods-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Payment Refunds API from Forage — 3 operation(s) for payment refunds.
  name: Forage Payment Refunds API
  phrasing_intents:
  - id: CreateARefund(customCheckout)
    intent: Refund a payment
    question: How do I refund an EBT payment?
  - id: GetAllPaymentRefunds
    intent: List refunds on a payment
    question: What refunds exist for a single payment?
  - id: GetAPaymentRefund
    intent: Get one refund on a payment
    question: Has a specific payment refund completed?
  - id: VoidARefund
    intent: Void a POS terminal refund
    question: Can I reverse a refund made at a POS terminal?
  phrasing_ops: 4
  slug: forage-payment-refunds-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Reports API from Forage — 4 operation(s) for reports.
  name: Forage Reports API
  phrasing_intents:
  - id: reporting:orders
    intent: Get an order report for a date range
    question: Which orders were placed between two dates?
  - id: reporting:payouts
    intent: Get a payout report for a date range
    question: When did Forage pay out funds to me?
  - id: reporting:transactions_by_payout
    intent: List the transactions in one payout
    question: Which transactions make up a specific payout?
  - id: reporting:transactions
    intent: Get a transaction log for a date range
    question: What transactions happened in a given date window?
  phrasing_ops: 4
  slug: forage-reports-api
- baseURL: https://api.joinforage.app
  baseurl_source: declared
  description: The Sandbox Testing API from Forage — 2 operation(s) for sandbox testing.
  name: Forage Sandbox Testing API
  slug: forage-sandbox-testing-api
artifact_total: 34
asyncapis:
- description: ''
  name: Forage Webhooks
  slug: forage-webhooks
common:
- group: other
  href: https://artifacts.apis.io/forage/capabilities/forage-capability-edges.yml
  title: Forage Business Capability Map
  type: CapabilityMap
  url: capabilities/forage-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/forage/plans/forage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forage-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/forage/agentic-access/forage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forage-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/forage/rules/forage-rules.yml
  title: ''
  type: Spectral
  url: rules/forage-rules.yml
- group: design
  href: https://artifacts.apis.io/forage/json-ld/forage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forage-context.jsonld
- group: design
  href: https://artifacts.apis.io/forage/vocabulary/forage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forage-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/forage/sandbox/forage-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/forage-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/forage/mcp/forage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/forage-mcp.yml
- group: other
  href: https://artifacts.apis.io/forage/hosts/forage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forage-hosts.yml
- group: other
  href: https://artifacts.apis.io/forage/vendors/forage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forage-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.joinforage.com/app/support/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.joinforage.com/newsroom
- group: auth
  href: https://artifacts.apis.io/forage/scopes/forage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/forage-scopes.yml
- group: auth
  href: https://artifacts.apis.io/forage/security/forage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinforage.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.joinforage.app/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinforage.app/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.joinforage.app/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.joinforage.app/docs/setup
- group: operate
  title: ''
  type: Support
  url: https://www.joinforage.com/get-in-touch
- group: company
  title: ''
  type: Blog
  url: https://www.joinforage.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamforage
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinforage.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.joinforage.com/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinforage.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinforage.com/pages/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinforage.app
- group: operate
  href: https://artifacts.apis.io/forage/changelog/forage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/forage-changelog.yml
- group: operate
  href: https://artifacts.apis.io/forage/lifecycle/forage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/forage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forage/lifecycle/forage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forage-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/forage/authentication/forage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forage-authentication.yml
- group: design
  href: https://artifacts.apis.io/forage/conventions/forage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/forage-conventions.yml
- group: design
  href: https://artifacts.apis.io/forage/conventions/forage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forage-conventions.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.joinforage.app/reference/request-limits
- group: agent
  href: https://artifacts.apis.io/forage/mcp/forage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/forage/llms/forage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forage-llms.txt
- group: build
  href: https://artifacts.apis.io/forage/packages/forage-packages.yml
  title: ''
  type: Packages
  url: packages/forage-packages.yml
- group: build
  href: https://artifacts.apis.io/forage/packages/forage-packages.yml
  title: ''
  type: SDKs
  url: packages/forage-packages.yml
- group: design
  href: https://artifacts.apis.io/forage/components/forage-components.yml
  title: ''
  type: Components
  url: components/forage-components.yml
- group: design
  href: https://artifacts.apis.io/forage/asyncapi/forage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/forage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/forage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forage/errors/forage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forage-problem-types.yml
- group: build
  href: https://artifacts.apis.io/forage/errors/forage-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/forage-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/forage/data-model/forage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forage-data-model.yml
- group: design
  href: https://artifacts.apis.io/forage/conformance/forage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forage-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.joinforage.app/
- group: auth
  href: https://artifacts.apis.io/forage/security/forage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forage-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/forage/terms/forage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forage/privacy/forage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forage/compliance/forage-compliance.yml
  title: ''
  type: Attestations
  url: compliance/forage-compliance.yml
- group: other
  href: https://artifacts.apis.io/forage/eligibility/forage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forage/ai-preferences/forage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/forage/data-license/forage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forage-data-license.yml
created: '2026-07-17'
description: Forage is a mission-driven payments company and one of only three payment processors approved by the USDA Food and Nutrition Service (FNS) to accept SNAP EBT and EBT Cash online. Forage gives grocery retailers, marketplaces, and platforms the API, SDKs, and regulatory expertise to add government-benefit tender (SNAP, EBT Cash, and HSA/FSA) to online and in-store checkout. The Forage Payments API tokenizes EBT cards, runs PIN-secured balance inquiries, and creates, captures, voids, and refunds EBT payments and orders, backed by JavaScript, iOS, Android, and POS Terminal SDKs, webhooks for order/payment/refund events, and daily CSV reconciliation reports.
finops:
- has_sources: true
  method: derived
  name: Forage Finops
  primary_unit: processing fee per transaction
  service_category: ''
  slug: forage-finops
  template: false
image: https://framerusercontent.com/assets/ZoPlyiuvY1BwAuHbWMWp7HW8UmE.png
json_schemas:
- name: ErrorResponseObject
  property_count: 2
  slug: forage-error-response-object
- name: OrderAndTaxesReportResponse
  property_count: 3
  slug: forage-order-and-taxes-report-response
- name: OrderPaymentResponse
  property_count: 19
  slug: forage-order-payment-response
- name: OrderRefundResponse
  property_count: 16
  slug: forage-order-refund-response
- name: PaymentRefundResponse
  property_count: 17
  slug: forage-payment-refund-response
- name: PaymentResponse
  property_count: 29
  slug: forage-payment-response
jsonld:
- class_count: 32
  name: Forage Context
  property_count: 96
  slug: forage-context
layout: provider
modified: '2026-07-19'
name: Forage
nav: Providers
network: true
overview: 'Forage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including EBT SNAP Payments API, Bearer Tokens API, Card Details API, and 10 more. Tagged areas include Company, Payments, EBT, SNAP, and EBT Cash.


  The Forage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Forage''s developer surface includes sandbox, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Forage Plans Pricing
  plan_count: 2
  slug: forage-plans-pricing
- name: Forage Price Estimates
  plan_count: 0
  slug: forage-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Forage Rate Limits
  slug: forage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Forage API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: forage-rules
scopes:
- name: Forage Scopes
  scope_count: 6
  slug: forage-scopes
  summary_line: 6 scopes · password/clientCredentials
score:
  band: exemplar
  composite: 73.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 19.5
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.25
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 79.3
    developer_ergonomics: 64.5
    discoverability: 73.3
    operational_transparency: 76.2
  previous_composite: 73.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/forage/forage-2026-07-25T214925.png
security:
- kind: authentication
  name: Forage Authentication
  slug: forage-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Forage Domain Security
  slug: forage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Forage Trust Center
  slug: forage-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Accept an EBT SNAP payment (SDK / Custom)
  slug: forage-accept-ebt-payment
  url: https://artifacts.apis.io/forage/skills/forage-accept-ebt-payment.md
- name: Run a Fully Hosted EBT checkout
  slug: forage-fully-hosted-checkout
  url: https://artifacts.apis.io/forage/skills/forage-fully-hosted-checkout.md
- name: Refund an EBT SNAP payment
  slug: forage-refund-ebt-payment
  url: https://artifacts.apis.io/forage/skills/forage-refund-ebt-payment.md
slug: forage
tags:
- Company
- Payments
- EBT
- SNAP
- EBT Cash
- HSA/FSA
- Fintech
- Government Benefits
- Grocery
- Checkout
- Financial Services
website: https://www.joinforage.com
---
