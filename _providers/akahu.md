---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 5
  name: Akahu Agentic Access
  operation_count: 88
  slug: akahu-agentic-access
  summary_line: 88 operations · 34 acting · 5 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Accounts API from Akahu — 5 operation(s) for accounts.
  name: Akahu Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List all accounts connected to my app
    question: Which bank accounts have users connected to my app?
  - id: getAccountsById
    intent: Get one connected account
    question: What are the details of a single account my app has access to?
  - id: deleteAccountsByIdPaymentConsentsByConsentId
    intent: Revoke an enduring payment consent
    question: How do I stop a payee from charging an account I connected?
  - id: getAccountsByIdVerificationToken
    intent: Get a verification token for an account
    question: How do I get a verification token so an account can be paid?
  - id: deleteAccountsByIdVerificationToken
    intent: Revoke the verification token for an account
    question: Can I revoke access to a single bank account by its verification token?
  - id: getAccountsByCode
    intent: Get accounts from a one-off code
    question: How do I get the accounts a user shared with my app through a one-off code?
  phrasing_ops: 6
  slug: akahu-accounts-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Applications API from Akahu — 4 operation(s) for applications.
  name: Akahu Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create a credit application
    question: How do I start a new credit application for a customer?
  - id: GetApplication
    intent: Get a credit application
    question: What is the status of a credit application?
  - id: UpdateApplication
    intent: Update a credit application
    question: Can I change the reference on an existing application?
  - id: ArchiveApplication
    intent: Archive a credit application
    question: Can I stop adding data to an application by archiving it?
  - id: UnarchiveApplication
    intent: Restore an archived credit application
    question: Can I restore an application after it has been archived?
  phrasing_ops: 5
  slug: akahu-applications-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Auth API from Akahu — 2 operation(s) for auth.
  name: Akahu Auth API
  phrasing_intents:
  - id: postPar
    intent: Start an enduring authorisation request
    question: How do I get a user's bank data for my app with enduring access?
  - id: postToken
    intent: Exchange an authorisation code for a user access token
    question: How do I turn an authorisation code into a user access token?
  - id: deleteToken
    intent: Revoke a user access token
    question: How do I revoke a user's access to my app?
  phrasing_ops: 3
  slug: akahu-auth-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Authorisations API from Akahu — 1 operation(s) for authorisations.
  name: Akahu Authorisations API
  phrasing_intents:
  - id: deleteAuthorisationsById
    intent: Revoke an authorisation
    question: How do I disconnect my app from a user's bank authorisation?
  phrasing_ops: 1
  slug: akahu-authorisations-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Categories API from Akahu — 2 operation(s) for categories.
  name: Akahu Categories API
  phrasing_intents:
  - id: getCategories
    intent: List all NZFCC categories
    question: What categories can I use to tag transactions?
  - id: getCategoriesById
    intent: Get one NZFCC category
    question: What does a single category contain?
  phrasing_ops: 2
  slug: akahu-categories-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Connections API from Akahu — 3 operation(s) for connections.
  name: Akahu Connections API
  phrasing_intents:
  - id: getConnections
    intent: List financial institutions I can connect to
    question: Which banks can my app connect to for data access?
  - id: getConnectionsById
    intent: Get one financial institution connection
    question: What details are stored for a single connection?
  - id: GetConnections
    intent: List one-off payment connections
    question: Which connections are available for one-off payments?
  phrasing_ops: 3
  slug: akahu-connections-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Data Refresh API from Akahu — 2 operation(s) for data refresh.
  name: Akahu Data Refresh API
  phrasing_intents:
  - id: postRefresh
    intent: Refresh all connected accounts' data
    question: How do I force Akahu to pull fresh balances and transactions for every account my app has access to?
  - id: postRefreshById
    intent: Refresh one account or connection
    question: How do I refresh just one specific account instead of all of them?
  phrasing_ops: 2
  slug: akahu-data-refresh-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Datafiles API from Akahu — 3 operation(s) for datafiles.
  name: Akahu Datafiles API
  phrasing_intents:
  - id: CreateDatafile
    intent: Create a pending datafile for an application
    question: How do I create a datafile record so I can upload a file?
  - id: ListDatafiles
    intent: List datafiles for an application
    question: Which datafiles have been uploaded for an application?
  - id: GetDatafile
    intent: Get details of a datafile
    question: What are the details of a specific datafile?
  - id: DeleteDatafile
    intent: Delete a datafile
    question: Can I delete a datafile I no longer need?
  - id: DownloadDatafile
    intent: Download a datafile's contents
    question: How do I download the actual file behind a datafile?
  phrasing_ops: 5
  slug: akahu-datafiles-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Documents API from Akahu — 3 operation(s) for documents.
  name: Akahu Documents API
  phrasing_intents:
  - id: CreateDocument
    intent: Create a pending document record
    question: How do I add a new supporting document to an application?
  - id: ListDocuments
    intent: List documents attached to an application
    question: What documents have been uploaded for an application?
  - id: GetDocument
    intent: Get a document's details
    question: What state is a document in, and when does it expire?
  - id: DeleteDocument
    intent: Delete a document
    question: How do I remove a document from an application?
  - id: DownloadDocument
    intent: Download a document
    question: How do I download a document attached to an application?
  phrasing_ops: 5
  slug: akahu-documents-api
- baseURL: https://api.genie.akahu.io/v1
  baseurl_source: declared
  description: The Feedback API from Akahu — 1 operation(s) for feedback.
  name: Akahu Feedback API
  phrasing_intents:
  - id: postFeedback
    intent: Submit feedback on transaction enrichment
    question: How do I correct a merchant or category Genie guessed wrong?
  phrasing_ops: 1
  slug: akahu-feedback-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Identity API from Akahu — 6 operation(s) for identity.
  name: Akahu Identity API
  phrasing_intents:
  - id: getIdentityById
    intent: Get a one-off identity result
    question: How do I get the identity data from an authorization code after a user finishes the one-off identity flow?
  - id: postIdentityByIdVerifyName
    intent: Verify a name from a one-off identity result
    question: How do I check that the name on file matches the one returned from a one-off identity result?
  - id: getParties
    intent: List parties who connected accounts
    question: Which parties have authorised financial account connections with my app?
  - id: postVerifyName
    intent: Verify a name across all connected accounts
    question: Can I verify a user's name against every account they have connected to my app?
  - id: postVerifyNameById
    intent: Verify a name against one account
    question: Can I verify a user's name against just one specific account?
  - id: postIdentityByCodeVerifyName
    intent: Verify a name from a one-off identity code
    question: How do I verify a user's name using the one-off authorization code?
  phrasing_ops: 6
  slug: akahu-identity-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Me API from Akahu — 1 operation(s) for me.
  name: Akahu Me API
  phrasing_intents:
  - id: getMe
    intent: Get the current user's profile
    question: Who is the user whose data my app is connected to?
  phrasing_ops: 1
  slug: akahu-me-api
- baseURL: https://api.genie.akahu.io/v1
  baseurl_source: declared
  description: The Merchants API from Akahu — 1 operation(s) for merchants.
  name: Akahu Merchants API
  phrasing_intents:
  - id: GenieGetMerchant
    intent: Look up a merchant's details
    question: How do I get the name and category of a merchant from a transaction?
  phrasing_ops: 1
  slug: akahu-merchants-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Orgs API from Akahu — 1 operation(s) for orgs.
  name: Akahu Orgs API
  phrasing_intents:
  - id: GetCurrentOrg
    intent: Get the current org
    question: Which Akahu Apply org does my API key belong to?
  phrasing_ops: 1
  slug: akahu-orgs-api
- baseURL: https://api.genie.akahu.io/v1
  baseurl_source: declared
  description: The Outlets API from Akahu — 1 operation(s) for outlets.
  name: Akahu Outlets API
  phrasing_intents:
  - id: GenieGetOutlet
    intent: Look up a merchant outlet
    question: How do I get the details of a merchant outlet?
  phrasing_ops: 1
  slug: akahu-outlets-api
- baseURL: https://api.oneoff.akahu.io/v1
  baseurl_source: declared
  description: The Parties API from Akahu — 1 operation(s) for parties.
  name: Akahu Parties API
  phrasing_intents:
  - id: getPartiesByCode
    intent: Look up a party by one-off code
    question: How do I get the identity data of the party behind an authorization code?
  phrasing_ops: 1
  slug: akahu-parties-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Payments API from Akahu — 6 operation(s) for payments.
  name: Akahu Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments made on behalf of the user
    question: Which payments has my app initiated for the user in the last 30 days?
  - id: postPayments
    intent: Pay another bank account from the user's account
    question: How do I pay another New Zealand bank account from the user's connected account?
  - id: postPaymentsIrd
    intent: Pay the Inland Revenue Department
    question: How do I pay tax to Inland Revenue from the user's account?
  - id: getPaymentsById
    intent: Get a payment my app initiated
    question: What's the status of a payment my app started for the user?
  - id: CreateOneOffPayment
    intent: Pay a one-off amount from a user's bank account
    question: How do I pay money from my user's New Zealand bank account?
  - id: GetOneOffPayment
    intent: Get a one-off payment
    question: Has the user completed authorisation of a one-off payment?
  - id: CancelOneOffPayment
    intent: Cancel a pending one-off payment
    question: Can I cancel a one-off payment before the user authorises it?
  phrasing_ops: 7
  slug: akahu-payments-api
- baseURL: https://api.oneoff.akahu.io/v1
  baseurl_source: declared
  description: The PDFs API from Akahu — 2 operation(s) for pdfs.
  name: Akahu PDFs API
  phrasing_intents:
  - id: getPdfsExportsByCode
    intent: List PDF transaction exports for a share
    question: Which PDF transaction exports are available for a user share?
  - id: getPdfsStatementsByCode
    intent: List PDF statements for a share
    question: Which PDF statements are available for a user share?
  phrasing_ops: 2
  slug: akahu-pdfs-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Referrals API from Akahu — 5 operation(s) for referrals.
  name: Akahu Referrals API
  phrasing_intents:
  - id: CreateReferral
    intent: Create a referral code for an application
    question: How do I generate a referral code so others can apply with my data?
  - id: ListReferrals
    intent: List referrals from an application
    question: Which referral codes have been created from my application?
  - id: GetReferral
    intent: Get a referral's code and expiry
    question: What is the redemption code and expiry of a referral?
  - id: RevokeReferral
    intent: Revoke a referral code
    question: Can I stop a referral code from being redeemed?
  - id: CreateReferralRedemption
    intent: Redeem a referral code into a new application
    question: How do I turn a referral code into a new application?
  - id: GetReferralRedemption
    intent: Check a referral redemption's status
    question: Has my referral redemption finished processing?
  phrasing_ops: 6
  slug: akahu-referrals-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Reports API from Akahu — 8 operation(s) for reports.
  name: Akahu Reports API
  phrasing_intents:
  - id: CreateReport
    intent: Generate an aggregate report for an application
    question: How do I get an enriched summary of all documents in an application?
  - id: GetReport
    intent: Check an application report's status
    question: Has my application report finished processing?
  - id: GetReportAccounts
    intent: List accounts in an application report
    question: Which accounts are included in an application report?
  - id: GetReportDataSources
    intent: List data sources in an application report
    question: Which financial statements back an application report?
  - id: GetReportHtmlDownload
    intent: Download an application report as HTML
    question: Can I download an application report as an HTML document?
  - id: GetReportInsights
    intent: List insights in an application report
    question: What insights does an application report contain?
  - id: GetReportJsonDownload
    intent: Download all application report data as JSON
    question: Can I download every data point from an application report in one JSON file?
  - id: GetReportTransactions
    intent: List transactions in an application report
    question: Which transactions are in an application report?
  phrasing_ops: 8
  slug: akahu-reports-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Resources API from Akahu — 1 operation(s) for resources.
  name: Akahu Resources API
  phrasing_intents:
  - id: ListResources
    intent: List data resources for an application
    question: Which data sources feed an application's financial report?
  phrasing_ops: 1
  slug: akahu-resources-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Sharing Requests API from Akahu — 2 operation(s) for sharing requests.
  name: Akahu Sharing Requests API
  phrasing_intents:
  - id: CreateSharingRequest
    intent: Create a sharing request for an applicant
    question: How do I ask an applicant for bank data for a credit application?
  - id: GetSharingRequest
    intent: Get a sharing request
    question: What is the status of a sharing request I created?
  phrasing_ops: 2
  slug: akahu-sharing-requests-api
- baseURL: https://api.oneoff.akahu.io/v1
  baseurl_source: declared
  description: The Status API from Akahu — 1 operation(s) for status.
  name: Akahu Status API
  phrasing_intents:
  - id: getStatusByCode
    intent: Check a one-off data retrieval status
    question: Has my one-off data retrieval finished processing?
  phrasing_ops: 1
  slug: akahu-status-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Support API from Akahu — 1 operation(s) for support.
  name: Akahu Support API
  phrasing_intents:
  - id: postSupportByTransactionId
    intent: Report a duplicate transaction or enrichment error
    question: How do I tell Akahu two transactions are actually the same?
  phrasing_ops: 1
  slug: akahu-support-api
- baseURL: https://api.genie.akahu.io/v1
  baseurl_source: declared
  description: The Transaction Enrichment API from Akahu — 1 operation(s) for transaction enrichment.
  name: Akahu Transaction Enrichment API
  phrasing_intents:
  - id: GenieSearch
    intent: Enrich a batch of transactions
    question: Can I enrich a batch of raw transactions with merchant and category details?
  phrasing_ops: 1
  slug: akahu-transaction-enrichment-api
- baseURL: https://api.akahu.io/v1
  baseurl_source: declared
  description: The Transactions API from Akahu — 7 operation(s) for transactions.
  name: Akahu Transactions API
  phrasing_intents:
  - id: getAccountsByIdTransactions
    intent: List settled transactions for an account
    question: How do I pull settled transactions for one connected bank account?
  - id: getAccountsByIdTransactionsPending
    intent: List pending transactions for an account
    question: What's in progress on a user's bank account right now?
  - id: getTransactions
    intent: List settled transactions across all accounts
    question: How do I get all settled transactions across every connected account?
  - id: postTransactionsIds
    intent: Fetch transactions by ID
    question: How do I get full transaction records from a list of transaction IDs?
  - id: getTransactionsPending
    intent: List pending transactions across all accounts
    question: Which transactions are still pending across all the accounts a user has connected to my app?
  - id: getTransactionsById
    intent: Get a single transaction
    question: How do I look up one transaction by its ID?
  - id: getTransactionsByCode
    intent: List transactions from a one-off authorization
    question: How do I get transactions after a user shares an account with my app through a one-off code?
  phrasing_ops: 7
  slug: akahu-transactions-api
- baseURL: https://api.apply.akahu.nz
  baseurl_source: declared
  description: The Webhooks API from Akahu — 5 operation(s) for webhooks.
  name: Akahu Webhooks API
  phrasing_intents:
  - id: getKeysById
    intent: Get a webhook signing key
    question: How do I get the public key Akahu uses to sign webhooks?
  - id: getWebhookEvents
    intent: List webhook events
    question: Which webhook events has Akahu sent to my app recently?
  - id: getWebhooks
    intent: List my active webhook subscriptions
    question: Which webhook subscriptions has my app created for a user?
  - id: postWebhooks
    intent: Subscribe to webhook events
    question: How do I start receiving webhook events for a user?
  - id: deleteWebhooksById
    intent: Unsubscribe from a webhook
    question: How do I stop receiving webhook events for a user?
  - id: GetWebhookSigningKey
    intent: Get a one-off payment webhook signing key
    question: How do I verify a one-off payment webhook signature?
  phrasing_ops: 6
  slug: akahu-webhooks-api
artifact_total: 96
asyncapis:
- description: ''
  name: Akahu Webhooks
  slug: akahu-webhooks
common:
- group: other
  href: https://artifacts.apis.io/akahu/capabilities/akahu-capability-edges.yml
  title: Akahu Business Capability Map
  type: CapabilityMap
  url: capabilities/akahu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/akahu/agentic-access/akahu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akahu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/akahu/plans/akahu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akahu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/akahu/rules/akahu-rules.yml
  title: ''
  type: Spectral
  url: rules/akahu-rules.yml
- group: design
  href: https://artifacts.apis.io/akahu/json-ld/akahu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akahu-context.jsonld
- group: design
  href: https://artifacts.apis.io/akahu/vocabulary/akahu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akahu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/akahu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/akahu/asyncapi/akahu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/akahu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/akahu/data-model/akahu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akahu-data-model.yml
- group: design
  href: https://artifacts.apis.io/akahu/errors/akahu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akahu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akahu/conformance/akahu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akahu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/akahu/llms/akahu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akahu-llms.txt
- group: agent
  href: https://artifacts.apis.io/akahu/well-known/akahu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akahu-well-known.yml
- group: other
  href: https://artifacts.apis.io/akahu/hosts/akahu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akahu-hosts.yml
- group: other
  href: https://artifacts.apis.io/akahu/vendors/akahu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akahu-vendors.yml
- group: build
  href: https://artifacts.apis.io/akahu/packages/akahu-packages.yml
  title: ''
  type: SDKs
  url: packages/akahu-packages.yml
- group: build
  href: https://artifacts.apis.io/akahu/packages/akahu-packages.yml
  title: ''
  type: Packages
  url: packages/akahu-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akahu.nz/pricing
- group: auth
  href: https://artifacts.apis.io/akahu/authentication/akahu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akahu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/akahu/security/akahu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akahu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akahu.nz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.akahu.nz
- group: docs
  title: ''
  type: Documentation
  url: https://developers.akahu.nz/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.akahu.nz/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.akahu.nz/contact
- group: company
  title: ''
  type: Blog
  url: https://www.akahu.nz/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akahu.nz/developer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akahu.nz/end-user-terms
- group: commercial
  href: https://artifacts.apis.io/akahu/terms/akahu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akahu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akahu/privacy/akahu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akahu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akahu/eligibility/akahu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akahu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/akahu/ai-preferences/akahu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/akahu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/akahu/data-license/akahu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/akahu-data-license.yml
created: '2026-10-26'
description: Akahu provides open banking and open finance infrastructure for New Zealand. It enables individuals and businesses to securely connect their financial accounts to trusted third‑party applications, offering APIs for account aggregation, payments, and data sharing while complying with local regulations and promoting financial innovation.
finops:
- has_sources: true
  method: derived
  name: Akahu Finops
  primary_unit: ''
  service_category: ''
  slug: akahu-finops
  template: true
image: https://cdn.prod.website-files.com/616d285d91f128e5ad44b5c2/642c92022d3d0366d87233ae_Open%20Graph%20with%20new%20colours%20-%20general.png
json_schemas:
- name: AccessRequest
  property_count: 0
  slug: akahu-access-request
- name: Account_2
  property_count: 8
  slug: akahu-account-2
- name: Account
  property_count: 14
  slug: akahu-account
- name: AppTokenId
  property_count: 0
  slug: akahu-app-token-id
- name: ApplicationCreateParams
  property_count: 2
  slug: akahu-application-create-params
- name: Application
  property_count: 8
  slug: akahu-application
- name: ApplicationUpdateParams
  property_count: 2
  slug: akahu-application-update-params
- name: AuthorisationRequestSuccessResponse
  property_count: 4
  slug: akahu-authorisation-request-success-response
- name: Category
  property_count: 3
  slug: akahu-category
- name: Connection
  property_count: 8
  slug: akahu-connection
- name: CreateReferralParams
  property_count: 1
  slug: akahu-create-referral-params
- name: CreateReferralRedemptionParams
  property_count: 3
  slug: akahu-create-referral-redemption-params
- name: CreateSharingRequestParams
  property_count: 8
  slug: akahu-create-sharing-request-params
- name: DatafileId
  property_count: 0
  slug: akahu-datafile-id
- name: Datafile
  property_count: 10
  slug: akahu-datafile
- name: DocumentId
  property_count: 0
  slug: akahu-document-id
- name: Document
  property_count: 11
  slug: akahu-document
- name: EnduringLoginHint
  property_count: 0
  slug: akahu-enduring-login-hint
- name: GenieCategory
  property_count: 3
  slug: akahu-genie-category
- name: GenieFeedback
  property_count: 7
  slug: akahu-genie-feedback
- name: GenieMerchant
  property_count: 9
  slug: akahu-genie-merchant
- name: GenieOutlet
  property_count: 8
  slug: akahu-genie-outlet
- name: GenieSearchRequest
  property_count: 0
  slug: akahu-genie-search-request
- name: GenieSearchResponse
  property_count: 2
  slug: akahu-genie-search-response
- name: Me
  property_count: 3
  slug: akahu-me
- name: OAuthRedirectMode
  property_count: 0
  slug: akahu-oauth-redirect-mode
- name: OneOffIdentity
  property_count: 6
  slug: akahu-one-off-identity
- name: OneOffPaymentConnectionsResponse
  property_count: 2
  slug: akahu-one-off-payment-connections-response
- name: OneOffPaymentRequestResponse
  property_count: 3
  slug: akahu-one-off-payment-request-response
- name: OneOffPaymentRequest
  property_count: 7
  slug: akahu-one-off-payment-request
- name: OneOffPayment
  property_count: 14
  slug: akahu-one-off-payment
- name: OneOffVerifyNameResult
  property_count: 0
  slug: akahu-one-off-verify-name-result
- name: Org
  property_count: 5
  slug: akahu-org
- name: Party
  property_count: 11
  slug: akahu-party
- name: Payment
  property_count: 13
  slug: akahu-payment
- name: PdfExport
  property_count: 6
  slug: akahu-pdf-export
- name: PdfStatement
  property_count: 6
  slug: akahu-pdf-statement
- name: PendingTransaction
  property_count: 9
  slug: akahu-pending-transaction
- name: ReferralRedemption
  property_count: 0
  slug: akahu-referral-redemption
- name: Referral
  property_count: 9
  slug: akahu-referral
- name: ReportAccount
  property_count: 9
  slug: akahu-report-account
- name: ReportDataSource
  property_count: 6
  slug: akahu-report-data-source
- name: ReportInsight
  property_count: 0
  slug: akahu-report-insight
- name: Report
  property_count: 10
  slug: akahu-report
- name: ReportTransaction
  property_count: 16
  slug: akahu-report-transaction
- name: Resource
  property_count: 0
  slug: akahu-resource
- name: SharingRequest
  property_count: 5
  slug: akahu-sharing-request
- name: Status
  property_count: 8
  slug: akahu-status
- name: Token
  property_count: 4
  slug: akahu-token
- name: Transaction_2
  property_count: 10
  slug: akahu-transaction-2
- name: Transaction
  property_count: 17
  slug: akahu-transaction
- name: VerifyNameData
  property_count: 4
  slug: akahu-verify-name-data
- name: VerifyNameResult
  property_count: 0
  slug: akahu-verify-name-result
- name: WebhookEvent
  property_count: 7
  slug: akahu-webhook-event
- name: Webhook
  property_count: 6
  slug: akahu-webhook
jsonld:
- class_count: 120
  name: Akahu Context
  property_count: 52
  slug: akahu-context
layout: provider
modified: '2026-10-26'
name: Akahu
nav: Providers
network: true
overview: 'Akahu publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Accounts API, Applications API, Auth API, and 24 more. Tagged areas include Company, Finance, Open Banking, and New Zealand.


  The Akahu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Akahu''s developer surface includes pricing, authentication, documentation, getting-started guide, support, engineering blog, and 27 more developer resources.'
plans:
- name: Akahu Plans Pricing
  plan_count: 1
  slug: akahu-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Akahu Rate Limits
  slug: akahu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Akahu API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: akahu-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 20.4
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.22
  coverage:
    artifact_dirs: 40
    catalog_earned: 76.8
    catalog_earned_first_party: 16.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 42.4
    discoverability: 80.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akahu/akahu-2026-11-03T120554.png
security:
- kind: authentication
  name: Akahu Authentication
  slug: akahu-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Akahu Domain Security
  slug: akahu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: akahu-create-and-retrieve-application
  slug: akahu-create-and-retrieve-application
  url: https://artifacts.apis.io/akahu/skills/akahu-create-and-retrieve-application.md
- name: akahu-get-account-transactions
  slug: akahu-get-account-transactions
  url: https://artifacts.apis.io/akahu/skills/akahu-get-account-transactions.md
- name: akahu-payments-make-and-retrieve
  slug: akahu-payments-make-and-retrieve
  url: https://artifacts.apis.io/akahu/skills/akahu-payments-make-and-retrieve.md
- name: akahu-sharing-requests-create-and-retrieve
  slug: akahu-sharing-requests-create-and-retrieve
  url: https://artifacts.apis.io/akahu/skills/akahu-sharing-requests-create-and-retrieve.md
- name: akahu-verify-name
  slug: akahu-verify-name
  url: https://artifacts.apis.io/akahu/skills/akahu-verify-name.md
slug: akahu
tags:
- Company
- Finance
- Open Banking
- New Zealand
website: https://www.akahu.nz/
---
