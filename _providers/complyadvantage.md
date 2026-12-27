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
  - scopes
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 1
  name: ComplyAdvantage Agentic Access
  operation_count: 184
  slug: complyadvantage-agentic-access
  summary_line: 184 operations · 93 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Comments, tags, assignment, and match status workflow on searches.
  name: ComplyAdvantage Case Management API
  phrasing_intents:
  - id: updateSearch
    intent: Update a search's match status and risk level
    question: How do I mark a potential match as a true positive?
  - id: updateSearchEntities
    intent: Update matched entities within a search
    question: How do I suppress a recurring false positive entity in a search?
  - id: createSearchComment
    intent: Add a comment to a search
    question: How do I add an analyst comment to a search?
  - id: listSearchComments
    intent: List comments on a search
    question: What comments have been added to a search?
  - id: detachSearchTag
    intent: Remove a tag from a search
    question: How do I remove a tag from a search?
  phrasing_ops: 5
  slug: complyadvantage-case-management-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Ongoing monitoring of searches, change differences, and acknowledgement.
  name: ComplyAdvantage Monitored Searches API
  phrasing_intents:
  - id: getMonitoredSearch
    intent: Get a monitored search's monitoring state
    question: Is a particular search currently being monitored?
  - id: updateMonitoredSearch
    intent: Start or stop monitoring a search
    question: How do I turn monitoring on or off for a search?
  - id: updateSearchProfile
    intent: Change the search profile a monitored search uses
    question: Can I switch which search profile a monitored search runs against?
  - id: getMonitoredSearchDifferences
    intent: See what changed on a monitored search
    question: What new, updated or removed matches does a monitored search have since my last ack?
  - id: acknowledgeMonitoredSearchChanges
    intent: Acknowledge pending changes on a monitored search
    question: How do I acknowledge pending changes on a monitored search?
  phrasing_ops: 5
  slug: complyadvantage-monitored-searches-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Create and manage AML screening searches against sanctions, PEP, warning, and adverse media data.
  name: ComplyAdvantage Searches API
  phrasing_intents:
  - id: createSearch
    intent: Screen a person or company against sanctions
    question: How do I screen a company name against sanctions and PEP lists?
  - id: listSearches
    intent: List previous screening searches
    question: Which sanctions searches have I run before?
  - id: getSearch
    intent: Get a screening search overview
    question: What is the overview of a screening search?
  - id: updateSearch
    intent: Set match status and risk on a search
    question: How do I mark a screening search as a true positive?
  - id: deleteSearch
    intent: Delete a screening search
    question: How do I delete a screening search from my account?
  - id: getSearchDetails
    intent: Get full results of a screening search
    question: What hits did a screening search find, with sources and media?
  - id: getSearchEntities
    intent: Get matching entities from a search
    question: Which entities matched a screening search from a particular data provider?
  - id: getSearchCertificate
    intent: Download a screening search certificate
    question: How do I get a PDF certificate for a screening search?
  phrasing_ops: 10
  slug: complyadvantage-searches-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Users on your ComplyAdvantage account.
  name: ComplyAdvantage Users API
  phrasing_intents:
  - id: listUsers
    intent: List users on my account
    question: Which users are on my ComplyAdvantage account?
  - id: identity_v2_users_createUser
    intent: Create a user
    question: How do I add a new person to my account?
  - id: identity_v2_users_me_getMyUser
    intent: Get my own user details
    question: What are my own user details?
  - id: identity_v2_users_me_patchMyUser
    intent: Update my own user profile
    question: Can I change my own locale or cookie consent?
  - id: identity_v2_users_me_accounts_getMyAccounts
    intent: List accounts my user can access
    question: Which accounts can I access?
  - id: identity_v2_users_me_permissions_getMyPermissions
    intent: List my own permissions
    question: What permissions do I have as a user?
  - id: identity_v2_users_roles_bulk_bulkUpdateUserAccountRoles
    intent: Bulk assign roles to users
    question: Can I assign the same roles to many users at once?
  - id: identity_v2_users_user_identifier_getSpecificUser
    intent: Get a user's details
    question: How do I look up one user's details?
  phrasing_ops: 11
  slug: complyadvantage-users-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Accounts API from ComplyAdvantage — 2 operation(s) for accounts.
  name: ComplyAdvantage Accounts API
  phrasing_intents:
  - id: identity_v2_accounts_me_getMyAccount
    intent: Get my account details
    question: What details are stored for the account I'm logged in as?
  - id: identity_v2_accounts_me_updateUserAccountMetadata
    intent: Switch the account I'm logged in as
    question: How do I switch to a different account on my user?
  - id: identity_v2_accounts_me_users_getMyAccountsUsers
    intent: List users in my account
    question: Who are the users in my account?
  phrasing_ops: 3
  slug: complyadvantage-accounts-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Alerts & Risks API from ComplyAdvantage — 8 operation(s) for alerts & risks.
  name: ComplyAdvantage Alerts & Risks API
  phrasing_intents:
  - id: alertServiceGetAlertMutes
    intent: List alert mutes for a customer
    question: Which alerts have been muted for a specific customer?
  - id: alertServiceCreateAlertMute
    intent: Mute future alerts about a risk
    question: How do I stop future alerts about a particular risk?
  - id: alertServiceDeleteAlertMute
    intent: Unmute a muted alert
    question: How do I turn alerts back on for a risk I muted?
  - id: alertServiceGetRisks
    intent: List risks within an alert
    question: What risks triggered a given alert?
  - id: alertServiceChangeRiskStatus
    intent: Update a risk's status
    question: How do I mark a risk as reviewed or dismissed?
  - id: alertServiceTransitionAlertState
    intent: Move an alert to a new state
    question: How do I close or reopen an alert?
  - id: entityScreeningGetRiskNotes
    intent: List notes on a screening risk
    question: What notes have been added to a screening risk?
  - id: entityScreeningCreateNote
    intent: Add a note to a screening risk
    question: How do I annotate a screening risk with a note?
  phrasing_ops: 11
  slug: complyadvantage-alerts-risks-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Audit API from ComplyAdvantage — 6 operation(s) for audit.
  name: ComplyAdvantage Audit API
  phrasing_intents:
  - id: auditGetMyAccountAuditTrailV2
    intent: Get my account's audit trail
    question: Who changed settings in my account and when?
  - id: auditGetCaseAuditTrailV2
    intent: Get a case's audit trail
    question: What happened to a specific case?
  - id: auditGetCustomerAuditTrailV2
    intent: Get a customer's audit trail
    question: Who looked at or changed a customer record?
  - id: auditGetRoleAuditTrailV2
    intent: Get a role's audit trail
    question: Who created or changed a role?
  - id: auditGetTransactionAuditTrailV2
    intent: Get a transaction's audit trail
    question: What happened to a specific transaction?
  - id: auditGetUserAuditTrailV2
    intent: Get a user's audit trail
    question: Who changed a user's profile or permissions?
  phrasing_ops: 6
  slug: complyadvantage-audit-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Authentication API from ComplyAdvantage — 2 operation(s) for authentication.
  name: ComplyAdvantage Authentication API
  phrasing_intents:
  - id: createToken
    intent: Get an access token with username and password (deprecated)
    question: How do I get an access token using my username and password for the older v2 token endpoint?
  - id: createTokenV3
    intent: Get an access token with API credentials
    question: How do I generate an access token using my API access key and secret?
  phrasing_ops: 2
  slug: complyadvantage-authentication-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Batch Processing API from ComplyAdvantage — 3 operation(s) for batch processing.
  name: ComplyAdvantage Batch Processing API
  phrasing_intents:
  - id: bulkUploaderGetAllV2BatchProcessing
    intent: List batch upload processes
    question: Which batch processes have I initiated for a given workflow type?
  - id: bulkUploaderPostV2BatchProcessing
    intent: Upload a file for batch processing
    question: How do I bulk upload a file for screening customers or transactions?
  - id: bulkUploaderDeleteV2BatchProcessing
    intent: Delete a failed batch upload
    question: Can I delete a batch file that failed validation?
  - id: bulkUploaderGetV2BatchProcessing
    intent: Check a batch process
    question: Has my batch upload finished processing?
  - id: bulkUploaderDownloadReportV2BatchProcessing
    intent: Download a batch processing report
    question: Where do I get a CSV report of customers that failed batch processing?
  phrasing_ops: 5
  slug: complyadvantage-batch-processing-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Case Workflows API from ComplyAdvantage — 3 operation(s) for case workflows.
  name: ComplyAdvantage Case Workflows API
  phrasing_intents:
  - id: casesService/v2/cases/workflows.get
    intent: List case workflows
    question: Which workflows can I use to group alerts into cases?
  - id: casesService/v2/cases/workflows/workflow_identifier.get
    intent: Get a case workflow
    question: What stages and settings does a specific workflow have?
  - id: casesService/v2/cases/workflows/workflow_identifier.put
    intent: Update a case workflow
    question: Can I rename the stages in a workflow?
  - id: casesService/v2/cases/workflows/workflow_identifier/versions/version.get
    intent: Get a version of a case workflow
    question: Can I see an earlier version of a workflow?
  phrasing_ops: 4
  slug: complyadvantage-case-workflows-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Cases API from ComplyAdvantage — 12 operation(s) for cases.
  name: ComplyAdvantage Cases API
  phrasing_intents:
  - id: casesService/v2/cases.get
    intent: List screening cases
    question: Which customer screening cases are open or in progress?
  - id: casesService/v2/cases/assign/bulk.post
    intent: Assign several cases at once
    question: Can I reassign a batch of cases to a different analyst?
  - id: casesService/v2/cases/notes/bulk.post
    intent: Add a note to many cases
    question: Can I leave the same note on a large batch of cases?
  - id: casesService/v2/cases/states.get
    intent: List case states
    question: What states can a case be in?
  - id: casesService/v2/cases/transition/bulk.post
    intent: Move many cases to a state
    question: Can I advance a batch of cases to a new stage?
  - id: casesService/v2/cases/case_identifier.get
    intent: Get a screening case
    question: What is the current state of one customer screening case?
  - id: casesService/v2/cases/case_identifier/alerts.get
    intent: List the alerts in a case
    question: Which alerts triggered a particular screening case?
  - id: casesService/v2/cases/case_identifier/alerts/alert_identifier/notes.get
    intent: List notes on an alert
    question: What notes have been left on a specific alert in a case?
  phrasing_ops: 14
  slug: complyadvantage-cases-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Clients API from ComplyAdvantage — 3 operation(s) for clients.
  name: ComplyAdvantage Clients API
  phrasing_intents:
  - id: identity_v2_clients_me_getMyClient
    intent: Get my client details
    question: What are the details of the client I am signed in as?
  - id: identity_v2_clients_me_accounts_getMyClientsAccounts
    intent: List accounts in my client
    question: Which accounts belong to my client?
  - id: identity_v2_clients_me_users_getClientUsers
    intent: List users in my client
    question: Who are the users in my client?
  phrasing_ops: 3
  slug: complyadvantage-clients-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Custom Fields API from ComplyAdvantage — 2 operation(s) for custom fields.
  name: ComplyAdvantage Custom Fields API
  phrasing_intents:
  - id: customerGetCustomFields
    intent: List custom fields on customers
    question: What custom fields are available on customer records?
  - id: customerCreateCustomField
    intent: Add a custom field to customers
    question: How do I add a custom field to customer records?
  - id: customerUpdateCustomerCustomField
    intent: Rename a customer custom field
    question: How do I rename a custom field on customer records?
  phrasing_ops: 3
  slug: complyadvantage-custom-fields-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Custom Lists API from ComplyAdvantage — 6 operation(s) for custom lists.
  name: ComplyAdvantage Custom Lists API
  phrasing_intents:
  - id: customListAPIAllCustomLists
    intent: List custom lists
    question: What custom lists do I have for screening?
  - id: customListAPINewCustomList
    intent: Create a custom list
    question: How do I create a custom list for screening?
  - id: customListAPINewEntityAddedToList
    intent: Add a person or company to a custom list
    question: How do I add a specific person or company to a custom list for screening?
  - id: customListAPINewEntityAddedOrUpdatedToList
    intent: Add or update an entity on a list
    question: How do I add a company to a custom list?
  - id: customListAPIEntityArchivedFromList
    intent: Archive an entity from a list
    question: How do I remove an entity from a custom list?
  - id: customListAPIFetchLatestEntityById
    intent: Get an entity from a list
    question: What company or person is on a custom list?
  - id: customListAPIAddRiskWordToList
    intent: Add a risk word to a custom list
    question: How do I add a single risk word to a custom list of type RISK_WORD?
  - id: customListAPIAddOrUpdateRiskWordInList
    intent: Add or update a risk word
    question: How do I add a risk word to a custom list?
  phrasing_ops: 12
  slug: complyadvantage-custom-lists-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Customers API from ComplyAdvantage — 13 operation(s) for customers.
  name: ComplyAdvantage Customers API
  phrasing_intents:
  - id: customerGetCustomersList
    intent: List customers
    question: Which customers are flagged as high risk?
  - id: customerGetAcquisitionSources
    intent: List customer acquisition sources
    question: What acquisition sources are available for filtering customers?
  - id: customerGetCustomerV2WithExternalIdentifier
    intent: Redirect a customer lookup by external ID
    question: How do I look up a customer using the external identifier I set?
  - id: customerGetCustomerV2
    intent: Get a customer's full profile
    question: What full details were submitted for a customer?
  - id: casesService/v2/customers/customer_identifier/cases.get
    intent: List a customer's adverse media cases
    question: What adverse media cases have been opened against a customer?
  - id: customerGetMonitoringConfig
    intent: Get a customer's monitoring status
    question: Is a customer currently being monitored for risk?
  - id: customerUpdateCustomerMonitorConfiguration
    intent: Turn monitoring on or off for a customer
    question: Can I stop monitoring a customer?
  - id: customerGetCustomerNotes
    intent: List notes on a customer
    question: What notes have been added to a customer?
  phrasing_ops: 16
  slug: complyadvantage-customers-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Email Configurations API from ComplyAdvantage — 3 operation(s) for email configurations.
  name: ComplyAdvantage Email Configurations API
  phrasing_intents:
  - id: notificationGetEmailConfigurations
    intent: List email notification configurations
    question: Which email notifications are configured for my account?
  - id: notificationCreateEmailConfiguration
    intent: Create an email notification configuration
    question: How do I get a case assigned email sent to a user?
  - id: notificationTestEmailConfiguration
    intent: Send a test email
    question: Can I send a test email to check my email configuration?
  - id: notificationDeleteEmailConfiguration
    intent: Delete an email notification configuration
    question: How do I remove an email notification configuration?
  - id: notificationPatchEmailConfiguration
    intent: Update an email notification configuration
    question: Can I change who gets a case assigned email?
  phrasing_ops: 5
  slug: complyadvantage-email-configurations-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Enrichment API from ComplyAdvantage — 10 operation(s) for enrichment.
  name: ComplyAdvantage Enrichment API
  phrasing_intents:
  - id: meshEnrichmentServiceListLookupLists
    intent: List lookup lists
    question: Which lookup lists do I have in Mesh Enrichment?
  - id: meshEnrichmentServiceCreateLookupList
    intent: Create a lookup list with a schema
    question: How do I create a lookup list for enriching transactions?
  - id: meshEnrichmentServiceGetLookupList
    intent: Get a lookup list by identifier
    question: What is the latest version of a lookup list?
  - id: meshEnrichmentServiceUpdateLookupList
    intent: Rename a lookup list
    question: Can I rename an existing lookup list?
  - id: meshEnrichmentServiceDeleteLookupListVersion
    intent: Delete a draft lookup list version
    question: How do I delete a lookup list draft I haven't promoted?
  - id: meshEnrichmentServicePostPromoteDraft
    intent: Promote a draft lookup list to active
    question: How do I make a draft lookup list live?
  - id: meshEnrichmentServiceListLookupListVersions
    intent: List all versions of a lookup list
    question: What versions exist for a lookup list?
  - id: meshEnrichmentServiceCreateLookupListVersion
    intent: Create a new version of a lookup list
    question: How do I add a new version to an existing lookup list?
  phrasing_ops: 16
  slug: complyadvantage-enrichment-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Exports API from ComplyAdvantage — 3 operation(s) for exports.
  name: ComplyAdvantage Exports API
  phrasing_intents:
  - id: exportsServiceListExports
    intent: List my export attempts
    question: Which exports have I tried to create, including the failed ones?
  - id: exportsServiceCreateExport
    intent: Create an export of a given type
    question: How do I export customer screening data for a date range?
  - id: exportsServiceGetExportTypes
    intent: List available export types
    question: What kinds of data can I export, and what does each contain?
  - id: exportsServiceGetExportDownloadUrl
    intent: Get a download link for an export
    question: How do I download an export I already created?
  phrasing_ops: 4
  slug: complyadvantage-exports-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The IAM API from ComplyAdvantage — 5 operation(s) for iam.
  name: ComplyAdvantage IAM API
  phrasing_intents:
  - id: identity_v2_iam_permissions_listPermissions
    intent: List IAM permissions (v2)
    question: What permissions are available in the v2 IAM API?
  - id: identity_v2_iam_permissions_groups_listPermissionGroups
    intent: List permission groups with permissions (v2)
    question: Which permission groups exist in the v2 IAM API?
  - id: identity_v2_iam_roles_getRoles
    intent: List roles (v2)
    question: What roles exist in my account according to the v2 IAM API?
  - id: identity_v2_iam_roles_createRole
    intent: Create a role (v2)
    question: How do I create a new role with specific permissions in the v2 IAM API?
  - id: identity_v2_iam_roles_role_identifier_deleteSpecificRole
    intent: Archive a role (v2)
    question: How do I archive a role in the v2 IAM API?
  - id: identity_v2_iam_roles_role_identifier_getSpecificRole
    intent: Get a role (v2)
    question: What permissions does a particular v2 role grant?
  - id: identity_v2_iam_roles_role_identifier_updateAccountRole
    intent: Update a role (v2)
    question: How do I rename a role or change its permissions in the v2 IAM API?
  - id: identity_v3_iam_permissions_listPermission
    intent: List permissions (v3)
    question: What permissions are available in the v3 IAM API?
  phrasing_ops: 8
  slug: complyadvantage-iam-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Labels API from ComplyAdvantage — 3 operation(s) for labels.
  name: ComplyAdvantage Labels API
  phrasing_intents:
  - id: customerGetLabelsV2
    intent: List labels on a customer
    question: Which labels have been set on a customer?
  - id: customerUpdateLabels
    intent: Set a customer's labels
    question: How do I replace all labels on a customer?
  - id: labelManagerGetLabelsList
    intent: List labels in the account
    question: What labels exist in my account?
  - id: labelManagerCreateLabels
    intent: Create labels
    question: How do I create new labels?
  - id: labelManagerRenameLabel
    intent: Rename a label
    question: How do I rename a label?
  phrasing_ops: 5
  slug: complyadvantage-labels-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Onboarding API from ComplyAdvantage — 3 operation(s) for onboarding.
  name: ComplyAdvantage Onboarding API
  phrasing_intents:
  - id: createCustomerAndScreenAsync
    intent: Create and screen a customer asynchronously
    question: How do I onboard a new customer and screen them in the background?
  - id: createCustomerAndScreenSync
    intent: Create and screen a customer synchronously
    question: Can I get a screening result back immediately when creating a customer?
  - id: getWorkflowState
    intent: Check an onboarding workflow's status
    question: Has my customer onboarding workflow finished?
  phrasing_ops: 3
  slug: complyadvantage-onboarding-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Payment Screening API from ComplyAdvantage — 7 operation(s) for payment screening.
  name: ComplyAdvantage Payment Screening API
  phrasing_intents:
  - id: paymentScreeningFetchConfigurationSummaries
    intent: List payment screening configurations
    question: Which payment screening configurations exist in my account?
  - id: paymentScreeningCreateConfiguration
    intent: Create a payment screening configuration
    question: How do I set up screening of card payments against sanctions lists?
  - id: paymentScreeningFetchLatestConfiguration
    intent: Get the latest version of a screening config
    question: What are the current settings of a payment screening configuration?
  - id: paymentScreeningUpdateConfiguration
    intent: Create a new version of a screening config
    question: How do I add a new version to an existing screening configuration?
  - id: paymentScreeningFetchConfigurationVersions
    intent: List versions of a screening config
    question: What versions exist for a payment screening configuration?
  - id: paymentScreeningFetchConfigurationByVersion
    intent: Get one version of a screening config
    question: Can I fetch a specific version of a payment screening configuration?
  - id: paymentScreeningGetRisksByTransaction
    intent: Get screening risks for a transaction
    question: Which sanctions risks were found for a transaction?
  - id: paymentScreeningBulkUpdateRiskStatus
    intent: Update status of many screening risks
    question: Can I mark several screening risks as reviewed in one request?
  phrasing_ops: 9
  slug: complyadvantage-payment-screening-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Regulatory Reporting API from ComplyAdvantage — 4 operation(s) for regulatory reporting.
  name: ComplyAdvantage Regulatory Reporting API
  phrasing_intents:
  - id: regulatoryReportingBulkUpsertCtrTransactionLocations
    intent: Create or update FinCEN CTR transaction locations
    question: How do I prefill transaction locations for a FinCEN CTR report?
  - id: regulatoryReportingBulkDeleteCtrTransactionLocations
    intent: Delete FinCEN CTR transaction locations
    question: How do I remove transaction locations from a FinCEN CTR report?
  - id: regulatoryReportingBulkUpsertSarFinancialInstitutions
    intent: Create or update SAR financial institutions and branches
    question: How do I prefill financial institutions and branches for a FinCEN SAR report?
  - id: regulatoryReportingBulkDeleteSarFinancialInstitutions
    intent: Delete SAR financial institutions and branches
    question: How do I remove financial institutions and branches from a FinCEN SAR report?
  phrasing_ops: 4
  slug: complyadvantage-regulatory-reporting-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Screening Configurations API from ComplyAdvantage — 4 operation(s) for screening configurations.
  name: ComplyAdvantage Screening Configurations API
  phrasing_intents:
  - id: entityScreeningGetConfigurations
    intent: List entity screening configurations
    question: Which entity screening configurations exist in my Mesh account?
  - id: entityScreeningCreateConfiguration
    intent: Create an entity screening configuration
    question: How do I add a new entity screening configuration?
  - id: entityScreeningUpdateConfiguration
    intent: Update an entity screening configuration
    question: Can I change the collections in an existing entity screening configuration?
  - id: entityScreeningGetConfigurationVersions
    intent: List versions of an entity screening configuration
    question: What versions of an entity screening configuration have been saved?
  - id: entityScreeningGetConfigurationVersion
    intent: Get one version of an entity screening configuration
    question: Can I fetch a specific version of an entity screening configuration?
  phrasing_ops: 5
  slug: complyadvantage-screening-configurations-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Transactions API from ComplyAdvantage — 10 operation(s) for transactions.
  name: ComplyAdvantage Transactions API
  phrasing_intents:
  - id: meshSearchServiceGetTransactions
    intent: List transactions
    question: Which transactions were screened or monitored in my account?
  - id: activityStoreListCustomFields
    intent: List transaction custom fields
    question: What custom fields are configured for transaction monitoring?
  - id: activityStoreCreateCustomField
    intent: Create a transaction custom field
    question: How do I add a custom field to transactions?
  - id: activityStoreUpdateCustomField
    intent: Update a transaction custom field
    question: Can I rename an existing transaction custom field?
  - id: activityStoreGetTransactionUsingExternalIdentifier
    intent: Retrieve a transaction by my identifier
    question: How do I look up a transaction using the identifier I gave it?
  - id: orchestrationLayerAPIPostV3TransactionProcess
    intent: Submit a transaction for screening and monitoring
    question: How do I send a transaction to be screened and monitored?
  - id: activityStoreGetTransactionUsingInternalIdentifier
    intent: Retrieve a transaction by our identifier
    question: How do I fetch a transaction using the internal ID we assigned?
  - id: activityStorePostTransactionReviewDecision
    intent: Release or reject a held transaction
    question: How do I release a transaction that was held?
  phrasing_ops: 11
  slug: complyadvantage-transactions-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Webhooks API from ComplyAdvantage — 3 operation(s) for webhooks.
  name: ComplyAdvantage Webhooks API
  phrasing_intents:
  - id: notificationGetWebhookConfigurations
    intent: List webhook notification configurations
    question: Which webhooks have I set up to get case state updates?
  - id: notificationCreateWebhookConfiguration
    intent: Create a webhook notification configuration
    question: How do I get case state updates sent to my own URL automatically?
  - id: notificationTestWebhookConfiguration
    intent: Test a webhook URL
    question: Can I send a test payload to the URL my webhook is set to?
  - id: notificationPatchWebhookConfiguration
    intent: Update a webhook notification configuration
    question: How do I change the URL a webhook sends to?
  phrasing_ops: 4
  slug: complyadvantage-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Complyadvantage Webhooks
  slug: complyadvantage-webhooks
collections:
- collection_type: open
  name: ComplyAdvantage Case Management API
  slug: open-complyadvantage-case-management-api
- collection_type: open
  name: ComplyAdvantage Case Management Monitored Searches API
  slug: open-complyadvantage-monitored-searches-api
- collection_type: open
  name: ComplyAdvantage Case Management Searches API
  slug: open-complyadvantage-searches-api
- collection_type: open
  name: ComplyAdvantage Case Management Users API
  slug: open-complyadvantage-users-api
- collection_type: open
  name: ComplyAdvantage API
  slug: open-complyadvantage
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://complyadvantage.com/feed/
- group: other
  href: https://artifacts.apis.io/complyadvantage/capabilities/complyadvantage-capability-edges.yml
  title: ComplyAdvantage Business Capability Map
  type: CapabilityMap
  url: capabilities/complyadvantage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/agentic-access/complyadvantage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/complyadvantage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/security/complyadvantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complyadvantage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/authentication/complyadvantage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complyadvantage-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complyadvantage
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/complyadvantage
- group: company
  title: ''
  type: Website
  url: https://complyadvantage.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.complyadvantage.com
- group: commercial
  title: ''
  type: Pricing
  url: https://complyadvantage.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/plans/complyadvantage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complyadvantage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/complyadvantage/rate-limits/complyadvantage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/complyadvantage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/finops/complyadvantage-finops.yml
  title: ''
  type: FinOps
  url: finops/complyadvantage-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://complyadvantage.com/insights/
- group: build
  href: https://artifacts.apis.io/complyadvantage/packages/complyadvantage-packages.yml
  title: ''
  type: Packages
  url: packages/complyadvantage-packages.yml
- group: build
  href: https://artifacts.apis.io/complyadvantage/packages/complyadvantage-packages.yml
  title: ''
  type: SDKs
  url: packages/complyadvantage-packages.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/well-known/complyadvantage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/complyadvantage-well-known.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/well-known/complyadvantage-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/complyadvantage-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/complyadvantage/mcp/complyadvantage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complyadvantage-mcp.yml
- group: build
  href: https://artifacts.apis.io/complyadvantage/mcp/complyadvantage-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/complyadvantage-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/llms/complyadvantage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complyadvantage-llms.txt
- group: other
  href: https://artifacts.apis.io/complyadvantage/overlays/complyadvantage-mesh-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/complyadvantage-mesh-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conformance/complyadvantage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complyadvantage-conformance.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/errors/complyadvantage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/complyadvantage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/lifecycle/complyadvantage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complyadvantage-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/complyadvantage/lifecycle/complyadvantage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/complyadvantage-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/scopes/complyadvantage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/complyadvantage-scopes.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conventions/complyadvantage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complyadvantage-conventions.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conventions/complyadvantage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/complyadvantage-conventions.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/data-model/complyadvantage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/complyadvantage-data-model.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/asyncapi/complyadvantage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/complyadvantage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/teamcomplyadvantage/workspace/complyadvantage/collection/37100431-42eb1f77-1374-485d-999c-f2bea24f2bec
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mesh.complyadvantage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mesh.complyadvantage.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mesh.complyadvantage.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.complyadvantage.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complyadvantage.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complyadvantage.com/privacy-notice/
- group: start
  title: ''
  type: SignUp
  url: https://complyadvantage.com/starter-plan/
- group: start
  title: ''
  type: Login
  url: https://mesh.complyadvantage.com/
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/terms/complyadvantage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complyadvantage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/privacy/complyadvantage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complyadvantage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/eligibility/complyadvantage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complyadvantage-eligibility.yml
created: '2026-07-11'
description: ComplyAdvantage provides AI-driven anti-money laundering (AML) and financial crime risk detection - screening people and companies against sanctions and watchlists, politically exposed persons (PEPs and RCAs), and adverse media, with ongoing monitoring that alerts you when a customer's risk profile changes. The REST API (api.complyadvantage.com, with US and APAC regional bases) exposes searches, monitored searches, case management, comments, tags, and users with api-key auth, plus webhooks for match and monitoring updates. The newer Mesh platform API adds customer lifecycle screening, cases and alerts, transaction monitoring, and fraud detection workflows. Used by banks, fintechs, payments, and crypto firms for KYC/AML compliance, sanctions screening, and fraud prevention.
finops:
- has_sources: true
  method: derived
  name: ComplyAdvantage Finops
  primary_unit: monitored entities
  service_category: ''
  slug: complyadvantage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/complyadvantage.png
layout: provider
mcp_servers:
- description: 'ComplyAdvantage serves a live, anonymous, remote MCP server from its own Mesh documentation host. It is a spec-introspection server rather than a business-capability server: the four tools let an agen'
  name: ComplyAdvantage Mesh Documentation MCP Server
  slug: complyadvantage-mesh-documentation-mcp-server
modified: '2026-10-06'
name: ComplyAdvantage
nav: Providers
network: true
overview: 'ComplyAdvantage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Case Management API, Monitored Searches API, Searches API, and 23 more. Tagged areas include AML, Fraud Prevention, Sanctions Screening, Compliance, and PEP Screening.


  The ComplyAdvantage catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ComplyAdvantage''s developer surface includes authentication, documentation, pricing, engineering blog, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: ComplyAdvantage Plans Pricing
  plan_count: 3
  slug: complyadvantage-plans-pricing
- name: ComplyAdvantage Price Estimates
  plan_count: 0
  slug: complyadvantage-price-estimates
random_paper: 39
rate_limits:
- limit_count: 4
  name: ComplyAdvantage Rate Limits
  slug: complyadvantage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ComplyAdvantage API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 20
  slug: complyadvantage-rules
score:
  band: exemplar
  composite: 67.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.53
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/complyadvantage/complyadvantage-2026-07-25T210154.png
security:
- kind: authentication
  name: ComplyAdvantage Authentication
  slug: complyadvantage-authentication
  summary_line: oauth2-client-credentials/http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: ComplyAdvantage Domain Security
  slug: complyadvantage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: complyadvantage-monitor-and-rescreen-customers
  slug: complyadvantage-monitor-and-rescreen-customers
  url: https://artifacts.apis.io/complyadvantage/skills/complyadvantage-monitor-and-rescreen-customers.md
- name: complyadvantage-onboard-and-screen-a-customer
  slug: complyadvantage-onboard-and-screen-a-customer
  url: https://artifacts.apis.io/complyadvantage/skills/complyadvantage-onboard-and-screen-a-customer.md
- name: complyadvantage-receive-and-verify-webhooks
  slug: complyadvantage-receive-and-verify-webhooks
  url: https://artifacts.apis.io/complyadvantage/skills/complyadvantage-receive-and-verify-webhooks.md
- name: complyadvantage-screen-and-review-a-transaction
  slug: complyadvantage-screen-and-review-a-transaction
  url: https://artifacts.apis.io/complyadvantage/skills/complyadvantage-screen-and-review-a-transaction.md
- name: complyadvantage-triage-a-screening-case
  slug: complyadvantage-triage-a-screening-case
  url: https://artifacts.apis.io/complyadvantage/skills/complyadvantage-triage-a-screening-case.md
slug: complyadvantage
tags:
- AML
- Fraud Prevention
- Sanctions Screening
- Compliance
- PEP Screening
- Adverse Media
- KYC
- Watchlist
- Transaction Monitoring
- Financial Crime
- RegTech
website: https://complyadvantage.com
---
