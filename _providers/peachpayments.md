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
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Peach Payments Agentic Access
  operation_count: 13
  slug: peachpayments-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: OAuth 2.0 token generation for Checkout, Payouts, and Reconciliation.
  name: Peach Payments Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an OAuth access token
    question: How do I get a short-lived bearer token for the Peach Payments APIs?
  phrasing_ops: 1
  slug: peachpayments-authentication-api
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: Hosted, Embedded, and Embedded Express checkout sessions.
  name: Peach Payments Checkout API
  phrasing_intents:
  - id: createCheckout
    intent: Create a hosted or embedded checkout
    question: How do I start a hosted checkout page for a customer?
  - id: getCheckoutStatus
    intent: Check a checkout session's status
    question: Has a shopper's checkout session completed?
  - id: getPaymentMethodsForCurrency
    intent: List enabled payment methods for a currency
    question: Which payment methods are enabled for a currency?
  phrasing_ops: 3
  slug: peachpayments-checkout-api
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: Shareable, single-use and bulk payment links.
  name: Peach Payments Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Generate a payment link
    question: How do I create a shareable pay-by-link for a customer?
  - id: listPaymentLinks
    intent: List a channel's payment links
    question: Which payment links have I generated for a channel?
  - id: cancelPaymentLink
    intent: Cancel a payment link
    question: Can I cancel a payment link before it is paid?
  phrasing_ops: 3
  slug: peachpayments-payment-links-api
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: Server-to-server debit and refund transactions.
  name: Peach Payments API
  phrasing_intents:
  - id: createPayment
    intent: Debit a shopper or refund a payment
    question: How do I charge a shopper's card through Peach Payments?
  - id: getPaymentStatus
    intent: Check a transaction's status
    question: Has a payment I initiated gone through yet?
  phrasing_ops: 2
  slug: peachpayments-payments-api
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: Merchant-initiated payouts and bank account verification.
  name: Peach Payments Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Payout money to a beneficiary bank account
    question: How do I pay out funds to a beneficiary's bank account?
  - id: getPayout
    intent: Check a payout's status
    question: Has my payout been paid out yet?
  - id: verifyBankAccount
    intent: Verify a beneficiary bank account
    question: Can I confirm a beneficiary's bank account is valid before paying it?
  phrasing_ops: 3
  slug: peachpayments-payouts-api
- baseURL: https://dashboard.peachpayments.com
  baseurl_source: declared
  description: Settlement and transaction reconciliation reporting.
  name: Peach Payments Reconciliation API
  phrasing_intents:
  - id: getTransactionsReconciliation
    intent: Reconcile a merchant's transactions
    question: How do I reconcile a merchant's transactions with settlement records?
  phrasing_ops: 1
  slug: peachpayments-reconciliation-api
artifact_total: 48
asyncapis:
- description: ''
  name: Peachpayments Webhooks
  slug: peachpayments-webhooks
collections:
- collection_type: postman
  name: Peach Payments Authentication API
  slug: postman-peachpayments-authentication-api
- collection_type: postman
  name: Peach Payments Authentication Checkout API
  slug: postman-peachpayments-checkout-api
- collection_type: postman
  name: Peach Payments Authentication Payment Links API
  slug: postman-peachpayments-payment-links-api
- collection_type: postman
  name: Peach Authentication Payments API
  slug: postman-peachpayments-payments-api
- collection_type: postman
  name: Peach Payments Authentication Payouts API
  slug: postman-peachpayments-payouts-api
- collection_type: postman
  name: Peach Payments Authentication Reconciliation API
  slug: postman-peachpayments-reconciliation-api
- collection_type: open
  name: Peach Payments Authentication API
  slug: open-peachpayments-authentication-api
- collection_type: open
  name: Peach Payments Authentication Checkout API
  slug: open-peachpayments-checkout-api
- collection_type: open
  name: Peach Payments Authentication Payment Links API
  slug: open-peachpayments-payment-links-api
- collection_type: open
  name: Peach Authentication Payments API
  slug: open-peachpayments-payments-api
- collection_type: open
  name: Peach Payments Authentication Payouts API
  slug: open-peachpayments-payouts-api
- collection_type: open
  name: Peach Payments Authentication Reconciliation API
  slug: open-peachpayments-reconciliation-api
common:
- group: operate
  href: https://artifacts.apis.io/peachpayments/changelog/peachpayments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/peachpayments-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.peachpayments.com/changelog
- group: design
  href: https://artifacts.apis.io/peachpayments/rules/peachpayments-rules.yml
  title: ''
  type: Spectral
  url: rules/peachpayments-rules.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/json-ld/peachpayments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peachpayments-context.jsonld
- group: design
  href: https://artifacts.apis.io/peachpayments/vocabulary/peachpayments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peachpayments-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.peachpayments.com/docs/v2-checkout
- group: other
  href: https://artifacts.apis.io/peachpayments/hosts/peachpayments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peachpayments-hosts.yml
- group: other
  href: https://artifacts.apis.io/peachpayments/vendors/peachpayments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peachpayments-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.peachpayments.com/media/
- group: other
  href: https://artifacts.apis.io/peachpayments/capabilities/peachpayments-capability-edges.yml
  title: Peach Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/peachpayments-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.peachpayments.com
- group: agent
  href: https://artifacts.apis.io/peachpayments/mcp/peachpayments-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/peachpayments-mcp.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/peach-payments/overview
- group: agent
  href: https://artifacts.apis.io/peachpayments/agentic-access/peachpayments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peachpayments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/security/peachpayments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peachpayments-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/security/peachpayments-trust-center.yml
  title: ''
  type: Compliance
  url: security/peachpayments-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/security/peachpayments-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peachpayments-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/security/peachpayments-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/peachpayments-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/security/peachpayments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peachpayments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/peachpayments/authentication/peachpayments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peachpayments-authentication.yml
- group: build
  href: https://artifacts.apis.io/peachpayments/packages/peachpayments-packages.yml
  title: ''
  type: Packages
  url: packages/peachpayments-packages.yml
- group: build
  href: https://artifacts.apis.io/peachpayments/packages/peachpayments-packages.yml
  title: ''
  type: SDKs
  url: packages/peachpayments-packages.yml
- group: agent
  href: https://artifacts.apis.io/peachpayments/llms/peachpayments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peachpayments-llms.txt
- group: other
  href: https://artifacts.apis.io/peachpayments/overlays/peachpayments-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peachpayments-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/peachpayments/conformance/peachpayments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peachpayments-conformance.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/errors/peachpayments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peachpayments-problem-types.yml
- group: build
  href: https://artifacts.apis.io/peachpayments/errors/peachpayments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/peachpayments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/lifecycle/peachpayments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peachpayments-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.peachpayments.com
- group: start
  href: https://artifacts.apis.io/peachpayments/sandbox/peachpayments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/peachpayments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/conventions/peachpayments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peachpayments-conventions.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/components/peachpayments-components.yml
  title: ''
  type: Components
  url: components/peachpayments-components.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/data-model/peachpayments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peachpayments-data-model.yml
- group: design
  href: https://artifacts.apis.io/peachpayments/asyncapi/peachpayments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peachpayments-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/peachpayments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peach-payments
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.peachpayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.peachpayments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.peachpayments.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.peachpayments.com/docs/product-portfolio-overview
- group: operate
  title: ''
  type: Support
  url: https://www.peachpayments.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.peachpayments.com/scale
- group: commercial
  title: ''
  type: Pricing
  url: https://www.peachpayments.com/fees
- group: start
  title: ''
  type: SignUp
  url: https://www.peachpayments.com/get-started
- group: start
  title: ''
  type: Login
  url: https://dashboard.peachpayments.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peachpayments.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peachpayments.com/legal
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/peachpayments/peach-payments-public-workspace
- group: commercial
  href: https://artifacts.apis.io/peachpayments/plans/peachpayments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peachpayments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peachpayments/rate-limits/peachpayments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peachpayments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peachpayments/finops/peachpayments-finops.yml
  title: ''
  type: FinOps
  url: finops/peachpayments-finops.yml
- group: other
  href: https://artifacts.apis.io/peachpayments/compliance/peachpayments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/peachpayments-compliance.yml
created: '2026-07-17'
description: Peach Payments is a pan-African payment orchestration gateway founded in 2012 in Cape Town, South Africa, operating across South Africa, Kenya, and Mauritius. Its PCI DSS Level 1 platform exposes REST APIs for Checkout (Hosted, Embedded, Embedded Express), server-to-server Payments, Payment Links, Payouts, and Reconciliation, supporting cards plus local methods like PayShap, Capitec Pay, 1Voucher, Mobicred, M-PESA, and MauCAS in ZAR, KES, and MUR.
finops:
- has_sources: true
  method: derived
  name: Peach Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: peachpayments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peachpayments.png
json_schemas:
- name: BankAccountVerifyRequest
  property_count: 4
  slug: peachpayments-bank-account-verify-request
- name: CheckoutRequest
  property_count: 7
  slug: peachpayments-checkout-request
- name: CheckoutResponse
  property_count: 2
  slug: peachpayments-checkout-response
- name: CheckoutStatusResponse
  property_count: 5
  slug: peachpayments-checkout-status-response
- name: MerchantSpecsRequest
  property_count: 2
  slug: peachpayments-merchant-specs-request
- name: MerchantSpecsResponse
  property_count: 2
  slug: peachpayments-merchant-specs-response
- name: OAuthTokenRequest
  property_count: 3
  slug: peachpayments-oauth-token-request
- name: OAuthTokenResponse
  property_count: 3
  slug: peachpayments-oauth-token-response
- name: PaymentLinkRequest
  property_count: 5
  slug: peachpayments-payment-link-request
- name: PaymentLinkResponse
  property_count: 5
  slug: peachpayments-payment-link-response
- name: PaymentRequest
  property_count: 12
  slug: peachpayments-payment-request
- name: PaymentResponse
  property_count: 7
  slug: peachpayments-payment-response
- name: PayoutRequest
  property_count: 4
  slug: peachpayments-payout-request
- name: PayoutResponse
  property_count: 4
  slug: peachpayments-payout-response
- name: ReconciliationResponse
  property_count: 4
  slug: peachpayments-reconciliation-response
jsonld:
- class_count: 16
  name: Peachpayments Context
  property_count: 40
  slug: peachpayments-context
layout: provider
modified: '2026-09-16'
name: Peach Payments
nav: Providers
network: true
overview: 'Peach Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Checkout API, Payment Links API, and 3 more. Tagged areas include Payments, Fintech, Africa, Payment Gateway, and Checkout.


  The Peach Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Peach Payments'' developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 45 more developer resources.'
plans:
- name: Peach Payments Plans Pricing
  plan_count: 10
  slug: peachpayments-plans-pricing
- name: Peach Payments Price Estimates
  plan_count: 0
  slug: peachpayments-price-estimates
random_paper: 34
rate_limits:
- limit_count: 2
  name: Peach Payments Rate Limits
  slug: peachpayments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Peach Payments API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: peachpayments-rules
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 19.5
      score: 44.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.83
  coverage:
    artifact_dirs: 44
    catalog_earned: 79.8
    catalog_earned_first_party: 12.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 71.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peachpayments/peachpayments-2026-08-07T191724.png
security:
- kind: authentication
  name: Peach Payments Authentication
  slug: peachpayments-authentication
  summary_line: http/inline-credentials · 3 schemes
- kind: domain-security
  name: Peach Payments Domain Security
  slug: peachpayments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Peach Payments Vulnerability Disclosure
  slug: peachpayments-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Peach Payments Trust Center
  slug: peachpayments-trust-center
  summary_line: PCI DSS Level 1, PCI DSS v4.0
skill_count: 3
skills:
- name: authenticate-and-create-a-checkout
  slug: peachpayments-authenticate-and-checkout
  url: https://artifacts.apis.io/peachpayments/skills/peachpayments-authenticate-and-checkout.md
- name: verify-a-bank-account-and-pay-out
  slug: peachpayments-payout-with-verification
  url: https://artifacts.apis.io/peachpayments/skills/peachpayments-payout-with-verification.md
- name: take-a-server-to-server-payment-and-refund-it
  slug: peachpayments-server-to-server-payment
  url: https://artifacts.apis.io/peachpayments/skills/peachpayments-server-to-server-payment.md
slug: peachpayments
tags:
- Payments
- Fintech
- Africa
- Payment Gateway
- Checkout
- Payouts
website: https://www.peachpayments.com
---
