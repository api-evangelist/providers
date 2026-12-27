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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Lean Technologies Agentic Access
  operation_count: 147
  slug: lean-technologies-agentic-access
  summary_line: 147 operations · 44 acting · 1 human-in-the-loop
api_count: 33
apis:
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Account Controls (New) API from Lean Technologies — 1 operation(s) for account controls (new).
  name: Lean Technologies Account Controls (New) API
  phrasing_intents:
  - id: getAccountControls
    intent: Get account controls and thresholds
    question: What thresholds and signals does the new account controls endpoint return?
  phrasing_ops: 1
  slug: lean-technologies-account-controls-new-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Account On File API from Lean Technologies — 2 operation(s) for account on file.
  name: Lean Technologies Account On File API
  phrasing_intents:
  - id: createAccountOnFileConsent
    intent: Create a non-authorized account-on-file consent
    question: How do I set up an account-on-file consent that isn't authorized yet?
  - id: postPaymentsAccountOnFile
    intent: Pay against an authorized account-on-file consent
    question: How do I pay from a customer's bank account using an authorized AoF consent?
  phrasing_ops: 2
  slug: lean-technologies-account-on-file-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Accounts Raw Data API from Lean Technologies — 1 operation(s) for accounts raw data.
  name: Lean Technologies Accounts Raw Data API
  phrasing_intents:
  - id: fetchAccountsV2
    intent: List a user's linked bank accounts
    question: Which bank accounts has a user linked through LinkSDK?
  phrasing_ops: 1
  slug: lean-technologies-accounts-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Assets API from Lean Technologies — 2 operation(s) for assets.
  name: Lean Technologies Assets API
  phrasing_intents:
  - id: getCashflows
    intent: Get personal or business cash flow
    question: How much cash comes in and goes out each month for a personal or business account?
  - id: getBalances
    intent: Get personal or business cash balances
    question: What are the current, historical and average cash balances for a personal or business account?
  phrasing_ops: 2
  slug: lean-technologies-assets-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Balance Raw Data API from Lean Technologies — 1 operation(s) for balance raw data.
  name: Lean Technologies Balance Raw Data API
  phrasing_intents:
  - id: fetchBalancesV2
    intent: Get a bank account's balances
    question: What is the closing available balance on a linked bank account?
  phrasing_ops: 1
  slug: lean-technologies-balance-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Balances API from Lean Technologies — 1 operation(s) for balances.
  name: Lean Technologies Balances API
  phrasing_intents:
  - id: getBalances
    intent: Get personal or business cash balances
    question: What is the current cash balance for a personal or business account?
  phrasing_ops: 1
  slug: lean-technologies-balances-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Bank Statements Report API from Lean Technologies — 2 operation(s) for bank statements report.
  name: Lean Technologies Bank Statements Report API
  phrasing_intents:
  - id: createBankStatementsReport
    intent: Request a bank statements report
    question: How do I get a bank statements report for a customer?
  - id: getBankStatementsReport
    intent: Get a bank statements report
    question: Where can I download a bank statements report once it's ready?
  phrasing_ops: 2
  slug: lean-technologies-bank-statements-report-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Banks API from Lean Technologies — 2 operation(s) for banks.
  name: Lean Technologies Banks API
  phrasing_intents:
  - id: getBanks
    intent: List supported banks
    question: Which banks can I connect to in my application?
  - id: listBanks
    intent: List banks for an account type
    question: Can I list only the personal banks?
  phrasing_ops: 2
  slug: lean-technologies-banks-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Behavioral Insights (New) API from Lean Technologies — 1 operation(s) for behavioral insights (new).
  name: Lean Technologies Behavioral Insights (New) API
  phrasing_intents:
  - id: getBehavioralInsights
    intent: Get spend analytics by category, merchant and geography
    question: How much has a customer spent by category and merchant over a period?
  phrasing_ops: 1
  slug: lean-technologies-behavioral-insights-new-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Beneficiaries Raw Data API from Lean Technologies — 1 operation(s) for beneficiaries raw data.
  name: Lean Technologies Beneficiaries Raw Data API
  phrasing_intents:
  - id: fetchBeneficiariesV2
    intent: List beneficiaries on an account
    question: Who are the beneficiaries on a Link account?
  phrasing_ops: 1
  slug: lean-technologies-beneficiaries-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Beneficiary name retrieval operations
  name: Lean Technologies Beneficiary Name Verification API
  phrasing_intents:
  - id: beneficiaryNameVerification
    intent: Get the beneficiary name for an IBAN
    question: Who is the beneficiary of a given IBAN?
  phrasing_ops: 1
  slug: lean-technologies-beneficiary-name-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Cashflow Patterns (New) API from Lean Technologies — 1 operation(s) for cashflow patterns (new).
  name: Lean Technologies Cashflow Patterns (New) API
  phrasing_intents:
  - id: getCashFlow
    intent: Detect recurring inflow and outflow patterns
    question: Which recurring inflows and outflows does cash flow pattern detection find?
  phrasing_ops: 1
  slug: lean-technologies-cashflow-patterns-new-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Consents Account On File API from Lean Technologies — 1 operation(s) for consents account on file.
  name: Lean Technologies Consents Account On File API
  phrasing_intents:
  - id: createAccountOnFileConsent
    intent: Create an account-on-file consent
    question: How do I let a customer pay me from their bank account later?
  phrasing_ops: 1
  slug: lean-technologies-consents-account-on-file-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Consents API provides endpoints for retrieving consents and their associated data.
  name: Lean Technologies Consents API
  phrasing_intents:
  - id: fetchConsent
    intent: Get a payment consent and its consumption data
    question: What does a customer's payment consent cover and how much has been consumed?
  - id: fetchConsentBalance
    intent: Get the balance of a consent-linked account
    question: How much money is left on the account behind an authorized consent?
  - id: fetchConsents
    intent: List a customer's payment consents
    question: Which payment consents does a customer have?
  - id: revokeConsent
    intent: Revoke an authorized payment consent
    question: How do I revoke a customer's payment consent?
  phrasing_ops: 4
  slug: lean-technologies-consents-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Corporate Verification API from Lean Technologies — 2 operation(s) for corporate verification.
  name: Lean Technologies Corporate Verification API
  phrasing_intents:
  - id: corporateVerification
    intent: Verify a corporate entity
    question: How do I verify a company's legal name and details from its unified number?
  - id: corporateManagerVerification
    intent: Verify a corporate manager
    question: How do I confirm a manager's identity and permissions within a company?
  phrasing_ops: 2
  slug: lean-technologies-corporate-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Credit Assessments (New) API from Lean Technologies — 1 operation(s) for credit assessments (new).
  name: Lean Technologies Credit Assessments (New) API
  phrasing_intents:
  - id: getCreditAssessments
    intent: Get credit assessments for an entity
    question: What is the DBR, affordability ratio and max installment capacity for a borrower?
  phrasing_ops: 1
  slug: lean-technologies-credit-assessments-new-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Credit Obligations (New) API from Lean Technologies — 1 operation(s) for credit obligations (new).
  name: Lean Technologies Credit Obligations (New) API
  phrasing_intents:
  - id: getCreditObligationsV3
    intent: Get a user's credit obligations
    question: What have I borrowed and repaid from each lender?
  phrasing_ops: 1
  slug: lean-technologies-credit-obligations-new-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Customer API from Lean Technologies — 3 operation(s) for customer.
  name: Lean Technologies Customer API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers have I created in Lean?
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer record from my own user ID?
  - id: getCustomerById
    intent: Get a customer by ID
    question: What details are stored for a customer with a given customer ID?
  - id: updateCustomer
    intent: Update a customer's government identifiers
    question: How do I correct the government ID on an existing customer?
  - id: getCustomerByUserId
    intent: Get a customer by app user ID
    question: Can I find a customer using the user ID from my own database?
  phrasing_ops: 5
  slug: lean-technologies-customer-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Customers API from Lean Technologies — 3 operation(s) for customers.
  name: Lean Technologies Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer object from an app user ID
    question: How do I create a customer object in Lean from a user ID in my own database?
  - id: getCustomers
    intent: List customers in the customer database
    question: Which customers are in our customer database?
  - id: getCustomerById
    intent: Get a customer by customer ID
    question: What details are stored for a customer with a given customer ID?
  - id: getCustomerByAppUserId
    intent: Get a customer by app user ID
    question: How do I find the customer object for a user ID from my own database?
  phrasing_ops: 4
  slug: lean-technologies-customers-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Data refresh API from Lean Technologies — 2 operation(s) for data refresh.
  name: Lean Technologies Data refresh API
  phrasing_intents:
  - id: triggerDataRefresh
    intent: Trigger a manual data refresh
    question: How do I force a data refresh for an entity with active consent?
  - id: getDataRefreshes
    intent: List data refreshes for an entity
    question: Which data refreshes have been run for an entity?
  - id: getDataRefreshStatus
    intent: Get the status of a data refresh
    question: Has a particular data refresh finished?
  phrasing_ops: 3
  slug: lean-technologies-data-refresh-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Deposits API from Lean Technologies — 1 operation(s) for deposits.
  name: Lean Technologies Deposits API
  phrasing_intents:
  - id: getDeposits
    intent: Get deposit records
    question: Which deposits has my application received?
  phrasing_ops: 1
  slug: lean-technologies-deposits-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Direct Debits Raw Data API from Lean Technologies — 1 operation(s) for direct debits raw data.
  name: Lean Technologies Direct Debits Raw Data API
  phrasing_intents:
  - id: fetchDirectDebits
    intent: List direct debits for an account
    question: Which direct debits are set up on a customer's account?
  phrasing_ops: 1
  slug: lean-technologies-direct-debits-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Entities API from Lean Technologies — 4 operation(s) for entities.
  name: Lean Technologies Entities API
  phrasing_intents:
  - id: listEntities
    intent: List entities created between two dates
    question: Which entities were created between two dates?
  - id: getEntities
    intent: List a customer's entities
    question: What entities does a customer have?
  - id: getEntityById
    intent: Get one entity by ID
    question: How do I look up a single entity by its ID?
  - id: deleteEntity
    intent: Delete an entity and revoke its permissions
    question: How do I delete an entity and revoke its permissions?
  - id: deleteConsent
    intent: Revoke a consent
    question: How do I revoke a customer's consent?
  phrasing_ops: 5
  slug: lean-technologies-entities-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Entity ownership verification operations
  name: Lean Technologies Entity Verification API
  phrasing_intents:
  - id: entityVerification
    intent: Verify entity ownership against IBANs
    question: How do I confirm an entity owns several IBANs?
  phrasing_ops: 1
  slug: lean-technologies-entity-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Events API from Lean Technologies — 1 operation(s) for events.
  name: Lean Technologies Events API
  phrasing_intents:
  - id: getEvents
    intent: List webhook events sent over the last 90 days
    question: Which events has Lean sent to my webhook over the last 90 days?
  phrasing_ops: 1
  slug: lean-technologies-events-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Expenses API from Lean Technologies — 1 operation(s) for expenses.
  name: Lean Technologies Expenses API
  phrasing_intents:
  - id: getExpenses
    intent: Get insights on bank outflows
    question: How much has my company spent out of its bank account?
  phrasing_ops: 1
  slug: lean-technologies-expenses-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Financial Insights Report API from Lean Technologies — 3 operation(s) for financial insights report.
  name: Lean Technologies Financial Insights Report API
  phrasing_intents:
  - id: createCustomerForReports
    intent: Generate a bank connection link for a customer
    question: How do I get a customer to connect their bank account so I can pull their transaction data?
  - id: getReport
    intent: Get a single financial report
    question: How do I retrieve one report that was generated for a customer?
  - id: getReportsByCustomer
    intent: List a customer's financial reports
    question: Which reports has Lean generated for a customer?
  phrasing_ops: 3
  slug: lean-technologies-financial-insights-report-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Freelancer API from Lean Technologies — 1 operation(s) for freelancer.
  name: Lean Technologies Freelancer API
  phrasing_intents:
  - id: getFreelancersCashflows
    intent: Get a freelancer's certified cashflow insights
    question: How much has a freelancer earned and spent in verified cashflows?
  phrasing_ops: 1
  slug: lean-technologies-freelancer-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Operations for verifying freelancer certificate information
  name: Lean Technologies Freelancer Verification API
  phrasing_intents:
  - id: verifyFreelancer
    intent: Verify a freelancer's certificate
    question: How do I check a freelancer's certificate using their national ID?
  phrasing_ops: 1
  slug: lean-technologies-freelancer-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: IBAN ownership verification operations
  name: Lean Technologies Iban Verification API
  phrasing_intents:
  - id: ibanVerification
    intent: Verify the owner of an IBAN
    question: Is this Saudi IBAN actually owned by the person or business I have on file?
  - id: getIbanVerificationBankConfigurations
    intent: List banks available for IBAN verification
    question: Which Saudi banks can I verify IBANs against?
  - id: updateIbanVerificationBankConfigurations
    intent: Enable or disable banks for IBAN verification
    question: How do I stop verifying IBANs against a bank?
  phrasing_ops: 3
  slug: lean-technologies-iban-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Identity Raw Data API from Lean Technologies — 1 operation(s) for identity raw data.
  name: Lean Technologies Identity Raw Data API
  phrasing_intents:
  - id: fetchIdentitiesV2
    intent: Get the account holder's identity details
    question: How do I pull the identity data the bank holds for an account holder?
  phrasing_ops: 1
  slug: lean-technologies-identity-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Income API from Lean Technologies — 3 operation(s) for income.
  name: Lean Technologies Income API
  phrasing_intents:
  - id: verifyIncome
    intent: Get income verification insights for a borrower
    question: How do I verify a borrower's stated income against their bank transactions?
  - id: getEmployment
    intent: Get employment verification results (async)
    question: How do I fetch employment verification results when the async flag is true?
  - id: getEmploymentDetails
    intent: Get employment verification insights
    question: How do I verify a user's employment and salary consistency from their bank account?
  phrasing_ops: 3
  slug: lean-technologies-income-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The International AVS API from Lean Technologies — 1 operation(s) for international avs.
  name: Lean Technologies International AVS API
  phrasing_intents:
  - id: internationalAvsVerification
    intent: Verify an international beneficiary's name
    question: Can I verify the name behind an international IBAN?
  phrasing_ops: 1
  slug: lean-technologies-international-avs-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Endpoints for retrieving KYC documents
  name: Lean Technologies KYC API
  phrasing_intents:
  - id: getPoaDocument
    intent: Download a proof of address document
    question: Can I download a proof of address document by its ID?
  phrasing_ops: 1
  slug: lean-technologies-kyc-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Liabilities API from Lean Technologies — 2 operation(s) for liabilities.
  name: Lean Technologies Liabilities API
  phrasing_intents:
  - id: getCreditObligations
    intent: Get a business's credit obligations
    question: What are a company's loan repayments and credit card balances?
  - id: getNonCreditObligations
    intent: Get a business's non-credit obligations
    question: What are a company's wage and remittance payments?
  phrasing_ops: 2
  slug: lean-technologies-liabilities-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Name Verification API from Lean Technologies — 1 operation(s) for name verification.
  name: Lean Technologies Name Verification API
  phrasing_intents:
  - id: nameVerification
    intent: Verify a bank name against a provided name
    question: Does the name on the bank account match the name I provided?
  phrasing_ops: 1
  slug: lean-technologies-name-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Account Parties API from Lean Technologies — 1 operation(s) for open banking account parties.
  name: Lean Technologies Open Banking Account Parties API
  phrasing_intents:
  - id: GetAccountPartiesV1
    intent: List parties linked to an account
    question: Who are the parties linked to a bank account in the KSA Open Banking ecosystem?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-account-parties-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Accounts API from Lean Technologies — 1 operation(s) for open banking accounts.
  name: Lean Technologies Open Banking Accounts API
  phrasing_intents:
  - id: GetAccountsV1
    intent: List a user's linked bank accounts
    question: Which bank accounts has a customer linked through LinkSDK?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-accounts-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking API from Lean Technologies — 4 operation(s) for open banking.
  name: Lean Technologies Open Banking API
  phrasing_intents:
  - id: createConnectLink
    intent: Create a link for bank consent
    question: How do I send a customer to their bank to give consent for data access?
  - id: getCustomerConsents
    intent: List all consents for a customer
    question: Which banks has a customer consented to share their account data with?
  - id: getCustomerConsentById
    intent: Get one customer consent
    question: What permissions does a specific consent cover?
  - id: trigger_data_refresh_v2
    intent: Refresh data for an entity
    question: How do I pull fresh data for an entity that already has consent?
  phrasing_ops: 4
  slug: lean-technologies-open-banking-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Balances API from Lean Technologies — 1 operation(s) for open banking balances.
  name: Lean Technologies Open Banking Balances API
  phrasing_intents:
  - id: GetAccountBalancesV1
    intent: Get balances for a linked bank account
    question: What is the current balance on a bank account linked through LinkSDK?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-balances-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Beneficiaries API from Lean Technologies — 1 operation(s) for open banking beneficiaries.
  name: Lean Technologies Open Banking Beneficiaries API
  phrasing_intents:
  - id: GetAccountBeneficiariesV1
    intent: List beneficiaries on an account
    question: Who are the payees saved on a customer's bank account?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-beneficiaries-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Direct Debits API from Lean Technologies — 1 operation(s) for open banking direct debits.
  name: Lean Technologies Open Banking Direct Debits API
  phrasing_intents:
  - id: GetAccountDirectDebitsV1
    intent: List a bank account's direct debits
    question: What direct debits are set up on a customer's bank account?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-direct-debits-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Parties API from Lean Technologies — 1 operation(s) for open banking parties.
  name: Lean Technologies Open Banking Parties API
  phrasing_intents:
  - id: GetPartiesV1
    intent: List parties linked to a customer
    question: Which parties are linked to a customer in the KSA Open Banking ecosystem?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-parties-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Scheduled Payments API from Lean Technologies — 1 operation(s) for open banking scheduled payments.
  name: Lean Technologies Open Banking Scheduled Payments API
  phrasing_intents:
  - id: GetAccountScheduledPaymentsV1
    intent: List scheduled payments on an account
    question: What scheduled payments are set up on a user's bank account?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-scheduled-payments-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Standing Orders API from Lean Technologies — 1 operation(s) for open banking standing orders.
  name: Lean Technologies Open Banking Standing Orders API
  phrasing_intents:
  - id: GetAccountStandingOrdersV1
    intent: List a user's standing orders
    question: What standing orders are set up on a user's account?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-standing-orders-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Open Banking Transactions API from Lean Technologies — 1 operation(s) for open banking transactions.
  name: Lean Technologies Open Banking Transactions API
  phrasing_intents:
  - id: GetAccountTransactionsV1
    intent: List a customer's transactions
    question: How do I see the transactions on a customer's bank account?
  phrasing_ops: 1
  slug: lean-technologies-open-banking-transactions-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payment Destination API from Lean Technologies — 3 operation(s) for payment destination.
  name: Lean Technologies Payment Destination API
  phrasing_intents:
  - id: createPaymentDestination
    intent: Add a payment destination
    question: How do I add a beneficiary bank account as a payment destination?
  - id: getPaymentDestinations
    intent: List my payment destinations
    question: Which bank accounts have I stored as payment destinations?
  - id: getPaymentDestinationsByCustomerId
    intent: List a customer's payment destinations
    question: Which payment destinations belong to a particular customer?
  - id: getPaymentDestinationById
    intent: Get a payment destination
    question: What are the details of one payment destination?
  phrasing_ops: 4
  slug: lean-technologies-payment-destination-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payment Intents API from Lean Technologies — 2 operation(s) for payment intents.
  name: Lean Technologies Payment Intents API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent for a customer?
  - id: listPaymentIntents
    intent: List payment intents
    question: Which payment intents have been created for a customer?
  - id: getPaymentIntentById
    intent: Get a payment intent
    question: How do I look up a payment intent by its ID?
  phrasing_ops: 3
  slug: lean-technologies-payment-intents-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Payment link management operations
  name: Lean Technologies Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I create a link a customer can pay through?
  - id: getPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: getPaymentLink
    intent: Get a payment link's status
    question: Is my payment link still active?
  - id: updatePaymentLink
    intent: Disable or re-enable a payment link
    question: How do I stop a payment link from accepting new payments?
  - id: listPaymentLinkUsages
    intent: List a payment link's usages
    question: Who has used my payment link?
  - id: getPaymentLinkUsage
    intent: Get one payment link usage
    question: What identifiers did a payer give when they used my link?
  phrasing_ops: 6
  slug: lean-technologies-payment-links-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payment Source API from Lean Technologies — 2 operation(s) for payment source.
  name: Lean Technologies Payment Source API
  phrasing_intents:
  - id: getPaymentSources
    intent: List a customer's saved payment sources
    question: Which cards or bank accounts has a customer saved for payments?
  - id: getPaymentSourceById
    intent: Get one saved payment source
    question: Can I look up a single saved payment source by its ID?
  - id: deletePaymentSource
    intent: Remove a saved payment source
    question: How do I delete a saved card or bank account from a customer's profile?
  phrasing_ops: 3
  slug: lean-technologies-payment-source-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payments Account On File API from Lean Technologies — 1 operation(s) for payments account on file.
  name: Lean Technologies Payments Account On File API
  phrasing_intents:
  - id: initiateAccountOnFilePayment
    intent: Pay from an authorized account-on-file consent
    question: How do I pay from a customer's authorized account-on-file consent?
  phrasing_ops: 1
  slug: lean-technologies-payments-account-on-file-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payments API from Lean Technologies — 1 operation(s) for payments.
  name: Lean Technologies Payments API
  phrasing_intents:
  - id: getPaymentById
    intent: Get a payment
    question: Can I look up one payment by its ID?
  phrasing_ops: 1
  slug: lean-technologies-payments-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Payouts API from Lean Technologies — 12 operation(s) for payouts.
  name: Lean Technologies Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Queue payouts for a payment
    question: How do I queue payouts for a payment intent?
  - id: getPayouts
    intent: List payout payments
    question: Which payouts have been processed in a given amount range?
  - id: getPaymentHistory
    intent: Get the history of a payment intent
    question: What happened to a payment intent over time?
  - id: getPaymentById
    intent: Get a single payout payment
    question: How do I look up one payout payment by its ID?
  - id: getPaymentIntentById
    intent: Get a payment intent
    question: What amount and currency does a payment intent cover?
  - id: createPayoutDestination
    intent: Create a payout destination
    question: How do I set up a bank account as a payout destination?
  - id: getPayoutDestinationById
    intent: Get a payout destination
    question: How do I look up a payout destination by ID?
  - id: splitPayout
    intent: Split a payout
    question: Can I split a payout by a fixed amount or a percentage?
  phrasing_ops: 13
  slug: lean-technologies-payouts-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Pending & Asynchronous Requests API from Lean Technologies — 1 operation(s) for pending & asynchronous requests.
  name: Lean Technologies Pending & Asynchronous Requests API
  phrasing_intents:
  - id: getResultsV2
    intent: Get the results of an asynchronous request
    question: How do I fetch the results of a request that came back with status PENDING?
  phrasing_ops: 1
  slug: lean-technologies-pending-asynchronous-requests-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Property ownership and title verification operations
  name: Lean Technologies Property Verification API
  phrasing_intents:
  - id: propertyVerification
    intent: Verify a property by Real Estate Number
    question: How do I check whether a property is registered in the Saudi Real Estate Registry?
  - id: propertySearch
    intent: List properties owned by an ID holder
    question: Which properties are registered under a national ID number?
  phrasing_ops: 2
  slug: lean-technologies-property-verification-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Raw Data API from Lean Technologies — 9 operation(s) for raw data.
  name: Lean Technologies Raw Data API
  phrasing_intents:
  - id: fetchAllIdentities
    intent: List the people linked to an account
    question: Who are the individuals linked to a customer's account?
  - id: fetchAccounts
    intent: List a user's linked bank accounts
    question: Which bank accounts has a user linked through LinkSDK?
  - id: fetchBalances
    intent: Get balances for a linked bank account
    question: What is the current balance on a user's linked account?
  - id: fetchTransactions
    intent: Get historical transactions for a bank account
    question: What transactions have been made on a user's linked account?
  - id: fetchCurrentIdentity
    intent: Get the consented user's identity
    question: Who is the person that gave consent for data access?
  - id: fetchBeneficiaries
    intent: Get beneficiaries on a bank account
    question: Who are the payees on a user's linked account?
  - id: fetchDirectDebits
    intent: Get direct debits on a bank account
    question: What direct debits are set up on a user's account?
  - id: fetchScheduledPayments
    intent: Get scheduled payments on a bank account
    question: Which payments are scheduled on a user's account?
  phrasing_ops: 9
  slug: lean-technologies-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The reconciliation API from Lean Technologies — 4 operation(s) for reconciliation.
  name: Lean Technologies Reconciliation API
  phrasing_intents:
  - id: getReconciliationPayments
    intent: Summarize payments for reconciliation
    question: How do I reconcile payments received on a given date?
  - id: getReconciliationPaymentById
    intent: Get a payment's reconciliation details
    question: What are the full details of one payment?
  - id: getDeposits
    intent: List bank deposits for reconciliation
    question: Which deposits have I received from my bank accounts?
  - id: getReconciliationV1PaymentsByPaymentId
    intent: Get a payment (legacy v1)
    question: Is there an older v1 endpoint for retrieving a payment?
  phrasing_ops: 4
  slug: lean-technologies-reconciliation-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Refunds API from Lean Technologies — 2 operation(s) for refunds.
  name: Lean Technologies Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Queue a refund for approval
    question: How do I refund money from a payout back to the sender?
  - id: processRefunds
    intent: Approve or reject a refund
    question: How do I confirm or reject a refund after it's been initiated?
  - id: listRefunds
    intent: List refund transactions
    question: Which refunds have been initiated on my payouts?
  - id: getRefundReasons
    intent: List refund reason codes
    question: What reason codes can I use when creating a refund?
  phrasing_ops: 4
  slug: lean-technologies-refunds-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Report API from Lean Technologies — 4 operation(s) for report.
  name: Lean Technologies Report API
  phrasing_intents:
  - id: createVerificationOfIncomeReport
    intent: Request a verification of income report
    question: How do I get a verification of income report for a customer?
  - id: getVerificationOfIncomeReport
    intent: Get a verification of income report
    question: What does a customer's verification of income report contain?
  - id: createBankStatementsReport
    intent: Request a bank statements report
    question: How do I generate a bank statements report for a customer?
  - id: getBankStatementsReport
    intent: Get a bank statements report
    question: What does a customer's bank statements report include?
  phrasing_ops: 4
  slug: lean-technologies-report-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Scheduled Payments Raw Data API from Lean Technologies — 1 operation(s) for scheduled payments raw data.
  name: Lean Technologies Scheduled Payments Raw Data API
  phrasing_intents:
  - id: fetchScheduledPayments
    intent: List scheduled payments for an account
    question: What payments are scheduled for a customer account?
  phrasing_ops: 1
  slug: lean-technologies-scheduled-payments-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The schedules API allows you to register, manage and inspect scheduled (recurring or explicit) payments executed against an authorized consent.
  name: Lean Technologies Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Register a recurring or explicit payment schedule
    question: How do I set up a recurring payment against an authorized consent?
  - id: listSchedules
    intent: List scheduled payments
    question: Which recurring or explicit payments are scheduled against my consent?
  - id: getSchedule
    intent: Get a schedule's details
    question: What are the full details of one schedule?
  - id: cancelSchedule
    intent: Cancel a schedule
    question: How do I stop a schedule from attempting any more payments?
  - id: pauseSchedule
    intent: Pause a schedule
    question: How do I temporarily stop a schedule without cancelling it?
  - id: resumeSchedule
    intent: Resume a paused schedule
    question: How do I restart a schedule that was paused?
  - id: listUpcomingPayments
    intent: List a schedule's upcoming payments
    question: Which payments are still due on a schedule?
  - id: listScheduledPayments
    intent: List a schedule's scheduled payments
    question: What payments has a schedule already scheduled?
  phrasing_ops: 9
  slug: lean-technologies-schedules-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: Create and inspect payment sessions. Each session has a limited lifetime and progresses through a defined lifecycle from `CREATED` to `COMPLETED` or `EXPIRED`.
  name: Lean Technologies Sessions API
  phrasing_intents:
  - id: createSession
    intent: Create a payment session
    question: How do I start a payment flow for a customer?
  - id: getSession
    intent: Get a payment session's state
    question: Has a customer finished the payment flow I sent them?
  phrasing_ops: 2
  slug: lean-technologies-sessions-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Standing Orders Raw Data API from Lean Technologies — 1 operation(s) for standing orders raw data.
  name: Lean Technologies Standing Orders Raw Data API
  phrasing_intents:
  - id: getStandingOrders
    intent: List an account's standing orders
    question: What standing orders are set up on an account?
  phrasing_ops: 1
  slug: lean-technologies-standing-orders-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Transactions Raw Data API from Lean Technologies — 1 operation(s) for transactions raw data.
  name: Lean Technologies Transactions Raw Data API
  phrasing_intents:
  - id: fetchTransactionsV2
    intent: Get a bank account's historical transactions
    question: How do I pull a user's bank transactions from LinkSDK?
  phrasing_ops: 1
  slug: lean-technologies-transactions-raw-data-api
- baseURL: https://api2.leantech.me
  baseurl_source: declared
  description: The Cash Flows API from Lean Technologies — 1 operation(s) for cash flows.
  name: Lean Technologies Cash Flows API
  phrasing_intents:
  - id: GetCashflow
    intent: Get personal or business cash flow insights
    question: How much cash comes in and out of a personal or business account each month?
  phrasing_ops: 1
  slug: lean-technologies-cash-flows-api
artifact_total: 144
asyncapis:
- description: ''
  name: Lean Technologies Webhooks
  slug: lean-technologies-webhooks
collections:
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Account Controls (New) API
  slug: open-lean-technologies-account-controls-new-api
- collection_type: open
  name: Consents Account Controls (New) Account Controls (New) Account On File API
  slug: open-lean-technologies-account-on-file-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Accounts Raw Data API
  slug: open-lean-technologies-accounts-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Assets API
  slug: open-lean-technologies-assets-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Balance Raw Data API
  slug: open-lean-technologies-balance-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Balances API
  slug: open-lean-technologies-balances-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Bank API
  slug: open-lean-technologies-bank-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Bank Statements Report API
  slug: open-lean-technologies-bank-statements-report-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Banks API
  slug: open-lean-technologies-banks-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Behavioral Insights (New) API
  slug: open-lean-technologies-behavioral-insights-new-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Beneficiaries Raw Data API
  slug: open-lean-technologies-beneficiaries-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Beneficiary Name Verification API
  slug: open-lean-technologies-beneficiary-name-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Cashflow Patterns (New) API
  slug: open-lean-technologies-cashflow-patterns-new-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Cashflows API
  slug: open-lean-technologies-cashflows-api
- collection_type: open
  name: Account Controls (New) Account Controls (New) Consents Account On File API
  slug: open-lean-technologies-consents-account-on-file-api
- collection_type: open
  name: Account On File Account Controls (New) Account Controls (New) Consents API
  slug: open-lean-technologies-consents-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Corporate Verification API
  slug: open-lean-technologies-corporate-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Credit Assessments (New) API
  slug: open-lean-technologies-credit-assessments-new-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Credit Obligations (New) API
  slug: open-lean-technologies-credit-obligations-new-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Customer API
  slug: open-lean-technologies-customer-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Customers API
  slug: open-lean-technologies-customers-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Data refresh API
  slug: open-lean-technologies-data-refresh-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Deposits API
  slug: open-lean-technologies-deposits-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Direct Debits Raw Data API
  slug: open-lean-technologies-direct-debits-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Enrichment API
  slug: open-lean-technologies-enrichment-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Entities API
  slug: open-lean-technologies-entities-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Entity Verification API
  slug: open-lean-technologies-entity-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Events API
  slug: open-lean-technologies-events-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Expenses API
  slug: open-lean-technologies-expenses-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Financial Insights Report API
  slug: open-lean-technologies-financial-insights-report-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Freelancer API
  slug: open-lean-technologies-freelancer-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Freelancer Verification API
  slug: open-lean-technologies-freelancer-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Iban Verification API
  slug: open-lean-technologies-iban-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Identity Raw Data API
  slug: open-lean-technologies-identity-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Income API
  slug: open-lean-technologies-income-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) International AVS API
  slug: open-lean-technologies-international-avs-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) KYC API
  slug: open-lean-technologies-kyc-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Liabilities API
  slug: open-lean-technologies-liabilities-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Name Verification API
  slug: open-lean-technologies-name-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Account Parties API
  slug: open-lean-technologies-open-banking-account-parties-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Accounts API
  slug: open-lean-technologies-open-banking-accounts-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking API
  slug: open-lean-technologies-open-banking-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Balances API
  slug: open-lean-technologies-open-banking-balances-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Beneficiaries API
  slug: open-lean-technologies-open-banking-beneficiaries-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Direct Debits API
  slug: open-lean-technologies-open-banking-direct-debits-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Parties API
  slug: open-lean-technologies-open-banking-parties-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Scheduled Payments API
  slug: open-lean-technologies-open-banking-scheduled-payments-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Standing Orders API
  slug: open-lean-technologies-open-banking-standing-orders-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Open Banking Transactions API
  slug: open-lean-technologies-open-banking-transactions-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payment Destination API
  slug: open-lean-technologies-payment-destination-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payment Intents API
  slug: open-lean-technologies-payment-intents-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payment Links API
  slug: open-lean-technologies-payment-links-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payment Source API
  slug: open-lean-technologies-payment-source-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payments Account On File API
  slug: open-lean-technologies-payments-account-on-file-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payments API
  slug: open-lean-technologies-payments-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Payouts API
  slug: open-lean-technologies-payouts-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Pending & Asynchronous Requests API
  slug: open-lean-technologies-pending-asynchronous-requests-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Property Verification API
  slug: open-lean-technologies-property-verification-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Raw Data API
  slug: open-lean-technologies-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) reconciliation API
  slug: open-lean-technologies-reconciliation-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Refunds API
  slug: open-lean-technologies-refunds-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Report API
  slug: open-lean-technologies-report-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Scheduled Payments Raw Data API
  slug: open-lean-technologies-scheduled-payments-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Schedules API
  slug: open-lean-technologies-schedules-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Sessions API
  slug: open-lean-technologies-sessions-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Standing Orders Raw Data API
  slug: open-lean-technologies-standing-orders-raw-data-api
- collection_type: open
  name: Consents Account On File Account Controls (New) Account Controls (New) Transactions Raw Data API
  slug: open-lean-technologies-transactions-raw-data-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.leantech.me/uae/en/blog
- group: company
  title: ''
  type: Website
  url: https://www.leantech.me/
- group: other
  href: https://artifacts.apis.io/lean-technologies/capabilities/lean-technologies-capability-edges.yml
  title: Lean Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/lean-technologies-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lean-technologies/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.leantech.me
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leantech.me
- group: docs
  title: ''
  type: APIReference
  url: https://docs.leantech.me/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leantech.me/docs/find-your-use-case
- group: start
  title: ''
  type: SignUp
  url: https://dev.leantech.me
- group: operate
  title: ''
  type: Support
  url: https://help.leantech.me
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leantech.me
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leantechnologies
- group: build
  title: ''
  type: Postman
  url: https://github.com/leantechnologies/lean-postman
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leantech.me/uae/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leantech.me/uae/en/legal
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.leantech.me/
- group: auth
  title: ''
  type: Compliance
  url: https://leantech.me/uae/en/security
- group: agent
  href: https://artifacts.apis.io/lean-technologies/llms/lean-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lean-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/lean-technologies/mcp/lean-technologies-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lean-technologies-mcp.yml
- group: build
  href: https://artifacts.apis.io/lean-technologies/packages/lean-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/lean-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/lean-technologies/packages/lean-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/lean-technologies-packages.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/components/lean-technologies-components.yml
  title: ''
  type: Components
  url: components/lean-technologies-components.yml
- group: agent
  href: https://artifacts.apis.io/lean-technologies/well-known/lean-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lean-technologies-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lean-technologies/authentication/lean-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lean-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lean-technologies/scopes/lean-technologies-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lean-technologies-scopes.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/conventions/lean-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lean-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/conventions/lean-technologies-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lean-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/errors/lean-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lean-technologies-problem-types.yml
- group: build
  href: https://artifacts.apis.io/lean-technologies/errors/lean-technologies-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/lean-technologies-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/lifecycle/lean-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lean-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/conformance/lean-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lean-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/data-model/lean-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lean-technologies-data-model.yml
- group: start
  href: https://artifacts.apis.io/lean-technologies/sandbox/lean-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lean-technologies-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lean-technologies/asyncapi/lean-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lean-technologies-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lean-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lean-technologies/agentic-access/lean-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lean-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lean-technologies/security/lean-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lean-technologies-domain-security.yml
created: '2026-07-17'
description: Lean Technologies is a MENA open finance and payments infrastructure platform serving the United Arab Emirates and Saudi Arabia. Its APIs let businesses connect to customers' bank accounts to read financial data (accounts, balances, transactions, identity, income and credit insights) and to move money via pay-by-bank payments, Account-on-File consents, payment links, payouts, refunds and scheduled payments. Lean provides the LinkSDK client for web, iOS, Android, React Native and Flutter, a FAPI-grade OAuth 2.0 authorization server, webhooks, a hosted documentation MCP server, and public Postman collections. Lean is regulated under the UAE Open Finance (CBUAE) and Saudi Open Banking (SAMA) frameworks and is SOC 2 Type II and ISO 27001 certified.
image: https://leantech.me/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at docs.leantech.me over HTTP.
  name: Lean Technologies MCP Server
  slug: lean-documentation
modified: '2026-10-06'
name: Lean Technologies
nav: Providers
network: true
overview: 'Lean Technologies publishes 33 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account Controls (New) API, Account On File API, Accounts Raw Data API, and 62 more. Tagged areas include Open Banking, Open Finance, Payments, Financial Data, and Fintech.


  The Lean Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lean Technologies'' developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, authentication, and 30 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Lean Technologies API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 15
  slug: lean-technologies-rules
scopes:
- name: Lean Technologies Scopes
  scope_count: 2
  slug: lean-technologies-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 20.4
      score: 43.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 60.4
    developer_ergonomics: 66.9
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 43.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lean-technologies/lean-technologies-2026-07-25T224735.png
security:
- kind: authentication
  name: Lean Technologies Authentication
  slug: lean-technologies-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lean Technologies Domain Security
  slug: lean-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lean Technologies Trust Center
  slug: lean-technologies-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, UAE Information Assurance (IAR)
skill_count: 4
skills:
- name: Set up recurring Account-on-File payments
  slug: lean-technologies-account-on-file
  url: https://artifacts.apis.io/lean-technologies/skills/lean-technologies-account-on-file.md
- name: Fetch a customer's bank data
  slug: lean-technologies-fetch-bank-data
  url: https://artifacts.apis.io/lean-technologies/skills/lean-technologies-fetch-bank-data.md
- name: Collect a pay-by-bank payment
  slug: lean-technologies-pay-by-bank
  url: https://artifacts.apis.io/lean-technologies/skills/lean-technologies-pay-by-bank.md
- name: Run income and credit assessment
  slug: lean-technologies-verify-income
  url: https://artifacts.apis.io/lean-technologies/skills/lean-technologies-verify-income.md
slug: lean-technologies
tags:
- Open Banking
- Open Finance
- Payments
- Financial Data
- Fintech
- MENA
- United Arab Emirates
- Saudi Arabia
- Pay by Bank
- Bank Data
- Account Verification
- Payouts
website: https://www.leantech.me/
---
