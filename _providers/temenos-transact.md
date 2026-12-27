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
    pagination_ratio: na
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
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Temenos Transact Agentic Access
  operation_count: 30
  slug: temenos-transact-agentic-access
  summary_line: 30 operations · 8 acting
api_count: 1
apis:
- description: APIs for Temenos Transact microservices including callback registry, configuration management, user entitlements, and service orchestration for building event-driven and composable banking application
  name: Temenos Transact Microservices APIs
  slug: temenos-transact-microservices-apis
- description: High-performance APIs built on the near real-time Analytics Data Store and Operational Data Store from Temenos Transact Data Hub, providing banking-specific analytical and operational data for reporti
  name: Temenos Transact Data Hub APIs
  slug: temenos-transact-data-hub-apis
- description: APIs built on the near real-time Operational Data Store from Temenos Transact Data Hub, presenting data in specific formats for operational and API use cases utilizing real-time data streams and ETL t
  name: Temenos Operational Data Store APIs
  slug: temenos-operational-data-store-apis
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Manage customer accounts created using the Arrangement Architecture including current accounts, savings accounts, corporate accounts, Islamic accounts, non-resident and minor accounts.
  name: Temenos Transact Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List customer accounts
    question: Which accounts does a customer hold across all products?
  - id: getAccount
    intent: Get an account's details
    question: What are the product conditions and interest on a specific account?
  - id: updateAccount
    intent: Update an account's attributes
    question: Can I raise an account's overdraft limit?
  - id: getAccountBalances
    intent: Get an account's balances
    question: What is the available balance on an account?
  - id: getCustomerAccounts
    intent: List a customer's accounts
    question: What accounts does a customer have, with balance summaries?
  phrasing_ops: 5
  slug: temenos-transact-accounts-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Manage payment beneficiaries including domestic and international beneficiary registration, validation, and maintenance.
  name: Temenos Transact Beneficiaries API
  phrasing_intents:
  - id: getBeneficiaries
    intent: List a customer's payment beneficiaries
    question: Which domestic and international beneficiaries are registered for a customer?
  - id: createBeneficiary
    intent: Register a new payment beneficiary
    question: How do I add a new beneficiary for a customer?
  phrasing_ops: 2
  slug: temenos-transact-beneficiaries-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Manage debit and credit card operations including card issuance, activation, blocking, and limit management.
  name: Temenos Transact Cards API
  phrasing_intents:
  - id: getCards
    intent: List a customer's cards
    question: Which debit and credit cards are linked to a customer account?
  - id: getCard
    intent: Get a card's details
    question: What is the status and limit of a specific card?
  phrasing_ops: 2
  slug: temenos-transact-cards-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Create, update, and manage customer profiles, contact details, KYC documentation, compliance records, communication preferences, and party relationships.
  name: Temenos Transact Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers are in a particular sector?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to the bank?
  - id: getCustomer
    intent: Get a customer's details
    question: What are the KYC and AML results for a customer?
  - id: updateCustomer
    intent: Update a customer record
    question: Can I change a customer's address or contact details?
  - id: getCustomerAccounts
    intent: List a customer's accounts
    question: Which accounts belong to a customer?
  phrasing_ops: 5
  slug: temenos-transact-customers-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Manage deposit arrangements including term deposits, savings deposits, and fixed deposit products with maturity tracking and renewal capabilities.
  name: Temenos Transact Deposits API
  phrasing_intents:
  - id: getDeposits
    intent: List a customer's deposits
    question: Which term and savings deposits does a customer hold?
  - id: getDeposit
    intent: Get a deposit's details
    question: What is the principal, interest rate and maturity of a deposit?
  phrasing_ops: 2
  slug: temenos-transact-deposits-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Create and manage loan arrangements, credit facilities, repayment schedules, drawdowns, and loan lifecycle operations.
  name: Temenos Transact Loans API
  phrasing_intents:
  - id: getLoans
    intent: List a customer's loans
    question: Which personal loans and mortgages does a customer hold?
  - id: getLoan
    intent: Get a loan's details
    question: What is the outstanding balance and next payment on a loan?
  phrasing_ops: 2
  slug: temenos-transact-loans-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Process fund transfers, standing orders, direct debits, payment orders, sweeps, and cross-border payments. Includes payment validation, cost calculation, status tracking, and cancellation.
  name: Temenos Transact Payments API
  phrasing_intents:
  - id: createFundTransfer
    intent: Transfer money between accounts
    question: How do I send money from one of my accounts to another?
  - id: getFundTransfer
    intent: Check a fund transfer's status
    question: Has my fund transfer gone through yet?
  - id: getPaymentOrders
    intent: List payment orders
    question: Which payments are still pending?
  - id: createPaymentOrder
    intent: Submit a new payment order
    question: How do I submit a SEPA or SWIFT payment for processing?
  - id: getPaymentOrder
    intent: Get a payment order's details
    question: What amount, charges and execution date does a payment order have?
  - id: cancelPaymentOrder
    intent: Cancel a pending payment order
    question: Can I stop a payment order that hasn't been processed yet?
  - id: getStandingOrders
    intent: List standing orders
    question: What recurring payments are set up on my account?
  - id: createStandingOrder
    intent: Create a standing order
    question: How do I set up a recurring payment from my account?
  phrasing_ops: 8
  slug: temenos-transact-payments-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Browse the product catalog and retrieve product conditions, eligibility criteria, and arrangement details.
  name: Temenos Transact Products API
  phrasing_intents:
  - id: getProducts
    intent: List the product catalog
    question: What account, deposit and loan products are available?
  phrasing_ops: 1
  slug: temenos-transact-products-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Access system-wide lookup and configuration data including currencies, countries, IBAN/BIC validation, interest rate tables, and balance type definitions.
  name: Temenos Transact Reference Data API
  phrasing_intents:
  - id: getCurrencies
    intent: List currencies and exchange rates
    question: Which currencies does Transact support with their ISO codes and decimal precision?
  - id: getCountries
    intent: List countries and their codes
    question: What countries are available with their ISO 3166 codes?
  - id: validateIban
    intent: Validate an IBAN and resolve bank details
    question: Is this IBAN valid, and which bank and branch does it belong to?
  phrasing_ops: 3
  slug: temenos-transact-reference-data-api
- baseURL: https://api.temenos.com/transact/v1
  baseurl_source: declared
  description: Retrieve transaction history, statement details, and account activity records for all account types and arrangements.
  name: Temenos Transact Transactions API
  phrasing_intents:
  - id: getAccountTransactions
    intent: List an account's transaction history
    question: What transactions have been posted to an account?
  phrasing_ops: 1
  slug: temenos-transact-transactions-api
artifact_total: 191
collections:
- collection_type: open
  name: Temenos Transact Core Banking Accounts API
  slug: open-temenos-transact-accounts-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Beneficiaries API
  slug: open-temenos-transact-beneficiaries-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Cards API
  slug: open-temenos-transact-cards-api
- collection_type: open
  name: Temenos Transact Core Banking API
  slug: open-temenos-transact-core-banking
- collection_type: open
  name: Temenos Transact Core Banking Accounts Customers API
  slug: open-temenos-transact-customers-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Deposits API
  slug: open-temenos-transact-deposits-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Loans API
  slug: open-temenos-transact-loans-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Payments API
  slug: open-temenos-transact-payments-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Products API
  slug: open-temenos-transact-products-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Reference Data API
  slug: open-temenos-transact-reference-data-api
- collection_type: open
  name: Temenos Transact Core Banking Accounts Transactions API
  slug: open-temenos-transact-transactions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/temenos-transact/overview
- group: commercial
  href: https://artifacts.apis.io/temenos-transact/plans/temenos-transact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temenos-transact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/temenos-transact/rate-limits/temenos-transact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/temenos-transact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/temenos-transact/finops/temenos-transact-finops.yml
  title: ''
  type: FinOps
  url: finops/temenos-transact-finops.yml
- group: other
  href: https://artifacts.apis.io/temenos-transact/capabilities/temenos-transact-capability-edges.yml
  title: Temenos Transact Business Capability Map
  type: CapabilityMap
  url: capabilities/temenos-transact-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/temenos-transact/agentic-access/temenos-transact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temenos-transact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/temenos-transact/security/temenos-transact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temenos-transact-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/temenos-transact/authentication/temenos-transact-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temenos-transact-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/temenos
- group: start
  title: ''
  type: Portal
  url: https://developer.temenos.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.temenos.com/article/sandbox-quick-guide
- group: docs
  title: ''
  type: Documentation
  url: https://developer.temenos.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.temenos.com/blog/the-modern-developer-portal/
- group: operate
  title: ''
  type: Community
  url: https://basecamp.temenos.com/s/
- group: start
  title: ''
  type: Signup
  url: https://tcsp-signup.temenos.com/signup/communityregistration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/temenostech
- group: company
  title: ''
  type: Website
  url: https://www.temenos.com/
- group: operate
  title: ''
  type: Support
  url: https://support.temenos.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.temenos.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.temenos.com/privacy-policy/
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/temenos-devex/temenos-essential-apis/documentation/sd6uv6m/temenos-essential-apis
- group: build
  title: ''
  type: Integrations
  url: https://www.temenos.com/partners/
- group: other
  href: https://artifacts.apis.io/temenos-transact/privacy/temenos-transact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/temenos-transact-privacy-policy.yml
created: '2024'
description: Core banking APIs from Temenos Transact, providing comprehensive banking functionality including accounts, transactions, payments, loans, and customer management.
examples:
- key_count: 10
  name: Temenos Transact Core Banking Account Balances Example
  slug: temenos-transact-core-banking-account-balances-example
- key_count: 0
  name: Temenos Transact Core Banking Account Balances Response Example
  slug: temenos-transact-core-banking-account-balances-response-example
- key_count: 0
  name: Temenos Transact Core Banking Account Details Response Example
  slug: temenos-transact-core-banking-account-details-response-example
- key_count: 16
  name: Temenos Transact Core Banking Account Example
  slug: temenos-transact-core-banking-account-example
- key_count: 2
  name: Temenos Transact Core Banking Account Update Request Example
  slug: temenos-transact-core-banking-account-update-request-example
- key_count: 1
  name: Temenos Transact Core Banking Accounts Response Example
  slug: temenos-transact-core-banking-accounts-response-example
- key_count: 7
  name: Temenos Transact Core Banking Address Example
  slug: temenos-transact-core-banking-address-example
- key_count: 1
  name: Temenos Transact Core Banking Beneficiaries Response Example
  slug: temenos-transact-core-banking-beneficiaries-response-example
- key_count: 2
  name: Temenos Transact Core Banking Beneficiary Create Request Example
  slug: temenos-transact-core-banking-beneficiary-create-request-example
- key_count: 12
  name: Temenos Transact Core Banking Beneficiary Example
  slug: temenos-transact-core-banking-beneficiary-example
- key_count: 0
  name: Temenos Transact Core Banking Beneficiary Response Example
  slug: temenos-transact-core-banking-beneficiary-response-example
- key_count: 0
  name: Temenos Transact Core Banking Card Details Response Example
  slug: temenos-transact-core-banking-card-details-response-example
- key_count: 10
  name: Temenos Transact Core Banking Card Example
  slug: temenos-transact-core-banking-card-example
- key_count: 1
  name: Temenos Transact Core Banking Cards Response Example
  slug: temenos-transact-core-banking-cards-response-example
- key_count: 1
  name: Temenos Transact Core Banking Countries Response Example
  slug: temenos-transact-core-banking-countries-response-example
- key_count: 5
  name: Temenos Transact Core Banking Country Example
  slug: temenos-transact-core-banking-country-example
- key_count: 1
  name: Temenos Transact Core Banking Currencies Response Example
  slug: temenos-transact-core-banking-currencies-response-example
- key_count: 7
  name: Temenos Transact Core Banking Currency Example
  slug: temenos-transact-core-banking-currency-example
- key_count: 2
  name: Temenos Transact Core Banking Customer Create Request Example
  slug: temenos-transact-core-banking-customer-create-request-example
- key_count: 0
  name: Temenos Transact Core Banking Customer Details Response Example
  slug: temenos-transact-core-banking-customer-details-response-example
- key_count: 22
  name: Temenos Transact Core Banking Customer Example
  slug: temenos-transact-core-banking-customer-example
- key_count: 2
  name: Temenos Transact Core Banking Customer Update Request Example
  slug: temenos-transact-core-banking-customer-update-request-example
- key_count: 1
  name: Temenos Transact Core Banking Customers Response Example
  slug: temenos-transact-core-banking-customers-response-example
- key_count: 0
  name: Temenos Transact Core Banking Deposit Details Response Example
  slug: temenos-transact-core-banking-deposit-details-response-example
- key_count: 14
  name: Temenos Transact Core Banking Deposit Example
  slug: temenos-transact-core-banking-deposit-example
- key_count: 1
  name: Temenos Transact Core Banking Deposits Response Example
  slug: temenos-transact-core-banking-deposits-response-example
- key_count: 2
  name: Temenos Transact Core Banking Error Response Example
  slug: temenos-transact-core-banking-error-response-example
- key_count: 16
  name: Temenos Transact Core Banking Fund Transfer Example
  slug: temenos-transact-core-banking-fund-transfer-example
- key_count: 2
  name: Temenos Transact Core Banking Fund Transfer Request Example
  slug: temenos-transact-core-banking-fund-transfer-request-example
- key_count: 0
  name: Temenos Transact Core Banking Fund Transfer Response Example
  slug: temenos-transact-core-banking-fund-transfer-response-example
- key_count: 1
  name: Temenos Transact Core Banking Iban Validation Response Example
  slug: temenos-transact-core-banking-iban-validation-response-example
- key_count: 0
  name: Temenos Transact Core Banking Loan Details Response Example
  slug: temenos-transact-core-banking-loan-details-response-example
- key_count: 17
  name: Temenos Transact Core Banking Loan Example
  slug: temenos-transact-core-banking-loan-example
- key_count: 1
  name: Temenos Transact Core Banking Loans Response Example
  slug: temenos-transact-core-banking-loans-response-example
- key_count: 3
  name: Temenos Transact Core Banking Pagination Info Example
  slug: temenos-transact-core-banking-pagination-info-example
- key_count: 19
  name: Temenos Transact Core Banking Payment Order Example
  slug: temenos-transact-core-banking-payment-order-example
- key_count: 2
  name: Temenos Transact Core Banking Payment Order Request Example
  slug: temenos-transact-core-banking-payment-order-request-example
- key_count: 0
  name: Temenos Transact Core Banking Payment Order Response Example
  slug: temenos-transact-core-banking-payment-order-response-example
- key_count: 1
  name: Temenos Transact Core Banking Payment Orders Response Example
  slug: temenos-transact-core-banking-payment-orders-response-example
- key_count: 9
  name: Temenos Transact Core Banking Product Example
  slug: temenos-transact-core-banking-product-example
- key_count: 1
  name: Temenos Transact Core Banking Products Response Example
  slug: temenos-transact-core-banking-products-response-example
- key_count: 4
  name: Temenos Transact Core Banking Response Header Example
  slug: temenos-transact-core-banking-response-header-example
- key_count: 13
  name: Temenos Transact Core Banking Standing Order Example
  slug: temenos-transact-core-banking-standing-order-example
- key_count: 2
  name: Temenos Transact Core Banking Standing Order Request Example
  slug: temenos-transact-core-banking-standing-order-request-example
- key_count: 0
  name: Temenos Transact Core Banking Standing Order Response Example
  slug: temenos-transact-core-banking-standing-order-response-example
- key_count: 1
  name: Temenos Transact Core Banking Standing Orders Response Example
  slug: temenos-transact-core-banking-standing-orders-response-example
- key_count: 18
  name: Temenos Transact Core Banking Transaction Example
  slug: temenos-transact-core-banking-transaction-example
- key_count: 1
  name: Temenos Transact Core Banking Transactions Response Example
  slug: temenos-transact-core-banking-transactions-response-example
features:
- description: Modular, component-based framework enabling reusable product components across retail, corporate, treasury, wealth, and Islamic banking.
  name: Arrangement Architecture
- description: Full support for multi-currency accounts, payments, and exchange rate management with ISO 4217 compliance.
  name: Multi-Currency Support
- description: Built-in customer verification, AML checks, and compliance tracking for regulatory requirements.
  name: KYC and AML Compliance
- description: Support for SEPA, SWIFT, ACH, RTGS, and domestic clearing payment types with real-time processing.
  name: Real-Time Payments
- description: Configurable product catalog with conditions, eligibility criteria, and arrangement details for banking products.
  name: Product Catalog
finops:
- has_sources: true
  method: generated
  name: Temenos Transact Finops
  primary_unit: ''
  service_category: Banking Software
  slug: temenos-transact-finops
  template: false
image: https://www.temenos.com/wp-content/uploads/2023/01/temenos-logo.svg
integrations:
- description: Integration with SWIFT, SEPA, ACH, and domestic clearing networks for cross-border and local payments.
  name: Payment Networks
- description: Integration with card issuance and processing networks for debit and credit card operations.
  name: Card Processing
- description: Integration with regulatory bodies for compliance reporting, AML screening, and KYC verification.
  name: Regulatory Reporting
json_schemas:
- name: AccountBalancesResponse
  property_count: 0
  slug: temenos-transact-core-banking-account-balances-response
- name: AccountBalances
  property_count: 10
  slug: temenos-transact-core-banking-account-balances
- name: AccountDetailsResponse
  property_count: 0
  slug: temenos-transact-core-banking-account-details-response
- name: Account
  property_count: 16
  slug: temenos-transact-core-banking-account
- name: AccountUpdateRequest
  property_count: 2
  slug: temenos-transact-core-banking-account-update-request
- name: AccountsResponse
  property_count: 1
  slug: temenos-transact-core-banking-accounts-response
- name: Address
  property_count: 7
  slug: temenos-transact-core-banking-address
- name: BeneficiariesResponse
  property_count: 1
  slug: temenos-transact-core-banking-beneficiaries-response
- name: BeneficiaryCreateRequest
  property_count: 2
  slug: temenos-transact-core-banking-beneficiary-create-request
- name: BeneficiaryResponse
  property_count: 0
  slug: temenos-transact-core-banking-beneficiary-response
- name: Beneficiary
  property_count: 12
  slug: temenos-transact-core-banking-beneficiary
- name: CardDetailsResponse
  property_count: 0
  slug: temenos-transact-core-banking-card-details-response
- name: Card
  property_count: 10
  slug: temenos-transact-core-banking-card
- name: CardsResponse
  property_count: 1
  slug: temenos-transact-core-banking-cards-response
- name: CountriesResponse
  property_count: 1
  slug: temenos-transact-core-banking-countries-response
- name: Country
  property_count: 5
  slug: temenos-transact-core-banking-country
- name: CurrenciesResponse
  property_count: 1
  slug: temenos-transact-core-banking-currencies-response
- name: Currency
  property_count: 7
  slug: temenos-transact-core-banking-currency
- name: CustomerCreateRequest
  property_count: 2
  slug: temenos-transact-core-banking-customer-create-request
- name: CustomerDetailsResponse
  property_count: 0
  slug: temenos-transact-core-banking-customer-details-response
- name: Customer
  property_count: 22
  slug: temenos-transact-core-banking-customer
- name: CustomerUpdateRequest
  property_count: 2
  slug: temenos-transact-core-banking-customer-update-request
- name: CustomersResponse
  property_count: 1
  slug: temenos-transact-core-banking-customers-response
- name: DepositDetailsResponse
  property_count: 0
  slug: temenos-transact-core-banking-deposit-details-response
- name: Deposit
  property_count: 14
  slug: temenos-transact-core-banking-deposit
- name: DepositsResponse
  property_count: 1
  slug: temenos-transact-core-banking-deposits-response
- name: ErrorResponse
  property_count: 2
  slug: temenos-transact-core-banking-error-response
- name: FundTransferRequest
  property_count: 2
  slug: temenos-transact-core-banking-fund-transfer-request
- name: FundTransferResponse
  property_count: 0
  slug: temenos-transact-core-banking-fund-transfer-response
- name: FundTransfer
  property_count: 16
  slug: temenos-transact-core-banking-fund-transfer
- name: IbanValidationResponse
  property_count: 1
  slug: temenos-transact-core-banking-iban-validation-response
- name: LoanDetailsResponse
  property_count: 0
  slug: temenos-transact-core-banking-loan-details-response
- name: Loan
  property_count: 17
  slug: temenos-transact-core-banking-loan
- name: LoansResponse
  property_count: 1
  slug: temenos-transact-core-banking-loans-response
- name: PaginationInfo
  property_count: 3
  slug: temenos-transact-core-banking-pagination-info
- name: PaymentOrderRequest
  property_count: 2
  slug: temenos-transact-core-banking-payment-order-request
- name: PaymentOrderResponse
  property_count: 0
  slug: temenos-transact-core-banking-payment-order-response
- name: PaymentOrder
  property_count: 19
  slug: temenos-transact-core-banking-payment-order
- name: PaymentOrdersResponse
  property_count: 1
  slug: temenos-transact-core-banking-payment-orders-response
- name: Product
  property_count: 9
  slug: temenos-transact-core-banking-product
- name: ProductsResponse
  property_count: 1
  slug: temenos-transact-core-banking-products-response
- name: ResponseHeader
  property_count: 4
  slug: temenos-transact-core-banking-response-header
- name: StandingOrderRequest
  property_count: 2
  slug: temenos-transact-core-banking-standing-order-request
- name: StandingOrderResponse
  property_count: 0
  slug: temenos-transact-core-banking-standing-order-response
- name: StandingOrder
  property_count: 13
  slug: temenos-transact-core-banking-standing-order
- name: StandingOrdersResponse
  property_count: 1
  slug: temenos-transact-core-banking-standing-orders-response
- name: Transaction
  property_count: 18
  slug: temenos-transact-core-banking-transaction
- name: TransactionsResponse
  property_count: 1
  slug: temenos-transact-core-banking-transactions-response
- name: Temenos Transact Banking Transaction
  property_count: 24
  slug: temenos-transaction
json_structures:
- name: Temenos Transact Core Banking Account Balances Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-account-balances-response-structure
- name: Temenos Transact Core Banking Account Balances Structure
  property_count: 10
  slug: temenos-transact-core-banking-account-balances-structure
- name: Temenos Transact Core Banking Account Details Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-account-details-response-structure
- name: Temenos Transact Core Banking Account Structure
  property_count: 16
  slug: temenos-transact-core-banking-account-structure
- name: Temenos Transact Core Banking Account Update Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-account-update-request-structure
- name: Temenos Transact Core Banking Accounts Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-accounts-response-structure
- name: Temenos Transact Core Banking Address Structure
  property_count: 7
  slug: temenos-transact-core-banking-address-structure
- name: Temenos Transact Core Banking Beneficiaries Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-beneficiaries-response-structure
- name: Temenos Transact Core Banking Beneficiary Create Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-beneficiary-create-request-structure
- name: Temenos Transact Core Banking Beneficiary Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-beneficiary-response-structure
- name: Temenos Transact Core Banking Beneficiary Structure
  property_count: 12
  slug: temenos-transact-core-banking-beneficiary-structure
- name: Temenos Transact Core Banking Card Details Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-card-details-response-structure
- name: Temenos Transact Core Banking Card Structure
  property_count: 10
  slug: temenos-transact-core-banking-card-structure
- name: Temenos Transact Core Banking Cards Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-cards-response-structure
- name: Temenos Transact Core Banking Countries Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-countries-response-structure
- name: Temenos Transact Core Banking Country Structure
  property_count: 5
  slug: temenos-transact-core-banking-country-structure
- name: Temenos Transact Core Banking Currencies Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-currencies-response-structure
- name: Temenos Transact Core Banking Currency Structure
  property_count: 7
  slug: temenos-transact-core-banking-currency-structure
- name: Temenos Transact Core Banking Customer Create Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-customer-create-request-structure
- name: Temenos Transact Core Banking Customer Details Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-customer-details-response-structure
- name: Temenos Transact Core Banking Customer Structure
  property_count: 22
  slug: temenos-transact-core-banking-customer-structure
- name: Temenos Transact Core Banking Customer Update Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-customer-update-request-structure
- name: Temenos Transact Core Banking Customers Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-customers-response-structure
- name: Temenos Transact Core Banking Deposit Details Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-deposit-details-response-structure
- name: Temenos Transact Core Banking Deposit Structure
  property_count: 14
  slug: temenos-transact-core-banking-deposit-structure
- name: Temenos Transact Core Banking Deposits Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-deposits-response-structure
- name: Temenos Transact Core Banking Error Response Structure
  property_count: 2
  slug: temenos-transact-core-banking-error-response-structure
- name: Temenos Transact Core Banking Fund Transfer Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-fund-transfer-request-structure
- name: Temenos Transact Core Banking Fund Transfer Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-fund-transfer-response-structure
- name: Temenos Transact Core Banking Fund Transfer Structure
  property_count: 16
  slug: temenos-transact-core-banking-fund-transfer-structure
- name: Temenos Transact Core Banking Iban Validation Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-iban-validation-response-structure
- name: Temenos Transact Core Banking Loan Details Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-loan-details-response-structure
- name: Temenos Transact Core Banking Loan Structure
  property_count: 17
  slug: temenos-transact-core-banking-loan-structure
- name: Temenos Transact Core Banking Loans Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-loans-response-structure
- name: Temenos Transact Core Banking Pagination Info Structure
  property_count: 3
  slug: temenos-transact-core-banking-pagination-info-structure
- name: Temenos Transact Core Banking Payment Order Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-payment-order-request-structure
- name: Temenos Transact Core Banking Payment Order Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-payment-order-response-structure
- name: Temenos Transact Core Banking Payment Order Structure
  property_count: 19
  slug: temenos-transact-core-banking-payment-order-structure
- name: Temenos Transact Core Banking Payment Orders Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-payment-orders-response-structure
- name: Temenos Transact Core Banking Product Structure
  property_count: 9
  slug: temenos-transact-core-banking-product-structure
- name: Temenos Transact Core Banking Products Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-products-response-structure
- name: Temenos Transact Core Banking Response Header Structure
  property_count: 4
  slug: temenos-transact-core-banking-response-header-structure
- name: Temenos Transact Core Banking Standing Order Request Structure
  property_count: 2
  slug: temenos-transact-core-banking-standing-order-request-structure
- name: Temenos Transact Core Banking Standing Order Response Structure
  property_count: 0
  slug: temenos-transact-core-banking-standing-order-response-structure
- name: Temenos Transact Core Banking Standing Order Structure
  property_count: 13
  slug: temenos-transact-core-banking-standing-order-structure
- name: Temenos Transact Core Banking Standing Orders Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-standing-orders-response-structure
- name: Temenos Transact Core Banking Transaction Structure
  property_count: 18
  slug: temenos-transact-core-banking-transaction-structure
- name: Temenos Transact Core Banking Transactions Response Structure
  property_count: 1
  slug: temenos-transact-core-banking-transactions-response-structure
jsonld:
- class_count: 31
  name: Temenos Transact Context
  property_count: 121
  slug: temenos-transact-context
- class_count: 0
  name: Temenos Transact Core Banking Context
  property_count: 0
  slug: temenos-transact-core-banking-context
layout: provider
modified: '2026-05-19'
name: Temenos Transact
nav: Providers
network: true
overview: 'Temenos Transact publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Beneficiaries API, Cards API, and 10 more. Tagged areas include Banking, Core Banking, Digital Banking, Enterprise, and Financial Services.


  The Temenos Transact catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Temenos Transact''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, signup flow, support, and 16 more developer resources.'
plans:
- name: Temenos Transact Plans Pricing
  plan_count: 1
  slug: temenos-transact-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Temenos Transact Rate Limits
  slug: temenos-transact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Temenos Transact — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: temenos-transact-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Temenos Transact API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: temenos-transact-spectral-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.9
    catalog_earned_first_party: 0.0
    catalog_gap: 58.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 74.8
    developer_ergonomics: 47.7
    discoverability: 64.3
    operational_transparency: 16.7
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/temenos-transact/temenos-transact-2026-06-20T195053.png
security:
- kind: authentication
  name: Temenos Transact Authentication
  slug: temenos-transact-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Temenos Transact Domain Security
  slug: temenos-transact-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: temenos-transact
tags:
- Banking
- Core Banking
- Digital Banking
- Enterprise
- Financial Services
- Fintech
use_cases:
- description: Build digital banking apps with account management, transaction history, and payment initiation APIs.
  name: Digital Banking
- description: Enable third-party access to banking data and payment services through standardized APIs.
  name: Open Banking
- description: Automate loan application, credit assessment, and disbursement workflows through API integration.
  name: Loan Origination
- description: Streamline customer registration with KYC verification, account opening, and beneficiary setup.
  name: Customer Onboarding
website: https://www.temenos.com/
---
