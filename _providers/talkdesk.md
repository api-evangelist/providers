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
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 548
  human_in_the_loop: 22
  name: Talkdesk Agentic Access
  operation_count: 1079
  slug: talkdesk-agentic-access
  summary_line: 1079 operations · 548 acting · 22 human-in-the-loop
api_count: 4
apis:
- baseURL: https://{account_name}.talkdeskid.com
  baseurl_source: declared
  description: Talkdesk's OAuth 2.0 authorization server (authorize, token, certs) served per account at https://{account_name}.talkdeskid.com, as documented in the Talkdesk API reference.
  name: Talkdesk Authentication API
  phrasing_intents:
  - id: oauth-token-post
    intent: Exchange an authorization code for an access token
    question: How do I get an access token after the user approves my app?
  - id: oauth-authorize-get
    intent: Get an authorization code
    question: How do I start the OAuth flow and get a code for my app?
  - id: oauth-introspect-post
    intent: Check whether a service token is valid
    question: Is a service token still valid, and when does it expire?
  - id: getPublicServerJwkSet
    intent: Get the public JWK set for token verification
    question: Where do I get the public keys to verify JWT tokens?
  - id: oauth-2023-10-certs-get
    intent: Get the 2023-10 JWK set
    question: Is there a 2023-10 JWK set for token verification?
  - id: oauth-end-user-session-post
    intent: End a user's sessions
    question: How do I force a user to log out of all their sessions?
  phrasing_ops: 6
  slug: authentication-api
- description: AsyncAPI 2.6 description of Talkdesk's publicly documented outbound webhook surface, covering the Events API (partner-app lifecycle), the Webhook Trigger API (Talkdesk Connections triggers for call/ag
  name: Talkdesk Webhook Surface
  slug: webhooks
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Accounts API
  phrasing_intents:
  - id: account_get
    intent: Get my account details
    question: What are the details of my Talkdesk account?
  phrasing_ops: 1
  slug: talkdesk-accounts-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk AI Agent Governance Export API
  phrasing_intents:
  - id: conversations-export-submit
    intent: Export AI agent conversations for governance
    question: How do I export every AI agent conversation from my account for a time window?
  - id: conversations-export-get
    intent: Download a finished AI agent conversation export
    question: Where do I download the conversations once an export is ready?
  phrasing_ops: 2
  slug: talkdesk-ai-agent-governance-export-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Appointment scheduling service API
  phrasing_intents:
  - id: getFlatAppointmentScheduling
    intent: Get flat appointment scheduling settings
    question: What are the appointment scheduling settings for a provider, service type or location?
  - id: getPhysiciansByPastEncounters
    intent: Find physicians based on a patient's past visits
    question: Which doctors have treated a patient before, so I can book them for a follow-up?
  phrasing_ops: 2
  slug: talkdesk-appointment-scheduling-service-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="3.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Apps API
  phrasing_intents:
  - id: apps-get
    intent: List installed apps
    question: Which apps are installed in my Talkdesk account?
  - id: apps-post
    intent: Submit an app for installation
    question: How do I submit a new app to be installed in my account?
  - id: apps-app-id-get
    intent: Get an app's information
    question: What details are stored for a particular installed app?
  - id: apps-app-id-patch
    intent: Update an app's information
    question: How do I rename an installed app or change its description?
  - id: apps-app-id-installations-id-get
    intent: Get an app installation
    question: Which Talkdesk server hosted an app installation?
  - id: apps-app-id-installations-id-users-get
    intent: List users enabled for an app installation
    question: Which users have access to a given app installation?
  - id: apps-app-id-installations-id-state-post
    intent: Set an app installation's state
    question: How do I set the state of an app installation?
  - id: apps-app-id-installations-id-subscription-get
    intent: Get an app installation's subscription
    question: What subscription does an app installation have?
  phrasing_ops: 13
  slug: talkdesk-apps-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Attachments API
  phrasing_intents:
  - id: attachments-2023-03-get
    intent: List account attachments
    question: Which files have been uploaded to my account?
  - id: attachments-2023-03-post
    intent: Create an attachment
    question: How do I register a file I've already uploaded as an attachment?
  - id: attachments-2023-03-upload-link-post
    intent: Request an upload link for a file
    question: How do I upload a file to become an attachment?
  - id: attachments-2023-03-id-get
    intent: Get an attachment's details
    question: What type and state is a particular attachment?
  - id: attachments-2023-03-id-delete
    intent: Delete an attachment
    question: How do I permanently remove an attachment?
  - id: attachments-2023-03-id-download-link-get
    intent: Get a download link for an attachment
    question: How do I download the file behind an attachment?
  phrasing_ops: 6
  slug: talkdesk-attachments-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Attributes API
  phrasing_intents:
  - id: GetAllAttributes
    intent: List routing attributes
    question: Which routing attributes exist in my account?
  - id: CreateAttribute
    intent: Create a routing attribute
    question: How do I add a new skill attribute like Spanish fluency?
  - id: GetAttribute
    intent: Get an attribute's details
    question: What category and proficiency does a given attribute have?
  - id: UpdateAttribute
    intent: Update an attribute
    question: How do I deactivate an attribute or change its category?
  - id: GetAllAttributeUsers
    intent: List users assigned to an attribute
    question: Which agents have a given skill attribute?
  - id: CreateAttributeUsers
    intent: Assign users to an attribute
    question: How do I give a proficiency level to several agents at once?
  - id: DeleteAttributeUsers
    intent: Remove users from an attribute
    question: How do I take a skill away from several agents?
  - id: GetAllAttributesCategories
    intent: List attribute categories
    question: What categories are available for routing attributes?
  phrasing_ops: 12
  slug: talkdesk-attributes-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.4"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Automated Notifications API
  phrasing_intents:
  - id: getAccountConfiguration
    intent: Get the automated notifications account configuration
    question: What automated notifications settings are configured for my account?
  - id: deleteAccountConfiguration
    intent: Delete the automated notifications account configuration
    question: How do I remove the account-wide automated notifications configuration?
  - id: getEventTypes
    intent: List automated notification event types
    question: Which event types can trigger automated notifications?
  - id: createEventType
    intent: Create an automated notification event type
    question: How do I add a new event type that can trigger notifications?
  - id: getEventType
    intent: Get an automated notification event type
    question: What are the details of one notification event type?
  - id: updateEventType
    intent: Update an automated notification event type
    question: How do I rename an existing notification event type?
  - id: deleteEventType
    intent: Delete an automated notification event type
    question: How do I remove an event type that no notification rules use?
  - id: upsertRule
    intent: Create or update an automated notification rule
    question: How do I create a rule that sends a notification when an event happens?
  phrasing_ops: 25
  slug: talkdesk-automated-notifications-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Billing API
  phrasing_intents:
  - id: GetAccountSubscription
    intent: Get my account's subscription
    question: Which product plan is my account on?
  - id: GetAccountSubscriptionLicenses
    intent: List licenses on my subscription
    question: Which licenses are included in my account subscription?
  - id: GetAccountSubscriptionLicenseDetails
    intent: Get details of one subscription license
    question: What are the rate plan and contract dates for a specific license?
  phrasing_ops: 3
  slug: talkdesk-billing-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Billing Insights API
  phrasing_intents:
  - id: expressGetAccounts
    intent: List accounts under my organization
    question: Which accounts sit under my organization?
  - id: getProducts
    intent: List available products
    question: What products are available to license?
  - id: getAccountSubscriptions
    intent: Get subscription info for accounts
    question: What subscriptions do my accounts have?
  - id: getAccountInvoices
    intent: Get invoice lines for accounts
    question: What invoices have been issued to my accounts?
  - id: getAccountUsageMonth
    intent: Get monthly usage data per product
    question: How much usage has each account racked up per month?
  phrasing_ops: 5
  slug: talkdesk-billing-insights-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Bulk Import API
  phrasing_intents:
  - id: bulk-imports-users-get
    intent: List user import jobs
    question: Which user import jobs have I run?
  - id: bulk-imports-users-post
    intent: Import users in bulk
    question: How do I bulk import users from a CSV file?
  - id: bulk-imports-users-import-id-get
    intent: Get a user import job
    question: What status is a specific user import job in?
  - id: bulk-imports-users-import-id-patch
    intent: Change a user import job's status
    question: Can I change the status of a user import job?
  - id: bulk-imports-users-import-id-errors-get
    intent: Download errors from a user import
    question: Where can I download the rows that failed in a user import?
  - id: bulk-imports-users-import-id-outputs-get
    intent: Download outputs of a user import
    question: What were the successful results of a user import?
  phrasing_ops: 6
  slug: talkdesk-bulk-import-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Callback API
  phrasing_intents:
  - id: calls-callback-post
    intent: Request a callback to a phone number
    question: How do I request a callback to a specific phone number?
  phrasing_ops: 1
  slug: talkdesk-callback-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.9"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Campaign Management API
  phrasing_intents:
  - id: do-not-call-lists-id-entries-id-entry-get
    intent: Get one entry in a Do Not Call List
    question: How do I look up a single phone number entry in a Do Not Call List?
  - id: do-not-call-lists-id-entries-id-entry-patch
    intent: Update one entry in a Do Not Call List
    question: How do I extend the expiration date of a number on a Do Not Call List?
  - id: do-not-call-lists-id-entries-id-entry-delete
    intent: Remove one entry from a Do Not Call List
    question: How do I permanently remove a phone number from a Do Not Call List?
  - id: do-not-call-lists-id-entries-get
    intent: List entries in a Do Not Call List
    question: Which phone numbers are on a particular Do Not Call List?
  - id: do-not-call-lists-id-entries-post
    intent: Add a number to a Do Not Call List
    question: How do I add a phone number to a Do Not Call List?
  - id: do-not-call-lists-id-entries-patch
    intent: Bulk update entries in a Do Not Call List
    question: How do I change the expiration dates of many numbers on a Do Not Call List?
  - id: do-not-call-lists-id-entries-delete
    intent: Bulk remove entries from a Do Not Call List
    question: How do I remove several phone numbers from a Do Not Call List at once?
  - id: do-not-call-lists-post
    intent: Create a Do Not Call List
    question: How do I create a new Do Not Call List?
  phrasing_ops: 28
  slug: talkdesk-campaign-management-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Campaign Messages API
  phrasing_intents:
  - id: SendCampaignMessages
    intent: Send a bulk SMS or email campaign
    question: How do I send a bulk text or email campaign to many contacts at once?
  - id: CampaignMessagesOptions
    intent: Check allowed methods on the campaign messages endpoint
    question: Which HTTP methods does the campaign messages endpoint accept?
  phrasing_ops: 2
  slug: talkdesk-campaign-messages-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.9"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Case API
  phrasing_intents:
  - id: CreatingACase
    intent: Create a support case
    question: How do I open a new support case for a contact?
  - id: DeletingCasesSoftly
    intent: Soft-delete support cases
    question: How do I soft-delete cases so they can be restored later?
  - id: GettingAListOfCases
    intent: List support cases
    question: How do I list all support cases?
  - id: GettingCaseDetails
    intent: Get a support case
    question: How do I read the details of one support case?
  - id: UpdatingACase
    intent: Update a support case
    question: How do I change the status or priority of an existing case?
  - id: GettingNewestCaseDetailsByContact
    intent: Get a contact's newest case
    question: What is the most recent case opened by a particular contact?
  - id: DeletingCasesPermanently
    intent: Permanently delete cases
    question: How do I permanently delete cases that are no longer needed?
  - id: UpdateACaseNote
    intent: Update a case note
    question: How do I edit a note already attached to a case?
  phrasing_ops: 9
  slug: talkdesk-case-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Contacts API
  phrasing_intents:
  - id: contacts_list
    intent: List contacts
    question: How do I find contacts by name or company?
  - id: contacts_get
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: contacts-contact-id-delete
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: contacts-contact-id-integrations-get
    intent: List where a contact is linked
    question: Which external systems is a given contact linked to?
  - id: contacts-contact-id-custom-fields-get
    intent: Get a contact's custom fields
    question: What custom attributes are stored on a contact?
  - id: internal-contacts-gdpr-post
    intent: Erase contacts under GDPR
    question: How do I erase contacts for a data erasure request?
  phrasing_ops: 6
  slug: talkdesk-contacts-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Data Search API
  phrasing_intents:
  - id: data_datasets_list
    intent: List reporting datasets
    question: Which reporting datasets can I query?
  - id: data_datasets_describe
    intent: Describe a dataset's fields
    question: What fields can I filter or sort on in a dataset?
  - id: data_datasets_query
    intent: Query a reporting dataset
    question: How do I get numbers back from a reporting dataset?
  phrasing_ops: 3
  slug: talkdesk-data-search-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.4"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Data Tables API
  phrasing_intents:
  - id: data-tables-post
    intent: Create a data table
    question: How do I create a data table with columns and assign it to teams?
  - id: data-tables-data-table-id-get
    intent: Get a data table's details
    question: What columns and teams are on a given data table?
  - id: data-tables-data-table-id-usages-get
    intent: List where a data table is used
    question: Which reports and dashboards reference a particular data table?
  - id: data-tables-data-table-id-rows-get
    intent: List rows in a data table
    question: How do I fetch all rows in a data table?
  - id: data-tables-data-table-id-rows-post
    intent: Create a row in a data table
    question: How do I add a single row to a data table by its key?
  - id: data-tables-data-table-id-rows-delete
    intent: Delete rows from a data table
    question: How do I delete specific rows from a data table?
  - id: data-tables-data-table-id-rows-row-id-put
    intent: Edit a data table row
    question: How do I change the key or values of an existing row?
  - id: data-tables-data-table-id-rows-bulk-post
    intent: Bulk edit or delete several rows
    question: How do I update many rows in a data table at once?
  phrasing_ops: 17
  slug: talkdesk-data-tables-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk DCE Tracking API
  phrasing_intents:
  - id: interactions_elimination
    intent: Delete interaction transcripts
    question: How do I permanently remove transcripts from interactions for compliance?
  - id: PostConnectionExecution
    intent: Execute an action on a digital connection
    question: How do I run a digital connection action on a message?
  - id: ConnectionExecutionOptions
    intent: Check allowed methods for connection execution
    question: Which HTTP methods does the connection execution endpoint accept?
  phrasing_ops: 3
  slug: talkdesk-dce-tracking-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Dialer Integrations API
  phrasing_intents:
  - id: GetCampaignRecord
    intent: Get a contact record in a dialer campaign
    question: How do I look up one contact record from a dialer campaign?
  phrasing_ops: 1
  slug: talkdesk-dialer-integrations-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.3"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Digital Connect API
  phrasing_intents:
  - id: create-digital-connect-conversations
    intent: Start a digital conversation from a touchpoint
    question: How do I start a digital conversation from a touchpoint?
  - id: create-digital-connect-messages
    intent: Send an inbound message to a digital conversation
    question: How do I send an inbound message to a digital conversation?
  - id: delete-digital-connect-conversation
    intent: Delete a digital conversation
    question: How do I delete a digital conversation?
  phrasing_ops: 3
  slug: talkdesk-digital-connect-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Events API
  phrasing_intents:
  - id: events-signature-keys-key-id-get
    intent: Get an Events API public key
    question: Where do I get the public key to validate Talkdesk Events API requests?
  phrasing_ops: 1
  slug: talkdesk-events-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Explore API
  phrasing_intents:
  - id: getReportJobs
    intent: List report jobs of one type
    question: Which report jobs have been run for a given report type?
  - id: createReportJob
    intent: Run a report job
    question: How do I run a report for a specific time range?
  - id: getReportJobDetail
    intent: Get a report job's execution details
    question: Has my report job finished yet?
  - id: deleteReportJob
    intent: Delete a report job
    question: Can I delete a report job I no longer need?
  - id: getReportJobResult
    intent: Download a report file
    question: Where do I download the finished report?
  - id: deleteReportFile
    intent: Delete a report file
    question: Can I delete a report file after it's run?
  - id: data-reports-type-jobs-get
    intent: List report jobs for a type
    question: What report jobs exist for a report type?
  - id: data-reports-type-jobs-post
    intent: Create a report job
    question: Can I kick off a new report job for a report type?
  phrasing_ops: 12
  slug: talkdesk-explore-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk EXPRESS API
  phrasing_intents:
  - id: getResellerContractInfo
    intent: Get reseller contract info for an Express account
    question: How many seats does an Express reseller account have?
  - id: getResellerContractAction
    intent: List contract actions for an Express account
    question: What subscription, amendment or cancellation actions have been taken on an Express account?
  - id: createResellerContractAction
    intent: Subscribe, amend or cancel an Express account contract
    question: How do I add licenses to an Express account?
  - id: createExpressAccount
    intent: Provision a new Express trial account
    question: How do I provision a new trial account for a customer?
  - id: validateAccount
    intent: Check whether an Express account name is taken
    question: Is an Express account name already in use?
  phrasing_ops: 5
  slug: talkdesk-express-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk External Credentials API
  phrasing_intents:
  - id: external-credentials-get-certificates
    intent: Get public keys for token verification
    question: Where do I get the public keys to verify Talkdesk signed tokens?
  - id: external-credentials-options-certificates
    intent: Check allowed methods on the certificates endpoint
    question: Which HTTP methods does the certificates endpoint accept?
  phrasing_ops: 2
  slug: talkdesk-external-credentials-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Fallback Experience API
  phrasing_intents:
  - id: fallback-experience-get
    intent: Check whether fallback experience is enabled
    question: Is the fallback experience turned on for my account?
  - id: fallback-experience-put
    intent: Enable or disable fallback experience
    question: How do I turn on fallback experience for new inbound calls?
  - id: getFallbackExperienceSettings
    intent: Get fallback experience settings
    question: What number and message does fallback experience use?
  - id: putFallbackExperienceSettings
    intent: Set fallback experience settings
    question: How do I change the fallback message played to callers?
  phrasing_ops: 4
  slug: talkdesk-fallback-experience-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Feedback API
  phrasing_intents:
  - id: CollectFeedbackData
    intent: Submit survey feedback for a conversation
    question: How does a contact submit survey answers after a Digital Connect conversation?
  phrasing_ops: 1
  slug: talkdesk-feedback-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Financial Services Experience Cloud for Banking API
  phrasing_intents:
  - id: fsi_workspace_contacts__update_talkdesk_Contact
    intent: Update a Talkdesk contact from an FSI member
    question: How do I sync a bank member's account details into a Talkdesk contact?
  phrasing_ops: 1
  slug: talkdesk-financial-services-experience-cloud-for-banking-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Financial Services Experience Cloud for Insurance API
  phrasing_intents:
  - id: create-fsi-insurance-connections-automated-notification
    intent: Publish an automated notification event
    question: How do I send an automated notification to a contact through the FSI connections system?
  - id: SearchingFsiInsuranceAccount
    intent: Find insurance accounts by holder details
    question: Which insurance accounts belong to a customer with a given SSN or phone number?
  - id: GettingFsiInsuranceAccount
    intent: Get an insurance account by number
    question: What are the details of a specific insurance account?
  - id: GettingFsiInsurancePolicies
    intent: List policies for an account holder
    question: Which policies are held by a given account holder?
  - id: GettingFsiInsurancePoliciesPeriod
    intent: Get a policy's period details
    question: What are the period dates of a given policy?
  - id: fsi-insurance-integrations-policies-get
    intent: Search insurance policies
    question: Which vehicle insurance policies cover a given VIN?
  - id: fsi-insurance-integrations-policies-id-metadata-get
    intent: Get metadata for a policy
    question: What metadata is stored on a policy, like its product type?
  - id: fsi-insurance-integrations-claims-post
    intent: File a claim through FNOL
    question: How do I file a claim for a vehicle accident through the FNOL flow?
  phrasing_ops: 18
  slug: talkdesk-financial-services-experience-cloud-for-insurance-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Flows API
  phrasing_intents:
  - id: flows-flow-id-interactions-post
    intent: Start an interaction on a published flow
    question: How do I kick off a published flow for a caller?
  phrasing_ops: 1
  slug: talkdesk-flows-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Flows Platform API
  phrasing_intents:
  - id: flows-platform-flows-flow-id-trigger-post
    intent: Trigger an automation flow by flow ID
    question: How do I start an automation flow on demand by its flow ID?
  - id: flows-api-products-product-id-flows-flow-id-trigger-post
    intent: Trigger an automation flow scoped to a product
    question: Can I trigger an automation flow within a specific product?
  phrasing_ops: 2
  slug: talkdesk-flows-platform-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.6"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk FSI Integrations API
  phrasing_intents:
  - id: fsi-contacts-contact-id-accounts-get
    intent: List a contact's accounts
    question: Which accounts are linked to a specific customer?
  - id: fsi-contacts-contact-id-accounts-account-id-payoff-post
    intent: Calculate a future payoff for an account
    question: How much would it cost to pay off a loan on a future date?
  - id: fsi-contacts-get
    intent: Find financial service customers
    question: Can I find a customer by their SSN or phone number?
  - id: fsi-contacts-contact-id-get
    intent: Get a financial service customer
    question: What information is stored for one customer?
  - id: fsi-contacts-contact-id-cards-card-id-get
    intent: Get a customer's card
    question: What are the details of one card a customer has?
  - id: fsi-contacts-contact-id-cards-card-id-deactivation-post
    intent: Deactivate a customer's card
    question: How do I deactivate a card a customer no longer uses?
  - id: fsi-contacts-contact-id-cards-card-id-activation-post
    intent: Reactivate a customer's card
    question: How do I reactivate a card a customer wants back?
  - id: fsi-contacts-contact-id-cards-card-id-lock-post
    intent: Lock a customer's card
    question: How do I temporarily block a card without deactivating it?
  phrasing_ops: 27
  slug: talkdesk-fsi-integrations-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Functions API
  phrasing_intents:
  - id: builder-functions-executions-post
    intent: Run inline custom code
    question: How do I run custom JavaScript code without saving it first?
  - id: builder-functions-function-id-executions-post
    intent: Run a saved function
    question: How do I run a function I saved earlier by its ID?
  phrasing_ops: 2
  slug: talkdesk-functions-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.9"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Guardian API
  phrasing_intents:
  - id: guardian_session_logs_list
    intent: List guardian session logs
    question: Can I see the guardian session logs for a given date range?
  - id: AgentsResource_getAllAgentsOdata
    intent: List guardian agents
    question: Who are the agents in guardian?
  - id: AgentsResource_getAgent
    intent: Get a guardian agent
    question: What details are stored for one guardian agent?
  - id: getAgentRoles
    intent: List an agent's guardian role changes
    question: Which roles has a guardian agent held over time?
  - id: CasesResource_getCasesOdata
    intent: List guardian cases
    question: What cases are tracked in guardian?
  - id: UsersResource_getAllUsersOdata
    intent: List guardian users
    question: Who are the users in guardian?
  - id: UsersResource_getUsers
    intent: Get a guardian user
    question: What details are stored for one guardian user?
  - id: UsersResource_getUserRoles
    intent: List a user's guardian role changes
    question: Which roles has a guardian user held over time?
  phrasing_ops: 9
  slug: talkdesk-guardian-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.4"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk HLS Payers API
  phrasing_intents:
  - id: upsertContact
    intent: Update a payer contact by phone number
    question: How do I update a healthcare payer contact's phone number?
  - id: healthcareConnectionsGetMemberById
    intent: Look up a payer member by id
    question: How do I find a payer member's record using their member id?
  - id: memberLookup
    intent: Find a payer member by name, phone or SSN
    question: How do I find a healthcare payer member by full name and date of birth?
  - id: get_claim_status_by_id_public
    intent: Get the status of a payer claim
    question: Has a payer claim been approved or denied?
  - id: get_prior_authorization_status_by_id_public
    intent: Get the status of a payer prior authorization
    question: Has a payer prior authorization been approved?
  - id: providerLookupConnections
    intent: Find a healthcare provider by name, NPI or phone
    question: How do I find a healthcare provider by NPI number?
  - id: get_claims_public
    intent: List a payer member's claims
    question: What claims has a payer member submitted?
  - id: get_prior_authorizations
    intent: List payer prior authorizations
    question: What prior authorizations have been issued to a payer member?
  phrasing_ops: 8
  slug: talkdesk-hls-payers-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk HLS PRE Detection API
  phrasing_intents:
  - id: analyzePreDetection
    intent: Analyze potentially recoverable events in a call
    question: Can Talkdesk Life Sciences PRE detect potentially recoverable events in a call?
  - id: preDetectionInteractionOptions
    intent: Check allowed methods for PRE analysis
    question: Which HTTP methods are allowed for PRE analysis of an interaction?
  phrasing_ops: 2
  slug: talkdesk-hls-pre-detection-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.1"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk HLS Providers API
  phrasing_intents:
  - id: getPatientBillingSummary
    intent: Get a patient's billing summary
    question: What is the total balance owed by a patient?
  - id: searchPatientCoverages
    intent: Search a patient's insurance coverage
    question: What insurance coverage does a patient have?
  - id: getPatientCoverageDetails
    intent: Get a patient's insurance coverage details
    question: What are the deductibles and visit limits on a patient's insurance?
  - id: scheduleAppointment
    intent: Schedule an appointment
    question: How do I book an appointment for a patient?
  - id: getFutureAppointments
    intent: List a patient's future appointments
    question: What appointments are scheduled for a patient in the future?
  - id: cancelAppointment
    intent: Cancel an appointment
    question: How do I cancel a patient's appointment?
  - id: sendHL7Events
    intent: Send raw HL7 events to a healthcare account
    question: How do I send an HL7 message to a healthcare account?
  - id: providerAvailableAppointmentsVA
    intent: Find VA provider appointment slots
    question: What VA provider appointment slots are available?
  phrasing_ops: 56
  slug: talkdesk-hls-providers-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk HLS Sycurio Integration API
  phrasing_intents:
  - id: sycurioLogin
    intent: Log in to the Sycurio client
    question: How do I authenticate with Sycurio for healthcare interactions?
  phrasing_ops: 1
  slug: talkdesk-hls-sycurio-integration-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Identity API
  phrasing_intents:
  - id: getActivities
    intent: List voice authentication activities
    question: What happened during a contact's voice authentication attempts?
  - id: getEmailValidation
    intent: Check an email's reputation
    question: Is this email address disposable or high-risk?
  - id: getEmailValidationStats
    intent: Count how often an email was validated
    question: How many times has this email been validated in my account?
  - id: getIpValidation
    intent: Check an IP's reputation
    question: Is this IP address high-risk?
  - id: getIpValidationStats
    intent: Get how often an IP was validated
    question: How many times has a given IP address been validated in my account?
  - id: getPhoneValidation
    intent: Check a phone number's reputation
    question: Is this phone number suspicious?
  - id: getPhoneValidationStats
    intent: Get validation counts for a phone number
    question: What's the validation history of a specific phone number?
  - id: deleteEnrollment
    intent: Remove a contact's voice enrollment
    question: How do I opt a contact out of voice authentication?
  phrasing_ops: 11
  slug: talkdesk-identity-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Activity API
  phrasing_intents:
  - id: industries-activities-activities-activity-id-patch
    intent: Update an industries activity
    question: Can I change the details of an industries activity?
  - id: industries-activities-activities-post
    intent: Create an industry activity
    question: How do I log a call or meeting as an industry activity?
  - id: industries-activities-activities-activity-id-events-post
    intent: Add an event to an industry activity
    question: How do I record an event like a note on an industry activity?
  phrasing_ops: 3
  slug: talkdesk-industries-activity-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Contexts API
  phrasing_intents:
  - id: getIndustriesContext
    intent: Get values stored in an industry context
    question: What key-value pairs are stored in an industry context?
  - id: deleteIndustriesContext
    intent: Delete an industry context
    question: How do I wipe all values from an industry context?
  - id: addIndustriesContextValue
    intent: Add a key-value pair to an industry context
    question: How do I store a new key-value pair in an industry context?
  - id: deleteIndustriesContextValue
    intent: Delete a key-value pair from an industry context
    question: How do I remove one key-value pair from an industry context?
  - id: updateIndustriesContextValue
    intent: Update a key-value pair in an industry context
    question: How do I change the value of a key in an industry context?
  phrasing_ops: 5
  slug: talkdesk-industries-contexts-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Conversations API Proxy API
  phrasing_intents:
  - id: InternalApiProxyConversationsAnalysisPost
    intent: Analyze a conversation by interaction ID
    question: Can I get an analysis of a conversation using its interaction ID?
  phrasing_ops: 1
  slug: talkdesk-industries-conversations-api-proxy-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries External Entity Mapper API
  phrasing_intents:
  - id: createMap
    intent: Map an external entity to an interaction
    question: How do I link a customer from my external system to an interaction?
  - id: createMaps
    intent: Map several external entities to an interaction
    question: Can I send multiple external entity mappings for one interaction in a single call?
  - id: searchContactByPhone
    intent: Find a contact by phone number
    question: How do I look up a contact's Talkdesk record from their phone number?
  - id: searchContactByChannels
    intent: Find a contact by email or phone
    question: Can I find a contact using either their email or phone?
  - id: searchAndCreateContact
    intent: Create a contact from external info
    question: How do I create a new contact in Talkdesk from an external ID?
  - id: bindContactToInteraction
    intent: Bind a contact to an interaction
    question: How do I attach an existing contact to an interaction?
  - id: searchAndUpsertContact
    intent: Upsert a contact by integration and external ID
    question: How do I create or update a contact when I know both the integration and external ID?
  phrasing_ops: 7
  slug: talkdesk-industries-external-entity-mapper-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Messaging Service API
  phrasing_intents:
  - id: send_message
    intent: Send an SMS to an industry contact
    question: How do I send a text message to a customer's phone number?
  - id: send_email
    intent: Send an email to an industry contact
    question: How do I send an email to a customer?
  phrasing_ops: 2
  slug: talkdesk-industries-messaging-service-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk INDUSTRIES SCHEDULER API
  phrasing_intents:
  - id: industries-scheduler-teams-get
    intent: List teams in the industry scheduler
    question: Which teams are set up in my industry scheduler account?
  - id: industries-scheduler-availabilities-post
    intent: Find when team members are available
    question: How do I find when a group of team members are free for a meeting?
  - id: industries-scheduler-appointment-get
    intent: List appointments in the industry scheduler
    question: What appointments are scheduled in my industry scheduler?
  - id: industries-scheduler-appointment-post
    intent: Schedule a new appointment with SMS
    question: How do I schedule a new appointment and notify the client by SMS?
  - id: industries-scheduler-appointment-put
    intent: Update an existing appointment
    question: How do I reschedule an appointment that already exists?
  - id: industries-scheduler-appointment-cancel-post
    intent: Cancel an appointment
    question: How do I cancel an appointment and send a cancellation SMS?
  phrasing_ops: 6
  slug: talkdesk-industries-scheduler-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.3"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Settings API
  phrasing_intents:
  - id: createInteractionConfiguration
    intent: Create an interaction configuration
    question: How do I create a configuration for a specific interaction ID?
  - id: industries-settings-configurations-service-type-type-id-filter-get
    intent: Get an interaction configuration for an agent or ring group
    question: What configuration is set for a ring group in an industry service?
  - id: industries-settings-configurations-service-type-filter-get
    intent: Get an interaction configuration for an account
    question: What configuration is set for an account in an industry service?
  phrasing_ops: 3
  slug: talkdesk-industries-settings-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.4"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Industries Workflows API
  phrasing_intents:
  - id: listIndustriesWorkflowSchedules
    intent: List scheduled workflow runs
    question: Which workflows are scheduled to run on a cron schedule?
  - id: createIndustriesWorkflowSchedule
    intent: Schedule a workflow to run on a cron schedule
    question: How do I run a workflow automatically on a recurring schedule?
  - id: updateIndustriesWorkflowSchedule
    intent: Pause or resume a workflow schedule
    question: Can I pause a scheduled workflow temporarily?
  - id: deleteIndustriesWorkflowSchedule
    intent: Delete a workflow schedule
    question: How do I permanently remove a scheduled workflow run?
  - id: listIndustriesWorkflows
    intent: List workflows
    question: Which workflows are running or finished on my account?
  - id: startIndustriesWorkflow
    intent: Start a workflow
    question: How do I kick off a workflow manually?
  - id: getIndustriesWorkflow
    intent: Get a workflow's state
    question: What is the current state of a workflow?
  - id: updateIndustriesWorkflow
    intent: Cancel or terminate a running workflow
    question: How do I cancel a workflow that is still running?
  phrasing_ops: 9
  slug: talkdesk-industries-workflows-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.6"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Knowledge Management API
  phrasing_intents:
  - id: SearchExternalSources
    intent: Search external knowledge sources
    question: Which external sources feed my knowledge base?
  - id: CreateExternalSource
    intent: Add an external knowledge source
    question: How do I add a new external source to pull articles into knowledge?
  - id: DeleteExternalSource
    intent: Delete an external knowledge source
    question: How do I remove an external source from knowledge?
  - id: GetExternalSource
    intent: Get an external knowledge source
    question: What type and status does a particular external source have?
  - id: UpdateExternalSource
    intent: Update an external knowledge source
    question: Can I rename an external source or change its knowledge type?
  - id: upsertKnowledgeManagementDocument
    intent: Upsert a document in a custom external source
    question: How do I add a new document to a custom external source?
  - id: deleteKnowledgeManagementDocument
    intent: Delete a document from a custom external source
    question: How do I remove a document from a custom external source?
  - id: getKnowledgeManagementDocumentStatus
    intent: Check a document's processing status
    question: Has my document been processed yet?
  phrasing_ops: 8
  slug: talkdesk-knowledge-management-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Licenses Manager API
  phrasing_intents:
  - id: GetAccountLicenses
    intent: List account licenses
    question: Which licenses does my account hold, and when do they start and end?
  phrasing_ops: 1
  slug: talkdesk-licenses-manager-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Live API
  phrasing_intents:
  - id: live-subscriptions-post-2
    intent: Subscribe to a live stream
    question: How do I get real-time data from Talkdesk Live over HTTP?
  - id: live-subscriptions-subscription-id-get-2
    intent: Get a live subscription
    question: What queries does a live subscription include?
  - id: live-subscriptions-subscription-id-stream-get
    intent: Connect to a live stream
    question: How do I connect to the stream of a live subscription?
  - id: live-subscriptions-subscription-id-entries-id-put-2
    intent: Update a query in a live subscription
    question: Can I change the filters or parameters of a query in a live subscription?
  - id: live-queries-get-2
    intent: List live queries
    question: Which queries can I subscribe to in Talkdesk Live?
  phrasing_ops: 5
  slug: talkdesk-live-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.1"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Locations Directory API
  phrasing_intents:
  - id: getLocations
    intent: List locations in the directory
    question: Which locations are in the directory?
  - id: createLocations
    intent: Create a location
    question: How do I add a new clinic location to the directory?
  - id: deleteLocations
    intent: Delete several locations
    question: How do I remove multiple locations from the directory at once?
  - id: getLocationCities
    intent: List cities with locations
    question: Which cities have locations in the directory?
  - id: getLocationNames
    intent: List location names
    question: Which location names are in the locations directory?
  - id: getLocationsAgent
    intent: List locations for the agent view
    question: Which locations appear in the agent view of the directory?
  - id: getLocationsStaffView
    intent: Find staff by location for agent view
    question: Which staff members can I assign to a location for agent view?
  - id: getCustomerAddresses
    intent: List customer addresses
    question: What addresses are on file for a customer?
  phrasing_ops: 49
  slug: talkdesk-locations-directory-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk MCP OpenAPI Server API
  phrasing_intents:
  - id: PostMcpJsonRpc
    intent: Call an MCP tool over JSON-RPC
    question: How do I call a Talkdesk API operation through the MCP JSON-RPC endpoint?
  phrasing_ops: 1
  slug: talkdesk-mcp-openapi-server-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Messages API
  phrasing_intents:
  - id: messages-post
    intent: Send an SMS to a contact
    question: How do I send a text message to a customer's phone number?
  phrasing_ops: 1
  slug: talkdesk-messages-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Numbers API
  phrasing_intents:
  - id: getAccountNumbers
    intent: List account phone numbers
    question: Which phone numbers does my account own?
  - id: getNumberDetail
    intent: Get a phone number's details
    question: What are the details of a specific phone number?
  phrasing_ops: 2
  slug: talkdesk-numbers-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Omnichannel API
  phrasing_intents:
  - id: conversations-interactions-get
    intent: List interactions and messages in a time range
    question: How do I get all conversations that started between two dates?
  - id: interactions-interaction-id-actions-start-recording-post
    intent: Start recording an interaction
    question: How do I start recording a live conversation?
  - id: interactions-interaction-id-actions-pause-recording-post
    intent: Pause recording an interaction
    question: How do I pause a recording mid-conversation?
  - id: interactions-interaction-id-announcement-post
    intent: Play an announcement in an interaction
    question: How do I play a beep to tell a caller the conversation is being recorded?
  phrasing_ops: 4
  slug: talkdesk-omnichannel-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Outbound Notifications API
  phrasing_intents:
  - id: SendOutboundNotificationMessage
    intent: Send WhatsApp or SMS notifications at scale
    question: How do I send WhatsApp messages with rich media to many numbers at once?
  - id: OutboundNotificationsOptions
    intent: Check allowed methods on the outbound notifications endpoint
    question: Which HTTP methods does the outbound notifications endpoint accept?
  phrasing_ops: 2
  slug: talkdesk-outbound-notifications-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Phone Details API
  phrasing_intents:
  - id: phone-details-outbound-numbers-get
    intent: List phone numbers available for outbound
    question: Which phone numbers can an agent dial out from?
  - id: phone-details-numbers-get
    intent: List phone numbers on the account
    question: What phone numbers does my account have?
  - id: phone-details-numbers-id-get
    intent: Get a phone number's details
    question: What are the details of a specific phone number?
  phrasing_ops: 3
  slug: talkdesk-phone-details-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Phone Labels API
  phrasing_intents:
  - id: phone-labels-get
    intent: List phone labels
    question: What phone labels are configured for my account?
  - id: phone-labels-put
    intent: Update custom phone labels
    question: How do I replace the custom phone labels on my account?
  phrasing_ops: 2
  slug: talkdesk-phone-labels-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="NaN"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-half" viewBox="0 0 16 16"><path d="M5.354 5.119 7.538.792A.516.516 0 0 1 8 .5c.18
  name: Talkdesk Presence API
  phrasing_intents:
  - id: users-id-presence-get
    intent: Get a user's presence status
    question: Is a given agent on the phone or away right now?
  - id: users-id-presence-post
    intent: Subscribe to a user's presence
    question: How do I start receiving presence updates for an agent?
  - id: users-id-presence-status-put
    intent: Set a user's presence status
    question: How do I mark an agent as busy or on a call?
  - id: users-id-presence-occupancy-patch
    intent: Change a user's occupancy
    question: How do I change whether an agent is occupied?
  phrasing_ops: 4
  slug: talkdesk-presence-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Proactive Outbound Client Custom Automations API
  phrasing_intents:
  - id: v1-record-list-record-list-id-record-record-id-call-attempt-disposition-disposition-post
    intent: Record a callback attempt disposition
    question: How do I mark a callback attempt as completed in an outbound record list?
  - id: v1-record-list-record-list-id-record-record-id-schedule-callback-created-post
    intent: Record a callback was scheduled
    question: How do I record that a callback was scheduled for a contact?
  - id: v1-record-list-record-list-id-record-record-id-callback-attempt-disposition-disposition-post
    intent: Trigger a callback disposition on an outbound contact
    question: How do I flag an outbound callback as abandoned?
  phrasing_ops: 3
  slug: talkdesk-proactive-outbound-client-custom-automations-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.4"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Prompts API
  phrasing_intents:
  - id: createPrompt
    intent: Create a Studio audio prompt
    question: How do I upload a new audio prompt for Studio?
  - id: ListPrompts
    intent: List Studio audio prompts
    question: Which audio prompts have I uploaded to Studio?
  - id: getPromptById
    intent: Get a Studio prompt
    question: What file name and description does a Studio prompt have?
  - id: deletePromptById
    intent: Delete a Studio prompt
    question: How do I remove an old Studio prompt?
  - id: PartiallyUpdatesPrompt
    intent: Partially update a prompt
    question: How do I change just one field of an existing prompt?
  - id: updatePromptById
    intent: Replace a Studio prompt
    question: How do I replace an existing Studio prompt with a new file?
  - id: prompts-id-download-link-get
    intent: Generate a download link for a prompt
    question: How do I download a Studio prompt file?
  - id: GetUsageByPromptId
    intent: Get usage of a Studio prompt
    question: How many times has a Studio prompt been used?
  phrasing_ops: 12
  slug: talkdesk-prompts-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Queues API
  phrasing_intents:
  - id: GetAllQueues
    intent: List queues in the account
    question: Which queues are configured in my account?
  - id: PatchQueueGlobalPreferences
    intent: Enable or disable transfers into a queue
    question: How do I stop other queues from transferring interactions to my queue?
  - id: AssignUsersToQueues
    intent: Assign users to queues
    question: How do I add agents to a queue?
  - id: UnassignUsersToQueues
    intent: Remove users from queues
    question: How do I take agents off a queue?
  - id: GetQueueUsers
    intent: List users assigned to a queue
    question: Who is assigned to a particular queue?
  phrasing_ops: 5
  slug: talkdesk-queues-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Record Lists API
  phrasing_intents:
  - id: record-lists-get
    intent: List record lists
    question: Which contact lists exist in my account?
  - id: record-lists-post
    intent: Create a record list
    question: How do I create a new contact list for outbound campaigns?
  - id: record-lists-id-get
    intent: Get a record list's details
    question: What is the full configuration of a record list?
  - id: record-lists-id-patch
    intent: Update a record list's status
    question: How do I start processing a record list after uploading its CSV?
  - id: record-lists-id-records-id-record-get
    intent: Get one record in a list
    question: What are the details of a single contact record in a list?
  - id: record-lists-id-records-id-record-delete
    intent: Delete one record from a list
    question: How do I remove a single contact record from a record list?
  - id: record-lists-id-records-id-record-patch
    intent: Update one record in a list
    question: How do I change a contact's phone number or priority in a record list?
  - id: record-lists-id-records-get
    intent: List records in a record list
    question: What contacts are in a record list?
  phrasing_ops: 17
  slug: talkdesk-record-lists-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.2"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Recordings API
  phrasing_intents:
  - id: calls-call-id-recordings-get
    intent: List recordings of a call
    question: Which recordings exist for a specific call?
  - id: interactions-interaction-id-recordings-recording-id-delete
    intent: Delete a recording from an interaction
    question: How do I permanently delete one recording from an interaction?
  - id: recordings-id-get
    intent: Get a recording's details
    question: What are the details of a recording?
  - id: recordings-id-media-get
    intent: Play or download a recording file
    question: How do I play or download a recording file?
  phrasing_ops: 4
  slug: talkdesk-recordings-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="6.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Reporting Custom Fields API
  phrasing_intents:
  - id: interaction-custom-fields-post
    intent: Publish custom fields for an interaction
    question: How do I attach custom fields to an interaction?
  phrasing_ops: 1
  slug: talkdesk-reporting-custom-fields-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Retail Experience Cloud Bridge API
  phrasing_intents:
  - id: erc-ecommerce-customers-customer-id-get
    intent: Get a customer's details
    question: How do I look up a customer's profile from their ID?
  - id: erc-ecommerce-customers-customer-id-orders-get
    intent: List a customer's orders
    question: What orders has a customer placed?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-get
    intent: Get one customer order
    question: How do I see the details of a single order for a customer?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-patch
    intent: Add tags to a customer order
    question: Can I tag a customer's order so it shows up in reports?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-items-get
    intent: List the items in a customer order
    question: Which products are in a customer's order?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-items-cancel-put
    intent: Cancel items from a customer order
    question: How do I cancel specific items from a customer's order?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-change-shipping-address-post
    intent: Change a customer order's shipping address
    question: Can I change the shipping address on a customer's order?
  - id: erc-ecommerce-customers-customer-id-orders-order-id-cancel-post
    intent: Cancel a customer order
    question: How do I cancel a customer's order?
  phrasing_ops: 47
  slug: talkdesk-retail-experience-cloud-bridge-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.9"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Retail Experience Cloud Integrations API
  phrasing_intents:
  - id: erc-ecommerce-connections-customers-customer-id-orders-order-id-cancel-post
    intent: Cancel a customer's order
    question: How do I cancel a customer's order in Talkdesk Retail Experience Cloud?
  - id: erc-ecommerce-connections-customers-customer-id-orders-order-id-change-shipping-address-post
    intent: Change a customer's order shipping address
    question: How do I change the shipping address on a customer's order?
  - id: erc-ecommerce-connections-customers-customer-id-shipments-get
    intent: Get a customer's shipments
    question: What shipments have been made for a customer?
  - id: erc-ecommerce-connections-customers-customer-id-shipments-schedule-post
    intent: Schedule a customer's shipment slot
    question: How do I schedule a delivery slot for a customer's order?
  - id: erc-ecommerce-connections-customers-customer-id-get
    intent: Get a customer
    question: How do I look up a customer's profile by id?
  - id: erc-ecommerce-connections-customers-customer-id-orders-get
    intent: List a customer's orders
    question: Which orders has a customer placed?
  - id: erc-ecommerce-connections-customers-customer-id-most-recent-order-get
    intent: Get a customer's most recent order
    question: What was the most recent order a customer placed?
  - id: erc-ecommerce-connections-customers-shipments-available-slots-get
    intent: Get available delivery slots for a customer
    question: What delivery slots are still available for a customer?
  phrasing_ops: 12
  slug: talkdesk-retail-experience-cloud-integrations-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.8"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Schedule Callbacks API
  phrasing_intents:
  - id: listScheduledCallbacks
    intent: List scheduled callbacks
    question: Which callbacks are scheduled for a given phone number?
  - id: createScheduledCallback
    intent: Schedule a callback
    question: How do I schedule a callback for a contact?
  - id: schedule-callbacks-id-delete
    intent: Cancel a scheduled callback
    question: How do I cancel a callback that is no longer needed?
  - id: schedule-callbacks-id-patch
    intent: Update a scheduled callback
    question: Can I reschedule a callback or change its agent assignment?
  - id: schedule-callbacks-id-get
    intent: Get a scheduled callback
    question: What is the status and timestamps of one callback?
  phrasing_ops: 5
  slug: talkdesk-schedule-callbacks-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Schedule Event Import API
  phrasing_intents:
  - id: PostScheduleEventImport
    intent: Import agent schedule events from a CSV
    question: How do I sync shifts, time off and breaks from my HR system into Talkdesk?
  - id: GetScheduleEventImport
    intent: Check a schedule import's status and errors
    question: Has my schedule import finished, and did it find any invalid rows?
  phrasing_ops: 2
  slug: talkdesk-schedule-event-import-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.7"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Scheduled Time Off API
  phrasing_intents:
  - id: DeleteTimeOffAionExternal
    intent: Delete an external time off
    question: How does an external system remove a time off entry?
  - id: UpdateTimeOffAionExternal
    intent: Update an external time off
    question: Can an external system change the dates of a time off?
  - id: CreateTimeOffAionExternal
    intent: Create an external time off
    question: How does an external system add a time off for an agent?
  - id: GetAgentCalendarSchedule
    intent: Get an agent's schedule as iCalendar
    question: Can an agent share their schedule as an iCalendar file?
  phrasing_ops: 4
  slug: talkdesk-scheduled-time-off-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="6.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk SCIM API
  phrasing_intents:
  - id: scim-users-get
    intent: List users in the account
    question: How do I pull all the users from my Talkdesk account?
  - id: users_create
    intent: Create a user
    question: How do I provision a new user in Talkdesk?
  - id: users_delete
    intent: Delete a user
    question: How do I remove a user from the account?
  - id: scim-users-user-id-get
    intent: Get a user's details
    question: How do I look up one user's profile?
  - id: users_patch
    intent: Partially update a user
    question: How do I change a few fields on a SCIM user without resending the whole user?
  - id: users_update
    intent: Replace a user's attributes
    question: How do I overwrite all of a user's fields at once?
  - id: getGroups
    intent: List groups in the account
    question: Which groups exist in my account?
  - id: getGroup
    intent: Get a group's details
    question: How do I look up one group's details?
  phrasing_ops: 13
  slug: talkdesk-scim-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Seat Manager API
  phrasing_intents:
  - id: GetLicenseSeats
    intent: List the seats on a license
    question: Which users hold seats on a given license?
  - id: AssignLicenseSeat
    intent: Assign a license seat to a user
    question: How do I give a user a seat on a license?
  - id: RemoveLicenseSeat
    intent: Remove a user's license seat
    question: How do I take a user's seat off a license?
  - id: BulkManageLicenseSeats
    intent: Assign and release many license seats at once
    question: Can I assign seats to several users and release others in one call?
  - id: GetLicenseUsers
    intent: List users with a seat flag
    question: Which users on a license have a seat assigned?
  - id: GetAssetSeatUsers
    intent: List users assigned seats on an asset
    question: Who holds seats on a given application asset?
  - id: RemoveUserSeats
    intent: Remove all of a user's seats
    question: How do I remove every seat a user holds across licenses?
  - id: AssignAccountSeats
    intent: Assign seats to users from any available license
    question: Can I assign seats to users from any license that still has seats?
  phrasing_ops: 8
  slug: talkdesk-seat-manager-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Simulated Email API
  phrasing_intents:
  - id: emails-simulation-message
    intent: Send a simulated email to an agent
    question: How do I send a simulated email to an agent for testing?
  phrasing_ops: 1
  slug: talkdesk-simulated-email-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Studio Callback API
  phrasing_intents:
  - id: studio-callbacks-get
    intent: List Studio callbacks
    question: Which Studio callbacks are scheduled to be called?
  phrasing_ops: 1
  slug: talkdesk-studio-callback-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.6"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Usage-Manager API
  phrasing_intents:
  - id: account-wallets-get
    intent: List account wallets
    question: Which credit wallets exist in my account?
  - id: account-wallets-name-get
    intent: Get an account wallet
    question: What are the details of one named wallet?
  - id: account-bucket-configurations-get
    intent: List account bucket configurations
    question: Which bucket configurations are set up for my account?
  phrasing_ops: 3
  slug: talkdesk-usage-manager-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk User Status API
  phrasing_intents:
  - id: ccaas-users-id-status-put
    intent: Set one agent's availability status
    question: How do I make one agent available or away through the API?
  - id: ccaas-users-status-post
    intent: Get the status of several agents
    question: How do I check which agents are available right now?
  phrasing_ops: 2
  slug: talkdesk-user-status-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.7"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Users API
  phrasing_intents:
  - id: users_list
    intent: List users
    question: Which users are active in my Talkdesk account?
  - id: users_get
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: users-user-id-integrations-integration-name-post
    intent: Set a user's external id from an integration
    question: How do I link a user to an external id from an integration?
  - id: users_current_get
    intent: Get my own user info
    question: How do I get the user info for the signed-in user?
  - id: users-email-recordings-pause-post
    intent: Pause a recording for a contact
    question: How do I pause a recording for a contact person?
  - id: users-email-recordings-start-post
    intent: Start a recording for a contact
    question: How do I start recording an interaction for a contact?
  - id: users-id-disposition-settings-patch
    intent: Update a user's disposition settings
    question: How do I turn on after-call work for a user?
  phrasing_ops: 7
  slug: talkdesk-users-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Voicemails API
  phrasing_intents:
  - id: voicemails-get
    intent: List voicemails
    question: Which voicemails are still open on my account?
  - id: GetVoicemail
    intent: Get a voicemail
    question: What does a specific voicemail say?
  - id: voicemails-voicemail-id-patch
    intent: Resolve or reassign a voicemail
    question: How do I mark a voicemail as resolved?
  - id: GetVoicemailTranscription
    intent: Get a voicemail's transcription
    question: What does the transcription of a voicemail say?
  phrasing_ops: 4
  slug: talkdesk-voicemails-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="6.0"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk Webhook Trigger API
  phrasing_intents:
  - id: postTrigger
    intent: Register a webhook trigger for an event
    question: How do I get Talkdesk to send a webhook when a contact is created?
  - id: deleteTrigger
    intent: Delete a webhook trigger
    question: How do I stop receiving webhooks for a specific event?
  phrasing_ops: 2
  slug: talkdesk-webhook-trigger-api-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="4.7"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk WFM API
  phrasing_intents:
  - id: uploadHistoryImport
    intent: Import historical forecast data from a CSV
    question: Can I load a CSV of past forecast data into agent forecasting?
  - id: GetHistoryImport
    intent: Get a time series history import
    question: Has my historical time series import finished?
  - id: uploadForecastImport
    intent: Import a forecast CSV for the account
    question: How do I upload a forecast CSV with offered volume and AHT for the account?
  - id: getForecastImportStatus
    intent: Get a forecast import's status
    question: Has my forecast import completed?
  phrasing_ops: 4
  slug: talkdesk-wfm-api
- baseURL: https://api.talkdeskapp.com
  baseurl_source: declared
  description: <span title="5.5"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" class="bi bi-star-fill" viewBox="0 0 16 16"><path d="M3.612 15.443c-.386.198-.824-.149-.746-.592l.8
  name: Talkdesk WFM Request Management API
  phrasing_intents:
  - id: PutTimeOffBalanceExternal
    intent: Import time off balances
    question: How do I import time off balances from an external HR system?
  - id: DeleteTimeOffBalanceExternal
    intent: Delete a time off balance
    question: How do I remove a time off balance an external system sent?
  phrasing_ops: 2
  slug: talkdesk-wfm-request-management-api-api
artifact_total: 95
asyncapis:
- description: AsyncAPI 2.6 description of Talkdesk's publicly documented outbound webhook surface. Talkdesk does not publish a single unified "Subscriptions Service" catalog of events such as call_started / call_en
  name: Talkdesk Webhook Surface
  slug: talkdesk-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/talkdesk/capabilities/talkdesk-capability-edges.yml
  title: Talkdesk Business Capability Map
  type: CapabilityMap
  url: capabilities/talkdesk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/talkdesk/agentic-access/talkdesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talkdesk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/talkdesk/rate-limits/talkdesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talkdesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talkdesk/plans/talkdesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talkdesk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/rules/talkdesk-rules.yml
  title: ''
  type: Spectral
  url: rules/talkdesk-rules.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/rules/talkdesk-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/talkdesk-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/vocabulary/talkdesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talkdesk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talkdesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/asyncapi/talkdesk-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/talkdesk-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/components/talkdesk-components.yml
  title: ''
  type: Components
  url: components/talkdesk-components.yml
- group: operate
  href: https://artifacts.apis.io/talkdesk/changelog/talkdesk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/talkdesk-changelog.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/conventions/talkdesk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/talkdesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/conventions/talkdesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talkdesk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/talkdesk/security/talkdesk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/talkdesk-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/talkdesk/lifecycle/talkdesk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/talkdesk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/lifecycle/talkdesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/talkdesk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/errors/talkdesk-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkdesk-error-codes.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/errors/talkdesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkdesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkdesk/conformance/talkdesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkdesk-conformance.yml
- group: other
  href: https://artifacts.apis.io/talkdesk/overlays/talkdesk-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talkdesk-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/talkdesk/llms/talkdesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkdesk-llms.txt
- group: auth
  href: https://artifacts.apis.io/talkdesk/well-known/talkdesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talkdesk-security.txt
- group: agent
  href: https://artifacts.apis.io/talkdesk/well-known/talkdesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talkdesk-well-known.yml
- group: other
  href: https://artifacts.apis.io/talkdesk/hosts/talkdesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talkdesk-hosts.yml
- group: build
  href: https://artifacts.apis.io/talkdesk/integrations/talkdesk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/talkdesk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/talkdesk/vendors/talkdesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talkdesk-vendors.yml
- group: build
  href: https://artifacts.apis.io/talkdesk/packages/talkdesk-packages.yml
  title: ''
  type: SDKs
  url: packages/talkdesk-packages.yml
- group: build
  href: https://artifacts.apis.io/talkdesk/packages/talkdesk-packages.yml
  title: ''
  type: Packages
  url: packages/talkdesk-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.talkdesk.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/talkdesk/scopes/talkdesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/talkdesk-scopes.yml
- group: auth
  href: https://artifacts.apis.io/talkdesk/authentication/talkdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkdesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talkdesk/security/talkdesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/talkdesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/talkdesk/security/talkdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkdesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.talkdesk.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.talkdesk.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talkdesk.com
- group: operate
  title: ''
  type: Support
  url: https://support.talkdesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talkdesk.com/terms-of-service/
- group: commercial
  title: ''
  type: Legal
  url: https://www.talkdesk.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talkdesk.com/terms-of-service/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://www.talkdesk.com/blog/
- group: other
  href: https://artifacts.apis.io/talkdesk/privacy/talkdesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talkdesk-privacy-policy.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.talkdesk.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.talkdesk.com/docs/partner-starting-point
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.talkdesk.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.talkdesk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.talkdesk.com/pricing-cxa/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Talkdesk
- group: company
  title: ''
  type: Newsroom
  url: https://www.talkdesk.com/news-and-press/press-releases/
created: '2026-05-30'
description: 'Talkdesk is a cloud contact center platform with Customer Experience Automation (CXA) capabilities including omnichannel engagement, workforce engagement management, quality management, analytics, and a marketplace of partner integrations. The Talkdesk developer surface exposes REST APIs and webhook delivery across three documented webhook services: the Events API (partner-app lifecycle events signed with ECDSA), the Webhook Trigger API (Talkdesk Connections triggers for call, agent, contact, and note events), and the Automated Notifications bridge for Digital Connect (DCE). This index currently models the webhook surface as an AsyncAPI 2.6 document.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talkdesk.png
layout: provider
modified: '2026-11-11'
name: Talkdesk
nav: Providers
network: true
overview: 'Talkdesk publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including Authentication API, Webhook Surface, Accounts API, and 79 more. Tagged areas include Contact Center, CCaaS, Voice, Webhook, and Event.


  The Talkdesk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Talkdesk''s developer surface includes changelog, authentication, documentation, support, legal docs, engineering blog, API reference, and 42 more developer resources.'
plans:
- name: Talkdesk Plans Pricing
  plan_count: 5
  slug: talkdesk-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Talkdesk Rate Limits
  slug: talkdesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Talkdesk — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: talkdesk-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Talkdesk API Rules
  rule_count: 64
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 20
  slug: talkdesk-rules
scopes:
- name: Talkdesk Scopes
  scope_count: 268
  slug: talkdesk-scopes
  summary_line: 268 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 59.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.83
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 60.7
    developer_ergonomics: 58.7
    discoverability: 83.9
    operational_transparency: 69.0
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 81
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/talkdesk/talkdesk-2026-06-20T194911.png
security:
- kind: authentication
  name: Talkdesk Authentication
  slug: talkdesk-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Talkdesk Domain Security
  slug: talkdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Talkdesk Vulnerability Disclosure
  slug: talkdesk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: talkdesk-manage-cases
  slug: talkdesk-manage-cases
  url: https://artifacts.apis.io/talkdesk/skills/talkdesk-manage-cases.md
- name: talkdesk-query-data-search
  slug: talkdesk-query-data-search
  url: https://artifacts.apis.io/talkdesk/skills/talkdesk-query-data-search.md
- name: talkdesk-schedule-callbacks
  slug: talkdesk-schedule-callbacks
  url: https://artifacts.apis.io/talkdesk/skills/talkdesk-schedule-callbacks.md
slug: talkdesk
tags:
- Contact Center
- CCaaS
- Voice
- Webhook
- Event
- Telephony
- Customer Experience
- Digital Connect
- App Connect
- Customer Service
website: https://www.talkdesk.com
---
