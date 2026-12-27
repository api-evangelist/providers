---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Ravelin Agentic Access
  operation_count: 21
  slug: ravelin-agentic-access
  summary_line: 21 operations · 19 acting
api_count: 2
apis:
- description: A purpose-built API surface for Payment Service Providers (PSPs) embedding Ravelin's risk scoring and dispute capture into their own merchant-facing product. Exposes Score, Transaction, Dispute, and t
  name: Ravelin PSP API
  slug: ravelin-psp-api
- baseURL: https://3ds.live.pci.ravelin.com
  baseurl_source: contract
  description: EMV 3DS 2.x authentication operations.
  name: Ravelin 3D Secure API
  slug: ravelin-3d-secure-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Login and registration events for account takeover scoring.
  name: Ravelin Authentication API
  slug: ravelin-authentication-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Pre-payment order risk scoring.
  name: Ravelin Checkout API
  slug: ravelin-checkout-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Cross-merchant identity and signal sharing.
  name: Ravelin Connect API
  slug: ravelin-connect-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Customer profile, identity, and label events.
  name: Ravelin Customer API
  slug: ravelin-customer-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Chargebacks, disputes, and reclaim events.
  name: Ravelin Disputes API
  slug: ravelin-disputes-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Outbound payouts to suppliers and recipients.
  name: Ravelin Payouts API
  slug: ravelin-payouts-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Refund requests and decisioning.
  name: Ravelin Refunds API
  slug: ravelin-refunds-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Supplier, driver, courier, and seller events for marketplace risk.
  name: Ravelin Supplier API
  slug: ravelin-supplier-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Payment attempts, captures, refunds, and authorizations.
  name: Ravelin Transactions API
  slug: ravelin-transactions-api
- baseURL: https://api.ravelin.com
  baseurl_source: declared
  description: Voucher, promo, and payment-method voucher events.
  name: Ravelin Vouchers API
  slug: ravelin-vouchers-api
artifact_total: 77
collections:
- collection_type: open
  name: Ravelin Server 3D Secure API
  slug: open-ravelin-3d-secure-api
- collection_type: open
  name: Ravelin 3D Secure Server API
  slug: open-ravelin-3ds-server-api
- collection_type: open
  name: Ravelin Server 3D Secure Authentication API
  slug: open-ravelin-authentication-api
- collection_type: open
  name: Ravelin Server 3D Secure Callbacks API
  slug: open-ravelin-callbacks-api
- collection_type: open
  name: Ravelin Server 3D Secure Checkout API
  slug: open-ravelin-checkout-api
- collection_type: open
  name: Ravelin Server 3D Secure Connect API
  slug: open-ravelin-connect-api
- collection_type: open
  name: Ravelin Server 3D Secure Customer API
  slug: open-ravelin-customer-api
- collection_type: open
  name: Ravelin Server 3D Secure Disputes API
  slug: open-ravelin-disputes-api
- collection_type: open
  name: Ravelin Merchant API
  slug: open-ravelin-merchant-api
- collection_type: open
  name: Ravelin Server 3D Secure Payouts API
  slug: open-ravelin-payouts-api
- collection_type: open
  name: Ravelin Server 3D Secure Refunds API
  slug: open-ravelin-refunds-api
- collection_type: open
  name: Ravelin Server 3D Secure Supplier API
  slug: open-ravelin-supplier-api
- collection_type: open
  name: Ravelin Server 3D Secure Transactions API
  slug: open-ravelin-transactions-api
- collection_type: open
  name: Ravelin Server 3D Secure Vouchers API
  slug: open-ravelin-vouchers-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ravelin.com/privacy-notice
- group: operate
  href: https://artifacts.apis.io/ravelin/rate-limits/ravelin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ravelin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ravelin/rules/ravelin-rules.yml
  title: ''
  type: Spectral
  url: rules/ravelin-rules.yml
- group: design
  href: https://artifacts.apis.io/ravelin/json-ld/ravelin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ravelin-context.jsonld
- group: design
  href: https://artifacts.apis.io/ravelin/vocabulary/ravelin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ravelin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ravelin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ravelin/data-model/ravelin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ravelin-data-model.yml
- group: start
  href: https://artifacts.apis.io/ravelin/sandbox/ravelin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ravelin-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/ravelin/security/ravelin-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ravelin-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ravelin/errors/ravelin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ravelin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ravelin/conformance/ravelin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ravelin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ravelin/llms/ravelin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ravelin-llms.txt
- group: auth
  href: https://artifacts.apis.io/ravelin/well-known/ravelin-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ravelin-support-security.txt
- group: auth
  href: https://artifacts.apis.io/ravelin/well-known/ravelin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ravelin-security.txt
- group: agent
  href: https://artifacts.apis.io/ravelin/well-known/ravelin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ravelin-well-known.yml
- group: other
  href: https://artifacts.apis.io/ravelin/hosts/ravelin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ravelin-hosts.yml
- group: build
  href: https://artifacts.apis.io/ravelin/packages/ravelin-packages.yml
  title: ''
  type: Packages
  url: packages/ravelin-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ravelin.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ravelin.com/merchant/guides/payment-fraud-integration/getting-started/
- group: other
  href: https://artifacts.apis.io/ravelin/capabilities/ravelin-capability-edges.yml
  title: Ravelin Business Capability Map
  type: X-CapabilityMap
  url: capabilities/ravelin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ravelin/agentic-access/ravelin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ravelin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ravelin/security/ravelin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ravelin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ravelin/security/ravelin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ravelin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ravelin/authentication/ravelin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ravelin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ravelin.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.ravelin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ravelin.com/merchant/
- group: start
  title: ''
  type: Signup
  url: https://www.ravelin.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://dashboard.ravelin.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ravelin.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://support.ravelin.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.ravelin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ravelin.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.ravelin.com/en
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://updates.ravelin.com/en
- group: company
  title: ''
  type: Careers
  url: https://www.ravelin.com/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.ravelin.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unravelin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ravelin/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ravelinhq
- group: build
  title: RavelinJS
  type: SDKs
  url: https://github.com/unravelin/ravelinjs
- group: build
  title: Ravelin Ruby
  type: SDKs
  url: https://github.com/unravelin/ravelin-ruby
- group: build
  title: Ravelin iOS Core SDK
  type: SDKs
  url: https://github.com/unravelin/ravelin-core-ios-xcframework-distribution
- group: build
  title: Ravelin iOS Encrypt SDK
  type: SDKs
  url: https://github.com/unravelin/ravelin-encrypt-ios-xcframework-distribution
- group: build
  title: Ravelin iOS 3DS SDK
  type: SDKs
  url: https://github.com/unravelin/ravelin-3ds-sdk-ios-xcframework-distribution
- group: build
  title: Ravelin Android (Core and 3DS)
  type: SDKs
  url: https://developer.ravelin.com/merchant/libraries-and-sdks/android/core-sdk/android/
- group: docs
  title: Ravelin 3DS Server Reference Integration
  type: ReferenceImplementation
  url: https://github.com/unravelin/ravelin-3ds-demo
- group: auth
  title: PCI-DSS
  type: Compliance
  url: https://www.ravelin.com/
- group: auth
  title: PCI 3DS
  type: Compliance
  url: https://www.ravelin.com/
- group: auth
  title: ISO 27001:2022
  type: Compliance
  url: https://www.ravelin.com/
- group: other
  href: https://artifacts.apis.io/ravelin/compliance/ravelin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ravelin-compliance.yml
created: '2026-05-25'
description: Ravelin is a London-based fraud detection and prevention platform offering AI-native, real-time decisioning APIs for online merchants. Their products cover payment fraud, chargeback recovery, account takeover (ATO) protection, refund and policy abuse, marketplace and supplier fraud, and a PSP-agnostic 3D Secure server. Ravelin combines per-merchant machine learning models, graph network analysis, and a consortium database of identity signals to score every customer interaction across checkout, login, registration, and post-transaction events.
features:
- description: Custom ML models trained and tuned to each merchant's traffic, products, and fraud patterns rather than a single global model.
  name: Per-Merchant Machine Learning
- description: Link analysis across customers, devices, payment instruments, and addresses to surface hidden fraud rings and shared-identity clusters.
  name: Graph Network Analysis
- description: A shared identity-signals consortium spanning 9+ billion identity elements used to enrich risk scoring across all merchants.
  name: Consortium Identity Database
- description: ALLOW / REVIEW / PREVENT decisions returned synchronously on every checkout, login, registration, voucher, and transaction event.
  name: Real-Time Decisioning
- description: A 3DS Server that works with any acquirer or PSP, supports dynamic exemption routing, and is bundled with native iOS and Android 3DS SDKs.
  name: PSP-Agnostic 3D Secure
- description: Built-in dashboard for human review of borderline cases with webhook callbacks to sync decisions back to the merchant's order management system.
  name: Manual Review Workflow
- description: Merchant-authored rules layered on top of ML scores, executed in active or passive mode so new rules can be safely shadow-tested before going live.
  name: Rules Engine
- description: A built-in 50 events-per-minute-per-customer guardrail that returns a PREVENT action with source RATE_LIMIT to defend against scripted abuse.
  name: Per-Customer Rate Limiting
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ravelin.png
integrations:
- description: Integrates with major PSPs and acquirers via the PSP API and the PSP-agnostic 3DS Server.
  name: Payment Service Providers
- description: Order, refund, and manual-review decisions are pushed to downstream OMS via webhook callbacks.
  name: Order Management Systems
- description: Native iOS Core, Encrypt, and 3DS SDKs distributed as XCFrameworks.
  name: iOS Applications
- description: Native Android Core and 3DS SDKs with bundled ProGuard rules.
  name: Android Applications
- description: RavelinJS browser SDK for device fingerprinting, encryption, and 3DS browser flows.
  name: Web Applications
json_schemas:
- name: AuthenticateRequest
  property_count: 4
  slug: ravelin-authenticate-request
- name: AuthenticateResponse
  property_count: 8
  slug: ravelin-authenticate-response
- name: CheckoutRequest
  property_count: 7
  slug: ravelin-checkout-request
- name: ConnectRequest
  property_count: 3
  slug: ravelin-connect-request
- name: CustomerLabelRequest
  property_count: 3
  slug: ravelin-customer-label-request
- name: CustomerRequest
  property_count: 4
  slug: ravelin-customer-request
- name: DecisionResponse
  property_count: 4
  slug: ravelin-decision-response
- name: DisputeRequest
  property_count: 4
  slug: ravelin-dispute-request
- name: LoginRequest
  property_count: 3
  slug: ravelin-login-request
- name: PaymentMethodRequest
  property_count: 3
  slug: ravelin-payment-method-request
- name: PayoutRequest
  property_count: 2
  slug: ravelin-payout-request
- name: ReclaimRequest
  property_count: 4
  slug: ravelin-reclaim-request
- name: RefundRequest
  property_count: 4
  slug: ravelin-refund-request
- name: RegistrationRequest
  property_count: 5
  slug: ravelin-registration-request
- name: SupplierLabelRequest
  property_count: 3
  slug: ravelin-supplier-label-request
- name: SupplierRequest
  property_count: 3
  slug: ravelin-supplier-request
- name: TransactionRequest
  property_count: 7
  slug: ravelin-transaction-request
- name: VoucherRequest
  property_count: 3
  slug: ravelin-voucher-request
jsonld:
- class_count: 23
  name: Ravelin Context
  property_count: 60
  slug: ravelin-context
layout: provider
modified: '2026-05-25'
name: Ravelin
nav: Providers
network: true
overview: 'Ravelin publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including 3D Secure API, Authentication API, Checkout API, and 9 more. Tagged areas include Fraud Prevention, Chargeback Prevention, Account Takeover, 3D Secure, and Risk Scoring.


  The Ravelin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ravelin''s developer surface includes sandbox, getting-started guide, authentication, developer portal, documentation, signup flow, pricing, and 44 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 1
  name: Ravelin Rate Limits
  slug: ravelin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Ravelin API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 3
  slug: ravelin-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 19.5
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.06
  coverage:
    artifact_dirs: 35
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 80.8
    discoverability: 85.7
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ravelin/ravelin-2026-06-20T192610.png
security:
- kind: authentication
  name: Ravelin Authentication
  slug: ravelin-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ravelin Domain Security
  slug: ravelin-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ravelin Vulnerability Disclosure
  slug: ravelin-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: ravelin-create-customer-with-label
  slug: ravelin-create-customer-with-label
  url: https://artifacts.apis.io/ravelin/skills/ravelin-create-customer-with-label.md
- name: ravelin-record-transaction-with-payment-method
  slug: ravelin-record-transaction-with-payment-method
  url: https://artifacts.apis.io/ravelin/skills/ravelin-record-transaction-with-payment-method.md
slug: ravelin
solutions:
- description: End-to-end protection of the checkout and transaction surface for online merchants.
  name: Payment Fraud
- description: Login, registration, and credential-event scoring for ATO prevention.
  name: Account Security
- description: Detection of refund and return abuse across orders and channels.
  name: Refund Abuse
- description: Supplier, courier, and seller risk scoring for marketplaces and gig platforms.
  name: Marketplace Risk
- description: PSP-agnostic 3DS Server with exemption routing and native mobile SDKs.
  name: 3D Secure and Transaction Optimization
tags:
- Fraud Prevention
- Chargeback Prevention
- Account Takeover
- 3D Secure
- Risk Scoring
- Payments
- Machine Learning
use_cases:
- description: Scoring checkout and transaction events to block fraudulent orders before they ship and reduce card scheme chargebacks.
  name: Online Payment Fraud and Chargeback Prevention
- description: Risk-scoring login events to detect credential stuffing, breach reuse, and session hijacking attempts in real time.
  name: Account Takeover (ATO) Protection
- description: Detecting customers who systematically exploit refund, return, and goodwill policies across orders and channels.
  name: Refund and Policy Abuse
- description: Scoring voucher and promo redemption events to stop bonus stacking, multi-accounting, and referral fraud.
  name: Promo, Voucher, and Loyalty Abuse
- description: Risk-scoring suppliers, drivers, couriers, sellers, and other marketplace participants to detect collusion and onboarding fraud.
  name: Marketplace and Supplier Fraud
- description: Running EMV 3DS 2.x authentication through Ravelin's 3DS Server with dynamic exemption routing to maximize approval and shift liability where appropriate.
  name: 3D Secure and SCA Optimization
website: https://www.ravelin.com/
---
