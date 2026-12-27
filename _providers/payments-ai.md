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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: payments-ai Agentic Access
  operation_count: 102
  slug: payments-ai-agentic-access
  summary_line: 102 operations · 30 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: List, create, and revoke Merchant API keys for your merchant or any sub-merchant in your allowed set.
  name: payments-ai API Keys API
  phrasing_intents:
  - id: PublicApiApiKeys_list
    intent: List a merchant's API keys
    question: Which API keys have I issued to my sub-merchants?
  - id: PublicApiApiKeys_create
    intent: Create an API key for a merchant
    question: How do I mint a new API key for a sub-merchant?
  - id: PublicApiApiKeys_revoke
    intent: Revoke an API key
    question: How do I revoke a leaked API key for a merchant?
  phrasing_ops: 3
  slug: payments-ai-api-keys-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Buyer checkout API from payments-ai — 16 operation(s) for buyer checkout.
  name: payments-ai Buyer checkout API
  phrasing_intents:
  - id: PublicCheckout_getByInvoiceId
    intent: Get the payable order for an invoice
    question: How do I turn an open or past-due invoice into a payable order?
  - id: PublicCheckout_getMerchantConfig
    intent: Get buyer checkout fields for a merchant
    question: What payment fields should I mount on my checkout page for a merchant?
  - id: PublicCheckout_getByOrderId
    intent: Get a buyer checkout order
    question: What does a buyer checkout order include, like line items?
  - id: PublicCheckout_confirmPaymentByOrderId
    intent: Charge a buyer checkout order
    question: How do I charge a buyer's card for an open checkout order?
  - id: PublicCheckout_redirectPolicyByOrderId
    intent: Open a policy PDF for a checkout order
    question: Where can a buyer read the terms or privacy policy for a checkout order?
  - id: PublicCheckout_previewPromoCodeByOrderId
    intent: Preview a promo code on a checkout order
    question: What would a promo code save on an open checkout order?
  - id: PublicCheckout_getReceiptByOrderId
    intent: Get a receipt for a checkout order
    question: How do I look up a receipt for a checkout order?
  - id: PublicCheckout_previewTaxByOrderId
    intent: Preview tax on a checkout order
    question: What tax will a buyer pay on an open checkout order?
  phrasing_ops: 16
  slug: payments-ai-buyer-checkout-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Checkout API from payments-ai — 9 operation(s) for checkout.
  name: payments-ai Checkout API
  phrasing_intents:
  - id: PublicApiCheckoutCustomizationApi_getCustomization
    intent: Get a merchant's checkout customization
    question: What colors and logo does a merchant's checkout use?
  - id: PublicApiCheckoutCustomizationApi_updateCustomization
    intent: Update a merchant's checkout customization
    question: How do I change the checkout colors for a merchant?
  - id: PublicApiCheckoutCustomizationApi_confirmLogo
    intent: Confirm a merchant's uploaded logo
    question: How do I save the logo I uploaded for a merchant's checkout?
  - id: PublicApiCheckoutCustomizationApi_createLogoUploadUrl
    intent: Get a URL to upload a merchant's logo
    question: How do I upload a logo for a merchant's checkout?
  - id: PublicApiCheckout_resolveByPlanId
    intent: Get a checkout plan for a merchant
    question: What does a particular checkout plan for a merchant look like?
  - id: PublicApiCheckout_confirmPaymentByPlanId
    intent: Confirm a checkout payment by plan ID
    question: How do I confirm a buyer's payment for a checkout plan?
  - id: PublicApiCheckout_previewPromoCodeByPlanId
    intent: Preview a promo code's effect on a plan
    question: What would a promo code save on a checkout plan?
  - id: PublicApiCheckout_applyPromoCodeByPlanId
    intent: Apply a promo code to a checkout plan
    question: How do I apply a promo code to a checkout plan?
  phrasing_ops: 10
  slug: payments-ai-checkout-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Customers API from payments-ai — 2 operation(s) for customers.
  name: payments-ai Customers API
  phrasing_intents:
  - id: PublicApiCustomers_listCustomers
    intent: List a merchant's customers
    question: Which customers have I onboarded?
  - id: PublicApiCustomers_getCustomer
    intent: Get a customer
    question: Can I look up one customer by ID?
  phrasing_ops: 2
  slug: payments-ai-customers-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Invoices API from payments-ai — 3 operation(s) for invoices.
  name: payments-ai Invoices API
  phrasing_intents:
  - id: PublicApiInvoices_listInvoices
    intent: List a merchant's invoices
    question: Which invoices does a merchant have outstanding?
  - id: PublicApiInvoices_getInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: PublicApiInvoices_downloadInvoice
    intent: Download an invoice
    question: Can I download an invoice as a PDF?
  phrasing_ops: 3
  slug: payments-ai-invoices-api
- baseURL: https://www.payments.ai
  baseurl_source: declared
  conformant_ops: 4
  description: Read-only JSON endpoints under /api/v1
  name: payments-ai JSON API
  phrasing_intents:
  - id: getSite
    intent: Get company and product facts
    question: What is the legal entity and contact for Payments AI?
  - id: getPages
    intent: List pages and their Markdown
    question: Which pages exist on the Payments AI website and where is their Markdown?
  - id: getMorPricing
    intent: Get Merchant of Record pricing
    question: What are the headline card rate and terms for the Merchant of Record product?
  - id: getPlatformsPricing
    intent: Get payment orchestration pricing
    question: What is the pricing model for payment orchestration?
  - id: getOpenapiJson
    intent: Get the root OpenAPI description
    question: Where is the OpenAPI description served at the root path?
  - id: getApiOpenapiJson
    intent: Get the API-prefixed OpenAPI description
    question: Is there an OpenAPI description served under the API prefix?
  phrasing_ops: 6
  slug: payments-ai-json-api
- baseURL: https://www.payments.ai
  baseurl_source: declared
  description: Markdown representations and machine-readable text files
  name: payments-ai Markdown API
  phrasing_intents:
  - id: getMarkdownIndexMd
    intent: Compare Merchant of Record and payment orchestration
    question: How do Merchant of Record and payment orchestration compare?
  - id: getMarkdownMorIndexMd
    intent: Read Merchant of Record checkout details
    question: What does Merchant of Record mean for my checkout?
  - id: getMarkdownMorMcpMd
    intent: Read the MCP setup steps for Merchant of Record
    question: What does an agent do to set up Merchant of Record payments?
  - id: getMarkdownMorPricingMd
    intent: Read Merchant of Record pricing
    question: What are the rates for payments, payouts and fraud with Merchant of Record?
  - id: getMarkdownPlatformsIndexMd
    intent: Read payment orchestration for platforms
    question: How does payment orchestration recover failed sales?
  - id: getMarkdownPlatformsPricingMd
    intent: Read payment orchestration pricing
    question: What is the pricing model for payment orchestration?
  - id: getMarkdownRoadmapMd
    intent: Read the product roadmap
    question: What is Payments AI building next?
  - id: getMarkdownMorTermsOfServiceMd
    intent: Read Merchant of Record terms of service
    question: What are the terms for Merchant of Record billing and payment infrastructure?
  phrasing_ops: 16
  slug: payments-ai-markdown-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: Partner onboarding and merchant team operations — create sub-merchants and assign active members of your team onto merchants you manage.
  name: payments-ai Merchant API
  phrasing_intents:
  - id: PublicApiMerchants_create
    intent: Create a sub-merchant
    question: How do I create a sub-merchant under my own merchant?
  - id: PublicApiMerchants_get
    intent: Check a merchant's activation status
    question: Has my sub-merchant been activated yet?
  - id: PublicApiMerchantWebsiteUrl_updateWebsiteUrl
    intent: Set a merchant's website URL
    question: How do I change the website URL on a sub-merchant?
  - id: PublicApiMerchantMembers_assign
    intent: Add a member to a merchant
    question: How do I add a team member to my sub-merchant?
  phrasing_ops: 4
  slug: payments-ai-merchant-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Orders API from payments-ai — 2 operation(s) for orders.
  name: payments-ai Orders API
  phrasing_intents:
  - id: PublicApiOrders_create
    intent: Create an order
    question: How do I create an order for a customer?
  - id: PublicApiOrders_getById
    intent: Get an order
    question: How do I look up an order by its ID?
  phrasing_ops: 2
  slug: payments-ai-orders-api
- baseURL: https://www.payments.ai
  baseurl_source: declared
  description: HTML pages that also serve Markdown via Accept negotiation
  name: payments-ai Pages API
  phrasing_intents:
  - id: getPageRoot
    intent: Compare Merchant of Record and payment orchestration
    question: How do I compare the Merchant of Record checkout product with payment orchestration?
  - id: getPageMor
    intent: Read the Merchant of Record product page
    question: What does Merchant of Record checkout do for AI apps and creators?
  - id: getPageMorMcp
    intent: Read the MCP setup steps for Merchant of Record
    question: What nine steps does an AI agent take to set up Merchant of Record?
  - id: getPageMorPricing
    intent: Read Merchant of Record pricing
    question: What are the rates for payments, payouts and fraud with Merchant of Record?
  - id: getPagePlatforms
    intent: Read the payment orchestration product page
    question: What does payment orchestration do for platforms?
  - id: getPagePlatformsPricing
    intent: Read payment orchestration pricing
    question: How is payment orchestration priced?
  - id: getPageRoadmap
    intent: Read the product roadmap
    question: What is Payments AI building for Merchant of Record and orchestration?
  - id: getPageMorTermsOfService
    intent: Read Merchant of Record terms of service
    question: What are the terms of service for Merchant of Record checkout?
  phrasing_ops: 13
  slug: payments-ai-pages-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Products API from payments-ai — 6 operation(s) for products.
  name: payments-ai Products API
  phrasing_intents:
  - id: PublicApiProducts_list
    intent: List a merchant's products
    question: Which products are live or draft for my merchant?
  - id: PublicApiProducts_create
    intent: Create a product for a merchant
    question: How do I add a new product to a merchant's public product catalog?
  - id: PublicApiProducts_getById
    intent: Get a product
    question: What plans and status does a specific product have?
  - id: PublicApiProducts_update
    intent: Update a product
    question: Can I deactivate a product without deleting it?
  - id: PublicApiProducts_confirmImage
    intent: Confirm a product image
    question: How do I link an uploaded image to a product?
  - id: PublicApiProducts_createImageUploadUrl
    intent: Get an upload URL for a product image
    question: How do I upload an image for a product?
  - id: PublicApiProducts_listPlans
    intent: List a product's plans
    question: What plans are available on a product?
  - id: PublicApiProducts_createPlan
    intent: Create a plan on a product
    question: How do I add a monthly plan to a product?
  phrasing_ops: 9
  slug: payments-ai-products-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Public Api API from payments-ai — 9 operation(s) for public api.
  name: payments-ai Public API
  phrasing_intents:
  - id: PublicApiOwnMerchants_list
    intent: List the merchants I belong to
    question: Which merchants is the signed-in user a member of?
  - id: PublicApiOwnMerchants_create
    intent: Create a top-level merchant
    question: How do I create a new top-level merchant as the owner?
  - id: PublicApiBalances_summary
    intent: Get a merchant's balance summary
    question: What is the current balance of a merchant?
  - id: PublicApiDiscountCodes_list
    intent: List a merchant's discount codes
    question: What discount codes does a merchant have?
  - id: PublicApiDiscountCodes_create
    intent: Create a discount code
    question: How do I create a discount code for a merchant?
  - id: PublicApiDiscountCodes_getById
    intent: Get a discount code
    question: How do I look up one discount code by ID?
  - id: PublicApiDiscountCodes_update
    intent: Update a discount code
    question: Can I change the amount off on an existing discount code?
  - id: PublicApiDiscountCodes_archive
    intent: Archive a discount code
    question: How do I retire a discount code so it can't be redeemed?
  phrasing_ops: 13
  slug: payments-ai-public-api-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Subscriptions API from payments-ai — 2 operation(s) for subscriptions.
  name: payments-ai Subscriptions API
  phrasing_intents:
  - id: PublicApiSubscriptions_listSubscriptions
    intent: List a merchant's subscriptions
    question: Which subscriptions does a merchant have?
  - id: PublicApiSubscriptions_getSubscription
    intent: Get one subscription
    question: How do I look up a single subscription?
  phrasing_ops: 2
  slug: payments-ai-subscriptions-api
- baseURL: https://sandbox.mor.payments.ai/api
  baseurl_source: declared
  description: The Transactions API from payments-ai — 2 operation(s) for transactions.
  name: payments-ai Transactions API
  phrasing_intents:
  - id: PublicApiTransactions_createTransaction
    intent: Charge a card token
    question: How do I charge a card token from my checkout?
  - id: PublicApiTransactions_listTransactions
    intent: List a merchant's transactions
    question: Which payments has a merchant received?
  - id: PublicApiTransactions_getTransaction
    intent: Get a transaction
    question: What is the status of a specific transaction?
  phrasing_ops: 3
  slug: payments-ai-transactions-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/payments-ai/capabilities/payments-ai-capability-edges.yml
  title: payments-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/payments-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payments-ai/mcp/payments-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/payments-ai-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/payments-ai/well-known/payments-ai-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payments-ai-status-security.txt
- group: agent
  href: https://artifacts.apis.io/payments-ai/agentic-access/payments-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payments-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/payments-ai/plans/payments-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payments-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payments-ai/rules/payments-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/payments-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/payments-ai/json-ld/payments-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payments-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/payments-ai/vocabulary/payments-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payments-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payments-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payments-ai/data-model/payments-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payments-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/payments-ai/errors/payments-ai-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/payments-ai-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/payments-ai/errors/payments-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payments-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payments-ai/conformance/payments-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payments-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payments-ai/llms/payments-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payments-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/payments-ai/well-known/payments-ai-mor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payments-ai-mor-security.txt
- group: auth
  href: https://artifacts.apis.io/payments-ai/well-known/payments-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payments-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/payments-ai/well-known/payments-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payments-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/payments-ai/hosts/payments-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payments-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/payments-ai/vendors/payments-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payments-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payments.ai/
- group: auth
  href: https://artifacts.apis.io/payments-ai/authentication/payments-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payments-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/payments-ai/security/payments-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payments-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payments.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payments.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.payments.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://www.payments.ai/mor/
- group: operate
  title: ''
  type: Support
  url: mailto:support@payments.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paymentsai
- group: operate
  title: ''
  type: Roadmap
  url: https://www.payments.ai/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payments.ai/mor/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.payments.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payments.ai/mor/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payments.ai/mor/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/paymentsai/workspace
- group: other
  href: https://artifacts.apis.io/payments-ai/privacy/payments-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payments-ai-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paymentsai/Payments-AI-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://doc.mor.payments.ai/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Payments AI is the AI-native Merchant of Record and payment orchestration platform. On the Merchant of Record product, the merchant of record is the seller of record and handles sales tax and VAT registration, filing, and remittance for you. On the orchestration product, you stay the merchant of record and we route payments across your gateways.
finops:
- has_sources: true
  method: derived
  name: payments-ai Finops
  primary_unit: ''
  service_category: ''
  slug: payments-ai-finops
  template: true
image: https://www.payments.ai/pai-og.png
json_schemas:
- name: CreatePlan
  property_count: 10
  slug: payments-ai-create-plan
- name: MorPricing
  property_count: 7
  slug: payments-ai-mor-pricing
- name: PageIndex
  property_count: 3
  slug: payments-ai-page-index
- name: PlatformsPricing
  property_count: 7
  slug: payments-ai-platforms-pricing
- name: PublicApiApiKeySummary
  property_count: 7
  slug: payments-ai-public-api-api-key-summary
- name: PublicApiApplyCheckoutPromoCodeResponse
  property_count: 11
  slug: payments-ai-public-api-apply-checkout-promo-code-response
- name: PublicApiCheckoutByPlanResponse
  property_count: 18
  slug: payments-ai-public-api-checkout-by-plan-response
- name: PublicApiCheckoutLogoUploadUrlResponse
  property_count: 3
  slug: payments-ai-public-api-checkout-logo-upload-url-response
- name: PublicApiCheckoutPaymentConfirmationResponse
  property_count: 4
  slug: payments-ai-public-api-checkout-payment-confirmation-response
- name: PublicApiCheckoutReceiptResponse
  property_count: 5
  slug: payments-ai-public-api-checkout-receipt-response
- name: PublicApiCreateApiKeyRequest
  property_count: 3
  slug: payments-ai-public-api-create-api-key-request
- name: PublicApiCreateApiKeyResponse
  property_count: 4
  slug: payments-ai-public-api-create-api-key-response
- name: PublicApiCreateDiscountCodeRequest
  property_count: 10
  slug: payments-ai-public-api-create-discount-code-request
- name: PublicApiCreateMerchantRequest
  property_count: 6
  slug: payments-ai-public-api-create-merchant-request
- name: PublicApiCreateOwnMerchantRequest
  property_count: 4
  slug: payments-ai-public-api-create-own-merchant-request
- name: PublicApiCreateProduct
  property_count: 7
  slug: payments-ai-public-api-create-product
- name: PublicApiCreateTransactionRequest
  property_count: 7
  slug: payments-ai-public-api-create-transaction-request
- name: PublicApiDiscountCode
  property_count: 18
  slug: payments-ai-public-api-discount-code
- name: PublicApiMerchantJoinLinkResponse
  property_count: 2
  slug: payments-ai-public-api-merchant-join-link-response
- name: PublicApiOrderResponse
  property_count: 14
  slug: payments-ai-public-api-order-response
- name: PublicApiPlan
  property_count: 14
  slug: payments-ai-public-api-plan
- name: PublicApiPreviewCheckoutPromoCodeResponse
  property_count: 11
  slug: payments-ai-public-api-preview-checkout-promo-code-response
- name: PublicApiProductImageUploadUrlResponse
  property_count: 4
  slug: payments-ai-public-api-product-image-upload-url-response
- name: PublicApiProduct
  property_count: 16
  slug: payments-ai-public-api-product
- name: PublicApiRequestPayoutBody
  property_count: 3
  slug: payments-ai-public-api-request-payout-body
- name: PublicApiSubscriptionResponse
  property_count: 12
  slug: payments-ai-public-api-subscription-response
- name: PublicApiTransactionDetailResponse
  property_count: 12
  slug: payments-ai-public-api-transaction-detail-response
- name: PublicApiTransactionListResponse
  property_count: 2
  slug: payments-ai-public-api-transaction-list-response
- name: PublicApiUpdateDiscountCodeRequest
  property_count: 10
  slug: payments-ai-public-api-update-discount-code-request
- name: PublicApiUpdatePlanRequest
  property_count: 9
  slug: payments-ai-public-api-update-plan-request
- name: PublicCheckoutByInvoiceResponse
  property_count: 23
  slug: payments-ai-public-checkout-by-invoice-response
- name: PublicCheckoutByPlanResponse
  property_count: 23
  slug: payments-ai-public-checkout-by-plan-response
- name: PublicCheckoutOrderResponse
  property_count: 20
  slug: payments-ai-public-checkout-order-response
- name: Site
  property_count: 12
  slug: payments-ai-site
jsonld:
- class_count: 120
  name: Payments Ai Context
  property_count: 191
  slug: payments-ai-context
layout: provider
modified: '2026-10-30'
name: payments-ai
nav: Providers
network: true
overview: 'payments-ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including API Keys API, Buyer checkout API, Checkout API, and 11 more. Tagged areas include Company, Payments, Artificial Intelligence, Fintech, and Merchant of Record.


  The payments-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  payments-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 30 more developer resources.'
plans:
- name: payments-ai Plans Pricing
  plan_count: 1
  slug: payments-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: payments-ai Rate Limits
  slug: payments-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: payments-ai API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 11
  slug: payments-ai-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.24
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/payments-ai/payments-ai-2026-11-03T141026.png
security:
- kind: authentication
  name: payments-ai Authentication
  slug: payments-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: payments-ai Domain Security
  slug: payments-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: merchant-management
  slug: payments-ai-merchant-management
  url: https://artifacts.apis.io/payments-ai/skills/payments-ai-merchant-management.md
- name: public-checkout
  slug: payments-ai-public-checkout
  url: https://artifacts.apis.io/payments-ai/skills/payments-ai-public-checkout.md
slug: payments-ai
tags:
- Company
- Payments
- Artificial Intelligence
- Fintech
- Merchant of Record
- Payment Orchestration
website: https://payments.ai/
---
