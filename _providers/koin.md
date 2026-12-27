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
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 36.5
  scored_at: '2026-12-26'
api_count: 8
apis:
- baseURL: https://www.sp-api.koin.com
  baseurl_source: contract
  description: The Access API from Koin — 1 operation(s) for access.
  name: Koin Access API
  phrasing_intents:
  - id: generate-by-rest
    intent: Generate an authorization token for the resource
    question: How do I get an access token for a resource using the resource endpoint?
  phrasing_ops: 1
  slug: koin-access-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Account Take Over Services API from Koin — 2 operation(s) for account take over services.
  name: Koin Account Take Over Services API
  phrasing_intents:
  - id: atoEvaluationUsingPOST
    intent: Evaluate a transaction for account takeover
    question: How do I send a new transaction to evaluate for account takeover?
  - id: sendAccountTakeOverUpdatesUsingPATCH
    intent: Send updates about an account takeover case
    question: How do I notify a customer about an account takeover case?
  phrasing_ops: 2
  slug: koin-account-take-over-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Availability Services API from Koin — 1 operation(s) for availability services.
  name: Koin Availability Services API
  phrasing_intents:
  - id: availabilityPOST
    intent: Check eligibility for buy now pay later
    question: Is this customer eligible for buy now pay later?
  phrasing_ops: 1
  slug: koin-availability-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Communication Services API from Koin — 1 operation(s) for communication services.
  name: Koin Communication Services API
  phrasing_intents:
  - id: validateAccountPOST
    intent: Validate an account for communications
    question: How do I check that an account is valid before sending a payment communication?
  phrasing_ops: 1
  slug: koin-communication-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Ecommerce API from Koin — 2 operation(s) for ecommerce.
  name: Koin Ecommerce API
  phrasing_intents:
  - id: createPreEvaluationUsingPOST
    intent: Send a transaction for antifraud pre-evaluation
    question: How do I get a fraud risk score before authorizing a payment?
  - id: createEvaluationUsingPOST
    intent: Send a transaction for antifraud evaluation after payment
    question: What do I send to antifraud after a payment has been authorized?
  phrasing_ops: 2
  slug: koin-ecommerce-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Notification Services Sales API from Koin — 1 operation(s) for notification services sales.
  name: Koin Notification Services Sales API
  phrasing_intents:
  - id: notificationPOST
    intent: Confirm or cancel a sale
    question: How do I confirm a sale was finalized?
  phrasing_ops: 1
  slug: koin-notification-services-sales-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: Onboarding Service
  name: Koin Onboarding Services API
  phrasing_intents:
  - id: evaluationUsingPOST
    intent: Send onboarding data
    question: How do I send onboarding data to Koin?
  - id: onboardingStatusUsingGET
    intent: Check an onboarding evaluation's status
    question: Has my onboarding evaluation finished?
  phrasing_ops: 2
  slug: koin-onboarding-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Payment Services API from Koin — 5 operation(s) for payment services.
  name: Koin Payment Services API
  phrasing_intents:
  - id: createPayment
    intent: Create a payment order
    question: How do I create a new payment order for a customer?
  - id: paymentByReferenceIdGET
    intent: Look up a payment by its reference ID
    question: How do I find a payment when I only have the client-generated reference ID?
  - id: paymentByTransactionIdGET
    intent: Look up payments by transaction ID
    question: Which payment orders were made with a given transaction ID?
  - id: capturePayment
    intent: Capture a payment
    question: How do I capture a card payment after it has been authorized?
  - id: paymentByOrderIdGET
    intent: Get a payment order
    question: What are the details of a specific payment order?
  - id: cancelPaymentPUT
    intent: Cancel a payment
    question: How do I cancel a payment that hasn't been captured yet?
  phrasing_ops: 6
  slug: koin-payment-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Payout Services API from Koin — 4 operation(s) for payout services.
  name: Koin Payout Services API
  phrasing_intents:
  - id: getCurrenciesPOST
    intent: List currencies available for crypto payouts
    question: Which cryptocurrencies can I payout to?
  - id: getQuotationsPOST
    intent: Get a cryptocurrency payout quotation
    question: What does a crypto payout quotation cost before I send it?
  - id: createPayoutPOST
    intent: Create a payout
    question: How do I send a payout to a recipient?
  - id: payoutByReferenceIdGET
    intent: Look up a payout by reference ID
    question: Has a payout with a given reference ID been processed?
  - id: payoutByPayoutId
    intent: Get a payout by payout ID
    question: What are the details of a payout I created?
  phrasing_ops: 5
  slug: koin-payout-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Recipient Services Account API from Koin — 1 operation(s) for recipient services account.
  name: Koin Recipient Services Account API
  phrasing_intents:
  - id: RecipientAccountPOST
    intent: Look up recipient account info from a payment key
    question: How do I find the bank account details behind a Pix payment key?
  phrasing_ops: 1
  slug: koin-recipient-services-account-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Refund Services API from Koin — 2 operation(s) for refund services.
  name: Koin Refund Services API
  phrasing_intents:
  - id: createRefundPUTbyOrderId
    intent: Refund an order payment
    question: How do I refund a customer's order payment?
  - id: consultRefundGET
    intent: Get an order refund
    question: Has a refund on my order gone through?
  phrasing_ops: 2
  slug: koin-refund-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Support Services API from Koin — 3 operation(s) for support services.
  name: Koin Support Services API
  phrasing_intents:
  - id: evaluationStatusUsingGET
    intent: Check an antifraud evaluation's status
    question: Has the antifraud evaluation I submitted been completed?
  - id: cancelEvaluationUsingDELETE
    intent: Cancel an antifraud evaluation
    question: How do I cancel an antifraud evaluation because the order was canceled?
  - id: sendEvaluationUpdatesUsingPATCH
    intent: Send antifraud notifications
    question: How do I report a chargeback on an evaluated transaction?
  - id: healthCheckUsingGET
    intent: Check antifraud service health
    question: Is the antifraud service up and responding?
  phrasing_ops: 4
  slug: koin-support-services-api
- baseURL: https://api-sandbox.koin.com.br
  baseurl_source: declared
  description: The Tokenize Services API from Koin — 1 operation(s) for tokenize services.
  name: Koin Tokenize Services API
  phrasing_intents:
  - id: tokenizeCardPOST
    intent: Create a secure token from a card
    question: How do I turn a card number into a token I can charge?
  phrasing_ops: 1
  slug: koin-tokenize-services-api
- baseURL: https://www.sp-api.koin.com
  baseurl_source: contract
  description: The Payment Request API from Koin — 2 operation(s) for payment request.
  name: Koin Payment Request API
  phrasing_intents:
  - id: check
    intent: Check a BNPL payment request
    question: Can I check whether a customer qualifies for a buy-now-pay-later plan?
  - id: include
    intent: Include an order in a payment request
    question: How do I add an order to a BNPL payment request?
  phrasing_ops: 2
  slug: koin-payment-request-api
artifact_total: 41
asyncapis:
- description: ''
  name: Koin Payments Webhooks
  slug: koin-payments-webhooks
collections:
- collection_type: open
  name: Antifraud Access API
  slug: open-koin-access-api
- collection_type: open
  name: Antifraud Access Account Take Over Services API
  slug: open-koin-account-take-over-services-api
- collection_type: open
  name: Antifraud Access Availability Services API
  slug: open-koin-availability-services-api
- collection_type: open
  name: Antifraud Access Communication Services API
  slug: open-koin-communication-services-api
- collection_type: open
  name: Antifraud Access Ecommerce API
  slug: open-koin-ecommerce-api
- collection_type: open
  name: Antifraud Access Notification Services Sales API
  slug: open-koin-notification-services-sales-api
- collection_type: open
  name: Antifraud Access Onboarding Services API
  slug: open-koin-onboarding-services-api
- collection_type: open
  name: Antifraud Access Payment Service Provider API
  slug: open-koin-payment-service-provider-api
- collection_type: open
  name: Antifraud Access Payment Services API
  slug: open-koin-payment-services-api
- collection_type: open
  name: Antifraud Access PaymentRequest API
  slug: open-koin-paymentrequest-api
- collection_type: open
  name: Antifraud Access Payout Services API
  slug: open-koin-payout-services-api
- collection_type: open
  name: Antifraud Access Recipient Services Account API
  slug: open-koin-recipient-services-account-api
- collection_type: open
  name: Antifraud Access Refund Services API
  slug: open-koin-refund-services-api
- collection_type: open
  name: Antifraud Access Support Services API
  slug: open-koin-support-services-api
- collection_type: open
  name: Antifraud Access Tokenize Services API
  slug: open-koin-tokenize-services-api
- collection_type: open
  name: Antifraud Access WireTransfer API
  slug: open-koin-wiretransfer-api
common:
- group: commercial
  href: https://artifacts.apis.io/koin/plans/koin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koin-plans-pricing.yml
- group: other
  title: Despegar
  type: ParentCompany
  url: https://apis.io/providers/despegar/
- group: other
  href: https://artifacts.apis.io/koin/capabilities/koin-capability-edges.yml
  title: Koin Business Capability Map
  type: CapabilityMap
  url: capabilities/koin-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/koin/overlays/koin-antifraud-ato-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/koin-antifraud-ato-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.koin.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.koin.com.br/docs/security-scheme
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.koin.com.br/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.koin.com.br/docs/integration-requirements
- group: company
  title: ''
  type: Website
  url: https://www.koin.com.br/
- group: operate
  title: ''
  type: Support
  url: https://www.koin.com.br/atendimento
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.koin.com.br/faq-b2b
- group: company
  title: ''
  type: Blog
  url: https://www.koin.com.br/conteudos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koinlatam
- group: commercial
  title: ''
  type: Pricing
  url: https://www.koin.com.br/plataforma-de-pagamentos-b2b
- group: start
  title: ''
  type: SignUp
  url: https://koin-prod.us.auth0.com/u/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termos.koin.com.br/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koin.com.br/politica-de-privacidade
- group: auth
  href: https://artifacts.apis.io/koin/authentication/koin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/koin-authentication.yml
- group: design
  href: https://artifacts.apis.io/koin/conventions/koin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/koin-conventions.yml
- group: design
  href: https://artifacts.apis.io/koin/conventions/koin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/koin-conventions.yml
- group: design
  href: https://artifacts.apis.io/koin/errors/koin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/koin-problem-types.yml
- group: build
  href: https://artifacts.apis.io/koin/errors/koin-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/koin-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/koin/asyncapi/koin-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/koin-payments-webhooks.yml
- group: design
  href: https://artifacts.apis.io/koin/lifecycle/koin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/koin-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://koin.statuspage.io/
- group: operate
  href: https://artifacts.apis.io/koin/changelog/koin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/koin-changelog.yml
- group: start
  href: https://artifacts.apis.io/koin/sandbox/koin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/koin-sandbox.yml
- group: build
  href: https://artifacts.apis.io/koin/packages/koin-packages.yml
  title: ''
  type: Packages
  url: packages/koin-packages.yml
- group: build
  href: https://artifacts.apis.io/koin/packages/koin-packages.yml
  title: ''
  type: SDKs
  url: packages/koin-packages.yml
- group: design
  href: https://artifacts.apis.io/koin/components/koin-components.yml
  title: ''
  type: Components
  url: components/koin-components.yml
- group: design
  href: https://artifacts.apis.io/koin/data-model/koin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/koin-data-model.yml
- group: design
  href: https://artifacts.apis.io/koin/conformance/koin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/koin/mcp/koin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/koin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/koin/llms/koin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koin-llms.txt
- group: agent
  href: https://artifacts.apis.io/koin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/koin/security/koin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/koin/terms/koin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koin/eligibility/koin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koin-eligibility.yml
created: '2026-07-17'
description: Koin is a Brazilian payments and fraud-prevention provider operating across Latin America, offering merchants a single private-key API for BNPL ("Pix Parcelado" / installment payments without a card), instant Pix, card payments with anti-fraud, crypto and Pix payouts, refunds, cancellations and account-validation. Its Antifraud API scores e-commerce, wire-transfer and account-takeover events with device fingerprinting, 3-D Secure and strategy-based recovery, while an Onboarding API registers merchants. Koin publishes a ReadMe-hosted developer portal with OpenAPI 3 contracts, first-party Magento 2, WooCommerce, VTEX, Shopify, Wake, Nuvemshop and Tiendanube plugins, and iOS/Android checkout SDKs. Founded in Brazil and backed by Speedinvest (2018), Koin was acquired by Despegar in 2020.
finops:
- has_sources: true
  method: derived
  name: Koin Finops
  primary_unit: transaction
  service_category: ''
  slug: koin-finops
  template: false
image: https://framerusercontent.com/images/PkgidZslCNXkKXqoQ6oHqtcYHo.png
layout: provider
modified: '2026-07-19'
name: Koin
nav: Providers
network: true
overview: 'Koin publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Access API, Account Take Over Services API, Availability Services API, and 11 more. Tagged areas include Payments, Fraud Prevention, Buy Now Pay Later, Pix, and E-Commerce.


  The Koin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Koin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Koin Plans Pricing
  plan_count: 3
  slug: koin-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Koin API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 9
    warn: 14
  slug: koin-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 18.2
    contract_quality: 56.9
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    conformance: derived
    contracts:
      callable: 85.7
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/koin/koin-2026-07-25T224112.png
security:
- kind: authentication
  name: Koin Authentication
  slug: koin-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Koin Domain Security
  slug: koin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Charge a card with Koin anti-fraud
  slug: koin-charge-card-with-antifraud
  url: https://artifacts.apis.io/koin/skills/koin-charge-card-with-antifraud.md
- name: Collect a Pix payment and refund it
  slug: koin-collect-and-refund-pix
  url: https://artifacts.apis.io/koin/skills/koin-collect-and-refund-pix.md
- name: Offer Koin BNPL installments at checkout
  slug: koin-offer-bnpl-installments
  url: https://artifacts.apis.io/koin/skills/koin-offer-bnpl-installments.md
- name: Run a Koin anti-fraud evaluation
  slug: koin-run-antifraud-evaluation
  url: https://artifacts.apis.io/koin/skills/koin-run-antifraud-evaluation.md
- name: Send a Koin payout by Pix or crypto
  slug: koin-send-payout
  url: https://artifacts.apis.io/koin/skills/koin-send-payout.md
slug: koin
tags:
- Payments
- Fraud Prevention
- Buy Now Pay Later
- Pix
- E-Commerce
- Financial Services
- Brazil
- Latin America
- Checkout
- Company
website: https://www.koin.com.br/
---
