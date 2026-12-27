---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Anrok Agentic Access
  operation_count: 26
  slug: anrok-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: A sales tax exemption certificate documents the exemption claimed by a purchaser to legally make a tax-free purchase. Certificates can be uploaded to Anrok via the Anrok UI as well as via the API. See
  name: Anrok Customer certificates API
  phrasing_intents:
  - id: certificatesCreate
    intent: Create a customer tax exemption certificate
    question: How do I upload a customer's tax exemption certificate?
  - id: certificatesArchive
    intent: Archive a customer certificate
    question: How do I invalidate a customer's tax exemption certificate?
  - id: certificatesGet
    intent: Get a customer certificate
    question: What are the details of a customer's tax exemption certificate?
  - id: certificatesList
    intent: List customer certificates
    question: Which tax exemption certificates have I uploaded?
  - id: certificateRequestsCreate
    intent: Request a customer's tax exemption certificate
    question: How do I ask a customer to upload their tax exemption certificate?
  phrasing_ops: 5
  slug: anrok-customer-certificates-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: '**The Filings endpoint is a premium feature. Please contact hello@anrok.com for more information to enable this on your seller account.** This endpoint can be used to fetch filings from Anrok.'
  name: Anrok Filings API
  phrasing_intents:
  - id: filingsList
    intent: List a seller's filings
    question: Which filings have I submitted to Anrok?
  - id: filingsListTransactionIds
    intent: List transaction IDs in a filing
    question: Which transactions are included in a filing?
  - id: filingsListTransactionsWithConversionRates
    intent: List a filing's transactions with conversion rates
    question: What were the exchange rates when I filed?
  - id: filingsRemoveTransactions
    intent: Remove transactions from a filing
    question: How do I take transactions out of a filing?
  phrasing_ops: 4
  slug: anrok-filings-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: The Anrok Product Mappings API endpoint allows you to dynamically map product IDs for [Anrok-built billing system integrations](https://help-center.anrok.com/hc/en-us/articles/41966628275219-Anrok-int
  name: Anrok Product mappings API
  phrasing_intents:
  - id: productIdMappingsList
    intent: List product ID mappings for an integration
    question: Which product IDs in my billing system map to Anrok product IDs?
  - id: productIdMappingsAdd
    intent: Map a billing product ID to an Anrok product ID
    question: How do I map a product in my billing system to an Anrok product?
  phrasing_ops: 2
  slug: anrok-product-mappings-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: The Anrok Products API endpoints allow you to manage the products on your seller account. Each product is identified by an external ID and is assigned a product tax category (PTC) which determines the
  name: Anrok Products API
  phrasing_intents:
  - id: productsCreate
    intent: Create a product with a tax category
    question: How do I add a new product to Anrok with a tax category?
  - id: productsGet
    intent: Look up a product by external ID
    question: What tax category is a product in, given its external ID?
  - id: productsList
    intent: List a seller's products
    question: Which products have I added to my seller account?
  - id: productTaxCategoriesList
    intent: List product tax categories
    question: What product tax categories are available on my seller account?
  phrasing_ops: 4
  slug: anrok-products-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: '**The Anrok Tax ID Validation endpoint is a premium feature. Please contact hello@anrok.com for more information to enable this on your Anrok seller account.** 1. Pass a customer address and an empty '
  name: Anrok Tax ID validation API
  phrasing_intents:
  - id: taxIdsValidate
    intent: Validate customer tax IDs
    question: Can I check whether a customer's tax ID is valid before collecting it?
  phrasing_ops: 1
  slug: anrok-tax-id-validation-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: 'This documentation describes how to use Anrok''s Transactions API to synchronize transactions between Anrok and your billing system, as well as calculate sales tax for new invoices. Use of this API is '
  name: Anrok Transactions API
  phrasing_intents:
  - id: transactionsCreateOrUpdate
    intent: Record a sale with tax calculation
    question: How do I record a sale so Anrok files the right sales tax return?
  - id: transactionsCreateEphemeral
    intent: Calculate tax on a sale without saving it
    question: Can I calculate sales tax for an invoice without saving it?
  - id: transactionsCreateNegation
    intent: Create a refund transaction
    question: How do I create a refund transaction that reverses a sale?
  - id: transactionsGet
    intent: Get a transaction
    question: What are the details of a transaction?
  - id: transactionsVoid
    intent: Void a transaction
    question: How do I void a transaction so it's excluded from returns?
  - id: transactionsList
    intent: List transactions
    question: Which transactions have been recorded?
  phrasing_ops: 6
  slug: anrok-transactions-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: The Anrok Address Resolution endpoint resolves a customer address to its normalized form, suitable for sales tax calculations, as well as taxable jurisdiction(s). It uses the same address resolution t
  name: Anrok Address resolution API
  phrasing_intents:
  - id: addressResolve
    intent: Resolve an address for tax jurisdiction
    question: How do I normalize a customer's address so tax calculation works?
  phrasing_ops: 1
  slug: anrok-address-resolution-api
- baseURL: https://api.anrok.com
  baseurl_source: declared
  description: The Anrok Customers API endpoints allow you to register customers on your seller account before their first transaction, and to retrieve the customers on your account. Normally a customer is created a
  name: Anrok Customers API
  phrasing_intents:
  - id: customersCreate
    intent: Create a customer
    question: How do I add a customer to Anrok with an external ID?
  - id: customersGet
    intent: Get a customer
    question: What details are stored for a customer on my account?
  - id: customersList
    intent: List customers
    question: Which customers are on my seller account?
  phrasing_ops: 3
  slug: anrok-customers-api
artifact_total: 65
collections:
- collection_type: open
  name: Anrok Customer certificates API
  slug: open-anrok-customer-certificates-api
- collection_type: open
  name: Anrok Customer certificates Filings API
  slug: open-anrok-filings-api
- collection_type: open
  name: Anrok Customer certificates Product mappings API
  slug: open-anrok-product-mappings-api
- collection_type: open
  name: Anrok Customer certificates Products API
  slug: open-anrok-products-api
- collection_type: open
  name: Anrok Customer certificates Tax ID validation API
  slug: open-anrok-tax-id-validation-api
- collection_type: open
  name: Anrok Customer certificates Transactions API
  slug: open-anrok-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/anrok/capabilities/anrok-capability-edges.yml
  title: Anrok Business Capability Map
  type: CapabilityMap
  url: capabilities/anrok-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anrok/agentic-access/anrok-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anrok-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anrok/security/anrok-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anrok-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anrok/security/anrok-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anrok-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anrok/security/anrok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anrok-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anrok/authentication/anrok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anrok-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.anrok.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.anrok.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Anrok
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anrok
- group: other
  title: ''
  type: X
  url: https://x.com/Anrok
- group: company
  title: ''
  type: Blog
  url: https://anrok.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anrok.com/pricing
- group: commercial
  href: https://artifacts.apis.io/anrok/plans/anrok-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anrok-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anrok/rate-limits/anrok-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anrok-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anrok/finops/anrok-finops.yml
  title: ''
  type: FinOps
  url: finops/anrok-finops.yml
- group: other
  href: https://artifacts.apis.io/anrok/compliance/anrok-compliance.yml
  title: ''
  type: Attestations
  url: compliance/anrok-compliance.yml
created: '2026-06-12'
description: Anrok is a SaaS-focused global sales tax and VAT compliance platform built for modern commerce. It provides a REST API that enables software companies to calculate sales tax in real time, manage nexus registrations across 11,000+ US jurisdictions, handle exemption certificates, and validate customer tax IDs. The platform integrates with billing systems such as Stripe, Chargebee, and Recurly, and automates tax filing and remittance across 100+ countries. Anrok also offers Anrok Atlas, an AI-native agentic tax partner for proactive compliance monitoring.
examples:
- key_count: 2
  name: Conflict Accounting Time Zone Not Set For Seller
  slug: conflict-accounting-time-zone-not-set-for-seller
- key_count: 2
  name: Conflict Product External Id Unknown
  slug: conflict-product-external-id-unknown
- key_count: 2
  name: Conflict Tax Date Too Far In Future
  slug: conflict-tax-date-too-far-in-future
- key_count: 2
  name: Conflict Tax Date Too Far In Past
  slug: conflict-tax-date-too-far-in-past
- key_count: 3
  name: Create Certificate Request
  slug: create-certificate-request
- key_count: 3
  name: Create Or Update Transaction Request
  slug: create-or-update-transaction-request
- key_count: 3
  name: Validate Tax Id Request
  slug: validate-tax-id-request
finops:
- has_sources: true
  method: derived
  name: Anrok Finops
  primary_unit: market
  service_category: ''
  slug: anrok-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anrok.png
json_schemas:
- name: CommonTransactionProperties
  property_count: 4
  slug: common-transaction-properties
- name: CreateEphemeralTransactionSuccess
  property_count: 4
  slug: create-ephemeral-transaction-success
- name: CreateEphemeralTransaction
  property_count: 1
  slug: create-ephemeral-transaction
- name: CreateOrUpdateTransactionSuccess
  property_count: 1
  slug: create-or-update-transaction-success
- name: CreateOrUpdateTransaction
  property_count: 2
  slug: create-or-update-transaction
- name: CreateProduct
  property_count: 4
  slug: create-product
- name: CreateTransactionCannotComputeTaxAmount
  property_count: 2
  slug: create-transaction-cannot-compute-tax-amount
- name: CreateTransactionCannotUpdate
  property_count: 1
  slug: create-transaction-cannot-update
- name: Address
  property_count: 5
  slug: customer-address
- name: CustomerCertificateFile
  property_count: 2
  slug: customer-certificate-file
- name: CustomerCertificateJurisResponse
  property_count: 4
  slug: customer-certificate-juris-response
- name: CustomerCertificateJuris
  property_count: 4
  slug: customer-certificate-juris
- name: CustomerCertificateResponse
  property_count: 10
  slug: customer-certificate-response
- name: CustomerCertificate
  property_count: 7
  slug: customer-certificate
- name: CustomerId
  property_count: 0
  slug: customer-id
- name: Legacy US only address
  property_count: 5
  slug: customer-legacy-us-only-address
- name: CustomerName
  property_count: 0
  slug: customer-name
- name: CustomerTaxId
  property_count: 2
  slug: customer-tax-id
- name: FilingInfoFilter
  property_count: 2
  slug: filing-info-filter
- name: JurisSummary
  property_count: 5
  slug: juris-summary
- name: LastModifiedAfterFilter
  property_count: 2
  slug: last-modified-after-filter
- name: LineItemJurisTax
  property_count: 7
  slug: line-item-juris-tax
- name: LineItem
  property_count: 8
  slug: line-item
- name: NormalTransactionBody
  property_count: 12
  slug: normal-transaction-body
- name: NormalTransactionResponse
  property_count: 2
  slug: normal-transaction-response
- name: NotTaxedReason
  property_count: 2
  slug: not-taxed-reason
- name: ProductTaxCategoryId
  property_count: 2
  slug: product-tax-category-id
- name: TaxAmountDue
  property_count: 3
  slug: tax-amount-due
- name: TransactionLineItem
  property_count: 5
  slug: transaction-line-item
- name: Transaction
  property_count: 10
  slug: transaction
- name: ValidateTaxIdSuccess
  property_count: 1
  slug: validate-tax-id-success
- name: ValidateTaxId
  property_count: 2
  slug: validate-tax-id
- name: VoidedTransactionResponse
  property_count: 1
  slug: voided-transaction-response
jsonld:
- class_count: 0
  name: Anrok Context
  property_count: 36
  slug: anrok-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.anrok.com over HTTP.
  name: Anrok MCP Server
  slug: anrok
modified: '2026-06-12'
name: Anrok
nav: Providers
network: true
overview: 'Anrok publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Customer certificates API, Filings API, Product mappings API, and 5 more. Tagged areas include Sales Tax, VAT, Tax Compliance, Software-as-a-Service, and Fintech.


  The Anrok catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anrok''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Anrok Plans Pricing
  plan_count: 3
  slug: anrok-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Anrok Rate Limits
  slug: anrok-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Anrok — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: anrok-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 47.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 75.2
    catalog_earned_first_party: 12.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 23.5
    contract_quality: 78.2
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/anrok/anrok-2026-06-20T172015.png
security:
- kind: authentication
  name: Anrok Authentication
  slug: anrok-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Anrok Domain Security
  slug: anrok-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Anrok Vulnerability Disclosure
  slug: anrok-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Anrok Trust Center
  slug: anrok-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: anrok
tags:
- Sales Tax
- VAT
- Tax Compliance
- Software-as-a-Service
- Fintech
- Tax Automation
- Nexus
- E-Invoicing
- Tax
website: https://www.anrok.com/
---
