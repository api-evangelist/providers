---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Sage Agentic Access
  operation_count: 25
  slug: sage-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- description: Sage Intacct provides both REST and XML APIs for advanced financial management including multi-entity consolidations, project accounting, revenue recognition, and advanced reporting. The REST API uses
  name: Sage Intacct API
  slug: intacct
- description: Sage X3 provides a GraphQL API offering flexible data access for ERP operations including manufacturing, distribution, procurement, finance, and CRM. Supports SOAP API for legacy integrations. Targete
  name: Sage X3 API
  slug: sage-x3
- description: Sage 200 API provides REST access to Sage 200 Standard and Professional business management data including customers, suppliers, stock, sales orders, purchase orders, nominal ledger, bank reconciliati
  name: Sage 200 API
  slug: sage-200
- description: Sage 50 Accounts API enables desktop accounting integration for UK small businesses. Provides access to accounts, transactions, customers, suppliers, products, and financial data within Sage 50 Accoun
  name: Sage 50 Accounts API
  slug: sage-50
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Bank account and transaction management
  name: Sage Bank Accounts API
  phrasing_intents:
  - id: listBankAccounts
    intent: List bank accounts connected to the business
    question: Which bank accounts are connected to my Sage Accounting business?
  - id: createBankAccount
    intent: Create a bank account record
    question: How do I add a new bank account to Sage Accounting?
  - id: getBankAccount
    intent: Get one bank account
    question: What are the details of a specific bank account?
  phrasing_ops: 3
  slug: sage-bank-accounts-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Business settings and configuration
  name: Sage Business API
  phrasing_intents:
  - id: getBusinessSettings
    intent: Get the business profile and settings
    question: What are my business's profile settings?
  phrasing_ops: 1
  slug: sage-business-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Customer and supplier contact management
  name: Sage Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List customers and suppliers
    question: Who are my customers and suppliers?
  - id: createContact
    intent: Create a customer or supplier
    question: How do I add a new customer?
  - id: getContact
    intent: Get a contact
    question: What are the details of one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change a customer's address?
  - id: deleteContact
    intent: Delete a contact
    question: Can I delete a customer who has no transactions?
  phrasing_ops: 5
  slug: sage-contacts-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Chart of accounts and ledger management
  name: Sage Ledger Accounts API
  phrasing_intents:
  - id: listLedgerAccounts
    intent: List ledger accounts
    question: What ledger accounts are set up in my Sage account?
  phrasing_ops: 1
  slug: sage-ledger-accounts-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Customer and supplier payment recording
  name: Sage Payments API
  phrasing_intents:
  - id: recordSalesPayment
    intent: Record a payment received on a sales invoice
    question: How do I mark a customer's payment as received on their sales invoice?
  - id: recordPurchasePayment
    intent: Record a payment made on a purchase invoice
    question: How do I record a payment I made against a supplier purchase invoice?
  phrasing_ops: 2
  slug: sage-payments-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Product and service catalog management
  name: Sage Products API
  phrasing_intents:
  - id: listProducts
    intent: List products and services
    question: What products and services are set up in Sage Accounting?
  - id: createProduct
    intent: Create a product or service
    question: How do I add a new product to the product catalog?
  - id: getProduct
    intent: Get a product or service
    question: What are the details of one product in the catalog?
  - id: updateProduct
    intent: Update a product or service
    question: How do I change the price of an existing product?
  phrasing_ops: 4
  slug: sage-products-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Purchase invoice and supplier bill management
  name: Sage Purchase Invoices API
  phrasing_intents:
  - id: listPurchaseInvoices
    intent: List supplier purchase invoices
    question: Which supplier bills have I raised?
  - id: createPurchaseInvoice
    intent: Create a supplier purchase invoice
    question: How do I raise a bill from a supplier?
  - id: getPurchaseInvoice
    intent: Get a purchase invoice
    question: What are the details of one purchase invoice?
  phrasing_ops: 3
  slug: sage-purchase-invoices-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Sales invoice creation and management
  name: Sage Sales Invoices API
  phrasing_intents:
  - id: listSalesInvoices
    intent: List sales invoices
    question: Which sales invoices have I sent to a particular customer?
  - id: createSalesInvoice
    intent: Create a sales invoice
    question: How do I create a new sales invoice for a customer?
  - id: getSalesInvoice
    intent: Get a sales invoice
    question: What are the details of one sales invoice?
  - id: updateSalesInvoice
    intent: Update a draft sales invoice
    question: Can I edit a sales invoice that hasn't been sent yet?
  - id: deleteSalesInvoice
    intent: Void or delete a sales invoice
    question: How do I cancel a sales invoice I no longer need?
  phrasing_ops: 5
  slug: sage-sales-invoices-api
- baseURL: https://api.accounting.sage.com/v3.1
  baseurl_source: spec
  description: Tax rate configuration
  name: Sage Tax Rates API
  phrasing_intents:
  - id: listTaxRates
    intent: List tax rates configured for the business
    question: What tax rates are configured for my business?
  phrasing_ops: 1
  slug: sage-tax-rates-api
artifact_total: 84
asyncapis:
- description: AsyncAPI 2.6 description of the documented webhook / event surface across Sage developer products. Sage's webhook story is fragmented across product lines and only a subset of products publish a webho
  name: Sage Webhooks
  slug: sage-webhooks-asyncapi
collections:
- collection_type: open
  name: Sage Accounting API
  slug: open-sage-accounting
- collection_type: open
  name: Sage Accounting Bank Accounts API
  slug: open-sage-bank-accounts-api
- collection_type: open
  name: Sage Accounting Bank Accounts Business API
  slug: open-sage-business-api
- collection_type: open
  name: Sage Accounting Bank Accounts Contacts API
  slug: open-sage-contacts-api
- collection_type: open
  name: Sage Accounting Bank Accounts Ledger Accounts API
  slug: open-sage-ledger-accounts-api
- collection_type: open
  name: Sage Accounting Bank Accounts Payments API
  slug: open-sage-payments-api
- collection_type: open
  name: Sage Accounting Bank Accounts Products API
  slug: open-sage-products-api
- collection_type: open
  name: Sage Accounting Bank Accounts Purchase Invoices API
  slug: open-sage-purchase-invoices-api
- collection_type: open
  name: Sage Accounting Bank Accounts Sales Invoices API
  slug: open-sage-sales-invoices-api
- collection_type: open
  name: Sage Accounting Bank Accounts Tax Rates API
  slug: open-sage-tax-rates-api
common:
- group: commercial
  href: https://artifacts.apis.io/sage/plans/sage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sage/rate-limits/sage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sage/finops/sage-finops.yml
  title: ''
  type: FinOps
  url: finops/sage-finops.yml
- group: other
  href: https://artifacts.apis.io/sage/capabilities/sage-capability-edges.yml
  title: Sage Business Capability Map
  type: CapabilityMap
  url: capabilities/sage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sage/agentic-access/sage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sage/security/sage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sage/security/sage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sage/authentication/sage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sage-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sage/scopes/sage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sage-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sage-software
- group: start
  title: ''
  type: Portal
  url: https://developer.sage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sage.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.sage.com/accounting/guides/concepts/authentication
- group: start
  title: ''
  type: Sandbox
  url: https://developer.sage.com/accounting/guides/test-drive/
- group: company
  title: ''
  type: Website
  url: https://www.sage.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.sage.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.sage.com/en-us/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sage
- group: docs
  href: https://artifacts.apis.io/sage/openapi/_original/sage-accounting-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sage-accounting-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sage/asyncapi/sage-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sage-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sage/rules/sage-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sage-rules.yml
- group: docs
  href: https://artifacts.apis.io/sage/json-schema/sage-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sage-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/sage/json-schema/sage-invoice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sage-invoice-schema.json
- group: design
  href: https://artifacts.apis.io/sage/json-structure/sage-contact-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sage-contact-structure.json
- group: design
  href: https://artifacts.apis.io/sage/json-structure/sage-invoice-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sage-invoice-structure.json
- group: design
  href: https://artifacts.apis.io/sage/json-ld/sage-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sage-context.jsonld
- group: design
  href: https://artifacts.apis.io/sage/vocabulary/sage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sage-vocabulary.yml
created: '2025-03-01'
description: Sage provides cloud-based ERP, accounting, payroll, and HR software for businesses worldwide. The Sage Developer program provides APIs for integrating with Sage products including Sage Accounting (Business Cloud), Sage Intacct, Sage 200, Sage X3, and Sage 50. APIs support OAuth 2.0 authentication and cover contacts, invoices, payments, ledger accounts, bank accounts, products, and financial reporting. Sage Accounting API v3.1 is the current supported REST version with daily limits of 1,296,000 requests per app.
examples:
- key_count: 2
  name: Sage Create Contact Example
  slug: sage-create-contact-example
- key_count: 2
  name: Sage Create Sales Invoice Example
  slug: sage-create-sales-invoice-example
- key_count: 2
  name: Sage Record Payment Example
  slug: sage-record-payment-example
finops:
- has_sources: true
  method: generated
  name: Sage Finops
  primary_unit: ''
  service_category: Business Software / ERP / Accounting
  slug: sage-finops
  template: false
graphqls:
- description: Sage X3 provides a GraphQL API offering flexible data access for ERP operations including manufacturing, distribution, procurement, finance, and CRM. Supports SOAP API for legacy integrations. Targete
  name: Sage GraphQL API
  slug: sage-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sage.png
json_schemas:
- name: Address
  property_count: 6
  slug: sage-address
- name: AddressInput
  property_count: 6
  slug: sage-addressinput
- name: BankAccount
  property_count: 7
  slug: sage-bankaccount
- name: BankAccountList
  property_count: 1
  slug: sage-bankaccountlist
- name: BankAccountRef
  property_count: 2
  slug: sage-bankaccountref
- name: Business
  property_count: 7
  slug: sage-business
- name: Sage Contact
  property_count: 14
  slug: sage-contact
- name: ContactList
  property_count: 5
  slug: sage-contactlist
- name: ContactRef
  property_count: 2
  slug: sage-contactref
- name: CountryRef
  property_count: 2
  slug: sage-countryref
- name: CreateBankAccountRequest
  property_count: 1
  slug: sage-createbankaccountrequest
- name: CreateContactRequest
  property_count: 1
  slug: sage-createcontactrequest
- name: CreateProductRequest
  property_count: 1
  slug: sage-createproductrequest
- name: CreatePurchaseInvoiceRequest
  property_count: 1
  slug: sage-createpurchaseinvoicerequest
- name: CreateSalesInvoiceRequest
  property_count: 1
  slug: sage-createsalesinvoicerequest
- name: CurrencyRef
  property_count: 2
  slug: sage-currencyref
- name: ErrorResponse
  property_count: 1
  slug: sage-errorresponse
- name: Sage Sales Invoice
  property_count: 13
  slug: sage-invoice
- name: LedgerAccount
  property_count: 6
  slug: sage-ledgeraccount
- name: LedgerAccountList
  property_count: 2
  slug: sage-ledgeraccountlist
- name: LedgerAccountRef
  property_count: 2
  slug: sage-ledgeraccountref
- name: LineItem
  property_count: 9
  slug: sage-lineitem
- name: LineItemInput
  property_count: 5
  slug: sage-lineiteminput
- name: Payment
  property_count: 5
  slug: sage-payment
- name: PaymentRequest
  property_count: 1
  slug: sage-paymentrequest
- name: Price
  property_count: 2
  slug: sage-price
- name: PriceInput
  property_count: 2
  slug: sage-priceinput
- name: Product
  property_count: 9
  slug: sage-product
- name: ProductList
  property_count: 2
  slug: sage-productlist
- name: PurchaseInvoice
  property_count: 12
  slug: sage-purchaseinvoice
- name: PurchaseInvoiceList
  property_count: 2
  slug: sage-purchaseinvoicelist
- name: SalesInvoice
  property_count: 13
  slug: sage-salesinvoice
- name: SalesInvoiceList
  property_count: 3
  slug: sage-salesinvoicelist
- name: StatusRef
  property_count: 2
  slug: sage-statusref
- name: TaxRate
  property_count: 5
  slug: sage-taxrate
- name: TaxRateList
  property_count: 1
  slug: sage-taxratelist
- name: TaxRateRef
  property_count: 2
  slug: sage-taxrateref
- name: TypeRef
  property_count: 2
  slug: sage-typeref
- name: UpdateContactRequest
  property_count: 1
  slug: sage-updatecontactrequest
- name: UpdateProductRequest
  property_count: 1
  slug: sage-updateproductrequest
- name: UpdateSalesInvoiceRequest
  property_count: 1
  slug: sage-updatesalesinvoicerequest
json_structures:
- name: Sage Contact Structure
  property_count: 0
  slug: sage-contact-structure
- name: Sage Invoice Structure
  property_count: 0
  slug: sage-invoice-structure
- name: Sage Structure
  property_count: 0
  slug: sage-structure
jsonld:
- class_count: 40
  name: Sage Context
  property_count: 1
  slug: sage-context
layout: provider
modified: '2026-05-30'
name: Sage
nav: Providers
network: true
overview: 'Sage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bank Accounts API, Business API, Contacts API, and 10 more. Tagged areas include Accounting, Business Management, Cloud Software, ERP, and Payroll.


  The Sage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Sage''s developer surface includes authentication, developer portal, documentation, sandbox, support, engineering blog, and 21 more developer resources.'
plans:
- name: Sage Plans Pricing
  plan_count: 1
  slug: sage-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Sage Rate Limits
  slug: sage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Sage — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: sage-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sage — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sage-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sage API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 5
    warn: 4
  slug: sage-rules
scopes:
- name: Sage Scopes
  scope_count: 2
  slug: sage-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 18.8
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 68.2
    developer_ergonomics: 55.8
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sage/sage-2026-06-20T193330.png
security:
- kind: authentication
  name: Sage Authentication
  slug: sage-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sage Domain Security
  slug: sage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sage Vulnerability Disclosure
  slug: sage-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sage
tags:
- Accounting
- Business Management
- Cloud Software
- ERP
- Payroll
- Human Resources
website: https://www.sage.com/
---
