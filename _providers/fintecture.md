---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Fintecture Agentic Access
  operation_count: 69
  slug: fintecture-agentic-access
  summary_line: 69 operations · 33 acting
api_count: 5
apis:
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Register and manage merchant customers, attach their bank accounts, and run identity verifications. Persisted customer records pre-fill payment fields and accelerate repeat checkouts; verifications co
  name: Fintecture Customers API
  phrasing_intents:
  - id: listAllCustomers
    intent: List all registered customers
    question: Who are all the customers registered in my Fintecture account?
  - id: createCustomer
    intent: Register a new customer
    question: How do I register a new customer to speed up payments?
  - id: getCustomerById
    intent: Get a customer's details
    question: What details are stored for a particular customer?
  phrasing_ops: 3
  slug: fintecture-customers-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Inspect transactions and settlements. Settlements represent outgoing disbursements from the merchant's Local Acquiring account to their own bank account. Sandbox includes a transaction simulator endpo
  name: Fintecture Transactions and Settlements API
  phrasing_intents:
  - id: getAisV1CustomerAccountTransactions
    intent: List transactions for an AIS account
    question: What transactions are linked to a bank account in a customer's AIS connection?
  - id: listAllTransactions
    intent: List all transactions across the account
    question: Which transactions have been recorded across all my accounts?
  - id: getTransactionById
    intent: Get a single transaction
    question: What are the details of one specific transaction?
  phrasing_ops: 3
  slug: fintecture-transactions-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Bank accounts, balances, and holders
  name: Fintecture Accounts API
  phrasing_intents:
  - id: getAisV1CustomerAccounts
    intent: List a customer's linked accounts
    question: Which bank accounts are linked to a customer's connection?
  - id: getAisV1CustomerAccount
    intent: Get one account's details
    question: What is the balance and status of a specific account?
  - id: getAisV1CustomerAccountHolders
    intent: Get the account holders
    question: Who are the beneficial owners of an account?
  phrasing_ops: 3
  slug: fintecture-accounts-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Applications API from Fintecture — 3 operation(s) for applications.
  name: Fintecture Applications API
  phrasing_intents:
  - id: getApplications
    intent: List applications in my organisation
    question: Which applications are linked to companies in my organisation?
  - id: postApplications
    intent: Create an application
    question: How do I create a new application for a company?
  - id: getResV1Applications
    intent: Get the application that made the request
    question: Which application was used to sign this request?
  - id: getApplicationById
    intent: Get an application
    question: What are the details of a specific application?
  - id: patchApplicationById
    intent: Update an application
    question: Can I change an application's name or webhooks?
  - id: deleteApplicationById
    intent: Remove an application
    question: Is removing an application reversible?
  phrasing_ops: 6
  slug: fintecture-applications-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: PSU bank authentication
  name: Fintecture Authentication API
  phrasing_intents:
  - id: getAisV1ProviderAuthorization
    intent: Start a bank login for AIS access
    question: How do I get a redirect URL so a user can log in to their bank for AIS access?
  - id: getAisV1ProviderAuthorizationDecoupled
    intent: Poll a decoupled bank login
    question: Has the user finished logging in to their bank in the mobile app?
  - id: getAisV2Connect
    intent: Start a connect session for AIS access
    question: How do I start a connect session so a user can link their bank account?
  - id: deleteAisV1Customer
    intent: Delete a bank connection
    question: How do I revoke all access tokens for a bank connection?
  phrasing_ops: 4
  slug: fintecture-authentication-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Customer bank accounts
  name: Fintecture Bank Accounts API
  phrasing_intents:
  - id: getBankAccounts
    intent: List bank accounts linked to my organisation
    question: Which bank accounts are linked to companies in my organisation's subtree?
  - id: postBankAccounts
    intent: Add a bank account to my organisation
    question: How do I add a new bank account to my organisation?
  - id: patchBankAccountById
    intent: Update a bank account in my organisation
    question: Can I change the IBAN or holder name of an organisation bank account?
  - id: deleteBankAccountById
    intent: Delete a bank account from my organisation
    question: How do I remove a bank account from my organisation?
  - id: listAllCustomerBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a particular customer have?
  - id: createCustomerBankAccount
    intent: Add a bank account to a customer
    question: How do I add a bank account to a specific customer?
  - id: getBankAccountById
    intent: Get one bank account of a customer
    question: Can I fetch a single bank account belonging to a customer?
  phrasing_ops: 7
  slug: fintecture-bank-accounts-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Companies API from Fintecture — 2 operation(s) for companies.
  name: Fintecture Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List companies
    question: Which companies are set up in my organisation?
  - id: postCompanies
    intent: Create a company
    question: How do I add a new company to my organisation?
  - id: getCompanyById
    intent: Get a company
    question: What details are stored for one company?
  - id: patchCompanyById
    intent: Update a company
    question: How do I rename an existing company?
  - id: deleteCompanyById
    intent: Remove a company
    question: How do I delete a company from my organisation?
  phrasing_ops: 5
  slug: fintecture-companies-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Customer e-mandates
  name: Fintecture E-Mandates API
  phrasing_intents:
  - id: listAllEmandates
    intent: List all e-mandates
    question: Which e-mandates has my merchant created?
  - id: createEmandate
    intent: Create an e-mandate
    question: How do I set up a recurring SEPA direct debit for a customer?
  - id: getEmandateById
    intent: Get an e-mandate
    question: What are the details of one e-mandate?
  - id: patchEmandateById
    intent: Cancel or revoke an e-mandate
    question: How do I cancel a customer's e-mandate?
  phrasing_ops: 4
  slug: fintecture-e-mandates-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Memberships API from Fintecture — 2 operation(s) for memberships.
  name: Fintecture Memberships API
  phrasing_intents:
  - id: postMemberships
    intent: Add a user to a company or node
    question: How do I give a user access to a company?
  - id: patchMembershipById
    intent: Change a membership's role or status
    question: How do I change a user's role in a company?
  - id: deleteMembershipById
    intent: Remove a user membership
    question: How do I revoke a user's access to a company?
  phrasing_ops: 3
  slug: fintecture-memberships-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Organisation Nodes API from Fintecture — 4 operation(s) for organisation nodes.
  name: Fintecture Organisation Nodes API
  phrasing_intents:
  - id: postOrganisationNodes
    intent: Create an organisation node
    question: How do I create a child organisation node?
  - id: getOrganisationNodeById
    intent: Get an organisation node
    question: What is the name of a given organisation node?
  - id: patchOrganisationNodeById
    intent: Rename or move an organisation node
    question: How do I rename an organisation node?
  - id: deleteOrganisationNodeById
    intent: Remove an organisation node
    question: How do I delete an organisation node?
  - id: getOrganisationNodeTree
    intent: Get the organisation tree
    question: What does the organisation tree look like from the top down to a node?
  - id: getOrganisationNodeCompanies
    intent: List companies in an organisation
    question: Which companies sit under a given organisation node?
  phrasing_ops: 6
  slug: fintecture-organisation-nodes-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Create and inspect payment sessions
  name: Fintecture Payments API
  phrasing_intents:
  - id: createPisV2Connect
    intent: Start a payment session
    question: How do I start a payment session for a customer to pay me?
  - id: getPisV2Payments
    intent: List payment sessions
    question: Which payment sessions has my application created?
  - id: getPaymentSession
    intent: Get a payment session
    question: What is the status of a specific payment session?
  - id: patchPisV2PaymentSession
    intent: Update a payment session
    question: Can I change the details of a payment session after it starts?
  phrasing_ops: 4
  slug: fintecture-payments-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Verified payouts and request-for-payout
  name: Fintecture Payouts API
  phrasing_intents:
  - id: createPisV2RequestForPayout
    intent: Create a payout request for a customer
    question: How do I let a customer pay me later by sharing a payout request?
  phrasing_ops: 1
  slug: fintecture-payouts-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Bank providers / coverage
  name: Fintecture Providers API
  phrasing_intents:
  - id: getResV1Providers
    intent: List supported banks and payment rails
    question: Which banks can I connect to for account data and payments?
  - id: getResV1Provider
    intent: Get a bank's AIS and PIS services
    question: What account data and payment services does a specific bank offer?
  phrasing_ops: 2
  slug: fintecture-providers-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Initiate immediate refunds
  name: Fintecture Refunds API
  phrasing_intents:
  - id: getPisV2PaymentRefunds
    intent: List refunds on a payment
    question: Which refunds have been issued against a specific payment?
  - id: createPisV2Refund
    intent: Refund a payment
    question: How do I refund a customer's payment through Payment Initiation?
  phrasing_ops: 2
  slug: fintecture-refunds-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Generate Fintecture payment links
  name: Fintecture Request To Pay API
  phrasing_intents:
  - id: createPisV2RequestToPay
    intent: Create a payment link
    question: How do I send a customer a payment link by email or SMS?
  phrasing_ops: 1
  slug: fintecture-request-to-pay-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Sandbox API from Fintecture — 1 operation(s) for sandbox.
  name: Fintecture Sandbox API
  slug: fintecture-sandbox-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Local Acquiring disbursements
  name: Fintecture Settlements API
  phrasing_intents:
  - id: getPisV2Settlements
    intent: List disbursements from the Local Acquiring account
    question: Which disbursements have settled out of my Local Acquiring account?
  - id: getSettlementById
    intent: Get one settlement
    question: What is the status of a specific settlement?
  phrasing_ops: 2
  slug: fintecture-settlements-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Sandbox test accounts
  name: Fintecture Test Accounts API
  phrasing_intents:
  - id: getResV1TestAccounts
    intent: List sandbox test accounts
    question: Which test accounts can I use for sandbox testing?
  - id: getResV1TestAccountById
    intent: Get one sandbox test account
    question: Can I fetch a single test account by its ID?
  phrasing_ops: 2
  slug: fintecture-test-accounts-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: The Users API from Fintecture — 2 operation(s) for users.
  name: Fintecture Users API
  phrasing_intents:
  - id: postUsers
    intent: Create a user
    question: How do I add a new user to my organisation?
  - id: getUserById
    intent: Get a user
    question: Can I look up a user by ID?
  - id: patchUserById
    intent: Update a user
    question: Can I change a user's phone number?
  - id: deleteUserById
    intent: Delete a user
    question: How do I remove a user from my organisation?
  phrasing_ops: 4
  slug: fintecture-users-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: AIS-based identity verification
  name: Fintecture Verification API
  phrasing_intents:
  - id: createAisV1Verification
    intent: Verify a user's identity with AIS
    question: Can I verify a user's identity through their bank account information?
  phrasing_ops: 1
  slug: fintecture-verification-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Customer identity verifications
  name: Fintecture Verifications API
  phrasing_intents:
  - id: initiateCustomerVerification
    intent: Start a customer identity verification
    question: How do I verify a customer's identity against their bank account?
  - id: listAllCustomerVerifications
    intent: List a customer's verification attempts
    question: Which verification attempts have been made for a customer?
  - id: getCustomerVerificationById
    intent: Get one customer verification attempt
    question: What happened in a specific verification attempt?
  phrasing_ops: 3
  slug: fintecture-verifications-api
- baseURL: https://api.fintecture.com
  baseurl_source: spec
  description: Access and refresh tokens
  name: Fintecture O Auth API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an access token for AIS
    question: How do I get an access token for a bank account information service?
  - id: createRefreshToken
    intent: Refresh an access token
    question: How do I renew an expired access token?
  phrasing_ops: 2
  slug: fintecture-oauth-api
arazzos:
- description: List a connection's accounts, read the first account's holders, then run an AIS identity verification.
  name: Fintecture Account Holders and Identity Verification
  slug: fintecture-account-holders-identity-workflow
- description: Open an AIS connect session, list the linked accounts, then pull one account's transactions.
  name: Fintecture Connect, List Accounts, and Pull Transactions
  slug: fintecture-connect-accounts-transactions-workflow
- description: Register a merchant customer, attach their bank account, then open a payment session for them.
  name: Fintecture Onboard Customer and Initiate Payment
  slug: fintecture-customer-onboard-payment-workflow
- description: Register a customer, start an AIS identity verification, then poll until it resolves.
  name: Fintecture Customer Verification with Polling
  slug: fintecture-customer-verification-poll-workflow
- description: Authenticate a PSU with the decoupled (mobile-app) model, poll until approved, then list accounts.
  name: Fintecture Decoupled Authentication then List Accounts
  slug: fintecture-decoupled-auth-accounts-workflow
- description: Discover supported bank providers, then open a payment session and inspect its status.
  name: Fintecture List Providers and Initiate Payment
  slug: fintecture-list-providers-initiate-payment-workflow
- description: Verify a payment is completed, issue a refund against it, then list the payment's refunds.
  name: Fintecture Refund a Completed Payment
  slug: fintecture-payment-refund-workflow
- description: Open a payment session and poll its status until it settles, branching on the outcome.
  name: Fintecture Create Payment and Poll Status
  slug: fintecture-payment-status-poll-workflow
- description: Generate a payment link, find the resulting payment by status filter, then read its details.
  name: Fintecture Request To Pay and Track Status
  slug: fintecture-request-to-pay-status-workflow
- description: Pick a sandbox test account, open a payment session against its bank, then poll for completion.
  name: Fintecture Sandbox Test Payment
  slug: fintecture-sandbox-test-payment-workflow
- description: List settlements, read one settlement's detail, then pull merchant transactions to reconcile.
  name: Fintecture Settlement Reconciliation
  slug: fintecture-settlement-reconciliation-workflow
- description: Mint a client-credentials access token, open a payment session, and read its status.
  name: Fintecture Mint Token then Initiate Payment
  slug: fintecture-token-then-payment-workflow
- description: Read a payment, patch its communication while it is still pending, then re-read to confirm.
  name: Fintecture Update Payment Communication
  slug: fintecture-update-payment-communication-workflow
artifact_total: 111
collections:
- collection_type: postman
  name: Fintecture Account Information Services API
  slug: postman-fintecture-ais-api
- collection_type: postman
  name: Fintecture Customers API
  slug: postman-fintecture-customers-api
- collection_type: postman
  name: Fintecture E-Mandates API
  slug: postman-fintecture-emandates-api
- collection_type: postman
  name: Fintecture Organisation Access Credentials API
  slug: postman-fintecture-oac-api
- collection_type: postman
  name: Fintecture OAuth and Tokens API
  slug: postman-fintecture-oauth-api
- collection_type: postman
  name: Fintecture Payment Initiation Services API
  slug: postman-fintecture-pis-api
- collection_type: postman
  name: Fintecture Resources API
  slug: postman-fintecture-resources-api
- collection_type: postman
  name: Fintecture Transactions and Settlements API
  slug: postman-fintecture-transactions-api
- collection_type: open
  name: Fintecture Account Information Services Accounts API
  slug: open-fintecture-accounts-api
- collection_type: open
  name: Fintecture Account Information Services API
  slug: open-fintecture-ais-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Applications API
  slug: open-fintecture-applications-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Authentication API
  slug: open-fintecture-authentication-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Bank Accounts API
  slug: open-fintecture-bank-accounts-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Companies API
  slug: open-fintecture-companies-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Customers API
  slug: open-fintecture-customers-api
- collection_type: open
  name: Fintecture Account Information Services Accounts E-Mandates API
  slug: open-fintecture-e-mandates-api
- collection_type: open
  name: Fintecture E-Mandates API
  slug: open-fintecture-emandates-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Memberships API
  slug: open-fintecture-memberships-api
- collection_type: open
  name: Fintecture Organisation Access Credentials API
  slug: open-fintecture-oac-api
- collection_type: open
  name: Fintecture Account Information Services Accounts OAuth API
  slug: open-fintecture-oauth-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Organisation Nodes API
  slug: open-fintecture-organisation-nodes-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Payments API
  slug: open-fintecture-payments-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Payouts API
  slug: open-fintecture-payouts-api
- collection_type: open
  name: Fintecture Payment Initiation Services API
  slug: open-fintecture-pis-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Providers API
  slug: open-fintecture-providers-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Refunds API
  slug: open-fintecture-refunds-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Request To Pay API
  slug: open-fintecture-request-to-pay-api
- collection_type: open
  name: Fintecture Resources API
  slug: open-fintecture-resources-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Sandbox API
  slug: open-fintecture-sandbox-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Settlements API
  slug: open-fintecture-settlements-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Test Accounts API
  slug: open-fintecture-test-accounts-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Transactions API
  slug: open-fintecture-transactions-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Users API
  slug: open-fintecture-users-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Verification API
  slug: open-fintecture-verification-api
- collection_type: open
  name: Fintecture Account Information Services Accounts Verifications API
  slug: open-fintecture-verifications-api
common:
- group: design
  href: https://artifacts.apis.io/fintecture/rules/fintecture-rules.yml
  title: ''
  type: Spectral
  url: rules/fintecture-rules.yml
- group: design
  href: https://artifacts.apis.io/fintecture/rules/fintecture-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fintecture-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fintecture/vocabulary/fintecture-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintecture-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fintecture/data-model/fintecture-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintecture-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fintecture/changelog/fintecture-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fintecture-changelog.yml
- group: start
  href: https://artifacts.apis.io/fintecture/sandbox/fintecture-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fintecture-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fintecture/errors/fintecture-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintecture-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fintecture/conformance/fintecture-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintecture-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintecture/llms/fintecture-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintecture-llms.txt
- group: other
  href: https://artifacts.apis.io/fintecture/hosts/fintecture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fintecture-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintecture/vendors/fintecture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fintecture-vendors.yml
- group: build
  href: https://artifacts.apis.io/fintecture/packages/fintecture-packages.yml
  title: ''
  type: Packages
  url: packages/fintecture-packages.yml
- group: commercial
  href: https://artifacts.apis.io/fintecture/plans/fintecture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fintecture-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fintecture/rate-limits/fintecture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fintecture-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fintecture/finops/fintecture-finops.yml
  title: ''
  type: FinOps
  url: finops/fintecture-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.fintecture.com/
- group: other
  href: https://artifacts.apis.io/fintecture/capabilities/fintecture-capability-edges.yml
  title: Fintecture Business Capability Map
  type: CapabilityMap
  url: capabilities/fintecture-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fintecture/agentic-access/fintecture-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fintecture-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fintecture/security/fintecture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintecture-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fintecture/authentication/fintecture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintecture-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fintecture/overview
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-account-holders-identity-workflow.yml
  title: Fintecture Account Holders and Identity Verification
  type: Arazzo
  url: arazzo/fintecture-account-holders-identity-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-connect-accounts-transactions-workflow.yml
  title: Fintecture Connect, List Accounts, and Pull Transactions
  type: Arazzo
  url: arazzo/fintecture-connect-accounts-transactions-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-customer-onboard-payment-workflow.yml
  title: Fintecture Onboard Customer and Initiate Payment
  type: Arazzo
  url: arazzo/fintecture-customer-onboard-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-customer-verification-poll-workflow.yml
  title: Fintecture Customer Verification with Polling
  type: Arazzo
  url: arazzo/fintecture-customer-verification-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-decoupled-auth-accounts-workflow.yml
  title: Fintecture Decoupled Authentication then List Accounts
  type: Arazzo
  url: arazzo/fintecture-decoupled-auth-accounts-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-list-providers-initiate-payment-workflow.yml
  title: Fintecture List Providers and Initiate Payment
  type: Arazzo
  url: arazzo/fintecture-list-providers-initiate-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-payment-refund-workflow.yml
  title: Fintecture Refund a Completed Payment
  type: Arazzo
  url: arazzo/fintecture-payment-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-payment-status-poll-workflow.yml
  title: Fintecture Create Payment and Poll Status
  type: Arazzo
  url: arazzo/fintecture-payment-status-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-request-to-pay-status-workflow.yml
  title: Fintecture Request To Pay and Track Status
  type: Arazzo
  url: arazzo/fintecture-request-to-pay-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-sandbox-test-payment-workflow.yml
  title: Fintecture Sandbox Test Payment
  type: Arazzo
  url: arazzo/fintecture-sandbox-test-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-settlement-reconciliation-workflow.yml
  title: Fintecture Settlement Reconciliation
  type: Arazzo
  url: arazzo/fintecture-settlement-reconciliation-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-token-then-payment-workflow.yml
  title: Fintecture Mint Token then Initiate Payment
  type: Arazzo
  url: arazzo/fintecture-token-then-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/fintecture/arazzo/fintecture-update-payment-communication-workflow.yml
  title: Fintecture Update Payment Communication
  type: Arazzo
  url: arazzo/fintecture-update-payment-communication-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fintecture
- group: start
  title: ''
  type: Portal
  url: https://fintecture.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.fintecture.com
- group: docs
  title: API Overview
  type: Documentation
  url: https://doc.fintecture.com/docs/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.fintecture.com/docs/api-overview
- group: docs
  title: HTTP Signature Guide
  type: Documentation
  url: https://doc.fintecture.com/docs/api-http-signature
- group: docs
  title: Webhooks Guide
  type: Documentation
  url: https://doc.fintecture.com/docs/api-webhooks
- group: docs
  title: Demo Bank Sandbox
  type: Documentation
  url: https://doc.fintecture.com/docs/demo-bank
- group: docs
  title: Testing Payment Flows in Sandbox
  type: Documentation
  url: https://doc.fintecture.com/docs/testing-complete-payment-flows-in-sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://doc.fintecture.com/changelog
- group: start
  title: Fintecture Console
  type: Signup
  url: https://console.fintecture.com/
- group: start
  title: Sandbox Console
  type: Sandbox
  url: https://console-sandbox.fintecture.com/
- group: build
  title: Postman Collection
  type: Postman
  url: https://doc.fintecture.com/docs/api-take-on-our-postman-collection
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fintecture
- group: build
  title: JavaScript / TypeScript SDK
  type: SDKs
  url: https://github.com/Fintecture/fintecture-sdk-javascript
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/Fintecture/fintecture-sdk-python
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/Fintecture/fintecture-sdk-php
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/Fintecture/fintecture-sdk-ruby
- group: build
  title: Node.js Express sample app
  type: SampleCode
  url: https://github.com/Fintecture/sample-nodejs
- group: build
  title: Ruby on Rails sample app
  type: SampleCode
  url: https://github.com/Fintecture/sample-ror
- group: build
  title: HTTP Signature Implementation Guide
  type: SampleCode
  url: https://github.com/Fintecture/signature-guide
- group: build
  title: Magento 2 Payment Module
  type: Plugins
  url: https://github.com/Fintecture/magento
- group: build
  title: Magento Hyva Theme Module
  type: Plugins
  url: https://github.com/Fintecture/magento-hyva
- group: build
  title: Magento 1.9 Payment Module
  type: Plugins
  url: https://github.com/Fintecture/magento19
- group: build
  title: Odoo Payment Module
  type: Plugins
  url: https://github.com/Fintecture/odoo
- group: build
  title: CMS Integrations (PrestaShop, Magento, Shopify, WordPress, Odoo, Intershop, Oasis)
  type: Integrations
  url: https://doc.fintecture.com/docs/cms-overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fintecture.com/politique-de-confidentialite
- group: operate
  title: ''
  type: Support
  url: https://fintecture.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fintecture.com
- group: company
  title: ''
  type: Blog
  url: https://fintecture.com/blog
- group: other
  title: ''
  type: Regions
  url: ''
- group: other
  title: ACPR — Autorite de Controle Prudentiel et de Resolution
  type: Regulator
  url: https://acpr.banque-france.fr/
- group: other
  href: https://artifacts.apis.io/fintecture/privacy/fintecture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fintecture-privacy-policy.yml
created: '2026-05-25T00:00:00.000Z'
description: Fintecture is a French Open Banking payments platform and ACPR-authorised payment institution (#17248). Its API stack covers PSD2 Payment Initiation (Immediate Transfer, Smart Transfer, Request To Pay, Buy Now Pay Later, Verified Payout, Immediate Refund), PSD2 Account Information (accounts, holders, transactions, identity verification), Customers, E-Mandates, and a beta Organisation Access Credentials surface for managing multi-tenant enterprise estates. Clients include Auchan, Bricoman, Pluxee, PMU, and Edenred, with 2M+ end payers served. Plug-and-play modules for PrestaShop, Magento, Shopify, WordPress, Odoo, Intershop, and Oasis sit on top of official JavaScript, Python, PHP, and Ruby SDKs.
examples:
- key_count: 2
  name: Fintecture Get Accounts Example
  slug: fintecture-get-accounts-example
- key_count: 2
  name: Fintecture Immediate Transfer Example
  slug: fintecture-immediate-transfer-example
- key_count: 2
  name: Fintecture Request To Pay Example
  slug: fintecture-request-to-pay-example
features:
- Immediate Transfer — pay-by-bank Open Banking transfers without IBAN entry, near-instant settlement
- Smart Transfer — auto-reconciled transfers using merchant-allocated virtual unique IBANs
- Request To Pay — payment links delivered via email, SMS, QR code, or invoice
- Verified Payout — refunds and customer reimbursements to verified bank accounts
- Buy Now Pay Later — BNPL composed inside the Payment Hub
- Immediate Refund — initiate full or partial refunds to original or alternative bank accounts
- Account Information Services (AIS) — accounts, holders, balances, transactions
- AIS-backed customer identity verification
- E-Mandates — SEPA-style mandates with unique RUM identifier and cancel/revoke lifecycle
- Payment Hub — single endpoint that orchestrates Immediate Transfer, Smart Transfer, and BNPL in one session
- Local Acquiring — merchant funds collected then settled to merchant bank account
- Decoupled bank authentication via PSU mobile banking app
- HTTP message signature security (RFC draft-cavage-http-signatures) with digest and x-request-id mandatory on production
- Webhook events with signature verification and an in-console Event Simulator
- Sandbox Demo Bank plus real test accounts for each provider bank
- Organisation Access Credentials (OAC, beta) — hierarchical Organisation Nodes, Companies, Memberships, Users
- Multi-currency PIS rails — SEPA, iSCT (SEPA Instant), FPS (UK), PLN (Poland), INT (international)
- Official SDKs for JavaScript / TypeScript, PHP, Python, Ruby
- Plug-and-play modules for PrestaShop, Magento (2, 1.9, Hyva), WooCommerce / WordPress, Shopify, Odoo, Intershop, Oasis
- Console with payment session tracking, application registration, SSO configuration, webhook setup, and pre-fill controls
- Fraud detection and transaction monitoring beyond regulatory minimums
finops:
- has_sources: true
  method: generated
  name: Fintecture Finops
  primary_unit: payment
  service_category: Financial Services
  slug: fintecture-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fintecture.png
json_schemas:
- name: AccessToken
  property_count: 5
  slug: fintecture-access-token
- name: Fintecture Bank Account
  property_count: 7
  slug: fintecture-account
- name: CustomerCreate
  property_count: 6
  slug: fintecture-customer-create
- name: CustomerList
  property_count: 2
  slug: fintecture-customer-list
- name: Customer
  property_count: 9
  slug: fintecture-customer
- name: MerchantTransaction
  property_count: 10
  slug: fintecture-merchant-transaction
- name: Fintecture Payment
  property_count: 6
  slug: fintecture-payment
- name: TransactionList
  property_count: 2
  slug: fintecture-transaction-list
jsonld:
- class_count: 0
  name: Fintecture Context
  property_count: 7
  slug: fintecture-context
layout: provider
modified: '2026-05-25'
name: Fintecture
nav: Providers
network: true
overview: 'Fintecture publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Customers API, Transactions and Settlements API, Accounts API, and 19 more. Tagged areas include Open Banking, Payments, PSD2, France, and Account Information.


  The Fintecture catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Fintecture''s developer surface includes changelog, sandbox, authentication, developer portal, documentation, getting-started guide, signup flow, and 59 more developer resources.'
plans:
- name: Fintecture Plans Pricing
  plan_count: 9
  slug: fintecture-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Fintecture Rate Limits
  slug: fintecture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fintecture — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fintecture-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Fintecture API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: fintecture-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 20.4
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 39
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 69.8
    discoverability: 69.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fintecture/fintecture-2026-06-20T181225.png
security:
- kind: authentication
  name: Fintecture Authentication
  slug: fintecture-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fintecture Domain Security
  slug: fintecture-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fintecture
tags:
- Open Banking
- Payments
- PSD2
- France
- Account Information
- Payment Initiation
- Instant Payments
- SEPA
- Smart Transfer
- Request to Pay
- Buy Now Pay Later
- E-Mandates
- Account-to-Account
- KYC
website: https://www.fintecture.com/
---
