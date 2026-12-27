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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: first direct Agentic Access
  operation_count: 86
  slug: first-direct-agentic-access
  summary_line: 86 operations · 20 acting
api_count: 4
apis:
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Account Access Consents API from first direct — 2 operation(s) for account access consents.
  name: first direct Account Access Consents API
  phrasing_intents:
  - id: CreateAccountAccessConsents
    intent: Request an account access consent
    question: How does an AISP ask a bank for permission to read a customer's accounts?
  - id: GetAccountAccessConsentsConsentId
    intent: Check an account access consent
    question: Has the customer's consent to read their accounts been granted yet?
  - id: DeleteAccountAccessConsentsConsentId
    intent: Revoke an account access consent
    question: How does an AISP tell the bank the customer revoked account access?
  phrasing_ops: 3
  slug: first-direct-account-access-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Accounts API from first direct — 2 operation(s) for accounts.
  name: first direct Accounts API
  phrasing_intents:
  - id: GetAccounts
    intent: List the PSU's accounts
    question: Which accounts does the PSU have consented to share with my app?
  - id: GetAccountsAccountId
    intent: Get one account
    question: How do I look up a single account by its ID?
  phrasing_ops: 2
  slug: first-direct-accounts-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting ATM data
  name: first direct ATM API
  phrasing_intents:
  - id: getAtms
    intent: List ATMs
    question: Where are all the ATMs located?
  - id: headAtms
    intent: Check the ATM list
    question: Has the ATM list changed since a date?
  phrasing_ops: 2
  slug: first-direct-atm-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Balances API from first direct — 2 operation(s) for balances.
  name: first direct Balances API
  phrasing_intents:
  - id: GetAccountsAccountIdBalances
    intent: Get the balance of one account
    question: What is the current balance of a specific account?
  - id: GetBalances
    intent: Get balances for accounts the PSU consented to
    question: How do I get the balances of all accounts the PSU consented to?
  phrasing_ops: 2
  slug: first-direct-balances-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Business Current Account data
  name: first direct BCA API
  phrasing_intents:
  - id: getBusinessCurrentAccounts
    intent: List business current accounts
    question: Which current accounts does the business current accounts endpoint return?
  - id: headBusinessCurrentAccounts
    intent: Check business current accounts
    question: Has the business current accounts data changed since a given date?
  phrasing_ops: 2
  slug: first-direct-bca-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Beneficiaries API from first direct — 2 operation(s) for beneficiaries.
  name: first direct Beneficiaries API
  phrasing_intents:
  - id: GetAccountsAccountIdBeneficiaries
    intent: List beneficiaries of a PSU account
    question: Which beneficiaries are set up on a specific PSU account?
  - id: GetBeneficiaries
    intent: List all beneficiaries across accounts
    question: What payees has the PSU consented to across all their accounts?
  phrasing_ops: 2
  slug: first-direct-beneficiaries-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Branch data
  name: first direct Branch API
  phrasing_intents:
  - id: getBranches
    intent: List branches
    question: What branches are open?
  - id: headBranches
    intent: Check the branches data
    question: When was the branches data last modified?
  phrasing_ops: 2
  slug: first-direct-branch-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Commercial Credit Card data
  name: first direct CCC API
  phrasing_intents:
  - id: getCommercialCreditCards
    intent: List commercial credit cards
    question: Which commercial credit cards does First Direct offer?
  - id: headCommercialCreditCards
    intent: Check the commercial credit cards list
    question: Has the commercial credit cards list changed since a given date?
  phrasing_ops: 2
  slug: first-direct-ccc-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Direct Debits API from first direct — 2 operation(s) for direct debits.
  name: first direct Debits API
  phrasing_intents:
  - id: GetAccountsAccountIdDirectDebits
    intent: List direct debits for an account
    question: Which direct debits are set up on a specific account?
  - id: GetDirectDebits
    intent: List direct debits across accounts
    question: What direct debits has the PSU consented to across all accounts?
  phrasing_ops: 2
  slug: first-direct-direct-debits-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Payment Consents API from first direct — 3 operation(s) for domestic payment consents.
  name: first direct Domestic Payment Consents API
  phrasing_intents:
  - id: CreateDomesticPaymentConsents
    intent: Register a consent to make a domestic payment
    question: How do I register a consent so a payee can take a payment from a payer's account?
  - id: GetDomesticPaymentConsentsConsentId
    intent: Check the status of a domestic payment consent
    question: Has the payer's consent to a domestic payment been granted yet?
  - id: GetDomesticPaymentConsentsConsentIdFundsConfirmation
    intent: Confirm funds for a domestic payment
    question: Does the payer have enough money to cover a domestic payment?
  phrasing_ops: 3
  slug: first-direct-domestic-payment-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Payments API from first direct — 3 operation(s) for domestic payments.
  name: first direct Domestic Payments API
  phrasing_intents:
  - id: CreateDomesticPayments
    intent: Initiate a domestic payment
    question: How do I send a domestic payment from a payer's account?
  - id: GetDomesticPaymentsDomesticPaymentId
    intent: Check a domestic payment's status
    question: Has my initiated domestic payment been processed yet?
  - id: GetDomesticPaymentsDomesticPaymentIdPaymentDetails
    intent: Get detailed status of a domestic payment
    question: Can I see the full transaction details of a domestic payment?
  phrasing_ops: 3
  slug: first-direct-domestic-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Scheduled Payment Consents API from first direct — 2 operation(s) for domestic scheduled payment consents.
  name: first direct Domestic Scheduled Payment Consents API
  phrasing_intents:
  - id: CreateDomesticScheduledPaymentConsents
    intent: Register an intent to send a scheduled payment
    question: How do I register a payer's intent to make a scheduled payment?
  - id: GetDomesticScheduledPaymentConsentsConsentId
    intent: Check a scheduled payment consent
    question: Has a scheduled payment consent been accepted yet?
  phrasing_ops: 2
  slug: first-direct-domestic-scheduled-payment-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from first direct — 3 operation(s) for domestic scheduled payments.
  name: first direct Domestic Scheduled Payments API
  phrasing_intents:
  - id: CreateDomesticScheduledPayments
    intent: Initiate a scheduled domestic payment
    question: How do I set up a recurring domestic payment that the payer already approved?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentId
    intent: Check the status of a scheduled payment
    question: Has my scheduled domestic payment gone through yet?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentIdPaymentDetails
    intent: Get detailed status of a scheduled payment
    question: Can I see the full payment details and status of a scheduled payment?
  phrasing_ops: 3
  slug: first-direct-domestic-scheduled-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Standing Order Consents API from first direct — 2 operation(s) for domestic standing order consents.
  name: first direct Domestic Standing Order Consents API
  phrasing_intents:
  - id: CreateDomesticStandingOrderConsents
    intent: Register a standing order consent
    question: How does a payer give a PISP permission to collect recurring domestic payments?
  - id: GetDomesticStandingOrderConsentsConsentId
    intent: Check a standing order consent
    question: Has a standing order consent been accepted yet?
  phrasing_ops: 2
  slug: first-direct-domestic-standing-order-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Domestic Standing Orders API from first direct — 3 operation(s) for domestic standing orders.
  name: first direct Domestic Standing Orders API
  phrasing_intents:
  - id: CreateDomesticStandingOrders
    intent: Submit a domestic standing order
    question: How do I set up a recurring domestic payment under an existing arrangement?
  - id: GetDomesticStandingOrdersDomesticStandingOrderId
    intent: Check a domestic standing order
    question: Has my domestic standing order been submitted yet?
  - id: GetDomesticStandingOrdersDomesticStandingOrderIdPaymentDetails
    intent: Get a standing order payment's details
    question: What are the payment details of a domestic standing order?
  phrasing_ops: 3
  slug: first-direct-domestic-standing-orders-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The File Payment Consents API from first direct — 3 operation(s) for file payment consents.
  name: first direct File Payment Consents API
  phrasing_intents:
  - id: CreateFilePaymentConsents
    intent: Register an intent to send a file payment
    question: How does a payment initiation service provider register an intent to send a file payment?
  - id: GetFilePaymentConsentsConsentId
    intent: Check a file payment consent's status
    question: Has the payer confirmed the file payment consent I registered?
  - id: CreateFilePaymentConsentsConsentIdFile
    intent: Upload a file of payments for a consent
    question: How does a PISP upload a file of payments for a consent so the PSU can authenticate it?
  - id: GetFilePaymentConsentsConsentIdFile
    intent: Download a file payment consent's uploaded file
    question: Can I download the file a payer uploaded for a file payment consent?
  phrasing_ops: 4
  slug: first-direct-file-payment-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The File Payments API from first direct — 4 operation(s) for file payments.
  name: first direct File Payments API
  phrasing_intents:
  - id: CreateFilePayments
    intent: Submit a file of payments to the ASPSP
    question: How does a payment initiation service send a batch of payments to a bank?
  - id: GetFilePaymentsFilePaymentId
    intent: Check the status of a file payment
    question: Has the bank started processing my file payment yet?
  - id: GetFilePaymentsFilePaymentIdPaymentDetails
    intent: Get payment details within a file payment
    question: Which individual payments are in a file payment and what is their status?
  - id: GetFilePaymentsFilePaymentIdReportFile
    intent: Download a payment report file
    question: Where do I download the report file the bank sent back for a file payment?
  phrasing_ops: 4
  slug: first-direct-file-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Funds Confirmation Consents API from first direct — 2 operation(s) for funds confirmation consents.
  name: first direct Funds Confirmation Consents API
  phrasing_intents:
  - id: CreateFundsConfirmationConsents
    intent: Request a funds confirmation consent
    question: How does a payment provider ask a bank to confirm a customer has funds?
  - id: GetFundsConfirmationConsentsConsentId
    intent: Check a funds confirmation consent
    question: Has the bank accepted my funds confirmation consent?
  - id: DeleteFundsConfirmationConsentsConsentId
    intent: Revoke a funds confirmation consent
    question: How do I cancel a funds confirmation consent?
  phrasing_ops: 3
  slug: first-direct-funds-confirmation-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Funds Confirmations API from first direct — 1 operation(s) for funds confirmations.
  name: first direct Funds Confirmations API
  phrasing_intents:
  - id: CreateFundsConfirmations
    intent: Check a payer has enough funds
    question: Can I check whether a customer has enough money to cover a payment?
  phrasing_ops: 1
  slug: first-direct-funds-confirmations-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Payment Consents API from first direct — 3 operation(s) for international payment consents.
  name: first direct International Payment Consents API
  phrasing_intents:
  - id: CreateInternationalPaymentConsents
    intent: Register an intent to make an international payment
    question: How does a payment initiation service provider register the intent to send an international payment?
  - id: GetInternationalPaymentConsentsConsentId
    intent: Check the status of an international payment consent
    question: Has the payer's consent to an international payment been recorded yet?
  - id: GetInternationalPaymentConsentsConsentIdFundsConfirmation
    intent: Confirm funds for an international payment
    question: Does the payer have enough money to cover an international payment?
  phrasing_ops: 3
  slug: first-direct-international-payment-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Payments API from first direct — 3 operation(s) for international payments.
  name: first direct International Payments API
  phrasing_intents:
  - id: CreateInternationalPayments
    intent: Initiate an international payment
    question: How do I send a cross-border payment from my app?
  - id: GetInternationalPaymentsInternationalPaymentId
    intent: Check an international payment's status
    question: Has my international payment been sent yet?
  - id: GetInternationalPaymentsInternationalPaymentIdPaymentDetails
    intent: Get detailed info on an international payment
    question: Where can I see the full details of a cross-border payment?
  phrasing_ops: 3
  slug: first-direct-international-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Scheduled Payments API from first direct — 3 operation(s) for international scheduled payments.
  name: first direct International Scheduled Payments API
  phrasing_intents:
  - id: CreateInternationalScheduledPayments
    intent: Schedule an international recurring payment
    question: How do I set up a recurring international payment approved by the payer?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentId
    intent: Check an international scheduled payment
    question: Has my scheduled international payment gone through?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentIdPaymentDetails
    intent: Get details of an international scheduled payment
    question: Can I see the full details of a scheduled international payment?
  phrasing_ops: 3
  slug: first-direct-international-scheduled-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Scheduled Payments Consents API from first direct — 3 operation(s) for international scheduled payments consents.
  name: first direct International Scheduled Payments Consents API
  phrasing_intents:
  - id: CreateInternationalScheduledPaymentConsents
    intent: Register an intent to send a scheduled international payment
    question: How does a payment initiation service provider register the intent to send a scheduled international payment?
  - id: GetInternationalScheduledPaymentConsentsConsentId
    intent: Get a scheduled international payment consent
    question: Has the payer given consent for my PIS service to make an international scheduled payment?
  - id: GetInternationalScheduledPaymentConsentsConsentIdFundsConfirmation
    intent: Confirm funds for a scheduled international payment
    question: Does the payer have enough funds to cover a scheduled international payment?
  phrasing_ops: 3
  slug: first-direct-international-scheduled-payments-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Standing Orders API from first direct — 3 operation(s) for international standing orders.
  name: first direct International Standing Orders API
  phrasing_intents:
  - id: CreateInternationalStandingOrders
    intent: Submit an international standing order
    question: How do I set up a recurring international SEPA standing order?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentId
    intent: Check an international standing order
    question: Has my international standing order been submitted?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentIdPaymentDetails
    intent: Get details of an international standing order
    question: What are the details of an international standing order payment?
  phrasing_ops: 3
  slug: first-direct-international-standing-orders-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The International Standing Orders Consents API from first direct — 2 operation(s) for international standing orders consents.
  name: first direct International Standing Orders Consents API
  phrasing_intents:
  - id: CreateInternationalStandingOrderConsents
    intent: Register an intent to make recurring international payments
    question: How do I register a standing order consent so a payer can pay me regularly?
  - id: GetInternationalStandingOrderConsentsConsentId
    intent: Check an international standing order consent
    question: Has the payer approved my international standing order consent?
  phrasing_ops: 2
  slug: first-direct-international-standing-orders-consents-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Offers API from first direct — 2 operation(s) for offers.
  name: first direct Offers API
  phrasing_intents:
  - id: GetAccountsAccountIdOffers
    intent: Get offers for an account
    question: What offers are available for a specific PSU account?
  - id: GetOffers
    intent: Get offers across all consented accounts
    question: Which offers apply across the accounts a user consented to?
  phrasing_ops: 2
  slug: first-direct-offers-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Parties API from first direct — 3 operation(s) for parties.
  name: first direct Parties API
  phrasing_intents:
  - id: GetAccountsAccountIdParties
    intent: List the account holder and operator parties
    question: Who are the account holders and operators for a PSU account?
  - id: GetAccountsAccountIdParty
    intent: Get the party that gave permission
    question: Which party granted the AISP permission to view an account?
  - id: GetParty
    intent: Get the party that gave consent for an account
    question: What details are held about the party that gave consent for an account?
  phrasing_ops: 3
  slug: first-direct-parties-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Personal Current Account data
  name: first direct PCA API
  phrasing_intents:
  - id: getPersonalCurrentAccounts
    intent: List personal current accounts
    question: Which personal current accounts are available in the Open Data dataset?
  - id: headPersonalCurrentAccounts
    intent: Check personal current accounts
    question: Has the personal current account data changed since a given date?
  phrasing_ops: 2
  slug: first-direct-pca-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Products API from first direct — 2 operation(s) for products.
  name: first direct Products API
  phrasing_intents:
  - id: GetAccountsAccountIdProduct
    intent: Get the product type of an account
    question: What product type is a particular PSU's account?
  - id: GetProducts
    intent: List account product types
    question: Which account product types can I offer?
  phrasing_ops: 2
  slug: first-direct-products-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Scheduled Payments API from first direct — 2 operation(s) for scheduled payments.
  name: first direct Scheduled Payments API
  phrasing_intents:
  - id: GetAccountsAccountIdScheduledPayments
    intent: List scheduled payments for an account
    question: What recurring payments are set up on a specific PSU account?
  - id: GetScheduledPayments
    intent: List scheduled payments across accounts
    question: Which scheduled payments has the PSU consented to across all accounts?
  phrasing_ops: 2
  slug: first-direct-scheduled-payments-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: Endpoint for getting Unsecured SME Loan data
  name: first direct SME API
  phrasing_intents:
  - id: getUnsecuredSmeLoans
    intent: List unsecured SME loans
    question: Which unsecured loans are available to small businesses?
  - id: headUnsecuredSmeLoans
    intent: Check unsecured SME loans
    question: Has the unsecured SME lending data changed since a date?
  phrasing_ops: 2
  slug: first-direct-sme-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Standing Orders API from first direct — 2 operation(s) for standing orders.
  name: first direct Standing Orders API
  phrasing_intents:
  - id: GetAccountsAccountIdStandingOrders
    intent: List standing orders on one account
    question: What standing orders are set up on a specific bank account?
  - id: GetStandingOrders
    intent: List standing orders across all accounts
    question: Which standing orders has the user consented to across all their accounts?
  phrasing_ops: 2
  slug: first-direct-standing-orders-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Statements API from first direct — 5 operation(s) for statements.
  name: first direct Statements API
  phrasing_intents:
  - id: GetAccountsAccountIdStatements
    intent: List statements for an account
    question: Which statements are available for a specific account?
  - id: GetAccountsAccountIdStatementsStatementId
    intent: Get one statement for an account
    question: What are the details of a single statement on an account?
  - id: GetAccountsAccountIdStatementsStatementIdFile
    intent: Download a statement as a file
    question: Can I download an account statement as a PDF or other file?
  - id: GetAccountsAccountIdStatementsStatementIdTransactions
    intent: List transactions on a statement
    question: Which transactions appear on a particular statement?
  - id: GetStatements
    intent: List statements across all accounts
    question: Which statements does the PSU have consented to across all accounts?
  phrasing_ops: 5
  slug: first-direct-statements-api
- baseURL: https://api.hsbc.com/open-banking/v2.2
  baseurl_source: declared
  description: The Transactions API from first direct — 2 operation(s) for transactions.
  name: first direct Transactions API
  phrasing_intents:
  - id: GetAccountsAccountIdTransactions
    intent: Get transactions for one account
    question: How do I pull the transaction history for a single bank account?
  - id: GetTransactions
    intent: Get transactions across accounts
    question: Can I fetch transaction history for all accounts the user consented to?
  phrasing_ops: 2
  slug: first-direct-transactions-api
artifact_total: 63
collections:
- collection_type: open
  name: Open Data API
  slug: open-obie-opendata
common:
- group: design
  href: https://artifacts.apis.io/first-direct/rules/first-direct-rules.yml
  title: ''
  type: Spectral
  url: rules/first-direct-rules.yml
- group: design
  href: https://artifacts.apis.io/first-direct/json-ld/first-direct-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/first-direct-context.jsonld
- group: design
  href: https://artifacts.apis.io/first-direct/vocabulary/first-direct-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/first-direct-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/first-direct/hosts/first-direct-hosts.yml
  title: ''
  type: Hosts
  url: hosts/first-direct-hosts.yml
- group: other
  href: https://artifacts.apis.io/first-direct/vendors/first-direct-vendors.yml
  title: ''
  type: Vendors
  url: vendors/first-direct-vendors.yml
- group: other
  href: https://artifacts.apis.io/first-direct/capabilities/first-direct-capability-edges.yml
  title: first direct Business Capability Map
  type: CapabilityMap
  url: capabilities/first-direct-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/first-direct/mcp/first-direct-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/first-direct-mcp.yml
- group: agent
  href: https://artifacts.apis.io/first-direct/agentic-access/first-direct-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/first-direct-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/first-direct/security/first-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-direct-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/first-direct/scopes/first-direct-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/first-direct-scopes.yml
- group: auth
  href: https://artifacts.apis.io/first-direct/authentication/first-direct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-direct-authentication.yml
- group: design
  href: https://artifacts.apis.io/first-direct/conventions/first-direct-conventions.yml
  title: ''
  type: Conventions
  url: conventions/first-direct-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-direct/conventions/first-direct-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/first-direct-conventions.yml
- group: design
  href: https://artifacts.apis.io/first-direct/errors/first-direct-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/first-direct-problem-types.yml
- group: design
  href: https://artifacts.apis.io/first-direct/conformance/first-direct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-direct-conformance.yml
- group: design
  href: https://artifacts.apis.io/first-direct/lifecycle/first-direct-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/first-direct-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://standards.openbanking.org.uk/operational-guidelines/change-and-communication-management/
- group: operate
  href: https://artifacts.apis.io/first-direct/changelog/first-direct-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/first-direct-changelog.yml
- group: design
  href: https://artifacts.apis.io/first-direct/data-model/first-direct-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-direct-data-model.yml
- group: start
  href: https://artifacts.apis.io/first-direct/sandbox/first-direct-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-direct-sandbox.yml
- group: build
  title: ''
  type: Postman
  url: https://develop.hsbc.com/knowledge-article/get-started-open-banking-apis
- group: agent
  href: https://artifacts.apis.io/first-direct/well-known/first-direct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-direct-well-known.yml
- group: auth
  href: https://artifacts.apis.io/first-direct/security/first-direct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-direct-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hsbc.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/first-direct/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/first-direct/overlays/first-direct-obie-account-info-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/first-direct-obie-account-info-overlay.yaml
- group: other
  href: https://artifacts.apis.io/first-direct/overlays/first-direct-obie-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/first-direct-obie-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/first-direct/overlays/first-direct-obie-confirmation-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/first-direct-obie-confirmation-funds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/first-direct/overlays/first-direct-obie-opendata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/first-direct-obie-opendata-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://develop.hsbc.com/knowledge-article/get-started-open-banking-apis
- group: start
  title: ''
  type: SignUp
  url: https://develop.hsbc.com/
- group: company
  title: ''
  type: Website
  url: https://www.firstdirect.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://develop.hsbc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://develop.hsbc.com/knowledge-article/get-started-open-banking-apis
- group: other
  title: ''
  type: OpenBanking
  url: https://www.firstdirect.com/ways-to-bank/open-banking/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hsbc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/first-direct
- group: operate
  title: ''
  type: Support
  url: https://www.firstdirect.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstdirect.com/legals/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstdirect.com/privacy/
- group: other
  href: https://artifacts.apis.io/first-direct/eligibility/first-direct-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-direct-eligibility.yml
created: '2026-07-23'
description: first direct is a telephone- and internet-based retail bank and a division of HSBC UK Bank plc, headquartered in Leeds, England and launched in 1989. It offers personal current accounts, savings, credit cards, loans, mortgages and insurance to UK consumers with a reputation for customer service, operating with no physical branches of its own. As an HSBC brand, first direct participates in the UK Open Banking regime under HSBC UK - one of the nine CMA9 banks mandated by the Competition and Markets Authority - and is regulated by the Financial Conduct Authority (FCA) and Prudential Regulation Authority (PRA). Its Open Banking surfaces conform to the Open Banking Implementation Entity (OBIE / Open Banking Limited) standards - a public, unauthenticated Open Data API (personal current account product reference data, ATM and branch locators, published on the shared HSBC api.hsbc.com host where "first direct" appears as a distinct brand) and the FAPI-secured OBIE Read/Write APIs -
  Account and Transaction Information (AIS), Payment Initiation (PIS) and Confirmation of Funds (CBPII) - onboarded and documented through HSBC's developer portal at develop.hsbc.com, which serves the HSBC UK, first direct and M&S Bank brands.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: File
  property_count: 0
  slug: first-direct-file
- name: OBFundsConfirmationConsent1
  property_count: 1
  slug: first-direct-obfunds-confirmation-consent1
- name: OBFundsConfirmation1
  property_count: 1
  slug: first-direct-obfunds-confirmation1
- name: OBReadConsent1
  property_count: 2
  slug: first-direct-obread-consent1
- name: OBWriteDomesticConsent4
  property_count: 2
  slug: first-direct-obwrite-domestic-consent4
- name: OBWriteDomesticScheduledConsent4
  property_count: 2
  slug: first-direct-obwrite-domestic-scheduled-consent4
- name: OBWriteDomesticScheduled2
  property_count: 2
  slug: first-direct-obwrite-domestic-scheduled2
- name: OBWriteDomesticStandingOrderConsent5
  property_count: 2
  slug: first-direct-obwrite-domestic-standing-order-consent5
- name: OBWriteDomesticStandingOrder3
  property_count: 2
  slug: first-direct-obwrite-domestic-standing-order3
- name: OBWriteDomestic2
  property_count: 2
  slug: first-direct-obwrite-domestic2
- name: OBWriteFileConsent3
  property_count: 1
  slug: first-direct-obwrite-file-consent3
- name: OBWriteFile2
  property_count: 1
  slug: first-direct-obwrite-file2
- name: OBWriteInternationalConsent5
  property_count: 2
  slug: first-direct-obwrite-international-consent5
- name: OBWriteInternationalScheduledConsent5
  property_count: 2
  slug: first-direct-obwrite-international-scheduled-consent5
- name: OBWriteInternationalScheduled3
  property_count: 2
  slug: first-direct-obwrite-international-scheduled3
- name: OBWriteInternationalStandingOrderConsent6
  property_count: 2
  slug: first-direct-obwrite-international-standing-order-consent6
- name: OBWriteInternationalStandingOrder4
  property_count: 2
  slug: first-direct-obwrite-international-standing-order4
- name: OBWriteInternational3
  property_count: 2
  slug: first-direct-obwrite-international3
jsonld:
- class_count: 120
  name: First Direct Context
  property_count: 123
  slug: first-direct-context
layout: provider
modified: '2026-09-16'
name: first direct
nav: Providers
network: true
overview: 'first direct publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, ATM API, and 31 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The first direct catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  first direct''s developer surface includes authentication, changelog, sandbox, getting-started guide, signup flow, documentation, support, and 34 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: first direct API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 8
    warn: 7
  slug: first-direct-rules
scopes:
- name: first direct Scopes
  scope_count: 3
  slug: first-direct-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 20.4
      score: 43.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.1
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 41.3
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 43.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/first-direct/first-direct-2026-07-25T214603.png
security:
- kind: authentication
  name: first direct Authentication
  slug: first-direct-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: first direct Domain Security
  slug: first-direct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: first direct Vulnerability Disclosure
  slug: first-direct-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 3
skills:
- name: Retrieve account information (AIS)
  slug: first-direct-account-information
  url: https://artifacts.apis.io/first-direct/skills/first-direct-account-information.md
- name: Confirm availability of funds (CBPII)
  slug: first-direct-confirmation-of-funds
  url: https://artifacts.apis.io/first-direct/skills/first-direct-confirmation-of-funds.md
- name: Initiate a domestic payment (PIS)
  slug: first-direct-domestic-payment
  url: https://artifacts.apis.io/first-direct/skills/first-direct-domestic-payment.md
slug: first-direct
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Open Data
- HSBC
- Fintech
website: https://www.firstdirect.com/
---
