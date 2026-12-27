---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: PayU Agentic Access
  operation_count: 47
  slug: payu-agentic-access
  summary_line: 47 operations · 29 acting
api_count: 1
apis:
- description: REST API for payment processing in India. Supports hosted checkout, payment links, recurring payments, subscription management, save cards / vault, split settlements, wallet operations, cross-border p
  name: PayU India REST API
  slug: payu-india-rest-api
- description: REST API for payment processing across Latin America including Argentina, Brazil, Chile, Colombia, Mexico, and Peru. Supports payments, refunds, recurring charges, installment financing, and the Prici
  name: PayU Latam Payments API
  slug: payu-latam-payments-api
- description: Enterprise-grade payment orchestration API powered by PaymentsOS. Provides a single entry point for processing payments across multiple provider connections with dynamic routing. Supports charge, auth
  name: PayU Enterprise API (PaymentsOS)
  slug: payu-enterprise-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Authentication involves generating an OAuth token, which is used for further communication with PayU servers. To create a standard OAuth token, you will need <code>client_id</code> and <code>client_se
  name: PayU Authorize API
  phrasing_intents:
  - id: oauth
    intent: Create an OAuth token
    question: How do I get an access token to call the PayU API?
  phrasing_ops: 1
  slug: payu-authorize-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Retrieve available card installments options for specific card. For merchants operating on the Romanian market (Requires contact with a Payu representative first).
  name: PayU Card Installments API
  phrasing_intents:
  - id: retrieve-card-installments
    intent: Get card installment options for a BIN
    question: Which card installment options are available for a given BIN?
  phrasing_ops: 1
  slug: payu-card-installments-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: According to regulations in the European Union countries, payment service providers and parties providing currency conversion services at the point of sale are obliged to express the total currency co
  name: PayU FX-Reference API
  phrasing_intents:
  - id: retrieve-reference-rates
    intent: Get daily FX reference rates
    question: What is the daily FX reference rate for a currency pair?
  phrasing_ops: 1
  slug: payu-fx-reference-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: In PayU, as a marketplace, you have the capability to manage various aspects of your submerchants.
  name: PayU Marketplace-Seller API
  phrasing_intents:
  - id: retrieve-seller-status
    intent: Check a submerchant's verification status
    question: Has my submerchant been verified yet?
  - id: retrieve-seller-balance
    intent: Get a submerchant's balance
    question: How much money is in a submerchant's balance?
  - id: retrieve-seller-operation-history
    intent: List a submerchant's transaction history
    question: What transactions have happened on a submerchant's account?
  - id: transfer-funds-from-seller-to-marketplace-balance
    intent: Move funds from a submerchant to the marketplace
    question: How do I move a submerchant's funds into the marketplace balance?
  - id: transfer-funds-from-marketplace-to-seller-balance
    intent: Credit a seller from the marketplace balance
    question: How do I pay out money from the marketplace's own balance to a seller's balance?
  phrasing_ops: 5
  slug: payu-marketplace-seller-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: PayU is required by the Anti-Money Laundering Act to verify customers in this context. For this purpose, we provide a collection of endpoints to make it easier for you to verify sellers.
  name: PayU Marketplace-Verification API
  phrasing_intents:
  - id: retrieve-marketplace-verification-advice
    intent: Check if a company or person is registered
    question: Has this company already been registered in PayU?
  - id: retrieve-marketplace-verification-status
    intent: Get the status of an AML verification
    question: Has a particular AML verification been completed?
  - id: create-marketplace-verification
    intent: Start a seller verification
    question: How do I start the AML verification for a new seller?
  - id: add-sellers-data
    intent: Send a seller's details
    question: How do I submit the business details of a submerchant?
  - id: add-associates-data
    intent: Add a company representative or beneficiary
    question: How do I record a director or beneficiary for an AML verification in PayU?
  - id: add-files
    intent: Upload documents
    question: How do I upload supporting documents for a verification?
  - id: add-sellers-documents
    intent: Upload a seller's company documents
    question: How do I upload a company's articles of incorporation?
  - id: add-associates-documents
    intent: Upload documents for an associate
    question: How do I upload an ID or passport for a beneficiary?
  phrasing_ops: 14
  slug: payu-marketplace-verification-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: We can convert your customers' payments to the currency of your shop set up with PayU.
  name: PayU MCP API
  phrasing_intents:
  - id: retrieve-rate-table
    intent: Get currency conversion rates
    question: What is the current exchange rate for EUR to USD?
  phrasing_ops: 1
  slug: payu-mcp-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: 'Order is the basic payment request for the standard integration with PayU. > If the response to the payment creation request is returned with an **HTTP 200** status and in HTML format, make sure that '
  name: PayU Order API
  phrasing_intents:
  - id: create-an-order
    intent: Create an order
    question: How do I create a new order in PayU?
  - id: retrieve-an-order
    intent: Get an order's status and details
    question: What is the status of an order I created?
  - id: cancel-an-order
    intent: Cancel an order
    question: How do I cancel an order that hasn't been paid yet?
  - id: capture-authorized-order
    intent: Capture an authorized order
    question: How do I capture a payment that was authorized but not yet settled?
  - id: capture-authorized-order-deprecated
    intent: Complete an authorized order (deprecated)
    question: Is there a deprecated way to finish an authorized order by setting its status to COMPLETED?
  - id: retrieve-a-transaction
    intent: Get the transactions for an order
    question: Which transactions were created for a given order?
  phrasing_ops: 6
  slug: payu-order-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Below are the endpoints that enable you to create the necessary entities (Firm, Url, Shop, POS) for your partner.
  name: PayU Partner-Merchant-Registration API
  phrasing_intents:
  - id: create-a-firm
    intent: Register a new merchant firm
    question: How do I register a new legal entity as a merchant partner?
  - id: create-a-url-for-the-partners-firm
    intent: Add a URL for a merchant firm
    question: How do I add a website URL to a merchant firm?
  - id: create-a-shop-for-the-partner
    intent: Create a shop for a merchant firm
    question: How do I create a shop under a merchant firm?
  - id: create-pos-for-partner
    intent: Create a point of sale for a shop
    question: How do I create a point of sale for a merchant shop?
  - id: retrieve-partners-pos-data
    intent: Get a point of sale's details
    question: What details are stored for a merchant's point of sale?
  - id: create-a-user
    intent: Add a user to a merchant firm
    question: How do I add another user to a merchant firm?
  phrasing_ops: 6
  slug: payu-partner-merchant-registration-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Retrieving payment methods allows you to remove the threat of presenting a disabled payment method with white-label integration. It also gives you the ability to retrieve stored tokens and customer ca
  name: PayU Payment-Methods API
  phrasing_intents:
  - id: retrieve-payment-methods
    intent: List available payment methods
    question: Which payment methods can I offer my customers?
  phrasing_ops: 1
  slug: payu-payment-methods-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: To widthraw funds from the PayU account you need to create a payout.
  name: PayU Payout API
  phrasing_intents:
  - id: create-a-payout
    intent: Create a payout
    question: How do I send a payout to a beneficiary?
  - id: retrieve-a-payout
    intent: Get a payout
    question: What is the status of a payout I created?
  phrasing_ops: 2
  slug: payu-payout-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Payment Facilitator (PF) is an advanced form of partnership where PayU cedes much of its own responsibilities, like e.g. Know Your Customer (KYC) and verification, customer support and settlement (pay
  name: PayU PF-Submerchant-Registration API
  phrasing_intents:
  - id: create-a-submerchant
    intent: Create a sub-merchant
    question: How do I register a sub-merchant under my firm?
  - id: update-submerchants-data
    intent: Update a sub-merchant's data
    question: Can I change a sub-merchant's details after registration?
  - id: retrieve-submerchant-data
    intent: Get a sub-merchant's data
    question: What details are stored for a sub-merchant?
  phrasing_ops: 3
  slug: payu-pf-submerchant-registration-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: The PayU system fully supports refunds for the processed payments, the balance of which is transferred directly to the buyer's account.
  name: PayU Refund API
  phrasing_intents:
  - id: create-a-refund
    intent: Refund an order
    question: How do I refund an order through PayU?
  - id: retrieve-all-refunds-for-the-specified-order
    intent: List refunds on an order
    question: Which refunds have been issued against a particular order?
  - id: retrieve-specific-refund
    intent: Get one refund on an order
    question: What are the details of a specific refund on an order?
  phrasing_ops: 3
  slug: payu-refund-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Shop is the main entity in the management panel. It is the place where you can manage incoming transactions processed by PayU.
  name: PayU Shop API
  phrasing_intents:
  - id: retrieve-shop-data
    intent: Get a shop's balance and details
    question: How much money is in my PayU shop?
  phrasing_ops: 1
  slug: payu-shop-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: Statements in PayU are comprehensive reports that provide a detailed summary of completed purchase transactions, refunds, and payouts.
  name: PayU Statements API
  phrasing_intents:
  - id: retrieve-statement
    intent: Download a statement file
    question: How do I download a statement report from PayU?
  phrasing_ops: 1
  slug: payu-statements-api
- baseURL: https://secure.payu.com
  baseurl_source: declared
  description: With tokenization, we are confident that your customers' card data is protected from third parties.
  name: PayU Token API
  phrasing_intents:
  - id: delete-a-token
    intent: Delete a stored card token
    question: How do I remove a saved card token from a customer's account?
  phrasing_ops: 1
  slug: payu-token-api
artifact_total: 44
collections:
- collection_type: open
  name: PayU GPO Europe REST Authorize API
  slug: open-payu-authorize-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Card Installments API
  slug: open-payu-card-installments-api
- collection_type: open
  name: PayU GPO Europe REST Authorize FX-Reference API
  slug: open-payu-fx-reference-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Marketplace-Seller API
  slug: open-payu-marketplace-seller-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Marketplace-Verification API
  slug: open-payu-marketplace-verification-api
- collection_type: open
  name: PayU GPO Europe REST Authorize MCP API
  slug: open-payu-mcp-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Order API
  slug: open-payu-order-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Partner-Merchant-Registration API
  slug: open-payu-partner-merchant-registration-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Payment-Methods API
  slug: open-payu-payment-methods-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Payout API
  slug: open-payu-payout-api
- collection_type: open
  name: PayU GPO Europe REST Authorize PF-Submerchant-Registration API
  slug: open-payu-pf-submerchant-registration-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Refund API
  slug: open-payu-refund-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Shop API
  slug: open-payu-shop-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Statements API
  slug: open-payu-statements-api
- collection_type: open
  name: PayU GPO Europe REST Authorize Token API
  slug: open-payu-token-api
common:
- group: other
  href: https://artifacts.apis.io/payu/capabilities/payu-capability-edges.yml
  title: PayU Business Capability Map
  type: CapabilityMap
  url: capabilities/payu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payu/agentic-access/payu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payu/security/payu-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payu-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/payu/security/payu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payu/security/payu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payu/authentication/payu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payu-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.payu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://corporate.payu.com/developer-documentation/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/PayU
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payu/
- group: company
  title: ''
  type: Blog
  url: https://corporate.payu.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://corporate.payu.com/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paymentsos.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/PayUindia
- group: commercial
  href: https://artifacts.apis.io/payu/plans/payu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payu/rate-limits/payu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payu/finops/payu-finops.yml
  title: ''
  type: FinOps
  url: finops/payu-finops.yml
created: '2026-06-13'
description: PayU is a global payment platform operating in 50+ emerging markets across Central & Eastern Europe, Latin America, the Middle East, and Africa. It provides REST APIs for payment processing, order management, refunds, payouts, subscriptions, fraud detection, checkout optimization, marketplace operations, tokenization, and financial services. PayU processes 4 million transactions daily for 450,000+ merchants through 450+ local payment methods.
finops:
- has_sources: true
  method: derived
  name: PayU Finops
  primary_unit: ''
  service_category: ''
  slug: payu-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payu.png
json_schemas:
- name: PayU GPO Europe REST API - JSON Schemas
  property_count: 0
  slug: payu-europe-rest-api
jsonld:
- class_count: 0
  name: Payu Europe Rest Api Context
  property_count: 0
  slug: payu-europe-rest-api
layout: provider
modified: '2026-06-13'
name: PayU
nav: Providers
network: true
overview: 'PayU publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Authorize API, Card Installments API, FX-Reference API, and 15 more. Tagged areas include Payments, Payment Processing, Fintech, Financial Services, and Subscription.


  The PayU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PayU''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: PayU Plans Pricing
  plan_count: 0
  slug: payu-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PayU Rate Limits
  slug: payu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PayU — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: payu-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.2
    catalog_earned_first_party: 0.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 68.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payu/payu-2026-08-17T124503.png
security:
- kind: authentication
  name: PayU Authentication
  slug: payu-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: PayU Domain Security
  slug: payu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayU Vulnerability Disclosure
  slug: payu-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PayU Trust Center
  slug: payu-trust-center
  summary_line: PCI DSS
slug: payu
tags:
- Payments
- Payment Processing
- Fintech
- Financial Services
- Subscription
- Fraud Prevention
- Checkout
- Marketplace
- Tokenization
- Emerging Markets
website: https://corporate.payu.com/
---
