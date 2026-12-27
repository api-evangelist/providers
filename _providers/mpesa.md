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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: M-Pesa (Safaricom Daraja) Agentic Access
  operation_count: 14
  slug: mpesa-agentic-access
  summary_line: 14 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Account Balance API from M-Pesa (Safaricom Daraja) — 1 operation(s) for account balance.
  name: M-Pesa (Safaricom Daraja) Account Balance API
  phrasing_intents:
  - id: accountBalance
    intent: Check a business shortcode's balance
    question: How much money is in my M-Pesa business shortcode?
  phrasing_ops: 1
  slug: mpesa-account-balance-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Authorization API from M-Pesa (Safaricom Daraja) — 1 operation(s) for authorization.
  name: M-Pesa (Safaricom Daraja) Authorization API
  phrasing_intents:
  - id: generateAccessToken
    intent: Get an OAuth access token
    question: How do I get a short-lived access token to call the M-Pesa Daraja API?
  phrasing_ops: 1
  slug: mpesa-authorization-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The B2C API from M-Pesa (Safaricom Daraja) — 1 operation(s) for b2c.
  name: M-Pesa (Safaricom Daraja) B2C API
  phrasing_intents:
  - id: b2cPaymentRequest
    intent: Pay a customer from a business shortcode
    question: How do I pay a customer from my business shortcode?
  phrasing_ops: 1
  slug: mpesa-b2c-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The C2B API from M-Pesa (Safaricom Daraja) — 2 operation(s) for c2b.
  name: M-Pesa (Safaricom Daraja) C2B API
  phrasing_intents:
  - id: c2bRegisterURL
    intent: Register C2B callback URLs
    question: How do I tell M-Pesa where to send my C2B payment confirmations?
  - id: c2bSimulate
    intent: Simulate an inbound C2B payment
    question: Can I test a C2B payment in the sandbox?
  phrasing_ops: 2
  slug: mpesa-c2b-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Dynamic QR API from M-Pesa (Safaricom Daraja) — 1 operation(s) for dynamic qr.
  name: M-Pesa (Safaricom Daraja) Dynamic QR API
  phrasing_intents:
  - id: dynamicQR
    intent: Generate a dynamic M-Pesa QR code
    question: How do I generate a QR code for a customer to pay a specific amount?
  phrasing_ops: 1
  slug: mpesa-dynamic-qr-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The M-Pesa Express API from M-Pesa (Safaricom Daraja) — 2 operation(s) for m-pesa express.
  name: M-Pesa (Safaricom Daraja) M-Pesa Express API
  phrasing_intents:
  - id: stkPush
    intent: Prompt a customer to pay by STK Push
    question: How do I prompt a customer's phone to pay a merchant?
  - id: stkPushQuery
    intent: Check an STK Push payment prompt
    question: Has the customer paid for an STK Push prompt?
  phrasing_ops: 2
  slug: mpesa-m-pesa-express-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Reversal API from M-Pesa (Safaricom Daraja) — 1 operation(s) for reversal.
  name: M-Pesa (Safaricom Daraja) Reversal API
  phrasing_intents:
  - id: reversal
    intent: Reverse a failed M-Pesa transaction
    question: Can I reverse a transaction that was charged to the wrong account?
  phrasing_ops: 1
  slug: mpesa-reversal-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Standing Order API from M-Pesa (Safaricom Daraja) — 1 operation(s) for standing order.
  name: M-Pesa (Safaricom Daraja) Standing Order API
  phrasing_intents:
  - id: createStandingOrder
    intent: Create an external standing order
    question: How do I set up a recurring payment from a customer's M-Pesa account?
  phrasing_ops: 1
  slug: mpesa-standing-order-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Tax Remittance API from M-Pesa (Safaricom Daraja) — 1 operation(s) for tax remittance.
  name: M-Pesa (Safaricom Daraja) Tax Remittance API
  phrasing_intents:
  - id: taxRemittance
    intent: Remit taxes to the Kenya Revenue Authority
    question: How do I pay my company's taxes to KRA through M-Pesa?
  phrasing_ops: 1
  slug: mpesa-tax-remittance-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The Transaction Status API from M-Pesa (Safaricom Daraja) — 1 operation(s) for transaction status.
  name: M-Pesa (Safaricom Daraja) Transaction Status API
  phrasing_intents:
  - id: transactionStatus
    intent: Check the status of an M-Pesa transaction
    question: Has my M-Pesa transaction been completed yet?
  phrasing_ops: 1
  slug: mpesa-transaction-status-api
- baseURL: https://api.safaricom.co.ke
  baseurl_source: declared
  description: The B2B API from M-Pesa (Safaricom Daraja) — 2 operation(s) for b2b.
  name: M-Pesa (Safaricom Daraja) B2B API
  phrasing_intents:
  - id: b2bPaymentRequest
    intent: Pay a business short code from another short code
    question: How do I pay a business short code from my own short code?
  - id: b2bExpressCheckout
    intent: Push a B2B Express Checkout USSD prompt to a till
    question: How do I prompt a till operator to pay a business short code?
  phrasing_ops: 2
  slug: mpesa-b2-b-api
artifact_total: 47
asyncapis:
- description: The asynchronous callback (webhook) surface of the M-Pesa Daraja API. Daraja delivers the real outcome of collections and funds-movement operations by POSTing JSON to caller-hosted HTTPS endpoints. Th
  name: M-Pesa Daraja Callbacks
  slug: mpesa-callbacks-asyncapi
collections:
- collection_type: postman
  name: M-Pesa Daraja Account Balance API
  slug: postman-mpesa-account-balance-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Authorization API
  slug: postman-mpesa-authorization-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance B2B API
  slug: postman-mpesa-b2b-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance B2C API
  slug: postman-mpesa-b2c-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance C2B API
  slug: postman-mpesa-c2b-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Dynamic QR API
  slug: postman-mpesa-dynamic-qr-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance M-Pesa Express API
  slug: postman-mpesa-m-pesa-express-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Reversal API
  slug: postman-mpesa-reversal-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Standing Order API
  slug: postman-mpesa-standing-order-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Tax Remittance API
  slug: postman-mpesa-tax-remittance-api
- collection_type: postman
  name: M-Pesa Daraja Account Balance Transaction Status API
  slug: postman-mpesa-transaction-status-api
- collection_type: open
  name: M-Pesa Daraja Account Balance API
  slug: open-mpesa-account-balance-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Authorization API
  slug: open-mpesa-authorization-api
- collection_type: open
  name: M-Pesa Daraja Account Balance B2B API
  slug: open-mpesa-b2b-api
- collection_type: open
  name: M-Pesa Daraja Account Balance B2C API
  slug: open-mpesa-b2c-api
- collection_type: open
  name: M-Pesa Daraja Account Balance C2B API
  slug: open-mpesa-c2b-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Dynamic QR API
  slug: open-mpesa-dynamic-qr-api
- collection_type: open
  name: M-Pesa Daraja Account Balance M-Pesa Express API
  slug: open-mpesa-m-pesa-express-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Reversal API
  slug: open-mpesa-reversal-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Standing Order API
  slug: open-mpesa-standing-order-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Tax Remittance API
  slug: open-mpesa-tax-remittance-api
- collection_type: open
  name: M-Pesa Daraja Account Balance Transaction Status API
  slug: open-mpesa-transaction-status-api
common:
- group: other
  href: https://artifacts.apis.io/mpesa/capabilities/mpesa-capability-edges.yml
  title: M-Pesa (Safaricom Daraja) Business Capability Map
  type: CapabilityMap
  url: capabilities/mpesa-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/m-pesa-safaricom-daraja/overview
- group: agent
  href: https://artifacts.apis.io/mpesa/agentic-access/mpesa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mpesa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/security/mpesa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mpesa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/security/mpesa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mpesa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/security/mpesa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mpesa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/authentication/mpesa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mpesa-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safaricom
- group: company
  title: ''
  type: Website
  url: https://developer.safaricom.co.ke/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.safaricom.co.ke/APIs
- group: commercial
  href: https://artifacts.apis.io/mpesa/plans/mpesa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mpesa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mpesa/rate-limits/mpesa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mpesa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mpesa/finops/mpesa-finops.yml
  title: ''
  type: FinOps
  url: finops/mpesa-finops.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/security/mpesa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mpesa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mpesa/security/mpesa-trust-center.yml
  title: ''
  type: Compliance
  url: security/mpesa-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mpesa/conformance/mpesa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mpesa-conformance.yml
- group: build
  href: https://artifacts.apis.io/mpesa/packages/mpesa-packages.yml
  title: ''
  type: Packages
  url: packages/mpesa-packages.yml
- group: agent
  href: https://artifacts.apis.io/mpesa/mcp/mpesa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mpesa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mpesa/llms/mpesa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mpesa-llms.txt
- group: other
  href: https://artifacts.apis.io/mpesa/overlays/mpesa-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mpesa-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/mpesa/errors/mpesa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mpesa-problem-types.yml
- group: build
  href: https://artifacts.apis.io/mpesa/errors/mpesa-result-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/mpesa-result-codes.yml
- group: design
  href: https://artifacts.apis.io/mpesa/lifecycle/mpesa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mpesa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mpesa/conventions/mpesa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mpesa-conventions.yml
- group: design
  href: https://artifacts.apis.io/mpesa/conventions/mpesa-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mpesa-conventions.yml
- group: start
  href: https://artifacts.apis.io/mpesa/sandbox/mpesa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mpesa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mpesa/data-model/mpesa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mpesa-data-model.yml
- group: docs
  href: https://artifacts.apis.io/mpesa/asyncapi/mpesa-callbacks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/mpesa-callbacks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mpesa/asyncapi/mpesa-callbacks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/mpesa-callbacks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/mpesa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.safaricom.co.ke/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.safaricom.co.ke/APIs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.safaricom.co.ke/
- group: operate
  title: ''
  type: Support
  url: https://developer.safaricom.co.ke/faqs
- group: start
  title: ''
  type: SignUp
  url: https://developer.safaricom.co.ke/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.safaricom.co.ke/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safaricom.co.ke/data-privacy-statements
- group: build
  href: https://artifacts.apis.io/mpesa/collections/mpesa.postman_collection.json
  title: ''
  type: Postman
  url: collections/mpesa.postman_collection.json
- group: other
  href: https://artifacts.apis.io/mpesa/privacy/mpesa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mpesa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mpesa/eligibility/mpesa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mpesa-eligibility.yml
created: '2026-07-17'
description: M-Pesa is Safaricom's mobile-money platform for Kenya, exposed to developers through the Daraja API. The Daraja REST APIs let businesses collect payments (M-Pesa Express / STK Push, C2B), disburse funds (B2C, B2B), query transactions and balances, reverse payments, generate dynamic QR codes, and run standing orders — authorized with OAuth bearer tokens minted from Basic credentials, priced in Kenyan Shillings (KES).
finops:
- has_sources: true
  method: generated
  name: M-Pesa (Safaricom Daraja) Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: mpesa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mpesa.png
layout: provider
modified: '2026-07-17'
name: M-Pesa (Safaricom Daraja)
nav: Providers
network: true
overview: 'M-Pesa (Safaricom Daraja) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account Balance API, Authorization API, B2C API, and 8 more. Tagged areas include Mobile Money, Payments, Fintech, Kenya, and Africa.


  The M-Pesa (Safaricom Daraja) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  M-Pesa (Safaricom Daraja)''s developer surface includes authentication, documentation, sandbox, API reference, getting-started guide, support, signup flow, and 33 more developer resources.'
plans:
- name: M-Pesa (Safaricom Daraja) Plans Pricing
  plan_count: 3
  slug: mpesa-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: M-Pesa (Safaricom Daraja) Rate Limits
  slug: mpesa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: M-Pesa (Safaricom Daraja) API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: mpesa-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 19.5
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.2
  coverage:
    artifact_dirs: 35
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 47.1
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mpesa/mpesa-2026-08-07T184414.png
security:
- kind: authentication
  name: M-Pesa (Safaricom Daraja) Authentication
  slug: mpesa-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: M-Pesa (Safaricom Daraja) Domain Security
  slug: mpesa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: M-Pesa (Safaricom Daraja) Vulnerability Disclosure
  slug: mpesa-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: M-Pesa (Safaricom Daraja) Trust Center
  slug: mpesa-trust-center
  summary_line: PCI DSS v4, ISO/IEC 27001, ISO/IEC 27701, GDPR-aligned / Kenya Data Protection Act 2019
skill_count: 4
skills:
- name: Collect a payment with M-Pesa Express (STK Push)
  slug: mpesa-collect-stk-payment
  url: https://artifacts.apis.io/mpesa/skills/mpesa-collect-stk-payment.md
- name: Disburse funds to a customer (B2C)
  slug: mpesa-disburse-b2c
  url: https://artifacts.apis.io/mpesa/skills/mpesa-disburse-b2c.md
- name: Register C2B callbacks and receive customer payments
  slug: mpesa-register-c2b-and-receive
  url: https://artifacts.apis.io/mpesa/skills/mpesa-register-c2b-and-receive.md
- name: Check transaction status and reverse a payment
  slug: mpesa-status-and-reversal
  url: https://artifacts.apis.io/mpesa/skills/mpesa-status-and-reversal.md
slug: mpesa
tags:
- Mobile Money
- Payments
- Fintech
- Kenya
- Africa
- M-PESA
website: https://developer.safaricom.co.ke/
---
