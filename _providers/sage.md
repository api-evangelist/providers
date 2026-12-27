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
    agent_skills: documented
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Sage Group plc Agentic Access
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
artifact_total: 105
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
- group: design
  href: https://artifacts.apis.io/sage/rules/sage-rules.yml
  title: ''
  type: Spectral
  url: rules/sage-rules.yml
- group: design
  href: https://artifacts.apis.io/sage/rules/sage-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sage-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sage/rules/sage-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sage-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sage/json-ld/sage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sage-context.jsonld
- group: agent
  href: https://artifacts.apis.io/sage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sage/asyncapi/sage-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sage-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sage/data-model/sage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sage-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sage.com/
- group: auth
  title: ''
  type: Security
  url: https://www.sage.com/en-gb/trust-security/
- group: design
  href: https://artifacts.apis.io/sage/errors/sage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sage/conformance/sage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sage-conformance.yml
- group: other
  href: https://artifacts.apis.io/sage/overlays/sage-bank-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sage-bank-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sage/llms/sage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sage-llms.txt
- group: auth
  href: https://artifacts.apis.io/sage/well-known/sage-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sage-security.txt
- group: auth
  href: https://artifacts.apis.io/sage/well-known/sage-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sage-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sage/well-known/sage-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sage-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sage/well-known/sage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sage-well-known.yml
- group: other
  href: https://artifacts.apis.io/sage/hosts/sage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sage-hosts.yml
- group: build
  href: https://artifacts.apis.io/sage/integrations/sage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sage/vendors/sage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sage-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sage/security/sage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sage-trust-center.yml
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
  type: X-CapabilityMap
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
  name: Sage Group plc Create Contact Example
  slug: sage-create-contact-example
- key_count: 2
  name: Sage Group plc Create Sales Invoice Example
  slug: sage-create-sales-invoice-example
- key_count: 2
  name: Sage Group plc Record Payment Example
  slug: sage-record-payment-example
finops:
- has_sources: true
  method: generated
  name: Sage Group plc Finops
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
- name: BankAccountList
  property_count: 1
  slug: sage-bank-account-list
- name: BankAccount
  property_count: 7
  slug: sage-bank-account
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
- name: ContactList
  property_count: 5
  slug: sage-contact-list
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
  slug: sage-create-bank-account-request
- name: CreateContactRequest
  property_count: 1
  slug: sage-create-contact-request
- name: CreateProductRequest
  property_count: 1
  slug: sage-create-product-request
- name: CreatePurchaseInvoiceRequest
  property_count: 1
  slug: sage-create-purchase-invoice-request
- name: CreateSalesInvoiceRequest
  property_count: 1
  slug: sage-create-sales-invoice-request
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
- name: LedgerAccountList
  property_count: 2
  slug: sage-ledger-account-list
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
- name: PaymentRequest
  property_count: 1
  slug: sage-payment-request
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
- name: ProductList
  property_count: 2
  slug: sage-product-list
- name: Product
  property_count: 9
  slug: sage-product
- name: ProductList
  property_count: 2
  slug: sage-productlist
- name: PurchaseInvoiceList
  property_count: 2
  slug: sage-purchase-invoice-list
- name: PurchaseInvoice
  property_count: 12
  slug: sage-purchase-invoice
- name: PurchaseInvoice
  property_count: 12
  slug: sage-purchaseinvoice
- name: PurchaseInvoiceList
  property_count: 2
  slug: sage-purchaseinvoicelist
- name: SalesInvoiceList
  property_count: 3
  slug: sage-sales-invoice-list
- name: SalesInvoice
  property_count: 13
  slug: sage-sales-invoice
- name: SalesInvoice
  property_count: 13
  slug: sage-salesinvoice
- name: SalesInvoiceList
  property_count: 3
  slug: sage-salesinvoicelist
- name: StatusRef
  property_count: 2
  slug: sage-statusref
- name: TaxRateList
  property_count: 1
  slug: sage-tax-rate-list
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
  slug: sage-update-contact-request
- name: UpdateProductRequest
  property_count: 1
  slug: sage-update-product-request
- name: UpdateSalesInvoiceRequest
  property_count: 1
  slug: sage-update-sales-invoice-request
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
- name: Sage Group plc Contact Structure
  property_count: 0
  slug: sage-contact-structure
- name: Sage Group plc Invoice Structure
  property_count: 0
  slug: sage-invoice-structure
- name: Sage Group plc Structure
  property_count: 0
  slug: sage-structure
jsonld:
- class_count: 40
  name: Sage Context
  property_count: 1
  slug: sage-context
layout: provider
modified: '2026-05-30'
name: Sage Group plc
nav: Providers
network: true
overview: 'Sage Group plc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Sage Bank Accounts API, Sage Business API, Sage Contacts API, and 10 more. Tagged areas include Accounting, Business Management, Cloud Software, ERP, and Payroll.


  The Sage Group plc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Sage Group plc''s developer surface includes authentication, developer portal, documentation, sandbox, support, engineering blog, and 42 more developer resources.'
plans:
- name: Sage Group plc Plans Pricing
  plan_count: 1
  slug: sage-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Sage Group plc Rate Limits
  slug: sage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Sage Group plc — asyncapi rules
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
  name: Sage Group plc — jsonschema rules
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
  name: Sage Group plc API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 5
    warn: 4
  slug: sage-rules
scopes:
- name: Sage Group plc Scopes
  scope_count: 2
  slug: sage-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 18.8
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.3
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.4
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 74.3
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sage/sage-2026-06-20T193330.png
security:
- kind: authentication
  name: Sage Group plc Authentication
  slug: sage-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sage Group plc Domain Security
  slug: sage-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sage Group plc Vulnerability Disclosure
  slug: sage-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sage Group plc Trust Center
  slug: sage-trust-center
  summary_line: ISO 27001
skill_count: 1
skills:
- name: sage-bank-accounts-list-and-get
  slug: sage-bank-accounts-list-and-get
  url: https://artifacts.apis.io/sage/skills/sage-bank-accounts-list-and-get.md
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
