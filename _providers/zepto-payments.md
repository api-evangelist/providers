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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: Zepto Agentic Access
  operation_count: 72
  slug: zepto-payments-agentic-access
  summary_line: 72 operations · 37 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Modify existing agreements
  name: Zepto Agreement modification API
  phrasing_intents:
  - id: postPaytoAgreementsByAgreementUidAmendment
    intent: Amend a PayTo agreement
    question: How do I change the payment terms on a PayTo agreement?
  - id: getPaytoAgreementsByAgreementUidAmendment
    intent: Check an in-progress amendment on a PayTo agreement
    question: Is there an amendment on this PayTo agreement that the debtor hasn't responded to?
  - id: postPaytoAgreementsByAgreementUidAmendmentRecall
    intent: Recall an in-progress amendment
    question: Can I withdraw an amendment on a PayTo agreement before the debtor responds?
  - id: postPaytoAgreementsByAgreementUidCancellation
    intent: Cancel a PayTo agreement
    question: How do I cancel a PayTo agreement with a reason?
  - id: postPaytoAgreementsByAgreementUidSuspension
    intent: Suspend a PayTo agreement
    question: How do I suspend a PayTo agreement?
  - id: postPaytoAgreementsByAgreementUidReactivation
    intent: Reactivate a suspended PayTo agreement
    question: How do I reactivate a PayTo agreement that was suspended?
  - id: postPaytoAgreementsByAgreementUidSimulateDebtorAction
    intent: Simulate a debtor action on a PayTo agreement
    question: Can I simulate the debtor accepting an amendment on a PayTo agreement?
  phrasing_ops: 7
  slug: zepto-payments-agreement-modification-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Create and query agreements
  name: Zepto Agreements API
  phrasing_intents:
  - id: postPaytoAgreements
    intent: Create a pay-to agreement
    question: How do I set up a recurring payment agreement with a debtor?
  - id: getPaytoAgreements
    intent: List pay-to agreements
    question: Which pay-to agreements have I set up for recurring payments?
  - id: getPaytoAgreementsByAgreementUid
    intent: Get a pay-to agreement
    question: What are the details of one pay-to agreement?
  - id: getPaytoAgreementsByAgreementUidHistory
    intent: List a pay-to agreement's history
    question: What has happened to a pay-to agreement over time?
  - id: ListOutgoingAgreements
    intent: List outgoing agreements
    question: Which agreements have I sent out to a contact?
  - id: GetAgreement
    intent: Get an agreement by reference
    question: How do I fetch one agreement by its reference?
  - id: CancelAgreement
    intent: Cancel an agreement
    question: Can I cancel an agreement I sent out?
  phrasing_ops: 7
  slug: zepto-payments-agreements-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Resolve the display name associated with a PayID alias
  name: Zepto Alias Resolution API
  phrasing_intents:
  - id: postPaytoAliasResolution
    intent: Resolve a PayTo alias to a display name
    question: How do I find the display name behind a PayTo alias in Zepto?
  phrasing_ops: 1
  slug: zepto-payments-alias-resolution-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Your currently linked up bank accounts.
  name: Zepto Bank Accounts API
  phrasing_intents:
  - id: ListAllBankAccounts
    intent: List all bank accounts
    question: Which bank accounts does my account hold?
  - id: GetABankAccount
    intent: Get a bank or float account
    question: What is the available balance of a float account?
  - id: ListFloatAccountEntries
    intent: List settled entries on a float account
    question: What transactions and transfers posted to a float account?
  - id: GetFloatAccountEntry
    intent: Get one float account entry
    question: Can I read a single entry posted to a float account?
  phrasing_ops: 4
  slug: zepto-payments-bank-accounts-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The Zepto Clients API allows registration of clients who indirectly use the Zepto platform via your Zepto integration.
  name: Zepto Clients API
  phrasing_intents:
  - id: postClients
    intent: Register a new client
    question: How do I register a new merchant as a sub-client?
  - id: getClients
    intent: List clients
    question: Which merchants have I registered as sub-clients?
  - id: getClientsByClientId
    intent: Get a client
    question: What are the details of one client?
  - id: patchClientsByClientId
    intent: Update a client's details
    question: How do I update a client's trading names or website?
  phrasing_ops: 4
  slug: zepto-payments-clients-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: 'Your Contacts form an address book of parties with whom you can interact. In order to initiate any type of transaction you must first have the party in your Contact list. <aside class="notice">In the '
  name: Zepto Contacts API
  phrasing_intents:
  - id: AddAnAnyoneContact
    intent: Add a contact by bank account
    question: How do I add a person to pay by bank account?
  - id: ListAllContacts
    intent: List contacts
    question: Who are my contacts?
  - id: GetAContact
    intent: Get a contact
    question: What bank details are on file for a contact?
  - id: RemoveAContact
    intent: Remove a contact
    question: Can I remove a contact without affecting my transaction history?
  - id: UpdateAContact
    intent: Update a contact
    question: Can I change a contact's bank account details?
  phrasing_ops: 5
  slug: zepto-payments-contacts-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The Contacts (Receivable) API from Zepto — 4 operation(s) for contacts (receivable).
  name: Zepto Contacts (Receivable) API
  phrasing_intents:
  - id: AddAReceivableContact
    intent: Add a customer contact for payments
    question: How do I let a customer pay me by PayID or bank account?
  - id: DisableAReceivableContact
    intent: Block a customer contact from paying
    question: How do I stop a customer from paying me?
  - id: ActivateAReceivableContact
    intent: Re-enable a customer contact
    question: How do I let a customer pay me again after disabling them?
  - id: UpdateAReceivableContact
    intent: Change a customer contact's PayID name
    question: How do I change the PayID name shown to a customer?
  phrasing_ops: 4
  slug: zepto-payments-contacts-receivable-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The CoP Account Validations API from Zepto — 1 operation(s) for cop account validations.
  name: Zepto CoP Account Validations API
  phrasing_intents:
  - id: postCopAccountValidate
    intent: Check if a payee name matches an account
    question: Is the name on a bank account the same as the payee I'm sending to?
  phrasing_ops: 1
  slug: zepto-payments-cop-account-validations-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The Zepto Disputes API is for managing disputes. Access to this API is limited. Please contact Zepto for more information.
  name: Zepto Disputes (Beta) API
  phrasing_intents:
  - id: postInvestigationsActionRequestsByActionRequestIdAccept
    intent: Accept a dispute action request
    question: How do I accept a chargeback investigation request and return the disputed amount?
  - id: postInvestigationsActionRequestsByActionRequestIdReject
    intent: Reject a dispute action request
    question: How do I decline a chargeback investigation request?
  - id: postInvestigationsActionRequestsByActionRequestIdUpload
    intent: Upload evidence for a dispute action request
    question: How do I upload evidence to a chargeback investigation request?
  - id: getInvestigationsDisputes
    intent: List chargeback investigations
    question: Which chargeback investigations are open?
  - id: getInvestigationsDisputesByDisputeId
    intent: Show a chargeback investigation
    question: What are the details of one chargeback investigation?
  - id: postInvestigationsSimulateIncomingMessage
    intent: Simulate a dispute message (sandbox)
    question: Can I test how my dispute handling works by simulating an incoming message?
  phrasing_ops: 6
  slug: zepto-payments-disputes-beta-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Webhooks relating to out of band activity on float bank accounts
  name: Zepto Float Accounts API
  slug: zepto-payments-float-accounts-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: A Payment Request (PR) is used to collect funds, via direct debit, from one of your Contacts (as long as there is an accepted Agreement in place). <div class="middle-header">Applicable scenarios</div>
  name: Zepto Payment Requests API
  phrasing_intents:
  - id: MakeAPaymentRequest
    intent: Request a payment from a contact
    question: How do I ask a customer to pay me through their bank account?
  - id: GetAPaymentRequest
    intent: Get a payment request
    question: What is the status of a payment request I sent?
  - id: CancelAPaymentRequest
    intent: Cancel a payment request
    question: Can I cancel a payment request before it's paid?
  - id: ListPaymentRequestCollections
    intent: List payment requests I am collecting
    question: Which payment requests am I waiting on from debtors?
  - id: ListPaymentRequestReceivables
    intent: List payments received
    question: What payments have been sent to me?
  phrasing_ops: 5
  slug: zepto-payments-payment-requests-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Make payments using an existing agreement
  name: Zepto Payments API
  phrasing_intents:
  - id: postPaytoPayments
    intent: Create a payment through the payto endpoint
    question: How do I pay a supplier through the payto endpoint?
  - id: getPaytoPayments
    intent: List payments through the payto endpoint
    question: Which payments have been made through the payto endpoint?
  - id: getPaytoPaymentsByPaymentUid
    intent: Get a payto payment
    question: What is the status of a payto payment?
  - id: postPaytoPaymentsByPaymentUidRetry
    intent: Retry a failed payto payment
    question: Can I retry a payto payment that failed?
  - id: MakeAPayment
    intent: Make a payment over the payments endpoint
    question: How do I pay someone over the payments endpoint?
  - id: ListAllPayments
    intent: List all payments
    question: Which payments have been made across the whole platform?
  - id: GetAPayment
    intent: Get a payment by reference
    question: What is the status of a payment I sent?
  phrasing_ops: 7
  slug: zepto-payments-payments-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: 'This endpoint gives you some control over a transaction: * After it has been created; and * Before it has been submitted to the banks. <aside class="notice"> Payments and Payment Requests are made up '
  name: Zepto Payouts API
  phrasing_intents:
  - id: VoidAPayment
    intent: Void a payment before it matures
    question: Can I cancel a payment that hasn't matured yet?
  phrasing_ops: 1
  slug: zepto-payments-payouts-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The PayTo Settlement API from Zepto — 1 operation(s) for payto settlement.
  name: Zepto PayTo Settlement API
  phrasing_intents:
  - id: postMerchantReportsPaytoSettlementByReportDateDownload
    intent: Get a download link for a PayTo settlement report
    question: How do I download the PayTo settlement report for a date?
  phrasing_ops: 1
  slug: zepto-payments-payto-settlement-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Test your connectivity and authentication.
  name: Zepto Ping API
  phrasing_intents:
  - id: Ping
    intent: Check connectivity and authentication
    question: Is my API key working and am I connected to Zepto?
  phrasing_ops: 1
  slug: zepto-payments-ping-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: 'Refunds can be issued for any successfully completed Payment Request transaction. This includes: 1. Payment Requests for direct debit payments **(Collections)**: 2. Payment Requests for funds received'
  name: Zepto Refunds API
  phrasing_intents:
  - id: IssueARefund
    intent: Refund a cleared payment
    question: How do I refund a customer's cleared payment?
  - id: ListOutgoingRefunds
    intent: List outgoing refunds
    question: Which refunds have I issued?
  - id: RetrieveARefund
    intent: Get a refund
    question: What is the status of a refund?
  phrasing_ops: 3
  slug: zepto-payments-refunds-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: 'Refund existing settled PayTo Payments ## Beta Release We''re excited to announce that this feature is now in beta! While we''ll aim to minimize breaking changes, some adjustments may occur as we refine'
  name: Zepto Refunds (Beta) API
  phrasing_intents:
  - id: postPaytoRefunds
    intent: Refund a PayTo payment
    question: How do I refund a customer's PayTo payment?
  - id: getPaytoRefunds
    intent: List refunds
    question: Which refunds have been issued on a PayTo payment?
  - id: getPaytoRefundsByRefundUid
    intent: Get one refund
    question: What is the status of a specific refund?
  phrasing_ops: 3
  slug: zepto-payments-refunds-beta-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: Special testing endpoints that only exist in the sandbox environment.
  name: Zepto Sandbox Only API
  slug: zepto-payments-sandbox-only-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: By default, the transactions endpoint provides a detailed look at all past, current and future debits & credits related to your account. <aside class="notice">Want to also know about the debits & cred
  name: Zepto Transactions API
  phrasing_intents:
  - id: ListAllTransactions
    intent: List transactions
    question: Which transactions have I made in the last 30 days?
  phrasing_ops: 1
  slug: zepto-payments-transactions-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: 'This endpoint lets you Transfer funds between any bank & float accounts registered under your Zepto account: 1. **From**: Bank Account **To**: Float Account: * Topping up a float account via Direct De'
  name: Zepto Transfers API
  phrasing_intents:
  - id: AddATransfer
    intent: Transfer money between float accounts
    question: How do I move money from one of my float accounts to another?
  - id: ListAllTransfers
    intent: List transfers between float accounts
    question: Which transfers have moved money between my float accounts?
  - id: GetATransfer
    intent: Get a transfer by reference
    question: What are the details of a specific transfer?
  phrasing_ops: 3
  slug: zepto-payments-transfers-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: All about the currently authenticated user.
  name: Zepto Users API
  phrasing_intents:
  - id: GetUserDetails
    intent: Get my user details
    question: What are my user details on Zepto?
  phrasing_ops: 1
  slug: zepto-payments-users-api
- baseURL: https://api.zeptopayments.com
  baseurl_source: declared
  description: The Webhooks API from Zepto — 4 operation(s) for webhooks.
  name: Zepto Webhooks API
  phrasing_intents:
  - id: GetWebhooks
    intent: List webhook configurations
    question: Which webhook endpoints are configured for my application?
  - id: GetWebhookDeliveries
    intent: List deliveries for a webhook
    question: Which deliveries failed for one of my webhooks?
  - id: GetAWebhookDelivery
    intent: Get one webhook delivery
    question: What payload and response did a specific webhook delivery carry?
  - id: ResendAWebhookDelivery
    intent: Resend a failed webhook delivery
    question: How do I resend a webhook delivery that failed?
  phrasing_ops: 4
  slug: zepto-payments-webhooks-api
artifact_total: 47
asyncapis:
- description: ''
  name: Zepto Payments Notifications Webhooks
  slug: zepto-payments-notifications-webhooks
collections:
- collection_type: postman
  name: Zepto Clients API (Alpha)
  slug: postman-zepto-payments-clients
- collection_type: postman
  name: Zepto Investigations API
  slug: postman-zepto-payments-investigations
- collection_type: postman
  name: Zepto Merchant Reports API
  slug: postman-zepto-payments-merchant-reports
- collection_type: postman
  name: Notifications
  slug: postman-zepto-payments-notifications
- collection_type: postman
  name: Zepto PayTo API
  slug: postman-zepto-payments-pay-to
- collection_type: postman
  name: Zepto Validate API (Confirmation of Payee)
  slug: postman-zepto-payments-validate-cop
- collection_type: postman
  name: Zepto API
  slug: postman-zepto-payments-zepto
- collection_type: open
  name: Zepto Clients API (Alpha)
  slug: open-zepto-payments-clients
- collection_type: open
  name: Zepto Investigations API
  slug: open-zepto-payments-investigations
- collection_type: open
  name: Zepto Merchant Reports API
  slug: open-zepto-payments-merchant-reports
- collection_type: open
  name: Notifications
  slug: open-zepto-payments-notifications
- collection_type: open
  name: Zepto PayTo API
  slug: open-zepto-payments-pay-to
- collection_type: open
  name: Zepto Validate API (Confirmation of Payee)
  slug: open-zepto-payments-validate-cop
- collection_type: open
  name: Zepto API
  slug: open-zepto-payments-zepto
common:
- group: other
  href: https://artifacts.apis.io/zepto-payments/capabilities/zepto-payments-capability-edges.yml
  title: Zepto Business Capability Map
  type: CapabilityMap
  url: capabilities/zepto-payments-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zepto/overview
- group: auth
  href: https://artifacts.apis.io/zepto-payments/security/zepto-payments-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zepto-payments-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zepto-payments/security/zepto-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zepto-payments-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zepto-payments/agentic-access/zepto-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zepto-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zepto-payments/authentication/zepto-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zepto-payments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zepto-payments/scopes/zepto-payments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zepto-payments-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://zepto.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zepto.com.au/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zeptopayments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zeptopayments.com/reference/openapi-specifications
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zeptopayments.com/docs/getting-started-in-sandbox
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zeptopayments.com/reference/change-log
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zeptopayments.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zepto.money/en/
- group: start
  title: ''
  type: Login
  url: https://go.zeptopayments.com/sign_in
- group: company
  title: ''
  type: Blog
  url: https://zepto.com.au/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zepto-payments
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zepto.com.au/website-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zepto.com.au/legal-and-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeptofs
- group: build
  href: https://artifacts.apis.io/zepto-payments/packages/zepto-payments-packages.yml
  title: ''
  type: Packages
  url: packages/zepto-payments-packages.yml
- group: agent
  href: https://artifacts.apis.io/zepto-payments/well-known/zepto-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zepto-payments-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zepto-payments/well-known/zepto-payments-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zepto-payments-security.txt
- group: auth
  title: ''
  type: Security
  url: https://zepto.com.au/uploads/documents/Vulnerability-Disclosure-Policy.pdf
- group: auth
  href: https://artifacts.apis.io/zepto-payments/security/zepto-payments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zepto-payments-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zepto.com.au/platform-and-accreditations
- group: design
  href: https://artifacts.apis.io/zepto-payments/conformance/zepto-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zepto-payments-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zepto-payments/llms/zepto-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zepto-payments-llms.txt
- group: agent
  href: https://artifacts.apis.io/zepto-payments/mcp/zepto-payments-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zepto-payments-mcp.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/conventions/zepto-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zepto-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/conventions/zepto-payments-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zepto-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/errors/zepto-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zepto-payments-problem-types.yml
- group: build
  href: https://artifacts.apis.io/zepto-payments/errors/zepto-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/zepto-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/lifecycle/zepto-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zepto-payments-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zepto-payments/changelog/zepto-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zepto-payments-changelog.yml
- group: start
  href: https://artifacts.apis.io/zepto-payments/sandbox/zepto-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zepto-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/data-model/zepto-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zepto-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/zepto-payments/asyncapi/zepto-payments-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zepto-payments-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zepto-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/zepto-payments/overlays/zepto-payments-zepto-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zepto-payments-zepto-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/zepto-payments/terms/zepto-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zepto-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zepto-payments/privacy/zepto-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zepto-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zepto-payments/compliance/zepto-payments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zepto-payments-compliance.yml
- group: other
  href: https://artifacts.apis.io/zepto-payments/eligibility/zepto-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zepto-payments-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zepto-payments/data-license/zepto-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zepto-payments-data-license.yml
created: '2026-07-24'
description: 'Zepto is a Gold Coast, Australia based account-to-account (A2A) payments company that gives merchants and platforms programmable, real-time access to Australia''s core money-movement rails. Its unified REST API moves money over the New Payments Platform (NPP) for instant account-to-account payments, PayTo for mandated real-time debits, PayID addressing, BECS Direct Entry (direct debit and direct credit), and stored-value float accounts, with real-time messaging, settlement and reconciliation. Zepto is the first non-authorised-deposit-taking institution (non-ADI) approved to connect directly to the NPP as a "Connected Institution" for PayTo, positioning it as an infrastructure-grade money-movement provider rather than a card acquirer. Its API posture is genuinely developer-first and API-native: a public ReadMe developer portal, a full sandbox, idempotent asynchronous payment flows, webhook notifications, and seven downloadable OpenAPI specifications covering the core payments
  API, PayTo, Confirmation of Payee (Validate), disputes, clients, merchant reports and notifications.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Zepto
nav: Providers
network: true
overview: 'Zepto publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agreement modification API, Agreements API, Alias Resolution API, and 19 more. Tagged areas include Payments, Australia, Real-Time Payments, Account-to-Account, and New Payments Platform.


  The Zepto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zepto''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, engineering blog, sandbox, and 39 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Zepto API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 12
  slug: zepto-payments-rules
scopes:
- name: Zepto Scopes
  scope_count: 9
  slug: zepto-payments-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 20.4
      score: 48.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.54
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 72.7
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: cdr-banking
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 48.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zepto-payments/zepto-payments-2026-08-17T083057.png
security:
- kind: authentication
  name: Zepto Authentication
  slug: zepto-payments-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Zepto Domain Security
  slug: zepto-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zepto Vulnerability Disclosure
  slug: zepto-payments-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zepto Trust Center
  slug: zepto-payments-trust-center
  summary_line: PCI DSS Level 1 (v4.0), ISO/IEC 27001, ASAE 3150 (independently certified by RSM Australia), CIS Benchmark Level 2, ISO 9362 (registered SWIFT BIC SPPYAU22)
skill_count: 3
skills:
- name: Set up a PayTo agreement and collect payment
  slug: zepto-payments-collect-with-payto
  url: https://artifacts.apis.io/zepto-payments/skills/zepto-payments-collect-with-payto.md
- name: Make an account-to-account payment with Zepto
  slug: zepto-payments-make-a-payment
  url: https://artifacts.apis.io/zepto-payments/skills/zepto-payments-make-a-payment.md
- name: Verify a payee with Confirmation of Payee before paying
  slug: zepto-payments-verify-payee
  url: https://artifacts.apis.io/zepto-payments/skills/zepto-payments-verify-payee.md
slug: zepto-payments
tags:
- Payments
- Australia
- Real-Time Payments
- Account-to-Account
- New Payments Platform
- PayTo
- PayID
- Direct Entry
- Open Banking
- Money Movement
website: https://zepto.com.au/
---
