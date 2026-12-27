---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.outreach.ai/pricing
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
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
- acting_count: 160
  human_in_the_loop: 0
  name: Outreach Agentic Access
  operation_count: 253
  slug: outreach-agentic-access
  summary_line: 253 operations · 160 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server exposing Outreach as 41 agent tools (27 read, 11 write, 3 schema introspection) over streamable HTTP, authorized by OAuth 2.1 with PKCE and RFC 7591 Dynamic Client
  name: Outreach MCP Server
  slug: outreach-mcp-server
- description: Client extensibility surface for embedding a web application inside the Outreach client — shell, tab and tile web-widget extensions, a text-editor extension, activity-feed custom events and a mailing-
  name: Outreach Client Extensions API
  slug: outreach-client-extensions-api
- description: Read-only access to an organization's Outreach data through Snowflake secure data sharing and Delta Sharing, in a ready-to-query format with no data copy or custom pipeline. Roughly 60 documented tabl
  name: Outreach Data Sharing
  slug: outreach-data-sharing
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: Event-driven webhook deliveries for accounts, calls, contacts, email addresses, imports, Kaia recordings, mailings, opportunities, opportunity prospect roles, prospects, sequences, sequence states, ta
  name: Outreach Webhooks
  slug: outreach-webhooks
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/account" /> ## Account Relationships <SchemaDefinition schemaRef="#/components/schemas/accountRelationships" /> ## Account Resource Metadata | **METAD'
  name: Outreach Account API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts
    question: Which accounts exist in Outreach?
  - id: postAccounts
    intent: Create an account
    question: How do I create a new account?
  - id: deleteAccountsById
    intent: Delete an account
    question: How do I delete an account?
  - id: getAccountsById
    intent: Get an account
    question: How do I look up one account by ID?
  - id: patchAccountsById
    intent: Update an account
    question: How do I update an existing account?
  phrasing_ops: 5
  slug: outreach-account-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/accountNote" /> ## Account Note Relationships <SchemaDefinition schemaRef="#/components/schemas/accountNoteRelationships" /> ## ⌵ Account Note Actions'
  name: Outreach Account Note API
  phrasing_intents:
  - id: getAccountNotes
    intent: List notes on accounts
    question: What notes have been recorded on our accounts?
  - id: postAccountNotes
    intent: Add a note to an account
    question: How do I record a note on an account?
  - id: deleteAccountNotesById
    intent: Delete an account note
    question: How do I remove a note from an account?
  - id: getAccountNotesById
    intent: Get an account note
    question: What does a specific account note say?
  - id: patchAccountNotesById
    intent: Edit an account note
    question: Can I edit the text of an account note?
  phrasing_ops: 5
  slug: outreach-account-note-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/auditLog" /> ## Audit Log Custom Filters | **NAME**| **VALUE TYPE** | **VALUE KIND** | **VALUE LENGTH** | | --- | --- | --- | --- | | agentEmail | str'
  name: Outreach Audit Log API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who changed what in Outreach recently?
  phrasing_ops: 1
  slug: outreach-audit-log-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/batch" /> ## Batch Relationships <SchemaDefinition schemaRef="#/components/schemas/batchRelationships" /> ## Batch Resource Metadata | **METADATA NAME'
  name: Outreach Batch API
  phrasing_intents:
  - id: getBatches
    intent: List account and prospect batches
    question: Which account and prospect batches have been run?
  - id: getBatchesById
    intent: Get an account or prospect batch
    question: What is in a particular account or prospect batch?
  - id: postBatchesByIdActionsCancel
    intent: Cancel an account or prospect batch
    question: Can I cancel a batch of account or prospect changes?
  - id: postBatchesByIdActionsConfirm
    intent: Confirm an account or prospect batch
    question: Can I confirm a batch of account or prospect changes?
  - id: postBatchesActionsAccountAddTags
    intent: Add tags to accounts in a batch
    question: Can I tag many accounts in one batch?
  - id: postBatchesActionsAccountsAddAssignments
    intent: Assign users to accounts in a batch
    question: Can I assign several users to accounts in one batch?
  - id: postBatchesActionsAccountsAssignOwner
    intent: Assign an owner to accounts in a batch
    question: Can I make one user the owner of many accounts in a batch?
  - id: postBatchesActionsAccountsBulkModify
    intent: Modify accounts in a batch
    question: Can I change several account fields in one batch?
  phrasing_ops: 27
  slug: outreach-batch-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/batchItem" /> ## Batch Item Relationships <SchemaDefinition schemaRef="#/components/schemas/batchItemRelationships" /> ## ⌵ Batch Item Actions'
  name: Outreach Batch Item API
  phrasing_intents:
  - id: getBatchItems
    intent: List batch items
    question: Which batch items have been processed?
  - id: getBatchItemsById
    intent: Get a batch item
    question: How do I check the status of one batch item?
  phrasing_ops: 2
  slug: outreach-batch-item-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/call" /> ## Call Relationships <SchemaDefinition schemaRef="#/components/schemas/callRelationships" /> ## Call Resource Metadata | **METADATA NAME**| '
  name: Outreach Call API
  phrasing_intents:
  - id: getCalls
    intent: List calls
    question: What calls have been logged in Outreach?
  - id: postCalls
    intent: Log a new call
    question: How do I log a phone call in Outreach?
  - id: deleteCallsById
    intent: Delete a call
    question: How do I delete a call I logged by mistake?
  - id: getCallsById
    intent: Get a call
    question: How do I look up one call by its ID?
  phrasing_ops: 4
  slug: outreach-call-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/callDisposition" /> ## Call Disposition Relationships <SchemaDefinition schemaRef="#/components/schemas/callDispositionRelationships" /> ## Call Dispo'
  name: Outreach Call Disposition API
  phrasing_intents:
  - id: getCallDispositions
    intent: List call dispositions
    question: What call dispositions are available for my account?
  - id: postCallDispositions
    intent: Create a call disposition
    question: How do I add a new disposition reason to my account?
  - id: deleteCallDispositionsById
    intent: Delete a call disposition
    question: How do I remove a disposition reason from my account?
  - id: getCallDispositionsById
    intent: Get a call disposition
    question: What are the details of one call disposition?
  - id: patchCallDispositionsById
    intent: Update a call disposition
    question: Can I rename or edit an existing call disposition?
  phrasing_ops: 5
  slug: outreach-call-disposition-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/callPurpose" /> ## Call Purpose Relationships <SchemaDefinition schemaRef="#/components/schemas/callPurposeRelationships" /> ## Call Purpose Resource '
  name: Outreach Call Purpose API
  phrasing_intents:
  - id: getCallPurposes
    intent: List call purposes
    question: What call purposes are available for sales reps to use?
  - id: postCallPurposes
    intent: Create a call purpose
    question: How do I add a new call purpose for reps to pick from?
  - id: deleteCallPurposesById
    intent: Delete a call purpose
    question: How do I remove a call purpose reps no longer use?
  - id: getCallPurposesById
    intent: Get a call purpose
    question: What are the details of one call purpose?
  - id: patchCallPurposesById
    intent: Update a call purpose
    question: Can I rename or edit an existing call purpose?
  phrasing_ops: 5
  slug: outreach-call-purpose-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/complianceRequest" /> ## Compliance Request Relationships <SchemaDefinition schemaRef="#/components/schemas/complianceRequestRelationships" /> ## ⌵ Co'
  name: Outreach Compliance Request API
  phrasing_intents:
  - id: getComplianceRequests
    intent: List compliance requests
    question: Which compliance requests have been submitted?
  - id: postComplianceRequests
    intent: Submit a compliance request
    question: How do I submit a compliance request for a contact?
  - id: getComplianceRequestsById
    intent: Get a compliance request
    question: How do I look up one compliance request by ID?
  phrasing_ops: 3
  slug: outreach-compliance-request-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/contentCategory" /> ## Content Category Relationships <SchemaDefinition schemaRef="#/components/schemas/contentCategoryRelationships" /> ## Content Ca'
  name: Outreach Content Category API
  phrasing_intents:
  - id: getContentCategories
    intent: List content categories
    question: What content categories are defined for my account?
  - id: postContentCategories
    intent: Create a content category
    question: How do I add a new content category?
  - id: deleteContentCategoriesById
    intent: Delete a content category
    question: How do I delete a content category?
  - id: getContentCategoriesById
    intent: Get a content category
    question: What are the details of one content category?
  - id: patchContentCategoriesById
    intent: Update a content category
    question: Can I rename or edit an existing content category?
  phrasing_ops: 5
  slug: outreach-content-category-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/contentCategoryMembership" /> ## Content Category Membership Relationships <SchemaDefinition schemaRef="#/components/schemas/contentCategoryMembership'
  name: Outreach Content Category Membership API
  phrasing_intents:
  - id: getContentCategoryMemberships
    intent: List content category memberships
    question: Which content categories is a given item a member of?
  - id: postContentCategoryMemberships
    intent: Add an item to a content category
    question: How do I put a piece of content into a content category?
  - id: deleteContentCategoryMembershipsById
    intent: Remove an item from a content category
    question: How do I take content out of a content category?
  - id: getContentCategoryMembershipsById
    intent: Get one content category membership
    question: What does a single content category membership record contain?
  phrasing_ops: 4
  slug: outreach-content-category-membership-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/contentCategoryOwnership" /> ## Content Category Ownership Relationships <SchemaDefinition schemaRef="#/components/schemas/contentCategoryOwnershipRel'
  name: Outreach Content Category Ownership API
  phrasing_intents:
  - id: getContentCategoryOwnerships
    intent: List content category ownerships
    question: Who owns each content category in Outreach?
  - id: postContentCategoryOwnerships
    intent: Assign content category ownership
    question: How do I assign a person or team as the owner of a content category?
  - id: deleteContentCategoryOwnershipsById
    intent: Remove a content category ownership
    question: How do I remove an owner from a content category?
  phrasing_ops: 3
  slug: outreach-content-category-ownership-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/customDuty" /> ## ⌵ Custom Duty Actions'
  name: Outreach Custom Duty API
  phrasing_intents:
  - id: postCustomDuties
    intent: Create a custom duty
    question: How do I add a new custom duty to a contact?
  phrasing_ops: 1
  slug: outreach-custom-duty-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/duty" /> ## ⌵ Duty Actions'
  name: Outreach Duty API
  phrasing_intents:
  - id: getDuties
    intent: List duties
    question: What duties are assigned to me?
  phrasing_ops: 1
  slug: outreach-duty-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/emailAddress" /> ## Email Address Relationships <SchemaDefinition schemaRef="#/components/schemas/emailAddressRelationships" /> ## Email Address Resou'
  name: Outreach Email Address API
  phrasing_intents:
  - id: getEmailAddresses
    intent: List email addresses
    question: Which email addresses are configured in Outreach?
  - id: postEmailAddresses
    intent: Create an email address
    question: How do I add a new email address?
  - id: deleteEmailAddressesById
    intent: Delete an email address
    question: How do I remove an email address?
  - id: getEmailAddressesById
    intent: Get an email address
    question: What are the details of one email address?
  - id: patchEmailAddressesById
    intent: Update an email address
    question: How do I edit an existing email address?
  phrasing_ops: 5
  slug: outreach-email-address-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/event" /> ## Event Relationships <SchemaDefinition schemaRef="#/components/schemas/eventRelationships" /> ## Event Resource Metadata | **METADATA NAME'
  name: Outreach Event API
  phrasing_intents:
  - id: getEvents
    intent: List events
    question: What events have happened in Outreach recently?
  - id: getEventsById
    intent: Get an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: outreach-event-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/favorite" /> ## Favorite Relationships <SchemaDefinition schemaRef="#/components/schemas/favoriteRelationships" /> ## Favorite Resource Metadata | **M'
  name: Outreach Favorite API
  phrasing_intents:
  - id: getFavorites
    intent: List my saved favorites
    question: Which saved favorites do I have in Outreach?
  - id: postFavorites
    intent: Save a favorite
    question: How do I save a favorite item?
  - id: deleteFavoritesById
    intent: Delete a favorite
    question: How do I remove a saved favorite?
  - id: getFavoritesById
    intent: Get a favorite by ID
    question: How do I look up one favorite by its ID?
  phrasing_ops: 4
  slug: outreach-favorite-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/import" /> ## Import Relationships <SchemaDefinition schemaRef="#/components/schemas/importRelationships" /> ## Import Resource Metadata | **METADATA '
  name: Outreach Import API
  phrasing_intents:
  - id: getImportsById
    intent: Get an import by ID
    question: How do I look up an import I already created?
  - id: postImportsActionsAccountsImport
    intent: Import accounts from a file
    question: How do I import a CSV of company accounts into Outreach?
  - id: postImportsActionsBulkUpsert
    intent: Bulk upsert API v2 objects
    question: How do I sync many API v2 objects into Outreach at once?
  - id: postImportsActionsCustomObjectBulkUpsert
    intent: Upsert records into a custom object
    question: How do I import records into a custom object?
  - id: postImportsActionsGenerateUploadLink
    intent: Generate a link to upload a file
    question: How do I get a URL where I can upload a file for import?
  - id: postImportsActionsProspectsImport
    intent: Import prospects from a file
    question: How do I import a list of prospects from a file?
  - id: postImportsActionsValidateUpload
    intent: Validate an uploaded import file
    question: How do I check that an uploaded file is valid before importing it?
  phrasing_ops: 7
  slug: outreach-import-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/kaiaRecording" /> ## Kaia Recording Relationships <SchemaDefinition schemaRef="#/components/schemas/kaiaRecordingRelationships" /> ## ⌵ Kaia Recording'
  name: Outreach Kaia Recording API
  phrasing_intents:
  - id: getKaiaRecordings
    intent: List Kaia recordings
    question: Which Kaia recordings are available for my account?
  - id: getKaiaRecordingsById
    intent: Get a Kaia recording
    question: How do I fetch one Kaia recording by its ID?
  phrasing_ops: 2
  slug: outreach-kaia-recording-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/kaiaVoiceImport" /> ## ⌵ Kaia Voice Import Actions'
  name: Outreach Kaia Voice Import API
  phrasing_intents:
  - id: postKaiaVoiceImports
    intent: Import a Kaia voice call log
    question: How do I import a Kaia voice call log into Outreach?
  phrasing_ops: 1
  slug: outreach-kaia-voice-import-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/mailAlias" /> ## Mail Alias Relationships <SchemaDefinition schemaRef="#/components/schemas/mailAliasRelationships" /> ## ⌵ Mail Alias Actions'
  name: Outreach Mail Alias API
  phrasing_intents:
  - id: getMailAliases
    intent: List mail aliases
    question: Which email aliases are configured for my account?
  - id: getMailAliasesById
    intent: Get a mail alias
    question: How do I look up one email alias by its ID?
  phrasing_ops: 2
  slug: outreach-mail-alias-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/mailbox" /> ## Mailbox Relationships <SchemaDefinition schemaRef="#/components/schemas/mailboxRelationships" /> ## Mailbox Resource Metadata | **METAD'
  name: Outreach Mailbox API
  phrasing_intents:
  - id: getMailboxes
    intent: List mailboxes
    question: Which mailboxes are configured in Outreach?
  - id: postMailboxes
    intent: Create a mailbox
    question: How do I add a new mailbox?
  - id: deleteMailboxesById
    intent: Delete a mailbox
    question: How do I remove a mailbox?
  - id: getMailboxesById
    intent: Get a mailbox
    question: What are the settings of one mailbox?
  - id: patchMailboxesById
    intent: Update a mailbox
    question: How do I change a mailbox's settings?
  - id: postMailboxesByIdActionsLinkEwsMasterAccount
    intent: Link a mailbox to an EWS master account
    question: How do I connect a mailbox to an Exchange Web Services master account?
  - id: postMailboxesByIdActionsTestSend
    intent: Test sending from a mailbox
    question: Can I test that a mailbox can actually send emails?
  - id: postMailboxesByIdActionsTestSync
    intent: Test syncing from a mailbox
    question: Can I check whether a mailbox is syncing emails?
  phrasing_ops: 9
  slug: outreach-mailbox-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/mailing" /> ## Mailing Relationships <SchemaDefinition schemaRef="#/components/schemas/mailingRelationships" /> ## Mailing Resource Metadata | **METAD'
  name: Outreach Mailing API
  phrasing_intents:
  - id: getMailings
    intent: List email mailings
    question: Which email mailings have been sent?
  - id: postMailings
    intent: Create an email mailing
    question: How do I create a new email mailing?
  - id: getMailingsById
    intent: Get an email mailing
    question: How do I look up one email mailing by ID?
  phrasing_ops: 3
  slug: outreach-mailing-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/opportunity" /> ## Opportunity Relationships <SchemaDefinition schemaRef="#/components/schemas/opportunityRelationships" /> ## Opportunity Resource Me'
  name: Outreach Opportunity API
  phrasing_intents:
  - id: getOpportunities
    intent: List opportunities
    question: What opportunities are in my pipeline?
  - id: postOpportunities
    intent: Create an opportunity
    question: How do I create a new opportunity from a lead?
  - id: deleteOpportunitiesById
    intent: Delete an opportunity
    question: How do I remove an opportunity I no longer need?
  - id: getOpportunitiesById
    intent: Get an opportunity
    question: What are the details of one opportunity?
  - id: patchOpportunitiesById
    intent: Update an opportunity
    question: Can I change the stage or close date of an opportunity?
  phrasing_ops: 5
  slug: outreach-opportunity-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/opportunityProspectRole" /> ## Opportunity Prospect Role Relationships <SchemaDefinition schemaRef="#/components/schemas/opportunityProspectRoleRelati'
  name: Outreach Opportunity Prospect Role API
  phrasing_intents:
  - id: getOpportunityProspectRoles
    intent: List opportunity prospect roles
    question: Which roles are set up for opportunity prospect roles?
  - id: postOpportunityProspectRoles
    intent: Create an opportunity prospect role
    question: How do I add a new role to an opportunity prospect?
  - id: deleteOpportunityProspectRolesById
    intent: Delete an opportunity prospect role
    question: How do I remove a role from an opportunity prospect?
  - id: getOpportunityProspectRolesById
    intent: Get an opportunity prospect role
    question: What are the details of one opportunity prospect role?
  - id: patchOpportunityProspectRolesById
    intent: Update an opportunity prospect role
    question: Can I change the details of an existing opportunity prospect role?
  phrasing_ops: 5
  slug: outreach-opportunity-prospect-role-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/opportunityStage" /> ## Opportunity Stage Relationships <SchemaDefinition schemaRef="#/components/schemas/opportunityStageRelationships" /> ## Opportu'
  name: Outreach Opportunity Stage API
  phrasing_intents:
  - id: getOpportunityStages
    intent: List opportunity stages
    question: What opportunity stages are defined in my account?
  - id: postOpportunityStages
    intent: Create an opportunity stage
    question: How do I add a new stage to the deal pipeline?
  - id: deleteOpportunityStagesById
    intent: Delete an opportunity stage
    question: How do I remove a stage from the deal pipeline?
  - id: getOpportunityStagesById
    intent: Get an opportunity stage
    question: What are the details of one opportunity stage?
  - id: patchOpportunityStagesById
    intent: Update an opportunity stage
    question: How do I rename or reorder an existing opportunity stage?
  phrasing_ops: 5
  slug: outreach-opportunity-stage-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/orgSetting" /> ## ⌵ Org Setting Actions'
  name: Outreach Org Setting API
  phrasing_intents:
  - id: getOrgSettingsById
    intent: Get an organization setting
    question: What is configured in my organization's settings?
  - id: patchOrgSettingsById
    intent: Update an organization setting
    question: How do I change a setting in my organization's settings?
  phrasing_ops: 2
  slug: outreach-org-setting-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/persona" /> ## Persona Relationships <SchemaDefinition schemaRef="#/components/schemas/personaRelationships" /> ## Persona Resource Metadata | **METAD'
  name: Outreach Persona API
  phrasing_intents:
  - id: getPersonas
    intent: List personas
    question: What personas have been defined in Outreach?
  - id: postPersonas
    intent: Create a persona
    question: How do I create a new persona?
  - id: deletePersonasById
    intent: Delete a persona
    question: How do I delete a persona?
  - id: getPersonasById
    intent: Get a persona
    question: How do I look up one persona by ID?
  - id: patchPersonasById
    intent: Update a persona
    question: How do I edit an existing persona?
  phrasing_ops: 5
  slug: outreach-persona-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/phoneNumber" /> ## Phone Number Relationships <SchemaDefinition schemaRef="#/components/schemas/phoneNumberRelationships" /> ## Phone Number Resource '
  name: Outreach Phone Number API
  phrasing_intents:
  - id: getPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are available for my account?
  - id: postPhoneNumbers
    intent: Create a phone number
    question: How do I add a new phone number to my account?
  - id: deletePhoneNumbersById
    intent: Delete a phone number
    question: How do I remove a phone number from my account?
  - id: getPhoneNumbersById
    intent: Get a phone number
    question: What are the details of one phone number?
  - id: patchPhoneNumbersById
    intent: Update a phone number
    question: Can I change the settings of an existing phone number?
  phrasing_ops: 5
  slug: outreach-phone-number-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/product" /> ## Product Relationships <SchemaDefinition schemaRef="#/components/schemas/productRelationships" /> ## Product Resource Metadata | **METAD'
  name: Outreach Product API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available in Outreach?
  - id: postProducts
    intent: Create a product
    question: How do I add a new product to Outreach?
  - id: deleteProductsById
    intent: Delete a product
    question: How do I remove a product from Outreach?
  - id: getProductsById
    intent: Get a product
    question: How do I look up one product by ID?
  - id: patchProductsById
    intent: Update a product
    question: How do I edit an existing product?
  phrasing_ops: 5
  slug: outreach-product-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/profile" /> ## Profile Resource Metadata | **METADATA NAME**| **DESCRIPTION** | **QUERY PARAM** | | --- | --- | --- | | canWrite | A boolean value ind'
  name: Outreach Profile API
  phrasing_intents:
  - id: getProfiles
    intent: List profiles
    question: Which profiles exist in Outreach?
  - id: postProfiles
    intent: Create a profile
    question: How do I create a new profile?
  - id: deleteProfilesById
    intent: Delete a profile
    question: How do I delete a profile?
  - id: getProfilesById
    intent: Get a profile
    question: What are the details of one profile?
  - id: patchProfilesById
    intent: Update a profile
    question: How do I update an existing profile?
  phrasing_ops: 5
  slug: outreach-profile-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/prospect" /> ## Prospect Relationships <SchemaDefinition schemaRef="#/components/schemas/prospectRelationships" /> ## Prospect Resource Metadata | **M'
  name: Outreach Prospect API
  phrasing_intents:
  - id: getProspects
    intent: List prospects
    question: Which prospects are in my account?
  - id: postProspects
    intent: Create a prospect
    question: How do I add a new person to my prospect list?
  - id: deleteProspectsById
    intent: Delete a prospect
    question: How do I remove a prospect I no longer need?
  - id: getProspectsById
    intent: Get a prospect
    question: What details are stored for one prospect?
  - id: patchProspectsById
    intent: Update a prospect
    question: How do I change a prospect's details?
  phrasing_ops: 5
  slug: outreach-prospect-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/prospectNote" /> ## Prospect Note Relationships <SchemaDefinition schemaRef="#/components/schemas/prospectNoteRelationships" /> ## ⌵ Prospect Note Act'
  name: Outreach Prospect Note API
  phrasing_intents:
  - id: getProspectNotes
    intent: List prospect notes
    question: What notes have been recorded on a prospect?
  - id: postProspectNotes
    intent: Add a note to a prospect
    question: How do I record a note on a prospect?
  - id: deleteProspectNotesById
    intent: Delete a prospect note
    question: How do I remove a note from a prospect?
  - id: getProspectNotesById
    intent: Get a prospect note
    question: What does a specific prospect note say?
  - id: patchProspectNotesById
    intent: Update a prospect note
    question: Can I edit an existing note on a prospect?
  phrasing_ops: 5
  slug: outreach-prospect-note-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/purchase" /> ## Purchase Relationships <SchemaDefinition schemaRef="#/components/schemas/purchaseRelationships" /> ## Purchase Resource Metadata | **M'
  name: Outreach Purchase API
  phrasing_intents:
  - id: getPurchases
    intent: List purchases
    question: Which purchases have been recorded in Outreach?
  - id: postPurchases
    intent: Create a purchase
    question: How do I record a new purchase?
  - id: deletePurchasesById
    intent: Delete a purchase
    question: How do I delete a purchase?
  - id: getPurchasesById
    intent: Get a purchase
    question: What are the details of one purchase?
  - id: patchPurchasesById
    intent: Update a purchase
    question: Can I edit an existing purchase?
  phrasing_ops: 5
  slug: outreach-purchase-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/recipient" /> ## Recipient Relationships <SchemaDefinition schemaRef="#/components/schemas/recipientRelationships" /> ## Recipient Resource Metadata |'
  name: Outreach Recipient API
  phrasing_intents:
  - id: getRecipients
    intent: List recipients
    question: Who are the recipients in my account?
  - id: postRecipients
    intent: Create a recipient
    question: How do I add a new person to my recipient list?
  - id: deleteRecipientsById
    intent: Delete a recipient
    question: How do I remove a recipient from my list?
  - id: getRecipientsById
    intent: Get a recipient
    question: How do I look up one recipient by ID?
  - id: patchRecipientsById
    intent: Update a recipient
    question: How do I change a recipient's details?
  phrasing_ops: 5
  slug: outreach-recipient-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/role" /> ## Role Relationships <SchemaDefinition schemaRef="#/components/schemas/roleRelationships" /> ## Role Resource Metadata | **METADATA NAME**| '
  name: Outreach Role API
  phrasing_intents:
  - id: getRoles
    intent: List roles
    question: What roles are available in Outreach?
  - id: postRoles
    intent: Create a role
    question: How do I create a new role?
  - id: deleteRolesById
    intent: Delete a role
    question: How do I delete a role?
  - id: getRolesById
    intent: Get a role
    question: How do I look up a role by ID?
  - id: patchRolesById
    intent: Update a role
    question: How do I rename a role?
  phrasing_ops: 5
  slug: outreach-role-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/sequence" /> ## Sequence Relationships <SchemaDefinition schemaRef="#/components/schemas/sequenceRelationships" /> ## Sequence Resource Metadata | **M'
  name: Outreach Sequence API
  phrasing_intents:
  - id: getSequences
    intent: List sequences
    question: Which sequences are set up in Outreach?
  - id: postSequences
    intent: Create a sequence
    question: How do I create a new sequence?
  - id: deleteSequencesById
    intent: Delete a sequence
    question: How do I delete a sequence?
  - id: getSequencesById
    intent: Get a sequence
    question: What are the details of one sequence?
  - id: patchSequencesById
    intent: Update a sequence
    question: Can I edit an existing sequence?
  - id: postSequencesByIdActionsActivate
    intent: Activate a sequence
    question: How do I turn a sequence on?
  - id: postSequencesByIdActionsDeactivate
    intent: Deactivate a sequence
    question: How do I pause a sequence?
  phrasing_ops: 7
  slug: outreach-sequence-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/sequenceState" /> ## Sequence State Relationships <SchemaDefinition schemaRef="#/components/schemas/sequenceStateRelationships" /> ## Sequence State R'
  name: Outreach Sequence State API
  phrasing_intents:
  - id: getSequenceStates
    intent: List sequence states
    question: What sequence states are defined in Outreach?
  - id: postSequenceStates
    intent: Create a sequence state
    question: How do I create a new sequence state?
  - id: deleteSequenceStatesById
    intent: Delete a sequence state
    question: How do I delete a sequence state?
  - id: getSequenceStatesById
    intent: Get a sequence state
    question: What are the details of one sequence state?
  - id: postSequenceStatesByIdActionsFinish
    intent: Finish a sequence state
    question: How do I mark a sequence state as finished?
  - id: postSequenceStatesByIdActionsPause
    intent: Pause a sequence state
    question: How do I pause an active sequence state?
  - id: postSequenceStatesByIdActionsResume
    intent: Resume a sequence state
    question: How do I resume a paused sequence state?
  phrasing_ops: 7
  slug: outreach-sequence-state-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/sequenceStep" /> ## Sequence Step Relationships <SchemaDefinition schemaRef="#/components/schemas/sequenceStepRelationships" /> ## Sequence Step Resou'
  name: Outreach Sequence Step API
  phrasing_intents:
  - id: getSequenceSteps
    intent: List sequence steps
    question: What steps are in my sequences?
  - id: postSequenceSteps
    intent: Create a sequence step
    question: How do I add a new step to a sequence?
  - id: getSequenceStepsById
    intent: Get a sequence step
    question: What does one sequence step contain?
  - id: patchSequenceStepsById
    intent: Update a sequence step
    question: How do I edit an existing sequence step?
  phrasing_ops: 4
  slug: outreach-sequence-step-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/sequenceTemplate" /> ## Sequence Template Relationships <SchemaDefinition schemaRef="#/components/schemas/sequenceTemplateRelationships" /> ## Sequenc'
  name: Outreach Sequence Template API
  phrasing_intents:
  - id: getSequenceTemplates
    intent: List sequence templates
    question: What sequence templates are available to me?
  - id: postSequenceTemplates
    intent: Create a sequence template
    question: How do I create a new sequence template?
  - id: deleteSequenceTemplatesById
    intent: Delete a sequence template
    question: How do I delete a sequence template?
  - id: getSequenceTemplatesById
    intent: Get a sequence template
    question: How do I view one sequence template?
  - id: patchSequenceTemplatesById
    intent: Update a sequence template
    question: How do I edit an existing sequence template?
  - id: postSequenceTemplatesByIdActionsActivate
    intent: Activate a sequence template
    question: How do I turn on a sequence template?
  - id: postSequenceTemplatesByIdActionsDeactivate
    intent: Deactivate a sequence template
    question: How do I pause a sequence template?
  phrasing_ops: 7
  slug: outreach-sequence-template-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/snippet" /> ## Snippet Relationships <SchemaDefinition schemaRef="#/components/schemas/snippetRelationships" /> ## Snippet Resource Metadata | **METAD'
  name: Outreach Snippet API
  phrasing_intents:
  - id: getSnippets
    intent: List saved email snippets
    question: Which saved email snippets do I have?
  - id: postSnippets
    intent: Create a saved email snippet
    question: How do I save a reusable email template?
  - id: deleteSnippetsById
    intent: Delete a saved email snippet
    question: How do I remove a snippet I no longer use?
  - id: getSnippetsById
    intent: Get a saved email snippet
    question: What does a specific saved snippet contain?
  - id: patchSnippetsById
    intent: Update a saved email snippet
    question: Can I edit the text of an existing snippet?
  phrasing_ops: 5
  slug: outreach-snippet-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/stage" /> ## Stage Relationships <SchemaDefinition schemaRef="#/components/schemas/stageRelationships" /> ## Stage Resource Metadata | **METADATA NAME'
  name: Outreach Stage API
  phrasing_intents:
  - id: getStages
    intent: List pipeline stages
    question: What stages are in my pipeline?
  - id: postStages
    intent: Create a pipeline stage
    question: How do I add a new stage to my pipeline?
  - id: deleteStagesById
    intent: Delete a pipeline stage
    question: How do I remove a stage from my pipeline?
  - id: getStagesById
    intent: Get a pipeline stage
    question: What are the details of one stage?
  - id: patchStagesById
    intent: Update a pipeline stage
    question: How do I rename or reorder a stage?
  phrasing_ops: 5
  slug: outreach-stage-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/task" /> ## Task Relationships <SchemaDefinition schemaRef="#/components/schemas/taskRelationships" /> ## Task Resource Metadata | **METADATA NAME**| '
  name: Outreach Task API
  phrasing_intents:
  - id: getTasks
    intent: List tasks
    question: What tasks are assigned to me?
  - id: postTasks
    intent: Create a task
    question: How do I create a follow-up task for a contact?
  - id: deleteTasksById
    intent: Delete a task
    question: How do I delete a task I no longer need?
  - id: getTasksById
    intent: Get a task
    question: What is the due date and owner of a specific task?
  - id: patchTasksById
    intent: Update a task
    question: Can I change the due date of an existing task?
  - id: postTasksByIdActionsAdvance
    intent: Advance a sequence task
    question: How do I move a sequence step to the next step?
  - id: postTasksByIdActionsDeliver
    intent: Schedule a task for delivery
    question: How do I schedule a mailing for delivery?
  - id: postTasksByIdActionsLogMeetInPerson
    intent: Log a meet-in-person task
    question: How do I mark a face-to-face meeting as complete?
  phrasing_ops: 14
  slug: outreach-task-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/taskDisposition" /> ## Task Disposition Relationships <SchemaDefinition schemaRef="#/components/schemas/taskDispositionRelationships" /> ## Task Dispo'
  name: Outreach Task Disposition API
  phrasing_intents:
  - id: getTaskDispositions
    intent: List task dispositions
    question: What dispositions have been recorded on tasks?
  - id: postTaskDispositions
    intent: Create a task disposition
    question: How do I record a disposition on a task?
  - id: deleteTaskDispositionsById
    intent: Delete a task disposition
    question: How do I remove a disposition from a task?
  - id: getTaskDispositionsById
    intent: Get a task disposition
    question: What disposition was recorded on a specific task?
  - id: patchTaskDispositionsById
    intent: Update a task disposition
    question: Can I edit an existing disposition on a task?
  phrasing_ops: 5
  slug: outreach-task-disposition-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/taskPriority" /> ## Task Priority Relationships <SchemaDefinition schemaRef="#/components/schemas/taskPriorityRelationships" /> ## ⌵ Task Priority Act'
  name: Outreach Task Priority API
  phrasing_intents:
  - id: getTaskPriorities
    intent: List task priorities
    question: What task priorities are available for tasks?
  - id: getTaskPrioritiesById
    intent: Get a task priority
    question: How do I look up one task priority by ID?
  phrasing_ops: 2
  slug: outreach-task-priority-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/taskPurpose" /> ## Task Purpose Relationships <SchemaDefinition schemaRef="#/components/schemas/taskPurposeRelationships" /> ## Task Purpose Resource '
  name: Outreach Task Purpose API
  phrasing_intents:
  - id: getTaskPurposes
    intent: List task purposes
    question: What task purposes are available for tasks?
  - id: postTaskPurposes
    intent: Create a task purpose
    question: How do I add a new task purpose?
  - id: deleteTaskPurposesById
    intent: Delete a task purpose
    question: How do I delete a task purpose?
  - id: getTaskPurposesById
    intent: Get a task purpose
    question: What is a specific task purpose?
  - id: patchTaskPurposesById
    intent: Update a task purpose
    question: Can I edit an existing task purpose?
  phrasing_ops: 5
  slug: outreach-task-purpose-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/team" /> ## Team Relationships <SchemaDefinition schemaRef="#/components/schemas/teamRelationships" /> ## Team Resource Metadata | **METADATA NAME**| '
  name: Outreach Team API
  phrasing_intents:
  - id: getTeams
    intent: List teams
    question: Which teams exist in our account?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team?
  - id: deleteTeamsById
    intent: Delete a team
    question: How do I delete a team?
  - id: getTeamsById
    intent: Get a team
    question: How do I look up one team by ID?
  - id: patchTeamsById
    intent: Update a team
    question: How do I rename or change a team?
  phrasing_ops: 5
  slug: outreach-team-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/template" /> ## Template Relationships <SchemaDefinition schemaRef="#/components/schemas/templateRelationships" /> ## Template Resource Metadata | **M'
  name: Outreach Template API
  phrasing_intents:
  - id: getTemplates
    intent: List email templates
    question: What email templates are available to use in Outreach?
  - id: postTemplates
    intent: Create an email template
    question: How do I create a new email template?
  - id: deleteTemplatesById
    intent: Delete an email template
    question: How do I delete an old email template?
  - id: getTemplatesById
    intent: Get an email template
    question: Can I fetch one email template by ID?
  - id: patchTemplatesById
    intent: Update an email template
    question: Can I edit an existing email template?
  phrasing_ops: 5
  slug: outreach-template-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/user" /> ## User Relationships <SchemaDefinition schemaRef="#/components/schemas/userRelationships" /> ## User Resource Metadata | **METADATA NAME**| '
  name: Outreach User API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Who are the users in my account?
  - id: postUsers
    intent: Create a user
    question: How do I add a new user to my account?
  - id: getUsersById
    intent: Get a user by ID
    question: How do I look up one user by their ID?
  - id: patchUsersById
    intent: Update a user
    question: How do I change a user's details?
  phrasing_ops: 4
  slug: outreach-user-api
- baseURL: https://api.outreach.io/api/v2
  baseurl_source: declared
  description: '<SchemaDefinition schemaRef="#/components/schemas/webhook" /> ## Webhook Relationships <SchemaDefinition schemaRef="#/components/schemas/webhookRelationships" /> ## Webhook Resource Metadata | **METAD'
  name: Outreach Webhook API
  phrasing_intents:
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I register a new webhook to receive notifications?
  - id: deleteWebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving notifications?
  - id: getWebhooksById
    intent: Get a webhook
    question: What URL and events does a particular webhook listen for?
  - id: patchWebhooksById
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  phrasing_ops: 5
  slug: outreach-webhook-api
- baseURL: https://api.outreach.io/mcp
  baseurl_source: declared
  description: '## Ruleset Relationships ## Ruleset Resource Metadata | **METADATA NAME**| **DESCRIPTION** | **QUERY PARAM** | | --- | --- | --- | | canWrite | A boolean value indicating whether the current API user '
  name: Outreach Rule Set API
  phrasing_intents:
  - id: getRulesets
    intent: List rulesets
    question: Which rulesets are defined in Outreach?
  - id: postRulesets
    intent: Create a ruleset
    question: How do I create a new ruleset?
  - id: deleteRulesetsById
    intent: Delete a ruleset
    question: How do I delete a ruleset?
  - id: getRulesetsById
    intent: Get a ruleset
    question: What rules does a particular ruleset contain?
  - id: patchRulesetsById
    intent: Update a ruleset
    question: Can I edit an existing ruleset?
  phrasing_ops: 5
  slug: outreach-rule-set-api
artifact_total: 72
common:
- group: design
  href: https://artifacts.apis.io/outreach/rules/outreach-rules.yml
  title: ''
  type: Spectral
  url: rules/outreach-rules.yml
- group: design
  href: https://artifacts.apis.io/outreach/json-ld/outreach-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outreach-context.jsonld
- group: design
  href: https://artifacts.apis.io/outreach/vocabulary/outreach-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outreach-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/outreach/errors/outreach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outreach-problem-types.yml
- group: other
  href: https://artifacts.apis.io/outreach/hosts/outreach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outreach-hosts.yml
- group: build
  href: https://artifacts.apis.io/outreach/integrations/outreach-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/outreach-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/outreach/vendors/outreach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outreach-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.outreach.ai/company/newsroom
- group: other
  href: https://artifacts.apis.io/outreach/capabilities/outreach-capability-edges.yml
  title: Outreach Business Capability Map
  type: CapabilityMap
  url: capabilities/outreach-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/outreach/overlays/outreach-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/outreach-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/outreach/agentic-access/outreach-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outreach-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/outreach/authentication/outreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outreach-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outreach/scopes/outreach-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/outreach-scopes.yml
- group: auth
  href: https://artifacts.apis.io/outreach/security/outreach-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/outreach-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.outreach.ai/platform/trust
- group: auth
  href: https://artifacts.apis.io/outreach/security/outreach-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/outreach-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.outreach.ai/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/outreach/security/outreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outreach-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/outreach/well-known/outreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outreach-well-known.yml
- group: design
  href: https://artifacts.apis.io/outreach/conformance/outreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outreach-conformance.yml
- group: design
  href: https://artifacts.apis.io/outreach/lifecycle/outreach-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outreach-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.outreach.io
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.outreach.io/api/deprecated-features
- group: operate
  href: https://artifacts.apis.io/outreach/changelog/outreach-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/outreach-changelog.yml
- group: build
  href: https://artifacts.apis.io/outreach/packages/outreach-packages.yml
  title: ''
  type: Packages
  url: packages/outreach-packages.yml
- group: build
  href: https://artifacts.apis.io/outreach/packages/outreach-packages.yml
  title: ''
  type: SDKs
  url: packages/outreach-packages.yml
- group: agent
  href: https://artifacts.apis.io/outreach/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getoutreach
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/outreach-saas
- group: company
  title: ''
  type: Website
  url: https://www.outreach.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.outreach.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.outreach.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.outreach.io/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.outreach.io/api/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.outreach.io/support/home
- group: commercial
  title: ''
  type: Pricing
  url: https://www.outreach.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.outreach.ai/request-demo
- group: start
  title: ''
  type: Login
  url: https://accounts.outreach.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outreach.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outreach.ai/privacy-statement
- group: commercial
  href: https://artifacts.apis.io/outreach/plans/outreach-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outreach-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/outreach/rate-limits/outreach-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/outreach-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/outreach/finops/outreach-finops.yml
  title: ''
  type: FinOps
  url: finops/outreach-finops.yml
- group: agent
  href: https://artifacts.apis.io/outreach/llms/outreach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outreach-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.outreach.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.outreach.ai/resources/blog
- group: commercial
  href: https://artifacts.apis.io/outreach/terms/outreach-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outreach-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outreach/privacy/outreach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outreach-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/outreach/deprecation/outreach-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/outreach-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/outreach/compliance/outreach-compliance.yml
  title: ''
  type: Attestations
  url: compliance/outreach-compliance.yml
- group: other
  href: https://artifacts.apis.io/outreach/eligibility/outreach-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outreach-eligibility.yml
created: '2026-05-08'
description: Outreach is a sales execution and revenue platform for go-to-market teams, unifying email, calling, social and meetings into sequenced outbound motions with AI agents layered on top. Its public developer surface is a JSON API 1.0 REST API at api.outreach.io/api/v2 covering accounts, prospects, opportunities, sequences, sequence states, mailings, calls, tasks, teams, users, imports and webhooks across 51 tagged resources and 253 operations, authorized by OAuth 2.0 with a scope-per-resource permission model and a separate server-to-server JWT token for unattended integrations. Outreach also runs a remote Model Context Protocol server at api.outreach.io/mcp with 41 tools, authorized by OAuth 2.1 with PKCE and Dynamic Client Registration, plus a client extensibility SDK for embedding web widgets inside the Outreach app, an event-driven webhook surface with HMAC-signed deliveries, and Outreach Data Sharing over Snowflake and Delta Sharing.
finops:
- has_sources: true
  method: derived
  name: Outreach Finops
  primary_unit: ''
  service_category: ''
  slug: outreach-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/outreach.png
json_schemas:
- name: Outreach Hyper
  property_count: 50
  slug: outreach-hyper
jsonld:
- class_count: 120
  name: Outreach Context
  property_count: 455
  slug: outreach-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.outreach.io over streamable HTTP requiring OAuth; 41 tools listed.
  name: Outreach MCP Server
  slug: outreach
modified: '2026-08-13'
name: Outreach
nav: Providers
network: true
overview: 'Outreach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Webhooks, Account API, Account Note API, and 52 more. Tagged areas include Sales, Sales Engagement, Sequences, CRM, and Email.


  The Outreach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Outreach''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, pricing, and 44 more developer resources.'
plans:
- name: Outreach Plans Pricing
  plan_count: 4
  slug: outreach-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Outreach Rate Limits
  slug: outreach-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Outreach API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: outreach-rules
scopes:
- name: Outreach Scopes
  scope_count: 46
  slug: outreach-scopes
  summary_line: 46 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 67.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.82
  coverage:
    artifact_dirs: 44
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 64.0
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 83.3
  previous_composite: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/outreach/outreach-2026-06-20T191233.png
security:
- kind: authentication
  name: Outreach Authentication
  slug: outreach-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Outreach Domain Security
  slug: outreach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Outreach Vulnerability Disclosure
  slug: outreach-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Outreach Trust Center
  slug: outreach-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 4
skills:
- name: connect-mcp-agent
  slug: outreach-connect-mcp-agent
  url: https://artifacts.apis.io/outreach/skills/outreach-connect-mcp-agent.md
- name: enroll-prospect-in-sequence
  slug: outreach-enroll-prospect-in-sequence
  url: https://artifacts.apis.io/outreach/skills/outreach-enroll-prospect-in-sequence.md
- name: read-collections-safely
  slug: outreach-read-collections-safely
  url: https://artifacts.apis.io/outreach/skills/outreach-read-collections-safely.md
- name: subscribe-to-webhooks
  slug: outreach-subscribe-to-webhooks
  url: https://artifacts.apis.io/outreach/skills/outreach-subscribe-to-webhooks.md
slug: outreach
tags:
- Sales
- Sales Engagement
- Sequences
- CRM
- Email
- Revenue Operations
- Sales Execution
- Prospecting
- Agents
- MCP
- Outreach
website: https://www.outreach.ai/
---
