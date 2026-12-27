---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: platform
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Breeze.cash Agentic Access
  operation_count: 58
  slug: breezecash-agentic-access
  summary_line: 58 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Customers API from Breeze.cash — 3 operation(s) for customers.
  name: Breeze.cash Customers API
  slug: breezecash-customers-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Direct Payment API from Breeze.cash — 5 operation(s) for direct payment.
  name: Breeze.cash Direct Payment API
  slug: breezecash-direct-payment-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Disputes API from Breeze.cash — 2 operation(s) for disputes.
  name: Breeze.cash Disputes API
  slug: breezecash-disputes-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Fraud Reports API from Breeze.cash — 2 operation(s) for fraud reports.
  name: Breeze.cash Fraud Reports API
  slug: breezecash-fraud-reports-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Headless KYC API from Breeze.cash — 6 operation(s) for headless kyc.
  name: Breeze.cash Headless KYC API
  slug: breezecash-headless-kyc-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Headless Payout API from Breeze.cash — 1 operation(s) for headless payout.
  name: Breeze.cash Headless Payout API
  slug: breezecash-headless-payout-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Invoices API from Breeze.cash — 1 operation(s) for invoices.
  name: Breeze.cash Invoices API
  slug: breezecash-invoices-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Liquidation Addresses API from Breeze.cash — 4 operation(s) for liquidation addresses.
  name: Breeze.cash Liquidation Addresses API
  slug: breezecash-liquidation-addresses-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Offramp API from Breeze.cash — 4 operation(s) for offramp.
  name: Breeze.cash Offramp API
  slug: breezecash-offramp-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Payment Pages API from Breeze.cash — 6 operation(s) for payment pages.
  name: Breeze.cash Payment Pages API
  slug: breezecash-payment-pages-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Payout Pages API from Breeze.cash — 5 operation(s) for payout pages.
  name: Breeze.cash Payout Pages API
  slug: breezecash-payout-pages-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Products API from Breeze.cash — 3 operation(s) for products.
  name: Breeze.cash Products API
  slug: breezecash-products-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Risk API from Breeze.cash — 1 operation(s) for risk.
  name: Breeze.cash Risk API
  slug: breezecash-risk-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Statements API from Breeze.cash — 2 operation(s) for statements.
  name: Breeze.cash Statements API
  slug: breezecash-statements-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Subscriptions API from Breeze.cash — 4 operation(s) for subscriptions.
  name: Breeze.cash Subscriptions API
  slug: breezecash-subscriptions-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: The Tax API from Breeze.cash — 1 operation(s) for tax.
  name: Breeze.cash Tax API
  slug: breezecash-tax-api
- baseURL: https://api.breeze.cash
  baseurl_source: declared
  description: Events Breeze sends to your configured webhook endpoint. Each delivery is an HTTP POST with a `{ type, data, signature }` body. Verify the signature before trusting the payload, and return a 2xx statu
  name: Breeze.cash Webhooks API
  slug: breezecash-webhooks-api
artifact_total: 77
asyncapis:
- description: ''
  name: Breezecash Webhooks
  slug: breezecash-webhooks
common:
- group: other
  href: https://artifacts.apis.io/breezecash/capabilities/breezecash-capability-edges.yml
  title: Breeze.cash Business Capability Map
  type: CapabilityMap
  url: capabilities/breezecash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/breezecash/well-known/breezecash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/breezecash-well-known.yml
- group: other
  href: https://artifacts.apis.io/breezecash/vendors/breezecash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/breezecash-vendors.yml
- group: agent
  href: https://artifacts.apis.io/breezecash/agentic-access/breezecash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/breezecash-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/breezecash/rules/breezecash-rules.yml
  title: ''
  type: Spectral
  url: rules/breezecash-rules.yml
- group: design
  href: https://artifacts.apis.io/breezecash/json-ld/breezecash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/breezecash-context.jsonld
- group: design
  href: https://artifacts.apis.io/breezecash/vocabulary/breezecash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/breezecash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/breezecash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/breezecash/asyncapi/breezecash-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/breezecash-webhooks.yml
- group: design
  href: https://artifacts.apis.io/breezecash/data-model/breezecash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/breezecash-data-model.yml
- group: design
  href: https://artifacts.apis.io/breezecash/errors/breezecash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/breezecash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/breezecash/conformance/breezecash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/breezecash-conformance.yml
- group: other
  href: https://artifacts.apis.io/breezecash/overlays/breezecash-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/breezecash-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/breezecash/llms/breezecash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breezecash-llms.txt
- group: other
  href: https://artifacts.apis.io/breezecash/hosts/breezecash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breezecash-hosts.yml
- group: build
  href: https://artifacts.apis.io/breezecash/packages/breezecash-packages.yml
  title: ''
  type: SDKs
  url: packages/breezecash-packages.yml
- group: build
  href: https://artifacts.apis.io/breezecash/packages/breezecash-packages.yml
  title: ''
  type: Packages
  url: packages/breezecash-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breeze.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.breeze.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breeze.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.breeze.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.breeze.com/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.breeze.cash/
- group: company
  title: ''
  type: Website
  url: https://breeze.cash/
- group: auth
  href: https://artifacts.apis.io/breezecash/authentication/breezecash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/breezecash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/breezecash/security/breezecash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breezecash-domain-security.yml
created: '2026-10-28'
description: 'Breeze.cash is a venture‑backed startup listed in the API Evangelist harvest backlog (source: vc‑portfolio; backed by Sequoia Capital). No public website, API documentation, or developer portal could be verified; attempts to resolve https://breeze.cash/ redirected to an unrelated payments platform. The company remains a stub pending further evidence.'
image: https://cdn.prod.website-files.com/69fd484633023d85dc4e556d/6a8f49079ad1fa61d283598e_OG%20Image.jpg
json_schemas:
- name: CancelOfframpRequestResponse
  property_count: 2
  slug: breezecash-cancel-offramp-request-response
- name: CreateCustomerRequest
  property_count: 11
  slug: breezecash-create-customer-request
- name: CreateCustomerResponse
  property_count: 15
  slug: breezecash-create-customer-response
- name: CreateGatewayPaymentRequest
  property_count: 11
  slug: breezecash-create-gateway-payment-request
- name: CreateGatewayPaymentResponse
  property_count: 17
  slug: breezecash-create-gateway-payment-response
- name: CreateHeadlessPayoutRequest
  property_count: 8
  slug: breezecash-create-headless-payout-request
- name: CreateHeadlessPayoutResponse
  property_count: 21
  slug: breezecash-create-headless-payout-response
- name: CreateLiquidationAddressRequest
  property_count: 6
  slug: breezecash-create-liquidation-address-request
- name: CreateLiquidationAddressResponse
  property_count: 13
  slug: breezecash-create-liquidation-address-response
- name: CreateOfframpRequestRequest
  property_count: 9
  slug: breezecash-create-offramp-request-request
- name: CreateOfframpRequestResponse
  property_count: 21
  slug: breezecash-create-offramp-request-response
- name: CreatePaymentPageResponse
  property_count: 25
  slug: breezecash-create-payment-page-response
- name: CreatePayoutPageRequest
  property_count: 7
  slug: breezecash-create-payout-page-request
- name: CreatePayoutPageResponse
  property_count: 21
  slug: breezecash-create-payout-page-response
- name: CreateProductPriceRequest
  property_count: 5
  slug: breezecash-create-product-price-request
- name: CreateProductPriceResponse
  property_count: 11
  slug: breezecash-create-product-price-response
- name: CreateSubscriptionRequest
  property_count: 12
  slug: breezecash-create-subscription-request
- name: DownloadStatementResponse
  property_count: 1
  slug: breezecash-download-statement-response
- name: ExpirePaymentPageResponse
  property_count: 25
  slug: breezecash-expire-payment-page-response
- name: GetAllPaymentAttemptsResponse
  property_count: 2
  slug: breezecash-get-all-payment-attempts-response
- name: GetCustomerByIdResponse
  property_count: 15
  slug: breezecash-get-customer-by-id-response
- name: GetCustomerByQueryResponse
  property_count: 15
  slug: breezecash-get-customer-by-query-response
- name: GetFraudReportResponse
  property_count: 1
  slug: breezecash-get-fraud-report-response
- name: GetHeadlessKycByCustomerReferenceIdResponse
  property_count: 11
  slug: breezecash-get-headless-kyc-by-customer-reference-id-response
- name: GetHeadlessKycByIdResponse
  property_count: 11
  slug: breezecash-get-headless-kyc-by-id-response
- name: GetInvoiceResponse
  property_count: 15
  slug: breezecash-get-invoice-response
- name: GetLiquidationAddressResponse
  property_count: 13
  slug: breezecash-get-liquidation-address-response
- name: GetLiquidationAddressTransactionResponse
  property_count: 19
  slug: breezecash-get-liquidation-address-transaction-response
- name: GetMerchantTaxRateResponse
  property_count: 3
  slug: breezecash-get-merchant-tax-rate-response
- name: GetOfframpRequestResponse
  property_count: 21
  slug: breezecash-get-offramp-request-response
- name: GetPayoutPageHistoryResponse
  property_count: 0
  slug: breezecash-get-payout-page-history-response
- name: GetPayoutPageResponse
  property_count: 21
  slug: breezecash-get-payout-page-response
- name: GetProductResponse
  property_count: 13
  slug: breezecash-get-product-response
- name: GetRiskStatusResponse
  property_count: 1
  slug: breezecash-get-risk-status-response
- name: InitiateHeadlessKycTier3Response
  property_count: 11
  slug: breezecash-initiate-headless-kyc-tier3-response
- name: ListDisputesResponse
  property_count: 2
  slug: breezecash-list-disputes-response
- name: ListFraudReportsResponse
  property_count: 3
  slug: breezecash-list-fraud-reports-response
- name: ListLiquidationAddressTransactionsResponse
  property_count: 2
  slug: breezecash-list-liquidation-address-transactions-response
- name: ListLiquidationAddressesResponse
  property_count: 2
  slug: breezecash-list-liquidation-addresses-response
- name: ListProductsResponse
  property_count: 0
  slug: breezecash-list-products-response
- name: ListStatementsResponse
  property_count: 2
  slug: breezecash-list-statements-response
- name: RegularProduct
  property_count: 8
  slug: breezecash-regular-product
- name: ReleaseOfframpRequestResponse
  property_count: 2
  slug: breezecash-release-offramp-request-response
- name: SandboxConfirmPayoutPageRequest
  property_count: 1
  slug: breezecash-sandbox-confirm-payout-page-request
- name: SimulateSandboxDisputeRequest
  property_count: 1
  slug: breezecash-simulate-sandbox-dispute-request
- name: SimulateSandboxDisputeResponse
  property_count: 2
  slug: breezecash-simulate-sandbox-dispute-response
- name: SubmitHeadlessKycWithImageUploadResponse
  property_count: 11
  slug: breezecash-submit-headless-kyc-with-image-upload-response
- name: SubmitHeadlessKycWithImageUrlRequest
  property_count: 13
  slug: breezecash-submit-headless-kyc-with-image-url-request
- name: SubmitHeadlessKycWithImageUrlResponse
  property_count: 11
  slug: breezecash-submit-headless-kyc-with-image-url-response
- name: SubscriptionProduct
  property_count: 5
  slug: breezecash-subscription-product
- name: SuccessResponse
  property_count: 2
  slug: breezecash-success-response
- name: UpdateCustomerRequest
  property_count: 9
  slug: breezecash-update-customer-request
- name: UpdateCustomerResponse
  property_count: 15
  slug: breezecash-update-customer-response
jsonld:
- class_count: 76
  name: Breezecash Context
  property_count: 191
  slug: breezecash-context
layout: provider
modified: '2026-10-28'
name: Breeze.cash
nav: Providers
network: true
overview: 'Breeze.cash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Customers API, Direct Payment API, Disputes API, and 14 more. Tagged areas include Company, Fintech, Payments, Cryptocurrency, and Startups.


  The Breeze.cash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Breeze.cash''s developer surface includes support, getting-started guide, documentation, authentication, and 22 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Breeze.cash API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: breezecash-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 49.3
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/breezecash/breezecash-2026-11-03T122537.png
security:
- kind: authentication
  name: Breeze.cash Authentication
  slug: breezecash-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Breeze.cash Domain Security
  slug: breezecash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: breezecash-create-customer
  slug: breezecash-create-customer
  url: https://artifacts.apis.io/breezecash/skills/breezecash-create-customer.md
slug: breezecash
tags:
- Company
- Fintech
- Payments
- Cryptocurrency
- Startups
website: https://breeze.cash/
---
