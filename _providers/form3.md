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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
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
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 2
  name: Form3 Agentic Access
  operation_count: 210
  slug: form3-agentic-access
  summary_line: 210 operations · 85 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The AccountIdentification API from Form3 — 2 operation(s) for accountidentification.
  name: Form3 Account Identification API
  phrasing_intents:
  - id: ListAccountIdentificationsByAccount
    intent: List an account's identification records
    question: What account identifiers are set up for a given account?
  - id: CreateAccountIdentification
    intent: Add an identification to an account
    question: How do I add an IBAN or sort code as an identifier for an account?
  - id: DeleteAccountIdentification
    intent: Delete an account identification
    question: How do I remove an identifier from an account?
  - id: GetAccountIdentification
    intent: Get one account identification
    question: What type and value does a specific account identification have?
  - id: PatchAccountIdentification
    intent: Amend an account identification
    question: Can I change the type or value of an existing account identification?
  phrasing_ops: 5
  slug: form3-accountidentification-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Accounts API from Form3 — 3 operation(s) for accounts.
  name: Form3 Accounts API
  phrasing_intents:
  - id: ListAccounts
    intent: List organisation accounts
    question: Which bank accounts does my organisation hold?
  - id: CreateAccount
    intent: Create an organisation account
    question: How do I open a new bank account for my organisation?
  - id: DeleteAccount
    intent: Delete an organisation account
    question: How do I close an organisation account?
  - id: GetAccount
    intent: Fetch an organisation account
    question: What details are held for a specific organisation account?
  - id: PatchAccount
    intent: Amend an organisation account
    question: Can I update the details of an existing organisation account?
  - id: GetAccountEvents
    intent: List events for an account
    question: What events have happened on an organisation account?
  phrasing_ops: 6
  slug: form3-accounts-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The ACE API from Form3 — 2 operation(s) for ace.
  name: Form3 ACE API
  phrasing_intents:
  - id: ListAllAccessControlsForRole
    intent: List a role's access controls
    question: Which resources can a given role access?
  - id: CreateAccessControlEntry
    intent: Grant a role access to a resource
    question: How do I give a role access to a resource?
  - id: DeleteAccessControlEntry
    intent: Revoke a role's access to a resource
    question: How do I take away a role's access to a resource?
  - id: FetchAccessControlEntry
    intent: Get one access control entry
    question: What does a specific access control entry on a role grant?
  phrasing_ops: 4
  slug: form3-ace-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Audit API from Form3 — 2 operation(s) for audit.
  name: Form3 Audit API
  phrasing_intents:
  - id: getAuditEntriesByRecordType
    intent: List audit entries for a record type
    question: What changes have been made to a given record type across my organisation?
  - id: getAuditEntriesByRecordTypeById
    intent: Get audit entries for one record
    question: Who changed a specific record and when?
  phrasing_ops: 2
  slug: form3-audit-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Branches API from Form3 — 2 operation(s) for branches.
  name: Form3 Branches API
  phrasing_intents:
  - id: ListBranches
    intent: List branches
    question: Which branches does my organisation have?
  - id: CreateBranch
    intent: Create a branch
    question: How do I add a new branch to my organisation?
  - id: DeleteBranch
    intent: Delete a branch
    question: How do I remove a branch from my organisation?
  - id: GetBranch
    intent: Fetch a branch
    question: What details are held for a single branch?
  - id: PatchBranch
    intent: Amend a branch
    question: Can I update the details of an existing branch?
  phrasing_ops: 5
  slug: form3-branches-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The BranchIdentification API from Form3 — 2 operation(s) for branchidentification.
  name: Form3 Branch Identification API
  phrasing_intents:
  - id: ListBranchIdentificationsByBranch
    intent: List a branch's identification records
    question: What identification records exist for a branch?
  - id: CreateBranchIdentification
    intent: Add an identification to a branch
    question: How do I add an identification to an existing branch?
  - id: DeleteBranchIdentification
    intent: Delete a branch identification
    question: How do I remove an identification from a branch?
  - id: GetBranchIdentification
    intent: Get one branch identification
    question: What details are on a single branch identification?
  - id: PatchBranchIdentification
    intent: Amend a branch identification
    question: Can I update an existing identification on a branch?
  phrasing_ops: 5
  slug: form3-branchidentification-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Claims API from Form3 — 8 operation(s) for claims.
  name: Form3 Claims API
  phrasing_intents:
  - id: getTransactionClaims
    intent: List claims
    question: Which claims have been submitted for a payment?
  - id: postTransactionClaims
    intent: Create a claim
    question: How do I submit a claim for a disputed payment?
  - id: getTransactionClaimsById
    intent: Fetch a claim
    question: What is the status of a claim I submitted?
  - id: postTransactionClaimsByIdReversals
    intent: Reverse a claim
    question: How do I reverse a claim I already submitted?
  - id: getTransactionClaimsByIdReversalsByReversalId
    intent: Get a claim reversal
    question: What are the details of one reversal on a transaction claim?
  - id: postTransactionClaimsByIdReversalsByReversalIdSubmissions
    intent: Submit a reversal to a claim reversal
    question: How do I confirm a reversal proposal for a transaction claim?
  - id: getTransactionClaimsByIdReversalsByReversalIdSubmissionsBySubmissionId
    intent: Get a claim reversal submission
    question: What are the details of one submission to a claim reversal?
  - id: postTransactionClaimsByIdSubmissions
    intent: Start a claim reversal
    question: How do I begin a reversal of a transaction claim?
  phrasing_ops: 9
  slug: form3-claims-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The DirectDebitsReads API from Form3 — 1 operation(s) for directdebitsreads.
  name: Form3 Direct Debits Reads API
  phrasing_intents:
  - id: GetDirectdebits
    intent: List direct debit payments
    question: Which direct debit payments have been submitted to the clearing?
  phrasing_ops: 1
  slug: form3-directdebitsreads-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Mandates API from Form3 — 9 operation(s) for mandates.
  name: Form3 Mandates API
  phrasing_intents:
  - id: GetMandates
    intent: List mandates
    question: Which mandates have been admitted into a scheme?
  - id: PostMandates
    intent: Create a mandate
    question: How do I set up a new direct debit mandate?
  - id: GetMandatesID
    intent: Fetch a mandate
    question: What are the details of one mandate?
  - id: PatchMandatesID
    intent: Update a mandate
    question: Can I change the details of an existing mandate?
  - id: GetMandatesIDAdmissionsAdmissionID
    intent: Get a mandate admission
    question: What was the scheme's admission status of a mandate?
  - id: PostMandatesIDReturns
    intent: Create a return on a mandate
    question: How do I raise a return against a direct debit mandate?
  - id: GetMandatesIDReturnsReturnID
    intent: Get a mandate return
    question: What details are recorded on a mandate return?
  - id: PostMandatesIDReturnsReturnIDSubmissions
    intent: Submit a mandate return
    question: How do I submit a return on a mandate?
  phrasing_ops: 11
  slug: form3-mandates-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Metrics API API from Form3 — 3 operation(s) for metrics api.
  name: Form3 Metrics API
  phrasing_intents:
  - id: getMetricsPrometheusApiV1Query
    intent: Query Prometheus metrics
    question: How do I run a Prometheus query against Form3 metrics?
  - id: postMetricsPrometheusApiV1Query
    intent: Post a Prometheus query
    question: Can I send a Prometheus query in a POST body?
  - id: getMetricsPrometheusApiV1QueryRange
    intent: Query Prometheus metrics over a range
    question: How do I get a time series of metrics over a range?
  - id: postMetricsPrometheusApiV1QueryRange
    intent: Post a Prometheus range query
    question: Can I POST a range query to Prometheus metrics?
  - id: getMetricsPrometheusFederate
    intent: Federate Prometheus metrics
    question: How do I federate Prometheus metrics from Form3?
  phrasing_ops: 5
  slug: form3-metrics-api-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Name Verification API API from Form3 — 3 operation(s) for name verification api.
  name: Form3 Name Verification API
  phrasing_intents:
  - id: CreateNameVerification
    intent: Request a name verification
    question: How do I check a company's name against its bank account?
  - id: ListNameVerifications
    intent: List name verifications
    question: Which name verifications exist for a company?
  - id: GetNameVerification
    intent: Get a name verification
    question: What is the status of a name verification?
  - id: GetNameVerificationAdmission
    intent: Get an admission on a name verification
    question: What did the verification admission say?
  phrasing_ops: 4
  slug: form3-name-verification-api-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Oauth2 API from Form3 — 1 operation(s) for oauth2.
  name: Form3 Oauth2 API
  phrasing_intents:
  - id: postOauth2Token
    intent: Request an access token
    question: How do I get an access token for the Form3 API?
  phrasing_ops: 1
  slug: form3-oauth2-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Organisations API from Form3 — 2 operation(s) for organisations.
  name: Form3 Organisations API
  phrasing_intents:
  - id: ListAllOrganisations
    intent: List all organisation units
    question: How do I get every organisation unit in my jurisdiction?
  - id: CreateOrganisation
    intent: Create an organisation unit
    question: How do I add a new organisation unit?
  - id: FetchOrganisation
    intent: Get an organisation unit
    question: What details are stored for one organisation unit?
  - id: UpdateOrganisation
    intent: Update an organisation unit
    question: Can I change the details of an existing organisation unit?
  phrasing_ops: 4
  slug: form3-organisations-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The PaymentReads API from Form3 — 31 operation(s) for paymentreads.
  name: Form3 Payment Reads API
  phrasing_intents:
  - id: ListPositions
    intent: List positions
    question: What positions does my organisation hold?
  - id: ListPayments
    intent: List payments
    question: Which payments were made to a particular account?
  - id: GetPayment
    intent: Get a payment
    question: What are the details of one payment?
  - id: GetPaymentAdmission
    intent: Get a payment's admission
    question: What was the admission status of a payment?
  - id: ListPaymentAdmissionTasks
    intent: List tasks on a payment admission
    question: What tasks are pending on a payment admission?
  - id: GetPaymentAdmissionTask
    intent: Get one task on a payment admission
    question: What is the status of a specific task on a payment admission?
  - id: GetPaymentAdvice
    intent: Get a payment advice
    question: What advice was sent for a payment?
  - id: GetPaymentAdviceSubmission
    intent: Get a payment advice submission
    question: What submission was made for a payment advice?
  phrasing_ops: 31
  slug: form3-paymentreads-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The PaymentWrites API from Form3 — 18 operation(s) for paymentwrites.
  name: Form3 Payment Writes API
  phrasing_intents:
  - id: CreatePayment
    intent: Submit a payment for processing
    question: How do I send a payment through the payment writes API?
  - id: PatchPaymentAdmissionTask
    intent: Update a payment admission task
    question: How do I approve or reject a payment admission task?
  - id: CreatePaymentAdvice
    intent: Record a payment advice
    question: How do I record a payment advice for a payment?
  - id: CreatePaymentAdviceSubmission
    intent: Submit a payment advice
    question: How do I submit a payment advice for a payment?
  - id: CreatePaymentRecall
    intent: Recall a payment
    question: How do I recall a payment that was sent?
  - id: CreatePaymentRecallDecision
    intent: Decide on a payment recall
    question: How do I decide whether to accept or decline a payment recall?
  - id: CreatePaymentRecallDecisionSubmission
    intent: Submit a payment recall decision
    question: How do I submit a decision on a payment recall?
  - id: CreatePaymentRecallSubmission
    intent: Submit a recall of a payment
    question: How do I recall a payment that was sent in error?
  phrasing_ops: 18
  slug: form3-paymentwrites-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The platformsecurityapi API from Form3 — 2 operation(s) for platformsecurityapi.
  name: Form3 Platformsecurityapi API
  phrasing_intents:
  - id: ListSigningKeys
    intent: List signing keys
    question: Which signing keys are configured for my platform?
  - id: GetSigningKey
    intent: Fetch a signing key
    question: How do I look up one signing key by its ID?
  phrasing_ops: 2
  slug: form3-platformsecurityapi-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Public Keys API from Form3 — 4 operation(s) for public keys.
  name: Form3 Public Keys API
  phrasing_intents:
  - id: ListPublicKeysForUser
    intent: List a user's public keys
    question: Which public keys are registered for a user?
  - id: CreatePublicKeyForUser
    intent: Add a public key to a user
    question: How do I register a new public key for a user?
  - id: FetchPublicKeyForUser
    intent: Get one public key for a user
    question: Can I fetch a single public key for a user?
  - id: CancelPublicKeyDeletion
    intent: Cancel a scheduled public key deletion
    question: Can I undo a scheduled deletion of a public key?
  - id: SchedulePublicKeyDeletion
    intent: Schedule a public key for deletion
    question: How do I schedule a public key to be deleted?
  phrasing_ops: 5
  slug: form3-public-keys-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The QualifiedTransactions API from Form3 — 2 operation(s) for qualifiedtransactions.
  name: Form3 Qualified Transactions API
  phrasing_intents:
  - id: ListQualifiedTransactions
    intent: List transaction qualifications
    question: Which transaction qualifications are waiting on a particular responsible party?
  - id: GetQualifiedTransactionByID
    intent: Get a transaction qualification
    question: How do I fetch one transaction qualification by its ID?
  phrasing_ops: 2
  slug: form3-qualifiedtransactions-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The query_api API from Form3 — 10 operation(s) for query_api.
  name: Form3 Query API
  phrasing_intents:
  - id: ListQueries
    intent: List transaction queries
    question: Which queries are still open on a payment?
  - id: CreateQuery
    intent: Open a transaction query
    question: How do I open a query on a payment?
  - id: GetQuery
    intent: Fetch a transaction query
    question: What is the status of a query?
  - id: GetQueryAdmission
    intent: Fetch a query admission
    question: What was the admission on a query?
  - id: CreateQueryResponse
    intent: Respond to a transaction query
    question: How do I answer a query from the payer?
  - id: GetQueryResponse
    intent: Fetch a query response
    question: What did the payer say in their query response?
  - id: GetQueryResponseAdmission
    intent: Fetch a query response admission
    question: What was the admission on a query response?
  - id: CreateQueryResponseSubmission
    intent: Submit a query response
    question: How do I submit a payer's response to a query?
  phrasing_ops: 11
  slug: form3-query-api-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Reports API from Form3 — 4 operation(s) for reports.
  name: Form3 Reports API
  phrasing_intents:
  - id: ListReports
    intent: List reports
    question: Which reports have been generated for my organisation?
  - id: GetReport
    intent: Get a report
    question: What is the status of a specific report?
  - id: GetReportAdmissionByID
    intent: Get one admission in a report
    question: How do I look up a single admission inside a report?
  - id: GetReportContent
    intent: Download a report's content
    question: How do I download the actual content of a report?
  phrasing_ops: 4
  slug: form3-reports-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Roles API from Form3 — 2 operation(s) for roles.
  name: Form3 Roles API
  phrasing_intents:
  - id: ListAllRoles
    intent: List security roles
    question: Which security roles exist in my account?
  - id: CreateRole
    intent: Create a security role
    question: How do I create a new security role?
  - id: DeleteRole
    intent: Delete a security role
    question: How do I delete a security role?
  - id: FetchRole
    intent: Get a security role
    question: What permissions does a particular role grant?
  phrasing_ops: 4
  slug: form3-roles-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Scheme File API API from Form3 — 6 operation(s) for scheme file api.
  name: Form3 Scheme File API
  phrasing_intents:
  - id: ListSchemeFiles
    intent: List scheme files
    question: Which files have been submitted to a payment scheme?
  - id: CreateSchemeFile
    intent: Create a scheme file
    question: How do I create a new scheme file for a payment scheme?
  - id: GetSchemeFile
    intent: Get a scheme file
    question: What is the status of a scheme file I created?
  - id: UploadSchemeFile
    intent: Upload a chunk of a scheme file
    question: How do I upload a chunk of a scheme file?
  - id: CreateSchemeFileAdmission
    intent: Admit a scheme file
    question: How do I admit a scheme file so it can be processed?
  - id: GetSchemeFileAdmission
    intent: Get a scheme file admission
    question: What was the outcome of admitting a scheme file?
  - id: CreateSchemeFileSubmission
    intent: Submit a scheme file
    question: How do I submit a scheme file for processing?
  - id: GetSchemeFileSubmission
    intent: Get a scheme file submission
    question: What was the result of submitting a scheme file?
  phrasing_ops: 8
  slug: form3-scheme-file-api-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The SchemeMessages API from Form3 — 3 operation(s) for schememessages.
  name: Form3 Scheme Messages API
  phrasing_intents:
  - id: ListMessages
    intent: List scheme messages
    question: Which scheme messages have been admitted to a payment scheme?
  - id: FetchMessage
    intent: Get a scheme message
    question: What is the content of a specific scheme message?
  - id: GetSchemeMessageAdmissionByAdmissionId
    intent: Get a scheme message admission
    question: What is the admission record for a scheme message?
  phrasing_ops: 3
  slug: form3-schememessages-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Subscriptions API from Form3 — 2 operation(s) for subscriptions.
  name: Form3 Subscriptions API
  phrasing_intents:
  - id: ListSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my organisation?
  - id: CreateSubscription
    intent: Create a webhook subscription
    question: How do I get notified when payments are paid?
  - id: DeleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription?
  - id: FetchSubscription
    intent: Get a webhook subscription
    question: What callback URL and transport does a subscription use?
  - id: PatchSubscription
    intent: Update a webhook subscription
    question: Can I change the callback URL of an existing subscription?
  phrasing_ops: 5
  slug: form3-subscriptions-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Transaction File API API from Form3 — 7 operation(s) for transaction file api.
  name: Form3 Transaction File API
  phrasing_intents:
  - id: ListTransactionFiles
    intent: List transaction files
    question: Which payment files have been submitted to a payment scheme?
  - id: CreateTransactionFile
    intent: Create a transaction file
    question: How do I create a new transaction file for a payment scheme?
  - id: GetTransactionFile
    intent: Fetch a transaction file
    question: Can I retrieve a transaction file by its ID?
  - id: UploadTransactionFile
    intent: Upload a chunk of a transaction file
    question: How do I upload a chunk of a large transaction file?
  - id: CreateTransactionFileAdmission
    intent: Admit a transaction file
    question: How do I admit a transaction file into a payment scheme?
  - id: GetTransactionFileAdmission
    intent: Fetch a transaction file admission
    question: Can I check the admission status of a transaction file?
  - id: CreateTransactionFileSubmission
    intent: Submit a transaction file to a scheme
    question: How do I submit a transaction file to a payment scheme?
  - id: GetTransactionFileSubmission
    intent: Fetch a transaction file submission
    question: Can I check whether a transaction file was submitted successfully?
  phrasing_ops: 10
  slug: form3-transaction-file-api-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Users API from Form3 — 11 operation(s) for users.
  name: Form3 Users API
  phrasing_intents:
  - id: ListAllUsers
    intent: List all users
    question: Who are all the users in the security system?
  - id: CreateUser
    intent: Create a user
    question: How do I add a new user to the security system?
  - id: DeleteUser
    intent: Delete a user
    question: How do I delete a user from the security system?
  - id: FetchUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: UpdateUserDetails
    intent: Update a user's details
    question: Can I change a user's details?
  - id: FetchAccessControlListForUser
    intent: List a user's access control entries
    question: Which records and actions does a user have access to?
  - id: ListPublicKeysForUser
    intent: List a user's public keys
    question: Which public keys are associated with a user?
  - id: CreatePublicKeyForUser
    intent: Add a public key to a user
    question: How do I add a public key to a user?
  phrasing_ops: 17
  slug: form3-users-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Account Validation API from Form3 — 2 operation(s) for account validation.
  name: Form3 Account Validation API
  phrasing_intents:
  - id: getValidationsGbdscSortcodesBySortcode
    intent: Look up a sort code
    question: Is a given sort code valid?
  - id: getValidationsGbdscSortcodesBySortcodeAccountnumbersByAccountnumber
    intent: Validate a sort code and account number
    question: Is a specific account number valid for a sort code?
  phrasing_ops: 2
  slug: form3-account-validation-api
- baseURL: https://api.form3.tech/v1
  baseurl_source: declared
  description: The Direct Debits API from Form3 — 26 operation(s) for direct debits.
  name: Form3 Direct Debits API
  phrasing_intents:
  - id: PostDirectdebits
    intent: Create a direct debit
    question: How do I set up a direct debit for a customer?
  - id: GetDirectdebitsID
    intent: Get a direct debit
    question: What are the details of a direct debit?
  - id: GetDirectdebitsIDAdmissionsAdmissionID
    intent: Get a direct debit admission
    question: What was the outcome of a direct debit admission?
  - id: PostDirectdebitsIDDecisions
    intent: Record a decision on a direct debit
    question: How do I record the outcome of a checking decision on a direct debit?
  - id: GetDirectdebitsIDDecisionsDecisionID
    intent: Get a direct debit decision
    question: What did a decision on a direct debit say?
  - id: GetDirectdebitsIDDecisionsDecisionIDAdmissionsAdmissionID
    intent: Get a decision admission
    question: What was the outcome of a decision admission?
  - id: PostDirectdebitsIDDecisionsDecisionIDSubmissions
    intent: Submit a decision submission for a direct debit
    question: Can I submit a follow-up submission to a direct debit decision?
  - id: GetDirectdebitsIDDecisionsDecisionIDSubmissionsSubmissionID
    intent: Get a decision submission
    question: What did a submission on a direct debit decision record?
  phrasing_ops: 26
  slug: form3-direct-debits-api
artifact_total: 154
asyncapis:
- description: ''
  name: Form3 Notifications Webhooks
  slug: form3-notifications-webhooks
collections:
- collection_type: postman
  name: Form3 Public API
  slug: postman-form3-payments
- collection_type: open
  name: Form3 Public API
  slug: open-form3-payments
common:
- group: design
  href: https://artifacts.apis.io/form3/rules/form3-rules.yml
  title: ''
  type: Spectral
  url: rules/form3-rules.yml
- group: design
  href: https://artifacts.apis.io/form3/json-ld/form3-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/form3-context.jsonld
- group: design
  href: https://artifacts.apis.io/form3/vocabulary/form3-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/form3-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/form3/hosts/form3-hosts.yml
  title: ''
  type: Hosts
  url: hosts/form3-hosts.yml
- group: other
  href: https://artifacts.apis.io/form3/vendors/form3-vendors.yml
  title: ''
  type: Vendors
  url: vendors/form3-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.form3.tech/platform/sandbox
- group: other
  title: ''
  type: Leadership
  url: https://www.form3.tech/company/team
- group: other
  href: https://artifacts.apis.io/form3/capabilities/form3-capability-edges.yml
  title: Form3 Business Capability Map
  type: CapabilityMap
  url: capabilities/form3-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/form3/overview
- group: auth
  href: https://artifacts.apis.io/form3/security/form3-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/form3-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/form3/security/form3-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/form3-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/form3/security/form3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/form3-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/form3/agentic-access/form3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/form3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/form3/authentication/form3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/form3-authentication.yml
- group: auth
  href: https://artifacts.apis.io/form3/security/form3-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/form3-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.form3.tech/
- group: auth
  href: https://artifacts.apis.io/form3/well-known/form3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/form3-security.txt
- group: agent
  href: https://artifacts.apis.io/form3/well-known/form3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/form3-well-known.yml
- group: build
  href: https://artifacts.apis.io/form3/packages/form3-packages.yml
  title: ''
  type: Packages
  url: packages/form3-packages.yml
- group: build
  href: https://artifacts.apis.io/form3/packages/form3-packages.yml
  title: ''
  type: SDKs
  url: packages/form3-packages.yml
- group: agent
  href: https://artifacts.apis.io/form3/mcp/form3-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/form3-mcp.yml
- group: agent
  href: https://artifacts.apis.io/form3/llms/form3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/form3-llms.txt
- group: other
  href: https://artifacts.apis.io/form3/overlays/form3-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/form3-payments-overlay.yaml
- group: design
  href: https://artifacts.apis.io/form3/conformance/form3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/form3-conformance.yml
- group: design
  href: https://artifacts.apis.io/form3/errors/form3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/form3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/form3/lifecycle/form3-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/form3-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.api-docs.form3.tech/changelog
- group: design
  href: https://artifacts.apis.io/form3/conventions/form3-conventions.yml
  title: ''
  type: Conventions
  url: conventions/form3-conventions.yml
- group: design
  href: https://artifacts.apis.io/form3/conventions/form3-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/form3-conventions.yml
- group: design
  href: https://artifacts.apis.io/form3/data-model/form3-data-model.yml
  title: ''
  type: DataModel
  url: data-model/form3-data-model.yml
- group: design
  href: https://artifacts.apis.io/form3/asyncapi/form3-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/form3-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/form3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.form3.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.api-docs.form3.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://www.api-docs.form3.tech/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.form3.tech/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.api-docs.form3.tech/api/tutorials/getting-started/introduction
- group: docs
  href: https://artifacts.apis.io/form3/openapi/_original/form3-payments.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/form3-payments.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/form3tech-oss
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/5561717/TWDTNzaD
- group: operate
  title: ''
  type: StatusPage
  url: https://status.form3.tech/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/form3
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.form3.tech/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.form3.tech/legal/data-privacy-statement
- group: commercial
  href: https://artifacts.apis.io/form3/terms/form3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/form3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/form3/privacy/form3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/form3-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/form3/data-license/form3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/form3-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.form3.tech/
created: '2026-07-24'
description: Form3 is a United Kingdom-headquartered, cloud-native payments technology company offering account-to-account payment processing as a single, unified REST API to banks and fintechs. Founded in 2016 and headquartered in London, Form3 runs a fully managed, Payments-as-a-Service platform that connects customers to domestic and cross-border schemes - UK Faster Payments, Bacs and CHAPS, SEPA Credit Transfer, SEPA Instant and SEPA Direct Debit, and US instant rails - alongside Confirmation of Payee / Verification of Payee name-checking, direct debit mandate management, scheme-addressable account identification, event notifications (webhooks), and full audit trails. Its public API is REST built on the json:api specification, documented at api-docs.form3.tech with a downloadable Swagger 2.0 definition, and authenticated with OAuth2 client-credentials plus HTTP Message Signatures request signing and, in some environments, mutual TLS. Form3 is API-native and developer-facing but is a
  regulated B2B rail rather than an open self-serve signup product; production access is contracted.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountAmendment
  property_count: 1
  slug: form3-account-amendment
- name: AccountCreationResponse
  property_count: 2
  slug: form3-account-creation-response
- name: AccountCreation
  property_count: 1
  slug: form3-account-creation
- name: AccountDetailsListResponse
  property_count: 2
  slug: form3-account-details-list-response
- name: AccountDetailsResponse
  property_count: 2
  slug: form3-account-details-response
- name: AccountEventListResponse
  property_count: 2
  slug: form3-account-event-list-response
- name: AccountIdentificationListResponse
  property_count: 2
  slug: form3-account-identification-list-response
- name: AccountIdentificationRequest
  property_count: 1
  slug: form3-account-identification-request
- name: AccountIdentificationResponse
  property_count: 1
  slug: form3-account-identification-response
- name: AccountNumberDetailsResponse
  property_count: 2
  slug: form3-account-number-details-response
- name: AceCreationResponse
  property_count: 2
  slug: form3-ace-creation-response
- name: AceCreation
  property_count: 1
  slug: form3-ace-creation
- name: AceDetailsListResponse
  property_count: 2
  slug: form3-ace-details-list-response
- name: AceDetailsResponse
  property_count: 2
  slug: form3-ace-details-response
- name: AuditEntryListResponse
  property_count: 2
  slug: form3-audit-entry-list-response
- name: BranchAmendment
  property_count: 1
  slug: form3-branch-amendment
- name: BranchCreationResponse
  property_count: 2
  slug: form3-branch-creation-response
- name: BranchCreation
  property_count: 1
  slug: form3-branch-creation
- name: BranchDetailsListResponse
  property_count: 2
  slug: form3-branch-details-list-response
- name: BranchDetailsResponse
  property_count: 2
  slug: form3-branch-details-response
- name: BranchIdentificationListResponse
  property_count: 2
  slug: form3-branch-identification-list-response
- name: BranchIdentificationRequest
  property_count: 1
  slug: form3-branch-identification-request
- name: BranchIdentificationResponse
  property_count: 1
  slug: form3-branch-identification-response
- name: ClaimDetailsListResponse
  property_count: 2
  slug: form3-claim-details-list-response
- name: ClaimDetailsResponse
  property_count: 2
  slug: form3-claim-details-response
- name: ClaimReversalDetailsResponse
  property_count: 2
  slug: form3-claim-reversal-details-response
- name: ClaimReversalSubmissionCreation
  property_count: 1
  slug: form3-claim-reversal-submission-creation
- name: ClaimReversalSubmissionDetailsResponse
  property_count: 2
  slug: form3-claim-reversal-submission-details-response
- name: ClaimSubmissionDetailsResponse
  property_count: 2
  slug: form3-claim-submission-details-response
- name: CredentialCreationResponse
  property_count: 2
  slug: form3-credential-creation-response
- name: DirectDebitDecisionAdmissionDetailsResponse
  property_count: 2
  slug: form3-direct-debit-decision-admission-details-response
- name: DirectDebitDecisionSubmissionCreationResponse
  property_count: 2
  slug: form3-direct-debit-decision-submission-creation-response
- name: DirectDebitDecisionSubmissionDetailsResponse
  property_count: 2
  slug: form3-direct-debit-decision-submission-details-response
- name: DirectDebitDetailsListResponse
  property_count: 2
  slug: form3-direct-debit-details-list-response
- name: DirectDebitReturnReversalAdmissionDetailsResponse
  property_count: 2
  slug: form3-direct-debit-return-reversal-admission-details-response
- name: DirectDebitReversalSubmissionCreationResponse
  property_count: 2
  slug: form3-direct-debit-reversal-submission-creation-response
- name: DirectDebitReversalSubmissionDetailsResponse
  property_count: 2
  slug: form3-direct-debit-reversal-submission-details-response
- name: FetchQualifiedTransactionResponse
  property_count: 1
  slug: form3-fetch-qualified-transaction-response
- name: ListSchemeFilesResponse
  property_count: 2
  slug: form3-list-scheme-files-response
- name: ListTransactionFilesResponse
  property_count: 2
  slug: form3-list-transaction-files-response
- name: MandateAdmissionDetailsResponse
  property_count: 2
  slug: form3-mandate-admission-details-response
- name: MandateDetailsListResponse
  property_count: 2
  slug: form3-mandate-details-list-response
- name: MandateReturnSubmissionCreationResponse
  property_count: 2
  slug: form3-mandate-return-submission-creation-response
- name: MandateReturnSubmissionDetailsResponse
  property_count: 2
  slug: form3-mandate-return-submission-details-response
- name: MandateSubmissionCreation
  property_count: 1
  slug: form3-mandate-submission-creation
- name: MandateSubmissionDetailsResponse
  property_count: 2
  slug: form3-mandate-submission-details-response
- name: MetricsQueryResponse
  property_count: 5
  slug: form3-metrics-query-response
- name: NameVerificationAdmissionDetailsResponse
  property_count: 1
  slug: form3-name-verification-admission-details-response
- name: NameVerificationCreationResponse
  property_count: 1
  slug: form3-name-verification-creation-response
- name: NameVerificationCreation
  property_count: 1
  slug: form3-name-verification-creation
- name: NameVerificationDetailsListResponse
  property_count: 2
  slug: form3-name-verification-details-list-response
- name: NameVerificationDetailsResponse
  property_count: 1
  slug: form3-name-verification-details-response
- name: OrganisationCreationResponse
  property_count: 2
  slug: form3-organisation-creation-response
- name: OrganisationCreation
  property_count: 1
  slug: form3-organisation-creation
- name: OrganisationDetailsListResponse
  property_count: 2
  slug: form3-organisation-details-list-response
- name: OrganisationDetailsResponse
  property_count: 2
  slug: form3-organisation-details-response
- name: OrganisationUpdate
  property_count: 1
  slug: form3-organisation-update
- name: PaymentAdmissionTaskDetailsResponse
  property_count: 2
  slug: form3-payment-admission-task-details-response
- name: PaymentAdmissionTaskListResponse
  property_count: 2
  slug: form3-payment-admission-task-list-response
- name: PaymentDetailsListResponse
  property_count: 2
  slug: form3-payment-details-list-response
- name: PaymentSubmissionCreationResponse
  property_count: 2
  slug: form3-payment-submission-creation-response
- name: PaymentSubmissionTaskDetailsResponse
  property_count: 2
  slug: form3-payment-submission-task-details-response
- name: PublicKeyCreationResponse
  property_count: 2
  slug: form3-public-key-creation-response
- name: PublicKeyCreation
  property_count: 1
  slug: form3-public-key-creation
- name: PublicKeyResponse
  property_count: 2
  slug: form3-public-key-response
- name: PublicKeysListResponse
  property_count: 2
  slug: form3-public-keys-list-response
- name: QualifiedTransactionsListResponse
  property_count: 2
  slug: form3-qualified-transactions-list-response
- name: QueryAdmissionResponse
  property_count: 2
  slug: form3-query-admission-response
- name: QueryListResponse
  property_count: 2
  slug: form3-query-list-response
- name: QueryResponseAdmissionResponse
  property_count: 2
  slug: form3-query-response-admission-response
- name: QueryResponseResponse
  property_count: 2
  slug: form3-query-response-response
- name: QueryResponseSubmissionResponse
  property_count: 2
  slug: form3-query-response-submission-response
- name: QuerySubmissionResponse
  property_count: 2
  slug: form3-query-submission-response
- name: RecallDecisionAdmissionFetchResponse
  property_count: 2
  slug: form3-recall-decision-admission-fetch-response
- name: RecallDecisionSubmissionCreationResponse
  property_count: 2
  slug: form3-recall-decision-submission-creation-response
- name: RecallDecisionSubmissionFetchResponse
  property_count: 2
  slug: form3-recall-decision-submission-fetch-response
- name: ReportAdmissionDetailsResponse
  property_count: 2
  slug: form3-report-admission-details-response
- name: ReportDetailsListResponse
  property_count: 2
  slug: form3-report-details-list-response
- name: ReportDetailsResponse
  property_count: 2
  slug: form3-report-details-response
- name: ReturnSubmissionTaskDetailsResponse
  property_count: 2
  slug: form3-return-submission-task-details-response
- name: ReturnSubmissionTaskListResponse
  property_count: 2
  slug: form3-return-submission-task-list-response
- name: ReversalAdmissionTaskDetailsResponse
  property_count: 2
  slug: form3-reversal-admission-task-details-response
- name: ReversalAdmissionTaskListResponse
  property_count: 2
  slug: form3-reversal-admission-task-list-response
- name: RoleCreationResponse
  property_count: 2
  slug: form3-role-creation-response
- name: RoleCreation
  property_count: 1
  slug: form3-role-creation
- name: RoleDetailsListResponse
  property_count: 2
  slug: form3-role-details-list-response
- name: RoleDetailsResponse
  property_count: 2
  slug: form3-role-details-response
- name: ScheduleDeletionResponse
  property_count: 1
  slug: form3-schedule-deletion-response
- name: SchemeFileAdmissionCreation
  property_count: 1
  slug: form3-scheme-file-admission-creation
- name: SchemeFileAdmissionResponse
  property_count: 2
  slug: form3-scheme-file-admission-response
- name: SchemeFileResponse
  property_count: 2
  slug: form3-scheme-file-response
- name: SchemeFileSubmissionCreation
  property_count: 1
  slug: form3-scheme-file-submission-creation
- name: SchemeFileSubmissionResponse
  property_count: 2
  slug: form3-scheme-file-submission-response
- name: SchemeMessageAdmissionDetailsResponse
  property_count: 2
  slug: form3-scheme-message-admission-details-response
- name: SchemeMessageDetailsListResponse
  property_count: 2
  slug: form3-scheme-message-details-list-response
- name: SchemeMessageDetailsResponse
  property_count: 2
  slug: form3-scheme-message-details-response
- name: SigningKeysListResponse
  property_count: 1
  slug: form3-signing-keys-list-response
- name: SortCodeDetailsResponse
  property_count: 2
  slug: form3-sort-code-details-response
- name: SubscriptionAmendment
  property_count: 1
  slug: form3-subscription-amendment
- name: SubscriptionCreationResponse
  property_count: 2
  slug: form3-subscription-creation-response
- name: SubscriptionCreation
  property_count: 1
  slug: form3-subscription-creation
- name: SubscriptionDetailsListResponse
  property_count: 2
  slug: form3-subscription-details-list-response
- name: SubscriptionDetailsResponse
  property_count: 2
  slug: form3-subscription-details-response
- name: Token
  property_count: 3
  slug: form3-token
- name: TransactionFileAdmissionResponse
  property_count: 2
  slug: form3-transaction-file-admission-response
- name: TransactionFileResponse
  property_count: 2
  slug: form3-transaction-file-response
- name: TransactionFileSubmissionResponse
  property_count: 2
  slug: form3-transaction-file-submission-response
- name: TransactionFileSubmissionTaskAmendment
  property_count: 1
  slug: form3-transaction-file-submission-task-amendment
- name: TransactionFileSubmissionTaskResponse
  property_count: 2
  slug: form3-transaction-file-submission-task-response
- name: UserCredentialListResponse
  property_count: 2
  slug: form3-user-credential-list-response
- name: UserDetailsListResponse
  property_count: 2
  slug: form3-user-details-list-response
- name: UserRoleListResponse
  property_count: 2
  slug: form3-user-role-list-response
jsonld:
- class_count: 120
  name: Form3 Context
  property_count: 120
  slug: form3-context
layout: provider
modified: '2026-09-16'
name: Form3
nav: Providers
network: true
overview: 'Form3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Account Identification API, Accounts API, ACE API, and 25 more. Tagged areas include Payments, United Kingdom, Payment Processing, Account-to-Account, and Real-Time Payments.


  The Form3 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Form3''s developer surface includes sandbox, authentication, changelog, documentation, API reference, getting-started guide, and 42 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Form3 API Rules
  rule_count: 49
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 14
  slug: form3-rules
scopes:
- name: Form3 Scopes
  scope_count: 0
  slug: form3-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 19.5
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.6
  coverage:
    artifact_dirs: 41
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/form3/form3-2026-07-25T214957.png
security:
- kind: authentication
  name: Form3 Authentication
  slug: form3-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Form3 Domain Security
  slug: form3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Form3 Vulnerability Disclosure
  slug: form3-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Form3 Trust Center
  slug: form3-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 3
skills:
- name: run-a-confirmation-of-payee-check-with-form3
  slug: form3-confirmation-of-payee
  url: https://artifacts.apis.io/form3/skills/form3-confirmation-of-payee.md
- name: receive-form3-event-notifications-webhooks
  slug: form3-event-notifications
  url: https://artifacts.apis.io/form3/skills/form3-event-notifications.md
- name: send-a-payment-with-form3
  slug: form3-send-a-payment
  url: https://artifacts.apis.io/form3/skills/form3-send-a-payment.md
slug: form3
tags:
- Payments
- United Kingdom
- Payment Processing
- Account-to-Account
- Real-Time Payments
- Faster Payments
- Bacs
- SEPA
- Direct Debit
- Confirmation of Payee
- Cross-Border
- Banking as a Service
- Embedded Payments
- Fintech
- Cloud
website: https://www.form3.tech/
---
