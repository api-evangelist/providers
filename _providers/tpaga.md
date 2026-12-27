---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://prod.wallet.tpaga.co/api/v1/otp
  baseurl_source: declared
  description: Merchant API for receiving payments from Tpaga Wallet users with one-time payment codes (OTP) scanned or typed at a point of sale - query a code, authorize and settle, capture in one step, cancel or r
  name: Tpaga OTP Payments API
  slug: otp-payments-api
- baseURL: https://prod.wallet.tpaga.co/api/v2/pos
  baseurl_source: declared
  description: Point-of-sale payment requests where the cashier enters the customer's ID document and amount and the customer approves the payment in the Tpaga app - create, get and cancel or void a payment request.
  name: Tpaga POS Payments API v2
  slug: pos-payments-api
- baseURL: https://prod.wallet.tpaga.co/merchants/api/v1
  baseurl_source: declared
  description: Lets a merchant create payment requests that Tpaga Wallet users pay inside the wallet (miniapp webview) or from an external web or mobile app via payment links, query their status, refund or cancel th
  name: Tpaga Merchant Payments API (Miniapps and Payment Links)
  slug: merchant-payments-api
- description: Lets users manage funds in their Tpaga accounts - create or retrieve an account (admin permission), query an account balance, and transfer an amount between accounts.
  name: Tpaga Ledger API
  slug: ledger-api
- description: 'Banking APIs from Tpaga for deposits, accounts and transfers - transfers by key over the Bre-B interoperable network, ACH transfers to any bank, electronic deposit accounts with real-time balance and '
  name: Tpaga Banking APIs
  slug: banking-apis
- description: Payment collection APIs from Tpaga - PSE bank debits, a card payment gateway with 3DS and tokenization, dynamic payment links, recurring subscriptions on tokenized cards and full or partial refunds.
  name: Tpaga Payments APIs
  slug: payments-apis
- description: Value-added service APIs from Tpaga for paying bills across billers, mobile top-ups and packages, retail cash-out authorization and transaction status lookups from a partner platform.
  name: Tpaga Value-Added APIs
  slug: value-added-apis
artifact_total: 34
common:
- group: build
  href: https://artifacts.apis.io/tpaga/integrations/tpaga-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tpaga-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/tpaga/rate-limits/tpaga-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tpaga-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tpaga/plans/tpaga-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tpaga-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tpaga/rules/tpaga-rules.yml
  title: ''
  type: Spectral
  url: rules/tpaga-rules.yml
- group: design
  href: https://artifacts.apis.io/tpaga/vocabulary/tpaga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tpaga-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tpaga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tpaga/conventions/tpaga-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tpaga-conventions.yml
- group: design
  href: https://artifacts.apis.io/tpaga/conventions/tpaga-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tpaga-conventions.yml
- group: start
  href: https://artifacts.apis.io/tpaga/sandbox/tpaga-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tpaga-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tpaga/authentication/tpaga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tpaga-authentication.yml
- group: design
  href: https://artifacts.apis.io/tpaga/lifecycle/tpaga-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tpaga-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/tpaga/errors/tpaga-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tpaga-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/tpaga/errors/tpaga-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tpaga-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tpaga/conformance/tpaga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tpaga-conformance.yml
- group: other
  href: https://artifacts.apis.io/tpaga/hosts/tpaga-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tpaga-hosts.yml
- group: other
  href: https://artifacts.apis.io/tpaga/vendors/tpaga-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tpaga-vendors.yml
- group: build
  href: https://artifacts.apis.io/tpaga/packages/tpaga-packages.yml
  title: ''
  type: SDKs
  url: packages/tpaga-packages.yml
- group: build
  href: https://artifacts.apis.io/tpaga/packages/tpaga-packages.yml
  title: ''
  type: Packages
  url: packages/tpaga-packages.yml
- group: auth
  href: https://artifacts.apis.io/tpaga/security/tpaga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tpaga-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tpaga.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tpaga.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tpaga.co/apis
- group: company
  title: ''
  type: Blog
  url: https://tpaga.co/blog
- group: operate
  title: ''
  type: Support
  url: https://tpaga.co/soporte
- group: start
  title: ''
  type: SignUp
  url: https://tpaga.co/registro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tpaga.co/terminos-billetera
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tpaga.co/privacidad
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tpaga
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tpaga.co/privacidad
created: '2026-12-24'
description: Tpaga (tpaga S.A.S.) is a Colombian digital wallet and fintech, backed by Y Combinator, whose app lets people pay bills, transfer money over the Bre-B interoperable network, save, buy insurance and use a Visa debit card. For businesses it offers digital disbursements, QR merchant payments and an API catalog grouped as Banking, Payments and Value-Added APIs, plus documented merchant APIs for accepting wallet payments with one-time payment codes (OTP), POS payment requests, payment links and miniapps, and a Ledger API for account balances and transfers.
image: https://s3.amazonaws.com/tpaga-public-assets/wiki/tpaga-icon.png
json_schemas:
- name: GetPaymentRequestsPaymentrequestidResponse
  property_count: 18
  slug: tpaga-get-payment-requests-paymentrequestid-response
- name: GetPaymentRequestsResponse
  property_count: 18
  slug: tpaga-get-payment-requests-response
- name: GetPaymentRequestsUsersTpagausertokenInfoResponse
  property_count: 8
  slug: tpaga-get-payment-requests-users-tpagausertoken-info-response
- name: PostApiV1OtpAuthorizeRequest
  property_count: 2
  slug: tpaga-post-api-v1-otp-authorize-request
- name: PostApiV1OtpAuthorizeResponse
  property_count: 5
  slug: tpaga-post-api-v1-otp-authorize-response
- name: PostApiV1OtpCaptureRequest
  property_count: 6
  slug: tpaga-post-api-v1-otp-capture-request
- name: PostApiV1OtpInfoRequest
  property_count: 2
  slug: tpaga-post-api-v1-otp-info-request
- name: PostApiV1OtpInfoResponse
  property_count: 4
  slug: tpaga-post-api-v1-otp-info-response
- name: PostApiV1OtpRevertResponse
  property_count: 5
  slug: tpaga-post-api-v1-otp-revert-response
- name: PostApiV2PosPaymentRequestsRequest
  property_count: 8
  slug: tpaga-post-api-v2-pos-payment-requests-request
- name: PostApiV2PosPaymentRequestsResponse
  property_count: 11
  slug: tpaga-post-api-v2-pos-payment-requests-response
- name: PostMerchantsApiV1LoginMiniappRequest
  property_count: 2
  slug: tpaga-post-merchants-api-v1-login-miniapp-request
- name: PostPaymentRequestsCancelRequest
  property_count: 1
  slug: tpaga-post-payment-requests-cancel-request
- name: PostPaymentRequestsCreateRequest
  property_count: 11
  slug: tpaga-post-payment-requests-create-request
- name: PostPaymentRequestsCreateResponse
  property_count: 18
  slug: tpaga-post-payment-requests-create-response
- name: PostPaymentRequestsPaymentrequestidCancelResponse
  property_count: 11
  slug: tpaga-post-payment-requests-paymentrequestid-cancel-response
- name: PostPaymentRequestsRefundRequest
  property_count: 1
  slug: tpaga-post-payment-requests-refund-request
- name: PostV1PaymentsRequest
  property_count: 3
  slug: tpaga-post-v1-payments-request
- name: PostV1PaymentsResponse
  property_count: 1
  slug: tpaga-post-v1-payments-response
layout: provider
modified: '2026-12-24'
name: Tpaga
nav: Providers
network: true
overview: 'Tpaga is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including OTP Payments API, POS Payments API v2, Merchant Payments API (Miniapps and Payment Links), and 4 more. Tagged areas include Company, Payments, Digital Wallet, Fintech, and Colombia.


  The Tpaga catalog on APIs.io includes 1 Spectral governance ruleset.


  Tpaga''s developer surface includes sandbox, authentication, documentation, engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: Tpaga Plans Pricing
  plan_count: 9
  slug: tpaga-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Tpaga Rate Limits
  slug: tpaga-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Tpaga API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: tpaga-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 39.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 20.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 59.9
    discoverability: 62.5
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 50.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tpaga Authentication
  slug: tpaga-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Tpaga Domain Security
  slug: tpaga-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: tpaga-accept-otp-payment
  slug: tpaga-accept-otp-payment
  url: https://artifacts.apis.io/tpaga/skills/tpaga-accept-otp-payment.md
- name: tpaga-merchant-payment-request
  slug: tpaga-merchant-payment-request
  url: https://artifacts.apis.io/tpaga/skills/tpaga-merchant-payment-request.md
- name: tpaga-pos-payment-request
  slug: tpaga-pos-payment-request
  url: https://artifacts.apis.io/tpaga/skills/tpaga-pos-payment-request.md
slug: tpaga
tags:
- Company
- Payments
- Digital Wallet
- Fintech
- Colombia
- Banking
- Disbursements
website: https://tpaga.co/
---
