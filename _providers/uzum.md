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
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Banking-as-a-Service JSON-RPC 2.0 API that lets partners embed payments, transfers and account and card operations inside Uzbekistan's national payment system. Covers account balance, history and atta
  name: Uzum BaaS Payment Hub
  slug: uzum-payment-hub-baas
- description: Seller-cabinet API for Uzum Market used to synchronise marketplace orders, inventory and prices for both Fulfilment by Operator (FBO) and Fulfilment by Seller (FBS) models. Access requires an API toke
  name: Uzum Market Seller API
  slug: uzum-market-seller
- baseURL: https://merchants-api.uzumnasiya.uz
  baseurl_source: contract
  description: The API MFO API from Uzum — 8 operation(s) for api mfo.
  name: Uzum API MFO API
  phrasing_intents:
  - id: checkBuyerStatus
    intent: Check a buyer's eligibility and plans
    question: Is a customer eligible for installment plans and what plans are available?
  - id: calculateOrder
    intent: Calculate installment plans for a cart
    question: What installment plans can I offer for a customer's cart before creating a contract?
  - id: createOrder
    intent: Create an installment contract
    question: How do I create a new installment contract for a customer?
  - id: checkContractStatus
    intent: Check an installment contract's status
    question: Has a customer's installment contract been signed yet?
  - id: confirmContract
    intent: Activate an installment contract
    question: How do I activate an installment contract after the customer signs it?
  - id: cancelContract
    intent: Cancel an installment contract
    question: Can I cancel an installment contract entirely?
  - id: sendContractSmsCode
    intent: Send an activation code for a contract
    question: How do I send a four-digit SMS code to activate a contract?
  - id: verifyContractSmsCode
    intent: Confirm an activation code
    question: How do I confirm the four-digit code a customer entered for a contract?
  phrasing_ops: 8
  slug: uzum-api-mfo-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The Auxiliary Methods API from Uzum — 4 operation(s) for auxiliary methods.
  name: Uzum Auxiliary Methods API
  phrasing_intents:
  - id: purchase_receipt_api_v1_acquiring_purchaseReceipt_post
    intent: Fiscalize a prepaid receipt
    question: How do I send a prepaid receipt for fiscalization?
  - id: get_order_status_api_v1_payment_getOrderStatus_post
    intent: Check a payment's status
    question: Is a customer's payment approved yet?
  - id: get_operation_state_api_v1_payment_getOperationState_post
    intent: Check an operation's status
    question: What is the status of a payment operation?
  - id: get_merchant_receipts_api_v1_payment_getReceipts_post
    intent: Get receipts for an order
    question: Where can I see the receipts for an order?
  phrasing_ops: 4
  slug: uzum-auxiliary-methods-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The Back-to-back Payment API from Uzum — 1 operation(s) for back-to-back payment.
  name: Uzum Back-to-back Payment API
  phrasing_intents:
  - id: get_merchant_certificate_api_v1_acquiring_getMerchantCertificate_post
    intent: Get the acquiring encryption certificate
    question: Where do I get the encryption certificate and fingerprint for my terminal?
  phrasing_ops: 1
  slug: uzum-back-to-back-payment-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: This method allows you to check the basic functionality and availability of the fiscalization service.
  name: Uzum Check Service Status API
  phrasing_intents:
  - id: health_health_get
    intent: Check the fiscalization service status
    question: Is the Uzum fiscalization service up right now?
  phrasing_ops: 1
  slug: uzum-check-service-status-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The Common methods API from Uzum — 5 operation(s) for common methods.
  name: Uzum Common methods API
  phrasing_intents:
  - id: convert
    intent: Get cross-border currency conversion rates
    question: How many Uzbek soms will I get for one US dollar?
  - id: transferStatus
    intent: Check a cross-border transfer's status
    question: Has my partner's cross-border transfer been received yet?
  - id: transferList
    intent: List cross-border transfers
    question: What cross-border transfers did I send in the last two months?
  - id: getClosingBalance
    intent: Get the partner account closing balance
    question: What is my partner account's closing balance?
  - id: getAccountOperations
    intent: Get partner account transactions
    question: What transactions have been posted to my partner account?
  phrasing_ops: 5
  slug: uzum-common-methods-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: Methods for cross-border payments for services in Uzbekistan
  name: Uzum Cross-border payments API
  phrasing_intents:
  - id: checkService
    intent: Check the amount of a cross-border payment
    question: How much will a cross-border payment cost before I commit?
  - id: checkPayment
    intent: Create and check a cross-border payment
    question: How do I create a cross-border payment and check it at the same time?
  - id: confirmPayment
    intent: Confirm a cross-border payment
    question: How do I confirm a cross-border payment once it's created?
  - id: getPaymentStatus
    intent: Get a cross-border payment's status
    question: Has my cross-border payment gone through?
  - id: getServiceList
    intent: List cross-border payment services
    question: Which cross-border payment services are available to me?
  - id: getPaymentList
    intent: List cross-border payments
    question: Which cross-border payments have I made in the last two months?
  phrasing_ops: 6
  slug: uzum-cross-border-payments-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: In this section, the API provides methods for working with fiscal receipts. `/v2/receipt` method allows you to register a sale operation and generate a fiscal receipt that complies with all legal requ
  name: Uzum Fiscalization API
  phrasing_intents:
  - id: fiscal_receipt_generation_fiscal_receipt_generation_post
    intent: Fiscalize a sales receipt
    question: How do I send a cash and card sale to the tax authority?
  - id: fiscal_receipt_refund_fiscal_receipt_refund_post
    intent: Fiscalize a refund receipt
    question: How do I register a refund with the tax authority?
  - id: get_receipt_url
    intent: Get a link to a fiscal receipt
    question: Where can I get a link to a fiscal receipt after it's registered?
  phrasing_ops: 3
  slug: uzum-fiscalization-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: Methods for transfers from Uzbekistan
  name: Uzum From Uzbekistan API
  phrasing_intents:
  - id: checkDebit
    intent: Register a cross-border transfer and send an OTP
    question: How do I send an international transfer from Uzbekistan and get an SMS code?
  - id: resendOTP
    intent: Resend a cross-border transfer OTP
    question: My customer didn't get the one-time code for a cross-border transfer, can I resend it?
  - id: confirmDebit
    intent: Confirm a cross-border transfer with an OTP
    question: How do I confirm a cross-border transfer after receiving the SMS code?
  - id: cancelDebit
    intent: Cancel a cross-border transfer that failed to credit
    question: Can I reverse a transfer that was debited but not credited?
  phrasing_ops: 4
  slug: uzum-from-uzbekistan-api
- baseURL: https://remit-core.ipt-merch.com
  baseurl_source: contract
  description: Auxiliary Information Methods
  name: Uzum Information retrieval API
  phrasing_intents:
  - id: convert
    intent: Convert an amount and get the exchange rate
    question: What will the recipient receive if I send a certain amount in another currency?
  - id: getBanks
    intent: Find banks an Uzbek recipient can be credited to
    question: Which banks can I credit a phone number in Uzbekistan to?
  - id: getBalance
    intent: Check the partner account balance
    question: What is my partner account balance right now?
  phrasing_ops: 3
  slug: uzum-information-retrieval-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The Managing Credit Cards Bindings API from Uzum — 3 operation(s) for managing credit cards bindings.
  name: Uzum Managing Credit Cards Bindings API
  phrasing_intents:
  - id: merchant_pay_api_v1_payment_merchantPay_post
    intent: Confirm a back-to-back payment
    question: How do I confirm a payment that was already authorized?
  - id: get_bindings_api_v1_acquiring_getBindings_post
    intent: List a customer's card bindings
    question: Which cards are bound to a customer?
  - id: unbind_card_api_v1_acquiring_unBindCard_post
    intent: Unbind a customer's card
    question: How do I unbind a card from a customer?
  phrasing_ops: 3
  slug: uzum-managing-credit-cards-bindings-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: QR CRM methods that are used to create an order, check the status of the order and transfer links to the fiscal receipt and cancel payment transactions.
  name: Uzum Methods API
  phrasing_intents:
  - id: create_order
    intent: Create a Dynamic QR order
    question: How do I create a Dynamic QR payment order for a customer?
  - id: check_order
    intent: Check a Dynamic QR order's status
    question: Has a Dynamic QR order been paid yet?
  - id: fiscal
    intent: Send a fiscal receipt link for a Dynamic QR payment
    question: How do I send the fiscal receipt link for a Dynamic QR payment?
  - id: reversal
    intent: Reverse a Dynamic QR payment
    question: How do I cancel a Dynamic QR payment transaction?
  - id: cancel_order
    intent: Cancel a Dynamic QR order
    question: How do I cancel a Dynamic QR order before it is paid?
  - id: payment
    intent: Create an Apelsin Pay payment
    question: How do I create a payment through Apelsin Pay?
  - id: postApiApelsinPayMerchantPaymentFiscal
    intent: Send a fiscal receipt link for an Apelsin Pay payment
    question: How do I send the fiscal receipt link for an Apelsin Pay payment?
  - id: putApiApelsinPayMerchantV2PaymentReversalByOrderId
    intent: Cancel an Apelsin Pay payment by order ID
    question: How do I cancel an Apelsin Pay payment using the order ID?
  phrasing_ops: 9
  slug: uzum-methods-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The One-Step Payment API from Uzum — 2 operation(s) for one-step payment.
  name: Uzum One-Step Payment API
  phrasing_intents:
  - id: register_payment_api_v1_payment_register_post
    intent: Register a one-step payment
    question: How do I register a one-step payment for a customer?
  - id: refund_api_v1_acquiring_refund_post
    intent: Refund a completed order
    question: How do I refund a completed order with a partial amount?
  phrasing_ops: 2
  slug: uzum-one-step-payment-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The partner API from Uzum — 2 operation(s) for partner.
  name: Uzum Partner API
  phrasing_intents:
  - id: convert_api_v1_partner_convert_post
    intent: Convert partner funds between currencies
    question: How do I convert a partner's funds from one currency to another?
  - id: limits_api_v1_partner_limits_post
    intent: Convert an amount into Uzbek som using a partner rate
    question: Can my partner account convert USD into UZS at a fixed rate?
  phrasing_ops: 2
  slug: uzum-partner-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: 'The method is designed to send information about payments made using QR codes directly to the tax authority. Using this method allows automating the fiscalization process for payments made at offline '
  name: Uzum Submit QR Code Payment Receipt to Tax Authorities API
  phrasing_intents:
  - id: save_qr_code_url_save_qr_code_url_post
    intent: Submit a QR payment receipt to tax authorities
    question: How do I submit a QR code payment receipt to Uzbekistan's tax authority?
  phrasing_ops: 1
  slug: uzum-submit-qr-code-payment-receipt-to-tax-authorities-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: Methods for transfers to Uzbekistan
  name: Uzum To Uzbekistan API
  phrasing_intents:
  - id: getReceiverCardsByPhone
    intent: List cards linked to a phone number
    question: Which cards can I send money to from a phone number?
  - id: getReceiverCardsByPAN
    intent: Look up a card by PAN
    question: Can I find a recipient's card details from its number?
  - id: getReceiverBanksList
    intent: List banks where a phone has cards
    question: Which banks hold cards for a given phone number?
  - id: checkCredit
    intent: Check if a transfer to Uzbekistan is possible
    question: Can I send money to Uzbekistan from my country?
  - id: confirmCredit
    intent: Confirm a transfer to Uzbekistan
    question: How do I confirm a cross-border transfer once it's approved?
  phrasing_ops: 5
  slug: uzum-to-uzbekistan-api
- baseURL: https://remit-core.ipt-merch.com
  baseurl_source: contract
  description: Methods used in the transfer process
  name: Uzum Transfer process API
  phrasing_intents:
  - id: registerTransfer
    intent: Register a transfer
    question: How do I start a new transfer by registering it?
  - id: processTransfer
    intent: Start processing a registered transfer
    question: How do I kick off processing of a transfer I already registered?
  - id: getStatus
    intent: Get a transfer's status
    question: Has my transfer been processed yet, and what is its current status?
  - id: confirm
    intent: Confirm a transfer with an OTP
    question: How do I confirm a transfer using the one-time password the client received?
  - id: resendOtp
    intent: Resend the OTP for a transfer
    question: What should I do if the client never got the OTP for a transfer?
  - id: cancel
    intent: Cancel a processed transfer
    question: Can I cancel a debit transfer that has already been processed?
  phrasing_ops: 6
  slug: uzum-transfer-process-api
- baseURL: https://crossborder.transfer.uz
  baseurl_source: declared
  description: The Two-Step Payment API from Uzum — 2 operation(s) for two-step payment.
  name: Uzum Two-Step Payment API
  phrasing_intents:
  - id: complete_api_v1_acquiring_complete_post
    intent: Confirm a two-step payment
    question: How do I confirm a two-step payment after the customer's card is authorized?
  - id: reverse_api_v1_acquiring_reverse_post
    intent: Reverse an authorized payment
    question: How do I cancel a payment that is still authorized?
  phrasing_ops: 2
  slug: uzum-two-step-payment-api
artifact_total: 32
asyncapis:
- description: ''
  name: Uzum Merchant Webhooks
  slug: uzum-merchant-webhooks
common:
- group: other
  href: https://artifacts.apis.io/uzum/capabilities/uzum-capability-edges.yml
  title: Uzum Business Capability Map
  type: CapabilityMap
  url: capabilities/uzum-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://uzum.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.uzumbank.uz/en/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uzumbank.uz/en/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.uzumbank.uz/en/checkout
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.uzumbank.uz/en/paymenthub/testing/getting-started/
- group: start
  title: ''
  type: SignUp
  url: https://merchants.uzumbank.uz/en/
- group: company
  title: ''
  type: Blog
  url: https://uzum.com/en/press-center/news-and-press-releases/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uzum.com/en/privacy-and-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uzum.com/en/privacy-and-terms/
- group: operate
  title: ''
  type: Support
  url: https://uzum.com/en/contacts/
- group: build
  title: ''
  type: Postman
  url: https://developer.uzumbank.uz/remitcore/remitcore_postman_collection_credit.json
- group: build
  href: https://artifacts.apis.io/uzum/packages/uzum-packages.yml
  title: ''
  type: Packages
  url: packages/uzum-packages.yml
- group: agent
  href: https://artifacts.apis.io/uzum/mcp/uzum-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/uzum-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uzum/llms/uzum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uzum-llms.txt
- group: other
  href: https://artifacts.apis.io/uzum/overlays/uzum-checkout-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uzum-checkout-overlay.yaml
- group: design
  href: https://artifacts.apis.io/uzum/conformance/uzum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uzum-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uzum/conformance/uzum-conformance.yml
  title: ''
  type: Compliance
  url: conformance/uzum-conformance.yml
- group: design
  href: https://artifacts.apis.io/uzum/errors/uzum-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uzum-problem-types.yml
- group: build
  href: https://artifacts.apis.io/uzum/errors/uzum-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/uzum-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/uzum/lifecycle/uzum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uzum-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/uzum/authentication/uzum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uzum-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uzum/security/uzum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uzum-domain-security.yml
- group: start
  href: https://artifacts.apis.io/uzum/sandbox/uzum-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uzum-sandbox.yml
- group: design
  href: https://artifacts.apis.io/uzum/conventions/uzum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uzum-conventions.yml
- group: operate
  href: https://artifacts.apis.io/uzum/changelog/uzum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uzum-changelog.yml
- group: design
  href: https://artifacts.apis.io/uzum/data-model/uzum-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uzum-data-model.yml
- group: design
  href: https://artifacts.apis.io/uzum/asyncapi/uzum-merchant-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uzum-merchant-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/uzum/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/uzum/plans/uzum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uzum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uzum/rate-limits/uzum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uzum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uzum/terms/uzum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uzum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uzum/privacy/uzum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uzum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uzum/eligibility/uzum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uzum-eligibility.yml
created: '2026-09-02'
description: 'Uzum is an Uzbekistan-based digital ecosystem headquartered in Tashkent that bundles e-commerce, fintech and digital banking into a single group: Uzum Market (the country''s largest online marketplace), Uzum Tezkor (rapid food and grocery delivery), Uzum Bank (a licensed digital bank), and Uzum Nasiya (consumer BNPL / installment lending). Its developer-facing API surface is published by Uzum Bank at developer.uzumbank.uz, where nine OpenAPI contracts and a JSON-RPC 2.0 Banking-as-a-Service hub cover card acquiring (Uzum Checkout), QR and cash-register payments (Uzum Fast Pay, Dynamic QR), tax receipt fiscalization to the Uzbek State Tax Committee (Uzum Fiscalization), inbound and outbound cross-border money transfer (Uzum CrossBorder Transfer, Remit Core), installment contract origination (Uzum Nasiya Partner API), in-app merchant billing (Merchant API webhooks) and FX rate quoting (RateKeeper). Uzum Market additionally operates a seller-cabinet API at api-seller.uzum.uz for
  FBO/FBS order, inventory and price synchronization, which is credential-gated. All Uzum Bank API programs are onboarded through an account manager rather than self-service signup.'
finops:
- has_sources: true
  method: derived
  name: Uzum Finops
  primary_unit: ''
  service_category: ''
  slug: uzum-finops
  template: true
image: https://developer.uzumbank.uz/en/img/logo.svg
layout: provider
modified: '2026-09-02'
name: Uzum
nav: Providers
network: true
overview: 'Uzum publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including API MFO API, Auxiliary Methods API, Back-to-back Payment API, and 16 more. Tagged areas include Company, Payments, Banking, Financial Services, and E-Commerce.


  The Uzum catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Uzum''s developer surface includes documentation, API reference, getting-started guide, signup flow, engineering blog, support, authentication, and 27 more developer resources.'
plans:
- name: Uzum Plans Pricing
  plan_count: 0
  slug: uzum-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Uzum Rate Limits
  slug: uzum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Uzum API Rules
  rule_count: 54
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 17
  slug: uzum-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 56.4
    discoverability: 71.4
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    conformance: derived
    contracts:
      callable: 17.6
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uzum/uzum-2026-10-11T131542.png
security:
- kind: authentication
  name: Uzum Authentication
  slug: uzum-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Uzum Domain Security
  slug: uzum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: uzum-accept-card-payment
  slug: uzum-accept-card-payment
  url: https://artifacts.apis.io/uzum/skills/uzum-accept-card-payment.md
- name: uzum-fiscalize-a-receipt
  slug: uzum-fiscalize-a-receipt
  url: https://artifacts.apis.io/uzum/skills/uzum-fiscalize-a-receipt.md
- name: uzum-offer-installments
  slug: uzum-offer-installments
  url: https://artifacts.apis.io/uzum/skills/uzum-offer-installments.md
- name: uzum-receive-in-app-payments
  slug: uzum-receive-in-app-payments
  url: https://artifacts.apis.io/uzum/skills/uzum-receive-in-app-payments.md
- name: uzum-send-cross-border-transfer
  slug: uzum-send-cross-border-transfer
  url: https://artifacts.apis.io/uzum/skills/uzum-send-cross-border-transfer.md
- name: uzum-take-qr-payment-at-pos
  slug: uzum-take-qr-payment-at-pos
  url: https://artifacts.apis.io/uzum/skills/uzum-take-qr-payment-at-pos.md
slug: uzum
tags:
- Company
- Payments
- Banking
- Financial Services
- E-Commerce
- Marketplace
- Money Transfer
- Remittances
- Buy Now Pay Later
- Acquiring
- QR Payments
- Fiscalization
- Banking as a Service
- Uzbekistan
- Central Asia
website: https://uzum.com/en/
---
