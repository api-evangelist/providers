---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Commonwealth Bank Agentic Access
  operation_count: 38
  slug: commonwealth-bank-agentic-access
  summary_line: 38 operations
api_count: 8
apis:
- description: 'Documented in CommBank''s business API catalogue as the Credit Transfer Initiation / Fast Payment API: a near real-time capability that lets a business send money to most Australian financial instituti'
  name: Commonwealth Bank Fast Payment (Credit Transfer Initiation) API
  slug: cba-fast-payment-credit-transfer-api
- description: 'Documented in CommBank''s business API catalogue: NameCheck is a security tool that helps organisations and their customers avoid false billing scams and mistaken payments by checking payee account nam'
  name: Commonwealth Bank NameCheck API
  slug: cba-namecheck-api
- description: 'Documented in CommBank''s business API catalogue: PayTo is a modern digital payment solution enabling near real-time, account-to-account payments from a customer''s bank account over the New Payments Pl'
  name: Commonwealth Bank PayTo API
  slug: cba-payto-api
- description: CommBank's merchant Payment Gateway exposes a hosted REST API for online card acceptance, authorisation, capture, refunds, tokenisation, and hosted checkout for eCommerce merchants. Integration guidel
  name: CommBank Payment Gateway API
  slug: cba-payment-gateway-api
- description: 'CommBank API Banking provides programmatic banking interfaces for business customers covering payments, account information, reconciliation, and direct integration with ERP and accounting systems for '
  name: CommBank API Banking for Business
  slug: commbank-app-api-banking
- description: CommBiz is CommBank's business and corporate online banking platform supporting multi-user payments, account management, bulk payments, foreign exchange, file-based banking, treasury management, and b
  name: CommBiz
  slug: commbiz
- description: CommBank International Payments provides foreign exchange, international money transfer, travel money cards, and overseas payment services for retail and business customers, including SWIFT integratio
  name: CommBank International Payments
  slug: commbank-international
- description: CommBank provides merchant payment acceptance through EFTPOS terminals, eCommerce gateways, BPAY merchant services, Smart mini and Smart Pos terminals, and online card acceptance. Includes integration
  name: CommBank Merchant Payments
  slug: commbank-merchant-payments
- description: NetBank is CommBank's web-based online banking platform giving personal customers access to account details, transactions, transfers, BPAY payments, statements, card services, and customer self-servic
  name: NetBank
  slug: netbank
- description: CommBank Yello is the bank's customer recognition and rewards program offering eligible customers exclusive cashback offers, partner discounts, fee waivers, and home loan benefits surfaced through the
  name: CommBank Yello
  slug: commbank-yello
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Obtain the list of accounts authorised to be shared by the customer. Account API is a consumer API. To access data you'll need the customer's consent.</p><h3 style="margin-top:30px;">Host URL</h3><p>C
  name: Commonwealth Bank Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List the customer's authorised accounts
    question: Which bank accounts has the customer authorised to be shared?
  - id: getAccountDetail
    intent: Get a single account's details
    question: What are the details of one specific account?
  phrasing_ops: 2
  slug: commonwealth-bank-accounts-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: 'Obtain the balance for a single specified account. Balances API is a consumer API. To access data you''ll need the customer''s consent.</p><h3 style="margin-top:30px;">Host URL</h3><p>CommBank requests '
  name: Commonwealth Bank Balances API
  phrasing_intents:
  - id: getBalances
    intent: Get the balance of one account
    question: What is the current balance of a single bank account?
  - id: listBalancesBulk
    intent: Get balances for many accounts
    question: Can I get balances for all my accounts in one call?
  - id: listBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: Can I fetch balances for a specific set of accounts in one request?
  phrasing_ops: 3
  slug: commonwealth-bank-balances-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Commonwealth Bank Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts
    question: How do I get the balances of all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of account IDs?
  - id: getBankingBalance
    intent: Get the balance of one account
    question: What is the current balance of a single account?
  phrasing_ops: 3
  slug: commonwealth-bank-banking-account-balances-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Commonwealth Bank Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single account?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: What direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for a list of accounts
    question: Can I get direct debit authorisations for several specific accounts at once?
  phrasing_ops: 3
  slug: commonwealth-bank-banking-account-direct-debits-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Commonwealth Bank Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments for one account
    question: Which outgoing payments are scheduled on a single account?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across several accounts
    question: What scheduled payments exist across a customer's accounts?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I fetch scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans for one account
    question: What instalment plans does a single account have?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across several accounts
    question: Which instalment plans exist across a customer's accounts?
  phrasing_ops: 5
  slug: commonwealth-bank-banking-account-scheduled-payments-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Commonwealth Bank Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions for a bank account
    question: What transactions have been posted to my bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: Can I see the full details of one transaction?
  phrasing_ops: 2
  slug: commonwealth-bank-banking-account-transactions-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Commonwealth Bank Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer have?
  - id: getBankingAccountDetail
    intent: Get a bank account's details
    question: What are the details of a specific bank account?
  phrasing_ops: 2
  slug: commonwealth-bank-banking-accounts-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Commonwealth Bank Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List my registered payees
    question: Which payees have I registered for future transfers?
  - id: getBankingPayeeDetail
    intent: Get a registered payee's details
    question: What details are stored for a payee I already registered?
  phrasing_ops: 2
  slug: commonwealth-bank-banking-payees-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Commonwealth Bank Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List products openly offered to the market
    question: What savings and transaction accounts are currently on offer?
  - id: getBankingProductDetail
    intent: Get details of one product
    question: What features does a specific product offer?
  phrasing_ops: 2
  slug: commonwealth-bank-banking-products-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Access a customer's basic contact details. The customer may choose to share their personal or organisation details. Customer API is a consumer API. To access data you'll need the customer's consent.</
  name: Commonwealth Bank Customer API
  phrasing_intents:
  - id: getCustomer
    intent: Get a customer's basic details
    question: How do I get a customer's name, address and contact details?
  - id: getCustomerDetail
    intent: Get a customer's detailed information
    question: Can I get a customer's full personal or organisation details?
  phrasing_ops: 2
  slug: commonwealth-bank-customer-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Obtain a list of pre-registered payees authorised to be shared by the customer. Payees API is a consumer API. To access data you'll need the customer's consent.</p><h3 style="margin-top:30px;">Host UR
  name: Commonwealth Bank Payees API
  phrasing_intents:
  - id: listPayees
    intent: List a customer's payees
    question: Which payees are pre-registered with my account?
  - id: getPayeeDetail
    intent: Get a payee's details
    question: What are the details of one payee?
  phrasing_ops: 2
  slug: commonwealth-bank-payees-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Get details on available CommBank products including deposit and transaction accounts, credit cards, home loans, personal loans, and offset accounts. Information available through the API includes eli
  name: Commonwealth Bank Products API
  phrasing_intents:
  - id: listProducts
    intent: List available products
    question: Which transaction accounts and credit cards can I apply for?
  - id: getProductDetail
    intent: Get a product's details
    question: What features and fees does a specific product have?
  phrasing_ops: 2
  slug: commonwealth-bank-products-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Obtain the Regular Payment details authorised to be shared by the customer. Regular Payments API is a consumer API. To access data you'll need the customer's consent.</p><h3 style="margin-top:30px;">H
  name: Commonwealth Bank Regular Payments API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on one of my accounts?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: What direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for selected accounts
    question: Can I get direct debit authorisations for a specific list of accounts?
  - id: listScheduledPayments
    intent: List scheduled outgoing payments for one account
    question: Which scheduled outgoing payments are set up on one of my accounts?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across accounts
    question: What scheduled payments are set up across all my accounts?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for selected accounts
    question: Can I get scheduled payments for a specific list of accounts?
  phrasing_ops: 6
  slug: commonwealth-bank-regular-payments-api-api
- baseURL: https://api.commbank.com.au/public/cds-au/v1/banking/products
  baseurl_source: declared
  description: Obtain the list of transactions for a CommBank account and details for each transaction. Transaction API is a consumer API. To access data you'll need the customer's consent. Seven years’ worth of tra
  name: Commonwealth Bank Transaction API
  phrasing_intents:
  - id: getTransactions
    intent: List transactions on an account
    question: How do I see all transactions on a CommBank account?
  - id: getTransactionDetail
    intent: Get a transaction's details
    question: What are the full details of one transaction?
  phrasing_ops: 2
  slug: commonwealth-bank-transaction-api-api
artifact_total: 95
collections:
- collection_type: open
  name: CommBank Accounts Accounts API API
  slug: open-commonwealth-bank-accounts-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Balances API API
  slug: open-commonwealth-bank-balances-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Account Balances API
  slug: open-commonwealth-bank-banking-account-balances-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Account Direct Debits API
  slug: open-commonwealth-bank-banking-account-direct-debits-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Account Scheduled Payments API
  slug: open-commonwealth-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Account Transactions API
  slug: open-commonwealth-bank-banking-account-transactions-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Accounts API
  slug: open-commonwealth-bank-banking-accounts-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Payees API
  slug: open-commonwealth-bank-banking-payees-api
- collection_type: open
  name: CommBank Accounts Accounts API Banking Products API
  slug: open-commonwealth-bank-banking-products-api
- collection_type: open
  name: CommBank Accounts Accounts API Customer API API
  slug: open-commonwealth-bank-customer-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Payees API API
  slug: open-commonwealth-bank-payees-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Products API API
  slug: open-commonwealth-bank-products-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Regular Payments API API
  slug: open-commonwealth-bank-regular-payments-api-api
- collection_type: open
  name: CommBank Accounts Accounts API Transaction API API
  slug: open-commonwealth-bank-transaction-api-api
common:
- group: agent
  href: https://artifacts.apis.io/commonwealth-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.commbank.com.au/
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/rules/commonwealth-bank-rules.yml
  title: ''
  type: Spectral
  url: rules/commonwealth-bank-rules.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/json-ld/commonwealth-bank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commonwealth-bank-context.jsonld
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/vocabulary/commonwealth-bank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commonwealth-bank-vocabulary.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.commbank.com.au/public/cds-au/v1/discovery/status
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/hosts/commonwealth-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonwealth-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/commonwealth-bank/integrations/commonwealth-bank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commonwealth-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/vendors/commonwealth-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonwealth-bank-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.commbank.com.au/newsroom/features.html
- group: other
  title: ''
  type: Leadership
  url: https://www.commbank.com.au/about-us/our-company/management/emma-bunnell.html
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/capabilities/commonwealth-bank-capability-edges.yml
  title: Commonwealth Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/commonwealth-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/overlays/commonwealth-bank-cdr-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commonwealth-bank-cdr-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commonwealth-bank/agentic-access/commonwealth-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commonwealth-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/commonwealth-bank/security/commonwealth-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonwealth-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/commonwealth-bank/authentication/commonwealth-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commonwealth-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commonwealth-bank/scopes/commonwealth-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commonwealth-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/conventions/commonwealth-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commonwealth-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/errors/commonwealth-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commonwealth-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/lifecycle/commonwealth-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commonwealth-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/conformance/commonwealth-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commonwealth-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.commbank.com.au/banking/open-banking.html
- group: design
  href: https://artifacts.apis.io/commonwealth-bank/data-model/commonwealth-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commonwealth-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/commonwealth-bank/mcp/commonwealth-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/commonwealth-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commonwealth-bank/llms/commonwealth-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commonwealth-bank-llms.txt
- group: start
  title: ''
  type: Portal
  url: https://developer.api.commbank.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: other
  title: ''
  type: OpenBanking
  url: https://www.commbank.com.au/banking/open-banking.html
- group: other
  title: ''
  type: DataSharing
  url: https://www.commbank.com.au/banking/open-banking/data-sharing-from-cba.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.api.commbank.com.au/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commbank.com.au/support/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://www.commbank.com.au/support.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commbank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commonwealthbank
- group: company
  title: ''
  type: Website
  url: https://www.commbank.com.au/
- group: start
  title: ''
  type: Login
  url: https://www.my.commbank.com.au/netbank/Logon/Logon.aspx
- group: other
  title: ''
  type: Business
  url: https://www.commbank.com.au/business.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.commbank.com.au/about-us/shareholders.html
- group: auth
  title: ''
  type: Security
  url: https://www.commbank.com.au/support/security.html
- group: company
  title: ''
  type: Blog
  url: https://www.commbank.com.au/newsroom.html
- group: commercial
  href: https://artifacts.apis.io/commonwealth-bank/terms/commonwealth-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commonwealth-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/privacy/commonwealth-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commonwealth-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commonwealth-bank/eligibility/commonwealth-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commonwealth-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commonwealth-bank/ai-preferences/commonwealth-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commonwealth-bank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commonwealth-bank/data-license/commonwealth-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commonwealth-bank-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: OpenAPI endpoint https://api.commbank.com.au/openapi.json returns a 403 HTML page, and other spec URLs serve only HTML shells, so no parsable contract is available.
  evidence:
  - status: 403
    url: https://api.commbank.com.au/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-05'
description: Commonwealth Bank of Australia (CBA) is Australia's largest bank by market capitalization, a "Big Four" authorised deposit-taking institution (ADI) regulated by APRA and listed on the ASX (CBA), providing retail, business, and institutional banking. CBA serves millions of customers through NetBank online banking, the CommBank mobile app, CommBiz for business, and CommBank Yello loyalty. As a designated data holder under Australia's Consumer Data Right (CDR / Open Banking) regime, CommBank exposes a PUBLIC, unauthenticated Product Reference Data (PRD) API and a full set of consumer-AUTHORIZED CDR Banking endpoints (accounts, balances, transactions, direct debits, scheduled payments, payees, customer) conforming to the DSB Consumer Data Standards CDR Banking API v1.36.0. The bank publishes its own first-party Swagger 2.0 specifications for each of these families on its developer portal, and additionally documents a business API catalogue (Fast Payment / NPP credit transfer initiation,
  NameCheck, PayTo) and a hosted merchant Payment Gateway.
features:
- description: Everyday accounts, savings, home loans, credit cards, and personal loans.
  name: Personal Banking
- description: Business accounts, lending, merchant services, and CommBiz integration.
  name: Business Banking
- description: Data holder under Australia's Consumer Data Right with public PRD and consent-driven data sharing.
  name: Open Banking (CDR)
- description: CommBank app with Money Plan budgeting, card controls, and Yello rewards.
  name: Mobile Banking
- description: CommBank Yello customer recognition with cashback offers and fee waivers.
  name: Loyalty Recognition
- description: EFTPOS, eCommerce, and integrated payment acceptance for businesses.
  name: Merchant Payments
- description: FX, SWIFT, and travel money card services for personal and business customers.
  name: International Payments
- description: Programmatic banking interfaces (Fast Payment, NameCheck, PayTo) for business integration.
  name: API Banking
- description: NPP and PayID instant transfer support across personal and business channels.
  name: Real-Time Payments
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commonwealth-bank.png
integrations:
- description: New Payments Platform real-time clearing and settlement integration.
  name: NPP Australia
- description: BPAY scheme for bill payment and merchant collections.
  name: BPAY
- description: PayID alias-based addressing for NPP real-time payments.
  name: PayID
- description: SWIFT messaging for cross-border payments and correspondent banking.
  name: SWIFT
- description: Consumer Data Right data sharing with Accredited Data Recipients.
  name: CDR Ecosystem
- description: Major card scheme acquiring and issuing partnerships.
  name: Mastercard and Visa
json_schemas:
- name: RequestAccountIds
  property_count: 2
  slug: commonwealth-bank-request-account-ids
- name: ResponseBankingAccountById
  property_count: 3
  slug: commonwealth-bank-response-banking-account-by-id
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: commonwealth-bank-response-banking-account-by-id-v5
- name: ResponseBankingAccountList
  property_count: 3
  slug: commonwealth-bank-response-banking-account-list
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: commonwealth-bank-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: commonwealth-bank-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: commonwealth-bank-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationBulkList
  property_count: 3
  slug: commonwealth-bank-response-banking-direct-debit-authorisation-bulk-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: commonwealth-bank-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: commonwealth-bank-response-banking-instalment-plan-list
- name: ResponseBankingPayeeById
  property_count: 3
  slug: commonwealth-bank-response-banking-payee-by-id
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: commonwealth-bank-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeList
  property_count: 3
  slug: commonwealth-bank-response-banking-payee-list
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: commonwealth-bank-response-banking-payee-list-v2
- name: ResponseBankingProductById
  property_count: 3
  slug: commonwealth-bank-response-banking-product-by-id
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: commonwealth-bank-response-banking-product-by-id-v7
- name: ResponseBankingProductList
  property_count: 3
  slug: commonwealth-bank-response-banking-product-list
- name: ResponseBankingProductListV4
  property_count: 3
  slug: commonwealth-bank-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsBulkList
  property_count: 3
  slug: commonwealth-bank-response-banking-scheduled-payments-bulk-list
- name: ResponseBankingScheduledPaymentsList
  property_count: 3
  slug: commonwealth-bank-response-banking-scheduled-payments-list
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: commonwealth-bank-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionById
  property_count: 3
  slug: commonwealth-bank-response-banking-transaction-by-id
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: commonwealth-bank-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionList
  property_count: 3
  slug: commonwealth-bank-response-banking-transaction-list
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: commonwealth-bank-response-banking-transaction-list-v2
- name: ResponseCommonCustomerDetail
  property_count: 3
  slug: commonwealth-bank-response-common-customer-detail
- name: ResponseCommonCustomer
  property_count: 3
  slug: commonwealth-bank-response-common-customer
jsonld:
- class_count: 120
  name: Commonwealth Bank Context
  property_count: 294
  slug: commonwealth-bank-context
layout: provider
modified: '2026-09-16'
name: Commonwealth Bank
nav: Providers
network: true
overview: 'Commonwealth Bank publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, Balances API, Banking Account Balances API, and 21 more. Tagged areas include Finance, Banks, Consumer Banking, Business Banking, and Open Banking.


  The Commonwealth Bank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commonwealth Bank''s developer surface includes documentation, authentication, developer portal, API reference, support, engineering blog, and 40 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Commonwealth Bank API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 7
  slug: commonwealth-bank-rules
scopes:
- name: Commonwealth Bank Scopes
  scope_count: 10
  slug: commonwealth-bank-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 20.4
      score: 36.4
      weight: 0.15
    base: 49.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.62
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.3
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 14
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/commonwealth-bank/commonwealth-bank-2026-07-21T114720.png
security:
- kind: authentication
  name: Commonwealth Bank Authentication
  slug: commonwealth-bank-authentication
  summary_line: oauth2/openIdConnect/mutualTLS/none · 4 schemes
- kind: domain-security
  name: Commonwealth Bank Domain Security
  slug: commonwealth-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: list-commbank-accounts-and-balances
  slug: commonwealth-bank-accounts-and-balances
  url: https://artifacts.apis.io/commonwealth-bank/skills/commonwealth-bank-accounts-and-balances.md
- name: fetch-commbank-product-reference-data
  slug: commonwealth-bank-product-reference-data
  url: https://artifacts.apis.io/commonwealth-bank/skills/commonwealth-bank-product-reference-data.md
- name: retrieve-commbank-account-transactions
  slug: commonwealth-bank-transactions
  url: https://artifacts.apis.io/commonwealth-bank/skills/commonwealth-bank-transactions.md
slug: commonwealth-bank
tags:
- Finance
- Banks
- Consumer Banking
- Business Banking
- Open Banking
- CDR
- Product Reference Data
- ADI
- Australia
use_cases:
- description: Authorized third parties access consumer banking data via CDR with consumer consent.
  name: Open Banking Data Sharing
- description: Automated reconciliation of accounts and payments via API Banking integrations.
  name: Business Reconciliation
- description: SME and enterprise card acceptance through CommBank merchant solutions.
  name: Merchant Acceptance
- description: Daily banking, transfers, and budgeting through the CommBank app.
  name: Consumer Mobile Banking
- description: Send and receive international payments for retail and business customers.
  name: Cross-Border Payments
- description: Corporate treasury automation using CommBiz and API Banking.
  name: Treasury Operations
website: https://www.commbank.com.au/
---
