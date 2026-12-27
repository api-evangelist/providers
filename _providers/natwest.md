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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: NatWest Group Agentic Access
  operation_count: 74
  slug: natwest-agentic-access
  summary_line: 74 operations · 20 acting
api_count: 3
apis:
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Account Access API from NatWest Group — 2 operation(s) for account access.
  name: NatWest Group Account Access API
  phrasing_intents:
  - id: CreateAccountAccessConsents
    intent: Request consent to access a customer's accounts
    question: How do I get a third-party app access to a customer's bank accounts?
  - id: GetAccountAccessConsentsConsentId
    intent: Check an account access consent
    question: Is a given account access consent still active?
  - id: DeleteAccountAccessConsentsConsentId
    intent: Revoke an account access consent
    question: How do I revoke a third-party app's access to a customer's accounts?
  phrasing_ops: 3
  slug: natwest-account-access-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Accounts API from NatWest Group — 2 operation(s) for accounts.
  name: NatWest Group Accounts API
  phrasing_intents:
  - id: GetAccounts
    intent: List the customer's accounts
    question: Which accounts does the customer hold?
  - id: GetAccountsAccountId
    intent: Get one account
    question: What is the balance of a specific account?
  phrasing_ops: 2
  slug: natwest-accounts-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Balances API from NatWest Group — 2 operation(s) for balances.
  name: NatWest Group Balances API
  phrasing_intents:
  - id: GetAccountsAccountIdBalances
    intent: Get balances for one account
    question: What is the current balance of a single account?
  - id: GetBalances
    intent: Get balances across all accounts
    question: What is the balance across all my accounts?
  phrasing_ops: 2
  slug: natwest-balances-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Beneficiaries API from NatWest Group — 2 operation(s) for beneficiaries.
  name: NatWest Group Beneficiaries API
  phrasing_intents:
  - id: GetAccountsAccountIdBeneficiaries
    intent: List beneficiaries of one account
    question: Who are the payees on a particular account?
  - id: GetBeneficiaries
    intent: List all beneficiaries across accounts
    question: Which payees have I saved across all my accounts?
  phrasing_ops: 2
  slug: natwest-beneficiaries-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Direct Debits API from NatWest Group — 2 operation(s) for direct debits.
  name: NatWest Group Direct Debits API
  phrasing_intents:
  - id: GetAccountsAccountIdDirectDebits
    intent: List direct debits on an account
    question: What direct debit payments are set up on one of my accounts?
  - id: GetDirectDebits
    intent: List direct debits across all accounts
    question: Which direct debit payments have I set up across all my accounts?
  phrasing_ops: 2
  slug: natwest-direct-debits-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Payments API from NatWest Group — 5 operation(s) for domestic payments.
  name: NatWest Group Domestic Payments API
  phrasing_intents:
  - id: CreateDomesticPaymentConsents
    intent: Create a consent for a domestic payment
    question: How do I get a customer's consent to pay a UK bank account?
  - id: GetDomesticPaymentConsentsConsentId
    intent: Get a domestic payment consent
    question: What is the status of a domestic payment consent I created?
  - id: GetDomesticPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for a domestic payment consent
    question: Do I have enough money before sending a UK payment?
  - id: CreateDomesticPayments
    intent: Send a domestic payment
    question: How do I send a payment to a UK bank account?
  - id: GetDomesticPaymentsDomesticPaymentId
    intent: Get a domestic payment
    question: Has my UK payment gone through?
  phrasing_ops: 5
  slug: natwest-domestic-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from NatWest Group — 4 operation(s) for domestic scheduled payments.
  name: NatWest Group Domestic Scheduled Payments API
  phrasing_intents:
  - id: CreateDomesticScheduledPaymentConsents
    intent: Consent to a scheduled payment
    question: How do I get a payer's consent for a scheduled payment?
  - id: GetDomesticScheduledPaymentConsentsConsentId
    intent: Get a scheduled payment consent
    question: What is the status of a scheduled payment consent?
  - id: CreateDomesticScheduledPayments
    intent: Schedule a recurring payment
    question: How do I schedule a recurring payment?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentId
    intent: Get a scheduled payment
    question: Has a scheduled payment gone out yet?
  phrasing_ops: 4
  slug: natwest-domestic-scheduled-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Domestic Standing Orders API from NatWest Group — 4 operation(s) for domestic standing orders.
  name: NatWest Group Domestic Standing Orders API
  phrasing_intents:
  - id: CreateDomesticStandingOrderConsents
    intent: Consent to a standing order
    question: How do I give consent for a recurring domestic standing order?
  - id: GetDomesticStandingOrderConsentsConsentId
    intent: Get a standing order consent
    question: What is the status of a standing order consent I created?
  - id: CreateDomesticStandingOrders
    intent: Create a domestic standing order
    question: How do I set up a recurring domestic payment?
  - id: GetDomesticStandingOrdersDomesticStandingOrderId
    intent: Get a domestic standing order
    question: What are the details of a domestic standing order?
  phrasing_ops: 4
  slug: natwest-domestic-standing-orders-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The File Payments API from NatWest Group — 6 operation(s) for file payments.
  name: NatWest Group File Payments API
  phrasing_intents:
  - id: CreateFilePaymentConsents
    intent: Create a file payment consent
    question: How do I give a third-party app permission to send file payments from my account?
  - id: GetFilePaymentConsentsConsentId
    intent: Get a file payment consent
    question: What is the status of a file payment consent I created?
  - id: CreateFilePaymentConsentsConsentIdFile
    intent: Upload a file of mandates or payments
    question: How do I charge a batch of payees with a file of mandates?
  - id: GetFilePaymentConsentsConsentIdFile
    intent: Download a file payment consent file
    question: Can I download the file that represents a file payment consent?
  - id: CreateFilePayments
    intent: Submit a file payment
    question: How do I send a file-based payment through the payment initiation service?
  - id: GetFilePaymentsFilePaymentId
    intent: Get a file payment
    question: What is the status of a file payment I submitted?
  - id: GetFilePaymentsFilePaymentIdReportFile
    intent: Download a file payment report
    question: Can I download the report file for a file payment?
  phrasing_ops: 7
  slug: natwest-file-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Funds Confirmations API from NatWest Group — 3 operation(s) for funds confirmations.
  name: NatWest Group Funds Confirmations API
  phrasing_intents:
  - id: CreateFundsConfirmationConsents
    intent: Request a funds confirmation consent
    question: How do I ask a customer to confirm their funds before a payment?
  - id: GetFundsConfirmationConsentsConsentId
    intent: Get a funds confirmation consent
    question: Is a funds confirmation consent still active?
  - id: DeleteFundsConfirmationConsentsConsentId
    intent: Revoke a funds confirmation consent
    question: How do I cancel a customer's funds confirmation consent?
  - id: CreateFundsConfirmations
    intent: Request a funds confirmation
    question: Can I check a customer's funds before a transaction?
  phrasing_ops: 4
  slug: natwest-funds-confirmations-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The International Payments API from NatWest Group — 5 operation(s) for international payments.
  name: NatWest Group International Payments API
  phrasing_intents:
  - id: CreateInternationalPaymentConsents
    intent: Create an international payment consent
    question: How do I get a payer's consent before sending an international payment?
  - id: GetInternationalPaymentConsentsConsentId
    intent: Get an international payment consent
    question: What is the status of an international payment consent I created?
  - id: GetInternationalPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for an international payment consent
    question: Do I have enough funds before sending an international payment?
  - id: CreateInternationalPayments
    intent: Send an international payment
    question: How do I send a payment to a recipient abroad?
  - id: GetInternationalPaymentsInternationalPaymentId
    intent: Get an international payment
    question: Has my international payment been sent?
  phrasing_ops: 5
  slug: natwest-international-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The International Scheduled Payments API from NatWest Group — 5 operation(s) for international scheduled payments.
  name: NatWest Group International Scheduled Payments API
  phrasing_intents:
  - id: CreateInternationalScheduledPaymentConsents
    intent: Consent to an international scheduled payment
    question: How do I get a payer's consent to send an international scheduled payment?
  - id: GetInternationalScheduledPaymentConsentsConsentId
    intent: Get an international scheduled payment consent
    question: What is the status of an international scheduled payment consent?
  - id: GetInternationalScheduledPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for an international scheduled payment consent
    question: Has enough money been confirmed for an international scheduled payment?
  - id: CreateInternationalScheduledPayments
    intent: Send an international scheduled payment
    question: How do I send an international scheduled payment?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentId
    intent: Get an international scheduled payment
    question: Has my international scheduled payment gone through?
  phrasing_ops: 5
  slug: natwest-international-scheduled-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The International Standing Orders API from NatWest Group — 4 operation(s) for international standing orders.
  name: NatWest Group International Standing Orders API
  phrasing_intents:
  - id: CreateInternationalStandingOrderConsents
    intent: Consent to an international standing order
    question: How do I set up a recurring international payment with a consent?
  - id: GetInternationalStandingOrderConsentsConsentId
    intent: Get an international standing order consent
    question: What are the details of an international standing order consent?
  - id: CreateInternationalStandingOrders
    intent: Set up an international standing order
    question: How do I create a recurring international payment?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentId
    intent: Get an international standing order
    question: What is the status of a recurring international payment?
  phrasing_ops: 4
  slug: natwest-international-standing-orders-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Offers API from NatWest Group — 2 operation(s) for offers.
  name: NatWest Group Offers API
  phrasing_intents:
  - id: GetAccountsAccountIdOffers
    intent: List offers for an account
    question: What offers are available on a specific account?
  - id: GetOffers
    intent: List offers across all accounts
    question: Which offers are available across all my accounts?
  phrasing_ops: 2
  slug: natwest-offers-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Parties API from NatWest Group — 3 operation(s) for parties.
  name: NatWest Group Parties API
  phrasing_intents:
  - id: GetAccountsAccountIdParties
    intent: List parties linked to an account
    question: Which parties are linked to a customer's account?
  - id: GetAccountsAccountIdParty
    intent: Get the party on an account
    question: What is the single party on an account?
  - id: GetParty
    intent: Get the current user's party
    question: What is my own party record?
  phrasing_ops: 3
  slug: natwest-parties-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Payment Details API from NatWest Group — 7 operation(s) for payment details.
  name: NatWest Group Payment Details API
  phrasing_intents:
  - id: GetDomesticPaymentsDomesticPaymentIdPaymentDetails
    intent: Get the details of a domestic payment
    question: What are the details of a domestic payment I sent?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentIdPaymentDetails
    intent: Get the details of a scheduled domestic payment
    question: What are the details of a scheduled domestic payment?
  - id: GetDomesticStandingOrdersDomesticStandingOrderIdPaymentDetails
    intent: Get the details of a domestic standing order
    question: What are the details of a domestic standing order?
  - id: GetFilePaymentsFilePaymentIdPaymentDetails
    intent: Get the details of a file payment
    question: What are the details of a file payment I sent?
  - id: GetInternationalPaymentsInternationalPaymentIdPaymentDetails
    intent: Get the details of an international payment
    question: What are the details of an international payment I sent?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentIdPaymentDetails
    intent: Get the details of a scheduled international payment
    question: What are the details of a scheduled international payment?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentIdPaymentDetails
    intent: Get the details of an international standing order
    question: What are the details of an international standing order?
  phrasing_ops: 7
  slug: natwest-payment-details-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Products API from NatWest Group — 2 operation(s) for products.
  name: NatWest Group Products API
  phrasing_intents:
  - id: GetAccountsAccountIdProduct
    intent: Get the product type of an account
    question: What type of product is a given account?
  - id: GetProducts
    intent: List available account products
    question: Which account products does the bank offer?
  phrasing_ops: 2
  slug: natwest-products-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Scheduled Payments API from NatWest Group — 2 operation(s) for scheduled payments.
  name: NatWest Group Scheduled Payments API
  phrasing_intents:
  - id: GetAccountsAccountIdScheduledPayments
    intent: List scheduled payments for an account
    question: What payments are scheduled to go out from one of my accounts?
  - id: GetScheduledPayments
    intent: List all scheduled payments
    question: Which payments have I scheduled across all my accounts?
  phrasing_ops: 2
  slug: natwest-scheduled-payments-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Standing Orders API from NatWest Group — 2 operation(s) for standing orders.
  name: NatWest Group Standing Orders API
  phrasing_intents:
  - id: GetAccountsAccountIdStandingOrders
    intent: List standing orders for an account
    question: What standing orders are set up on one of my accounts?
  - id: GetStandingOrders
    intent: List all standing orders across accounts
    question: Which standing orders exist across all my accounts?
  phrasing_ops: 2
  slug: natwest-standing-orders-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Statements API from NatWest Group — 4 operation(s) for statements.
  name: NatWest Group Statements API
  phrasing_intents:
  - id: GetAccountsAccountIdStatements
    intent: List statements for an account
    question: Which statements have been issued for one of my accounts?
  - id: GetAccountsAccountIdStatementsStatementId
    intent: Get one statement
    question: Can I fetch a single statement by its ID?
  - id: GetAccountsAccountIdStatementsStatementIdFile
    intent: Download a statement file
    question: Can I download a statement as a file?
  - id: GetStatements
    intent: List all statements across accounts
    question: Can I list every statement across all my accounts?
  phrasing_ops: 4
  slug: natwest-statements-api
- baseURL: https://api.sandbox.natwest.com/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Transactions API from NatWest Group — 3 operation(s) for transactions.
  name: NatWest Group Transactions API
  phrasing_intents:
  - id: GetAccountsAccountIdStatementsStatementIdTransactions
    intent: List statement transactions
    question: How do I see the transactions on a specific statement?
  - id: GetAccountsAccountIdTransactions
    intent: List an account's transactions
    question: What transactions have been made on an account?
  - id: GetTransactions
    intent: List transactions across all accounts
    question: Can I see transactions across every account I have?
  phrasing_ops: 3
  slug: natwest-transactions-api
artifact_total: 70
collections:
- collection_type: open
  name: Account and Transaction API Specification Account Access API
  slug: open-natwest-account-access-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Accounts API
  slug: open-natwest-accounts-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Balances API
  slug: open-natwest-balances-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Beneficiaries API
  slug: open-natwest-beneficiaries-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Direct Debits API
  slug: open-natwest-direct-debits-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Domestic Payments API
  slug: open-natwest-domestic-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Domestic Scheduled Payments API
  slug: open-natwest-domestic-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Domestic Standing Orders API
  slug: open-natwest-domestic-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access File Payments API
  slug: open-natwest-file-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Funds Confirmations API
  slug: open-natwest-funds-confirmations-api
- collection_type: open
  name: Account and Transaction API Specification Account Access International Payments API
  slug: open-natwest-international-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access International Scheduled Payments API
  slug: open-natwest-international-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access International Standing Orders API
  slug: open-natwest-international-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Offers API
  slug: open-natwest-offers-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Parties API
  slug: open-natwest-parties-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Payment Details API
  slug: open-natwest-payment-details-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Products API
  slug: open-natwest-products-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Scheduled Payments API
  slug: open-natwest-scheduled-payments-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Standing Orders API
  slug: open-natwest-standing-orders-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Statements API
  slug: open-natwest-statements-api
- collection_type: open
  name: Account and Transaction API Specification Account Access Transactions API
  slug: open-natwest-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/natwest/rules/natwest-rules.yml
  title: ''
  type: Spectral
  url: rules/natwest-rules.yml
- group: design
  href: https://artifacts.apis.io/natwest/json-ld/natwest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/natwest-context.jsonld
- group: design
  href: https://artifacts.apis.io/natwest/vocabulary/natwest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/natwest-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/natwest/errors/natwest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/natwest-problem-types.yml
- group: other
  href: https://artifacts.apis.io/natwest/hosts/natwest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/natwest-hosts.yml
- group: build
  href: https://artifacts.apis.io/natwest/integrations/natwest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/natwest-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/natwest/vendors/natwest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/natwest-vendors.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/natwest-group/overview
- group: other
  href: https://artifacts.apis.io/natwest/capabilities/natwest-capability-edges.yml
  title: NatWest Group Business Capability Map
  type: CapabilityMap
  url: capabilities/natwest-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/natwest/well-known/natwest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/natwest-well-known.yml
- group: auth
  href: https://artifacts.apis.io/natwest/well-known/natwest-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/natwest-security.txt
- group: design
  href: https://artifacts.apis.io/natwest/lifecycle/natwest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/natwest-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bankofapis.com/performance/service-interruptions
- group: operate
  title: ''
  type: Deprecation
  url: https://www.bankofapis.com/updates-and-releases
- group: operate
  href: https://artifacts.apis.io/natwest/changelog/natwest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/natwest-changelog.yml
- group: design
  href: https://artifacts.apis.io/natwest/conformance/natwest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/natwest-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bankofapis.com/products/natwest-group-open-banking/fca-service-metrics
- group: design
  href: https://artifacts.apis.io/natwest/errors/natwest-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/natwest-error-codes.yml
- group: design
  href: https://artifacts.apis.io/natwest/conventions/natwest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/natwest-conventions.yml
- group: design
  href: https://artifacts.apis.io/natwest/conventions/natwest-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/natwest-conventions.yml
- group: design
  href: https://artifacts.apis.io/natwest/data-model/natwest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/natwest-data-model.yml
- group: start
  href: https://artifacts.apis.io/natwest/sandbox/natwest-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/natwest-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/natwest/mcp/natwest-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/natwest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/natwest/llms/natwest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/natwest-llms.txt
- group: agent
  href: https://artifacts.apis.io/natwest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/natwest/overlays/natwest-account-transaction-overlay.yaml
  title: Account and Transaction overlay
  type: Overlay
  url: overlays/natwest-account-transaction-overlay.yaml
- group: other
  href: https://artifacts.apis.io/natwest/overlays/natwest-payment-initiation-overlay.yaml
  title: Payment Initiation overlay
  type: Overlay
  url: overlays/natwest-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/natwest/overlays/natwest-confirmation-of-funds-overlay.yaml
  title: Confirmation of Funds overlay
  type: Overlay
  url: overlays/natwest-confirmation-of-funds-overlay.yaml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/natwest-vdp
- group: auth
  href: https://artifacts.apis.io/natwest/security/natwest-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/natwest-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/natwest/security/natwest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natwest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/natwest/agentic-access/natwest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/natwest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/natwest/scopes/natwest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/natwest-scopes.yml
- group: auth
  href: https://artifacts.apis.io/natwest/authentication/natwest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/natwest-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.natwest.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bankofapis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankofapis.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bankofapis.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://www.bankofapis.com/documentation/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bankofapis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/natwest-group
- group: company
  title: ''
  type: Blog
  url: https://www.bankofapis.com/community/articles
- group: operate
  title: ''
  type: Support
  url: https://www.bankofapis.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankofapis.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankofapis.com/privacy-notice
- group: start
  title: ''
  type: SignUp
  url: https://www.bankofapis.com/register
- group: commercial
  href: https://artifacts.apis.io/natwest/terms/natwest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/natwest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/natwest/privacy/natwest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/natwest-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/natwest/deprecation/natwest-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/natwest-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/natwest/eligibility/natwest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/natwest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/natwest/ai-preferences/natwest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/natwest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/natwest/data-license/natwest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/natwest-data-license.yml
created: '2026-07-20'
description: NatWest Group is a major UK retail and commercial bank (formerly Royal Bank of Scotland Group) serving personal, business, and corporate customers across the NatWest, Royal Bank of Scotland, Ulster Bank, Coutts, and NatWest International brands. It operates a public developer platform branded the "Bank of APIs" that publishes UK Open Banking (CMA9 / PSD2) APIs - Account and Transaction Information, Payment Initiation, and Confirmation of Funds - conformant to the Open Banking Implementation Entity (OBIE) Read/Write API Standard, alongside premium and commercial APIs. Access is secured with FAPI-grade OAuth2/OIDC, PSD2 strong customer authentication, mutual-TLS client authentication, and dynamic client registration using OBIE/eIDAS certificates, with a full sandbox for onboarding and testing before production.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/natwest.png
json_schemas:
- name: File
  property_count: 0
  slug: natwest-file
- name: OBFundsConfirmationConsent1
  property_count: 1
  slug: natwest-obfunds-confirmation-consent1
- name: OBFundsConfirmation1
  property_count: 1
  slug: natwest-obfunds-confirmation1
- name: OBReadConsent1
  property_count: 2
  slug: natwest-obread-consent1
- name: OBWriteDomesticConsent4
  property_count: 2
  slug: natwest-obwrite-domestic-consent4
- name: OBWriteDomesticScheduledConsent4
  property_count: 2
  slug: natwest-obwrite-domestic-scheduled-consent4
- name: OBWriteDomesticScheduled2
  property_count: 2
  slug: natwest-obwrite-domestic-scheduled2
- name: OBWriteDomesticStandingOrderConsent5
  property_count: 2
  slug: natwest-obwrite-domestic-standing-order-consent5
- name: OBWriteDomesticStandingOrder3
  property_count: 2
  slug: natwest-obwrite-domestic-standing-order3
- name: OBWriteDomestic2
  property_count: 2
  slug: natwest-obwrite-domestic2
- name: OBWriteFileConsent3
  property_count: 1
  slug: natwest-obwrite-file-consent3
- name: OBWriteFile2
  property_count: 1
  slug: natwest-obwrite-file2
- name: OBWriteInternationalConsent5
  property_count: 2
  slug: natwest-obwrite-international-consent5
- name: OBWriteInternationalScheduledConsent5
  property_count: 2
  slug: natwest-obwrite-international-scheduled-consent5
- name: OBWriteInternationalScheduled3
  property_count: 2
  slug: natwest-obwrite-international-scheduled3
- name: OBWriteInternationalStandingOrderConsent6
  property_count: 2
  slug: natwest-obwrite-international-standing-order-consent6
- name: OBWriteInternationalStandingOrder4
  property_count: 2
  slug: natwest-obwrite-international-standing-order4
- name: OBWriteInternational3
  property_count: 2
  slug: natwest-obwrite-international3
jsonld:
- class_count: 120
  name: Natwest Context
  property_count: 127
  slug: natwest-context
layout: provider
modified: '2026-07-20'
name: NatWest Group
nav: Providers
network: true
overview: 'NatWest Group publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Account Access API, Accounts API, Balances API, and 18 more. Tagged areas include Banking, Open Banking, Financial Services, Payments, and PSD2.


  The NatWest Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NatWest Group''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, support, and 45 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NatWest Group API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: natwest-rules
scopes:
- name: NatWest Group Scopes
  scope_count: 5
  slug: natwest-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 20.4
      score: 38.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 14.9
    contract_governance: 35.6
    contract_quality: 63.1
    developer_ergonomics: 9.9
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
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
    score: 38.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/natwest/natwest-2026-08-07T184715.png
security:
- kind: authentication
  name: NatWest Group Authentication
  slug: natwest-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: NatWest Group Domain Security
  slug: natwest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NatWest Group Vulnerability Disclosure
  slug: natwest-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 3
skills:
- name: retrieve-natwest-account-information-aisp
  slug: natwest-account-information
  url: https://artifacts.apis.io/natwest/skills/natwest-account-information.md
- name: confirm-funds-availability-cbpii
  slug: natwest-confirmation-of-funds
  url: https://artifacts.apis.io/natwest/skills/natwest-confirmation-of-funds.md
- name: Initiate a NatWest domestic payment (PISP)
  slug: natwest-domestic-payment
  url: https://artifacts.apis.io/natwest/skills/natwest-domestic-payment.md
slug: natwest
tags:
- Banking
- Open Banking
- Financial Services
- Payments
- PSD2
- FAPI
- Fintech
- Account Information
website: https://www.natwest.com/
---
