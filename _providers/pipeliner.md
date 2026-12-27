---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1098
  human_in_the_loop: 0
  name: Pipeliner CRM Agentic Access
  operation_count: 1510
  slug: pipeliner-agentic-access
  summary_line: 1510 operations · 1098 acting
api_count: 1
apis:
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Account API from Pipeliner CRM — 68 operation(s) for account.
  name: Pipeliner CRM Account API
  phrasing_intents:
  - id: Accounts.get
    intent: Get an account
    question: How do I look up one account by its ID?
  - id: Accounts.delete
    intent: Delete an account
    question: How do I permanently remove an account?
  - id: Accounts.update
    intent: Update an account
    question: How do I change an account's address or phone number?
  - id: Accounts.list
    intent: List accounts
    question: Which accounts exist in the system?
  - id: Accounts.create
    intent: Create an account
    question: How do I create a new account for a customer?
  - id: Accounts.merge
    intent: Merge accounts into one
    question: Can I combine duplicate accounts into a single master account?
  - id: Accounts.batch_delete
    intent: Delete a batch of accounts by id
    question: Can I delete a whole list of accounts in one request?
  - id: Accounts.batch_create_or_update
    intent: Create or update many accounts in one call
    question: Can I create or update a batch of accounts in a single request?
  phrasing_ops: 107
  slug: pipeliner-account-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Activity API from Pipeliner CRM — 79 operation(s) for activity.
  name: Pipeliner CRM Activity API
  phrasing_intents:
  - id: Activities.get
    intent: Get an activity
    question: How do I look up one activity by its ID?
  - id: Activities.list
    intent: List activities
    question: What activities are defined in the activities entity?
  - id: ActivityComments.get
    intent: Get an activity comment
    question: How do I read a single comment on an activity?
  - id: ActivityComments.delete
    intent: Delete an activity comment
    question: How do I remove a comment left on an activity?
  - id: ActivityComments.update
    intent: Edit an activity comment
    question: How do I change the text of an existing activity comment?
  - id: ActivityComments.list
    intent: List activity comments
    question: What comments have been left on activities?
  - id: ActivityComments.create
    intent: Add a comment to an activity
    question: How do I add a comment to an activity?
  - id: ActivityComments.batch_delete
    intent: Bulk delete activity comments
    question: Can I remove many activity comments in one call by passing a list of IDs?
  phrasing_ops: 124
  slug: pipeliner-activity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Approval API from Pipeliner CRM — 20 operation(s) for approval.
  name: Pipeliner CRM Approval API
  phrasing_intents:
  - id: Approvals.get
    intent: Get an approval
    question: How do I look up one approval by its ID?
  - id: Approvals.delete
    intent: Delete an approval
    question: How do I delete an approval that was raised by mistake?
  - id: Approvals.update
    intent: Update an approval
    question: How do I approve or reject an approval?
  - id: Approvals.list
    intent: List approvals
    question: Which approvals are waiting for my review?
  - id: Approvals.create
    intent: Create an approval
    question: How do I raise an approval for a quote?
  - id: Approvals.batch_delete
    intent: Delete a batch of approvals
    question: How do I permanently remove several approvals at once?
  - id: Approvals.batch_create_or_update
    intent: Create or update approvals in bulk
    question: Can I create a batch of approvals and update existing ones in one call?
  - id: Approvals.batch_restore
    intent: Restore a batch of approvals
    question: Can I undo the deletion of several approvals in one go?
  phrasing_ops: 32
  slug: pipeliner-approval-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Call API from Pipeliner CRM — 5 operation(s) for call.
  name: Pipeliner CRM Call API
  phrasing_intents:
  - id: Calls.get
    intent: Get a call
    question: Can I look up a single call by its ID?
  - id: Calls.delete
    intent: Delete a call
    question: How do I delete a call that was recorded by mistake?
  - id: Calls.update
    intent: Update a call
    question: Can I change the caller or phone number on an existing call?
  - id: Calls.list
    intent: List calls
    question: Which calls have been logged in Pipeliner?
  - id: Calls.create
    intent: Create a call
    question: How do I log a new phone call from a sales rep?
  - id: Calls.batch_delete
    intent: Delete several calls at once
    question: Can I remove a batch of calls in one request?
  - id: Calls.batch_create_or_update
    intent: Create or update many calls at once
    question: Can I create a batch of new calls and update existing ones in one request?
  - id: Calls.batch_restore
    intent: Restore several deleted calls
    question: How do I bring back a batch of calls I deleted by mistake?
  phrasing_ops: 8
  slug: pipeliner-call-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Chat API from Pipeliner CRM — 5 operation(s) for chat.
  name: Pipeliner CRM Chat API
  phrasing_intents:
  - id: ChatConversations.get
    intent: Get a chat conversation
    question: How do I read the messages in one chat conversation?
  - id: ChatConversations.delete
    intent: Delete a chat conversation
    question: How do I delete a chat conversation?
  - id: ChatConversations.update
    intent: Update a chat conversation
    question: How do I change the owner of a chat conversation?
  - id: ChatConversations.list
    intent: List chat conversations
    question: Which chat conversations exist?
  - id: ChatConversations.create
    intent: Create a chat conversation
    question: How do I create a new chat conversation?
  - id: ChatConversations.batch_delete
    intent: Delete several chat conversations
    question: Can I delete many chat conversations at once?
  - id: ChatConversations.batch_create_or_update
    intent: Create or update many chat conversations
    question: Can I create or update a batch of chat conversations in one call?
  - id: ChatConversations.batch_restore
    intent: Restore several chat conversations
    question: How do I bring back several deleted chat conversations?
  phrasing_ops: 8
  slug: pipeliner-chat-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Client API from Pipeliner CRM — 22 operation(s) for client.
  name: Pipeliner CRM Client API
  phrasing_intents:
  - id: Clients.get
    intent: Get a client
    question: How do I look up one client by ID?
  - id: Clients.delete
    intent: Delete a client
    question: How do I permanently remove a client?
  - id: Clients.update
    intent: Update a client
    question: How do I change a client's job title or type?
  - id: Clients.list
    intent: List clients
    question: Which clients are defined in Pipeliner?
  - id: Clients.create
    intent: Create a client
    question: How do I create a new client record?
  - id: Clients.batch_delete
    intent: Delete several clients at once
    question: Can I remove a list of clients in one request?
  - id: Clients.batch_create_or_update
    intent: Create or update many clients in one request
    question: Can I create or update a batch of clients with a single call?
  - id: Clients.batch_restore
    intent: Restore several clients
    question: Can I restore deleted clients in one request?
  phrasing_ops: 34
  slug: pipeliner-client-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Company Email API from Pipeliner CRM — 2 operation(s) for company email.
  name: Pipeliner CRM Company Email API
  phrasing_intents:
  - id: CompanyEmails.get
    intent: Get a company email address
    question: What is the email address stored for a company?
  - id: CompanyEmails.list
    intent: List company email addresses
    question: Which company email addresses are defined?
  phrasing_ops: 2
  slug: pipeliner-company-email-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Contact API from Pipeliner CRM — 83 operation(s) for contact.
  name: Pipeliner CRM Contact API
  phrasing_intents:
  - id: Contacts.get
    intent: Get one contact
    question: What fields are on a single contact?
  - id: Contacts.delete
    intent: Delete a contact
    question: How do I permanently remove a contact?
  - id: Contacts.update
    intent: Update a contact
    question: How do I change a contact's email or phone number?
  - id: Contacts.list
    intent: List contacts
    question: Which contacts are in my account?
  - id: Contacts.create
    intent: Create a contact
    question: How do I add a new contact?
  - id: Contacts.merge
    intent: Merge contacts into one
    question: How do I combine duplicate contacts into a master record?
  - id: Contacts.batch_delete
    intent: Delete many contacts at once
    question: Can I delete a list of contacts in a single request?
  - id: Contacts.batch_create_or_update
    intent: Create or update contacts in bulk
    question: How do I upsert a batch of contacts?
  phrasing_ops: 131
  slug: pipeliner-contact-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Country API from Pipeliner CRM — 5 operation(s) for country.
  name: Pipeliner CRM Country API
  phrasing_intents:
  - id: CountryCrms.get
    intent: Get a country CRM record
    question: What does a particular country CRM record contain?
  - id: CountryCrms.delete
    intent: Delete a country CRM record
    question: How do I permanently remove a country CRM record?
  - id: CountryCrms.update
    intent: Update a country CRM record
    question: Can I rename a country CRM record?
  - id: CountryCrms.list
    intent: List country CRM records
    question: Which country CRM records are defined?
  - id: CountryCrms.create
    intent: Create a country CRM record
    question: How do I add a new country CRM record?
  - id: CountryCrms.batch_delete
    intent: Delete several country CRM records at once
    question: Can I delete multiple country CRM records in one request?
  - id: CountryCrms.batch_create_or_update
    intent: Create or update many country CRM records
    question: Can I create or update a batch of country CRM records together?
  - id: CountryCrms.batch_restore
    intent: Restore several deleted country CRM records
    question: How do I bring back deleted country CRM records?
  phrasing_ops: 8
  slug: pipeliner-country-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Currency API from Pipeliner CRM — 15 operation(s) for currency.
  name: Pipeliner CRM Currency API
  phrasing_intents:
  - id: Currencies.get
    intent: Get a currency
    question: How do I look up a currency by its ID?
  - id: Currencies.delete
    intent: Delete a currency
    question: How do I remove a currency from the system?
  - id: Currencies.update
    intent: Update a currency
    question: How do I change a currency's exchange rates?
  - id: Currencies.list
    intent: List currencies
    question: Which currencies are defined in the system?
  - id: Currencies.create
    intent: Create a currency
    question: How do I add a new currency with its exchange rates?
  - id: Currencies.batch_delete
    intent: Delete several currencies at once
    question: How do I remove several currencies in a single request?
  - id: Currencies.batch_create_or_update
    intent: Create or update currencies in bulk
    question: Can I create new currencies and update existing ones in one batch?
  - id: Currencies.batch_restore
    intent: Restore several deleted currencies at once
    question: Can I bring back deleted currencies in one batch?
  phrasing_ops: 24
  slug: pipeliner-currency-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Custom Entity API from Pipeliner CRM — 17 operation(s) for custom entity.
  name: Pipeliner CRM Custom Entity API
  phrasing_intents:
  - id: '{custom_entity_api_name}.get'
    intent: Get a custom entity record by id
    question: Can I fetch a single record of one of my custom entities by its id?
  - id: '{custom_entity_api_name}.delete'
    intent: Delete a custom entity record
    question: How do I remove one record from a custom entity?
  - id: '{custom_entity_api_name}.update'
    intent: Update a custom entity record
    question: How do I change the owner of a custom entity record?
  - id: '{custom_entity_api_name}.list'
    intent: List records of a custom entity
    question: Which records exist in one of my custom entities?
  - id: '{custom_entity_api_name}.create'
    intent: Create a custom entity record
    question: How do I add a new record to a custom entity?
  - id: '{custom_entity_api_name}.batch_delete'
    intent: Delete many custom entity records at once
    question: Can I delete several custom entity records in one request?
  - id: '{custom_entity_api_name}.batch_create_or_update'
    intent: Create or update many custom entity records
    question: How do I create and update many custom entity records in a single call?
  - id: '{custom_entity_api_name}.batch_restore'
    intent: Restore deleted custom entity records
    question: How do I undelete records of a custom entity?
  phrasing_ops: 26
  slug: pipeliner-custom-entity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Data API from Pipeliner CRM — 5 operation(s) for data.
  name: Pipeliner CRM Data API
  phrasing_intents:
  - id: Data.get
    intent: Get a data option
    question: How do I look up one data option by its ID?
  - id: Data.delete
    intent: Delete a data option
    question: How do I delete a data option?
  - id: Data.update
    intent: Update a data option
    question: How do I change the name or sort order of a data option?
  - id: Data.list
    intent: List data options
    question: What data options are defined in a data set?
  - id: Data.create
    intent: Create a data option
    question: How do I add a new option to a dropdown data set?
  - id: Data.batch_delete
    intent: Delete several data options at once
    question: Can I delete a batch of data options in one call?
  - id: Data.batch_create_or_update
    intent: Create or update many data options
    question: How do I create or update a batch of data options in one request?
  - id: Data.batch_restore
    intent: Restore deleted data options
    question: Can I bring back several deleted data options at once?
  phrasing_ops: 8
  slug: pipeliner-data-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Document API from Pipeliner CRM — 25 operation(s) for document.
  name: Pipeliner CRM Document API
  phrasing_intents:
  - id: CloudObjects.get
    intent: Get a document object
    question: How do I fetch a file stored in Pipeliner Cloud?
  - id: CloudObjects.delete
    intent: Delete a document object
    question: How do I delete a file from Cloud?
  - id: CloudObjects.update
    intent: Update a document object
    question: How do I rename a stored file or mark it public?
  - id: CloudObjects.list
    intent: List document objects
    question: Which files are stored in Cloud?
  - id: CloudObjects.create
    intent: Upload a file to Cloud
    question: How do I upload a file to Pipeliner Cloud?
  - id: CloudObjects.batch_delete
    intent: Delete a batch of stored files
    question: Can I delete many stored files in a single request by passing a list of ids?
  - id: CloudObjects.batch_create_or_update
    intent: Create or update many files
    question: Can I create or update a batch of files in one call?
  - id: CloudObjects.batch_restore
    intent: Restore a batch of deleted files
    question: Can I bring back several deleted files at once?
  phrasing_ops: 40
  slug: pipeliner-document-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Email API from Pipeliner CRM — 50 operation(s) for email.
  name: Pipeliner CRM Email API
  phrasing_intents:
  - id: Emails.get
    intent: Get an email by ID
    question: How do I fetch a single email when I know its ID?
  - id: Emails.delete
    intent: Delete an email
    question: How do I permanently remove an email from the account?
  - id: Emails.update
    intent: Update an email
    question: How do I change the subject or body of an existing email?
  - id: Emails.list
    intent: List emails
    question: Which emails have been sent or received?
  - id: Emails.create
    intent: Create an email
    question: How do I create a new email record from scratch?
  - id: Emails.batch_delete
    intent: Permanently delete several emails
    question: How do I permanently remove a batch of emails from a folder?
  - id: Emails.batch_create_or_update
    intent: Create or update many emails in one call
    question: Is there a bulk call that creates new emails and updates existing ones?
  - id: Emails.batch_restore
    intent: Restore emails from the recycle bin
    question: Can I pull several emails back from the recycle bin?
  phrasing_ops: 80
  slug: pipeliner-email-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Email Sequence API from Pipeliner CRM — 20 operation(s) for email sequence.
  name: Pipeliner CRM Email Sequence API
  phrasing_intents:
  - id: EmailSequences.get
    intent: Get an email sequence
    question: How do I look up one email sequence by its ID?
  - id: EmailSequences.delete
    intent: Delete an email sequence
    question: How do I delete an email sequence?
  - id: EmailSequences.update
    intent: Update an email sequence
    question: How do I rename or change the settings of an email sequence?
  - id: EmailSequences.list
    intent: List email sequences
    question: Which email sequences are defined in my account?
  - id: EmailSequences.create
    intent: Create an email sequence
    question: How do I create a new email sequence?
  - id: EmailSequences.batch_delete
    intent: Bulk delete email sequences
    question: Can I delete several email sequences in a single request?
  - id: EmailSequences.batch_create_or_update
    intent: Create or update many email sequences
    question: Can I create or update a batch of email sequences in one request?
  - id: EmailSequences.batch_restore
    intent: Bulk restore deleted email sequences
    question: Can I bring back several deleted email sequences at once?
  phrasing_ops: 32
  slug: pipeliner-email-sequence-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Entities API from Pipeliner CRM — 2 operation(s) for entities.
  name: Pipeliner CRM Entities API
  phrasing_intents:
  - id: ApiAccesses.get
    intent: Get an API access definition
    question: How do I look up one API access definition by ID?
  - id: ApiAccesses.list
    intent: List API access definitions
    question: Which API access definitions are defined in Pipeliner?
  phrasing_ops: 2
  slug: pipeliner-entities-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Field API from Pipeliner CRM — 15 operation(s) for field.
  name: Pipeliner CRM Field API
  phrasing_intents:
  - id: Fields.get
    intent: Get a custom field definition
    question: How do I look up one custom field by its ID?
  - id: Fields.delete
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  - id: Fields.update
    intent: Update a custom field
    question: How do I rename a custom field or change its default value?
  - id: Fields.list
    intent: List custom fields
    question: Which custom fields exist in my Pipeliner account?
  - id: Fields.create
    intent: Create a custom field
    question: How do I add a new custom field to an entity?
  - id: Fields.batch_restore
    intent: Restore deleted custom fields
    question: How do I bring back custom fields I deleted?
  - id: FieldMappings.get
    intent: Get a field mapping
    question: How do I look up a field mapping by its ID?
  - id: FieldMappings.delete
    intent: Delete a field mapping
    question: How do I remove a field mapping?
  phrasing_ops: 24
  slug: pipeliner-field-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Forecast API from Pipeliner CRM — 5 operation(s) for forecast.
  name: Pipeliner CRM Forecast API
  phrasing_intents:
  - id: Forecasts.get
    intent: Get a forecast
    question: How do I look up one forecast by its ID?
  - id: Forecasts.delete
    intent: Delete a forecast
    question: How do I permanently remove a forecast?
  - id: Forecasts.update
    intent: Update a forecast
    question: How do I change the settings of an existing forecast?
  - id: Forecasts.list
    intent: List forecasts
    question: Which forecasts are defined in my account?
  - id: Forecasts.create
    intent: Create a forecast
    question: How do I create a new forecast?
  - id: Forecasts.batch_delete
    intent: Delete several forecasts at once
    question: Can I delete multiple forecasts in one request?
  - id: Forecasts.batch_create_or_update
    intent: Create or update forecasts in bulk
    question: How do I create or update many forecasts in one call?
  - id: Forecasts.batch_restore
    intent: Restore deleted forecasts
    question: How do I bring back forecasts I deleted?
  phrasing_ops: 8
  slug: pipeliner-forecast-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Form API from Pipeliner CRM — 15 operation(s) for form.
  name: Pipeliner CRM Form API
  phrasing_intents:
  - id: FormViews.get
    intent: Get a form view
    question: How do I look up one form view by its ID?
  - id: FormViews.delete
    intent: Delete a form view
    question: How do I delete a form view?
  - id: FormViews.update
    intent: Update a form view
    question: How do I change which fields are hidden in a form view?
  - id: FormViews.list
    intent: List form views
    question: Which form views exist in my Pipeliner account?
  - id: FormViews.create
    intent: Create a form view
    question: How do I create a form view with hidden fields and colors?
  - id: FormViews.batch_delete
    intent: Delete several form views
    question: How do I delete a batch of form views at once?
  - id: FormViews.batch_create_or_update
    intent: Create or update form views in bulk
    question: Can I create or update many form views in a single request?
  - id: FormViews.batch_restore
    intent: Restore deleted form views
    question: How do I bring back form views I deleted?
  phrasing_ops: 24
  slug: pipeliner-form-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Import API from Pipeliner CRM — 5 operation(s) for import.
  name: Pipeliner CRM Import API
  phrasing_intents:
  - id: ImportMappingMasks.get
    intent: Get an import mapping mask
    question: What does a specific import mapping mask contain?
  - id: ImportMappingMasks.delete
    intent: Delete an import mapping mask
    question: How do I delete an import mapping mask?
  - id: ImportMappingMasks.update
    intent: Update an import mapping mask
    question: Can I change the field mapping of an existing import mapping mask?
  - id: ImportMappingMasks.list
    intent: List import mapping masks
    question: Which import mapping masks are defined?
  - id: ImportMappingMasks.create
    intent: Create an import mapping mask
    question: How do I create an import mapping mask for a custom entity?
  - id: ImportMappingMasks.batch_delete
    intent: Delete several import mapping masks
    question: How do I remove a batch of obsolete import mapping masks?
  - id: ImportMappingMasks.batch_create_or_update
    intent: Create or update many import mapping masks
    question: Can I create or update a batch of import mapping masks in one request?
  - id: ImportMappingMasks.batch_restore
    intent: Restore several import mapping masks
    question: How do I bring back a batch of import mapping masks I deleted?
  phrasing_ops: 8
  slug: pipeliner-import-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Interface API from Pipeliner CRM — 5 operation(s) for interface.
  name: Pipeliner CRM Interface API
  phrasing_intents:
  - id: InterfacePreviews.get
    intent: Get an interface preview
    question: How do I see the fields and charts configured in one interface preview?
  - id: InterfacePreviews.delete
    intent: Delete an interface preview
    question: How do I remove an interface preview I no longer use?
  - id: InterfacePreviews.update
    intent: Update an interface preview
    question: How do I change which fields appear in a record's preview pane?
  - id: InterfacePreviews.list
    intent: List interface previews
    question: Which interface previews are defined in my Pipeliner account?
  - id: InterfacePreviews.create
    intent: Create an interface preview
    question: How do I define a new interface preview for a record type?
  - id: InterfacePreviews.batch_delete
    intent: Delete several interface previews at once
    question: How do I delete a batch of interface previews in one call?
  - id: InterfacePreviews.batch_create_or_update
    intent: Create or update interface previews in bulk
    question: How do I create several interface previews at once?
  - id: InterfacePreviews.batch_restore
    intent: Restore several deleted interface previews
    question: Is there a way to recover a batch of interface previews I deleted?
  phrasing_ops: 8
  slug: pipeliner-interface-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Lead API from Pipeliner CRM — 5 operation(s) for lead.
  name: Pipeliner CRM Lead API
  phrasing_intents:
  - id: EntityScorings.get
    intent: Get an entity scoring configuration
    question: How do I look up one entity scoring rule by ID?
  - id: EntityScorings.delete
    intent: Delete an entity scoring configuration
    question: How do I permanently remove an entity scoring rule?
  - id: EntityScorings.update
    intent: Update an entity scoring configuration
    question: How do I change the settings of an existing entity scoring rule?
  - id: EntityScorings.list
    intent: List entity scoring rules
    question: What entity scoring rules are defined in Pipeliner?
  - id: EntityScorings.create
    intent: Create an entity scoring configuration
    question: How do I create a new scoring rule for leads or accounts?
  - id: EntityScorings.batch_delete
    intent: Delete several entity scorings at once
    question: How do I delete several entity scoring rules in a single request?
  - id: EntityScorings.batch_create_or_update
    intent: Create or update many entity scoring configurations
    question: Can I create or update several entity scoring rules in one batch?
  - id: EntityScorings.batch_restore
    intent: Restore several deleted entity scorings
    question: Can I bring back several deleted entity scoring rules at once?
  phrasing_ops: 8
  slug: pipeliner-lead-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Lead & Opportunity API from Pipeliner CRM — 104 operation(s) for lead & opportunity.
  name: Pipeliner CRM Lead & Opportunity API
  phrasing_intents:
  - id: Leads.get
    intent: Get a lead
    question: How do I look up one lead by its ID?
  - id: Leads.delete
    intent: Delete a lead
    question: How do I delete a lead?
  - id: Leads.update
    intent: Update a lead
    question: How do I change a lead's owner or ranking?
  - id: Leads.list
    intent: List leads
    question: Which leads are in my pipeline?
  - id: Leads.create
    intent: Create a lead
    question: How do I create a new lead from a contact form?
  - id: Leads.batch_delete
    intent: Delete several leads at once
    question: How do I remove a batch of leads in one call?
  - id: Leads.batch_create_or_update
    intent: Create or update leads in bulk
    question: How do I upsert many leads in a single request?
  - id: Leads.batch_restore
    intent: Restore deleted leads
    question: How do I bring back leads I deleted by mistake?
  phrasing_ops: 164
  slug: pipeliner-lead-opportunity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The MasterRight API from Pipeliner CRM — 40 operation(s) for masterright.
  name: Pipeliner CRM Master Right API
  phrasing_intents:
  - id: AllowedAccountTypes.get
    intent: Get an allowed account type
    question: What master right is allowed for a given account type?
  - id: AllowedAccountTypes.delete
    intent: Delete an allowed account type
    question: How do I remove an allowed account type?
  - id: AllowedAccountTypes.update
    intent: Update an allowed account type
    question: Can I change the master right allowed for an account type?
  - id: AllowedAccountTypes.list
    intent: List allowed account types
    question: Which account types are allowed to have a given master right?
  - id: AllowedAccountTypes.create
    intent: Create an allowed account type
    question: How do I allow a new account type to have a master right?
  - id: AllowedAccountTypes.batch_delete
    intent: Delete several allowed account types at once
    question: How do I remove several allowed account types in one request?
  - id: AllowedAccountTypes.batch_create_or_update
    intent: Create or update allowed account types in bulk
    question: Can I bulk create or update allowed account types?
  - id: AllowedAccountTypes.batch_restore
    intent: Restore several allowed account types at once
    question: Can I bring back a batch of deleted allowed account types?
  phrasing_ops: 64
  slug: pipeliner-masterright-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Media API from Pipeliner CRM — 5 operation(s) for media.
  name: Pipeliner CRM Media API
  phrasing_intents:
  - id: Medias.get
    intent: Get a media record
    question: How do I look up a media file by its ID?
  - id: Medias.delete
    intent: Delete a media record
    question: How do I remove a media file?
  - id: Medias.update
    intent: Update a media record
    question: How do I change the status of a media file?
  - id: Medias.list
    intent: List media files
    question: Which media files have been uploaded?
  - id: Medias.create
    intent: Create a media record
    question: How do I add a new media file?
  - id: Medias.batch_delete
    intent: Delete several media files at once
    question: How do I bulk delete media files by ID?
  - id: Medias.batch_create_or_update
    intent: Create or update many media files
    question: Can I create or update a batch of media files in one call?
  - id: Medias.batch_restore
    intent: Restore several deleted media files
    question: How do I bring back deleted media files?
  phrasing_ops: 8
  slug: pipeliner-media-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Memo API from Pipeliner CRM — 10 operation(s) for memo.
  name: Pipeliner CRM Memo API
  phrasing_intents:
  - id: Memos.get
    intent: Get a memo
    question: How do I read the subject and content of a memo?
  - id: Memos.delete
    intent: Delete a memo
    question: How do I delete a memo?
  - id: Memos.update
    intent: Update a memo
    question: How do I change the subject of an existing memo?
  - id: Memos.list
    intent: List memos
    question: Which memos have been created in Pipeliner?
  - id: Memos.create
    intent: Create a memo
    question: How do I create a new memo with a subject?
  - id: Memos.batch_delete
    intent: Delete several memos at once
    question: How do I delete a list of memos in one request?
  - id: Memos.batch_create_or_update
    intent: Create or update many memos at once
    question: How do I create a batch of new memos and update existing ones in one call?
  - id: Memos.batch_restore
    intent: Restore deleted memos
    question: How do I bring back deleted memos?
  phrasing_ops: 16
  slug: pipeliner-memo-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Message API from Pipeliner CRM — 15 operation(s) for message.
  name: Pipeliner CRM Message API
  phrasing_intents:
  - id: MessageRelations.get
    intent: Get a message relation
    question: How do I look up a message relation by id?
  - id: MessageRelations.delete
    intent: Delete a message relation
    question: How do I unlink a message from an account or contact?
  - id: MessageRelations.update
    intent: Update a message relation
    question: How do I change which account a message is linked to?
  - id: MessageRelations.list
    intent: List message relations
    question: Which messages are linked to accounts, contacts or leads?
  - id: MessageRelations.create
    intent: Link a message to an account or contact
    question: How do I link an email to an account?
  - id: MessageRelations.batch_delete
    intent: Delete several message relations
    question: Can I unlink many messages from accounts in one call?
  - id: MessageRelations.batch_create_or_update
    intent: Create or update many message relations
    question: Can I create or update a batch of message relations at once?
  - id: MessageRelations.batch_restore
    intent: Restore deleted message relations
    question: How do I bring back message relations I deleted?
  phrasing_ops: 24
  slug: pipeliner-message-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Note API from Pipeliner CRM — 5 operation(s) for note.
  name: Pipeliner CRM Note API
  phrasing_intents:
  - id: Notes.get
    intent: Get a note
    question: How do I read the text of a note?
  - id: Notes.delete
    intent: Delete a note
    question: How do I delete a note?
  - id: Notes.update
    intent: Update a note
    question: How do I edit the text of an existing note?
  - id: Notes.list
    intent: List notes
    question: Which notes exist in the account?
  - id: Notes.create
    intent: Create a note
    question: How do I add a note to a contact or lead?
  - id: Notes.batch_delete
    intent: Delete several notes at once
    question: Can I delete many notes in one call?
  - id: Notes.batch_create_or_update
    intent: Create or update notes in bulk
    question: Can I create or update notes for a batch of leads in one request?
  - id: Notes.batch_restore
    intent: Restore several notes at once
    question: Can I bring back notes I deleted?
  phrasing_ops: 8
  slug: pipeliner-note-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Online API from Pipeliner CRM — 35 operation(s) for online.
  name: Pipeliner CRM Online API
  phrasing_intents:
  - id: OnlineForms.get
    intent: Get an online form
    question: How do I fetch the fields and settings of an online form?
  - id: OnlineForms.delete
    intent: Delete an online form
    question: How do I permanently remove an online form?
  - id: OnlineForms.update
    intent: Update an online form
    question: Can I change the fields or status of an existing online form?
  - id: OnlineForms.list
    intent: List online forms
    question: Which online forms are defined in my account?
  - id: OnlineForms.create
    intent: Create an online form
    question: How do I create a new online form with its fields?
  - id: OnlineForms.batch_delete
    intent: Bulk delete Online Forms
    question: How do I permanently remove several Online Forms at once?
  - id: OnlineForms.batch_create_or_update
    intent: Create or update many online forms at once
    question: Can I create or update a batch of online forms in one call?
  - id: OnlineForms.batch_restore
    intent: Bulk restore Online Forms
    question: Can I bring back several Online Forms I deleted?
  phrasing_ops: 56
  slug: pipeliner-online-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Opportunity API from Pipeliner CRM — 10 operation(s) for opportunity.
  name: Pipeliner CRM Opportunity API
  phrasing_intents:
  - id: EntityFitnesses.get
    intent: Get an entity fitness configuration
    question: How do I look up one entity fitness configuration by ID?
  - id: EntityFitnesses.delete
    intent: Delete an entity fitness configuration
    question: How do I delete an entity fitness configuration?
  - id: EntityFitnesses.update
    intent: Update an entity fitness configuration
    question: How do I change the fitness indicators on an entity fitness configuration?
  - id: EntityFitnesses.list
    intent: List entity fitness configurations
    question: Which entity fitness configurations are defined?
  - id: EntityFitnesses.create
    intent: Create an entity fitness configuration
    question: How do I create a new entity fitness configuration?
  - id: EntityFitnesses.batch_delete
    intent: Delete several entity fitness configurations
    question: Can I delete multiple entity fitness configurations in one call?
  - id: EntityFitnesses.batch_create_or_update
    intent: Create or update many entity fitness configurations
    question: Can I create or update many entity fitness configurations at once?
  - id: EntityFitnesses.batch_restore
    intent: Restore several entity fitness configurations
    question: How do I bring back deleted entity fitness configurations?
  phrasing_ops: 16
  slug: pipeliner-opportunity-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Phone API from Pipeliner CRM — 5 operation(s) for phone.
  name: Pipeliner CRM Phone API
  phrasing_intents:
  - id: Phones.get
    intent: Get a phone number
    question: How do I look up a phone number by its ID?
  - id: Phones.delete
    intent: Delete a phone number
    question: How do I remove a phone number from a user?
  - id: Phones.update
    intent: Update a phone number
    question: How do I change a phone number's owner or type?
  - id: Phones.list
    intent: List phone numbers
    question: Which phone numbers are set up in Pipeliner?
  - id: Phones.create
    intent: Create a phone number
    question: How do I add a new phone number for calling?
  - id: Phones.batch_delete
    intent: Delete several phone numbers
    question: How do I remove a batch of phone numbers at once?
  - id: Phones.batch_create_or_update
    intent: Create or update many phones
    question: How do I bulk add or update several phone numbers?
  - id: Phones.batch_restore
    intent: Restore deleted phone numbers
    question: How do I bring back phones I deleted?
  phrasing_ops: 8
  slug: pipeliner-phone-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Pipeline API from Pipeliner CRM — 5 operation(s) for pipeline.
  name: Pipeliner CRM Pipeline API
  phrasing_intents:
  - id: Pipelines.get
    intent: Get a pipeline
    question: How do I look up one sales pipeline by ID?
  - id: Pipelines.delete
    intent: Delete a pipeline
    question: How do I delete a pipeline?
  - id: Pipelines.update
    intent: Rename or recolor a pipeline
    question: How do I rename a pipeline?
  - id: Pipelines.list
    intent: List pipelines
    question: What pipelines are defined in my account?
  - id: Pipelines.create
    intent: Create a pipeline
    question: How do I create a new pipeline?
  - id: Pipelines.batch_delete
    intent: Delete several pipelines in one request
    question: Can I remove several pipelines by id in a single request?
  - id: Pipelines.batch_create_or_update
    intent: Create or update pipelines in bulk
    question: Can I create or update many pipelines in one request?
  - id: Pipelines.batch_restore
    intent: Restore several deleted pipelines in one request
    question: Can I bring back several deleted pipelines at once?
  phrasing_ops: 8
  slug: pipeliner-pipeline-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Process API from Pipeliner CRM — 20 operation(s) for process.
  name: Pipeliner CRM Process API
  phrasing_intents:
  - id: Processes.get
    intent: Get a process
    question: How do I look up one process by its ID?
  - id: Processes.delete
    intent: Delete a process
    question: How do I delete a process?
  - id: Processes.update
    intent: Update a process
    question: How do I rename or retag a process?
  - id: Processes.list
    intent: List processes
    question: Which processes are defined in my Pipeliner account?
  - id: Processes.create
    intent: Create a process
    question: How do I create a new process?
  - id: Processes.batch_delete
    intent: Delete several processes in one batch
    question: Can I remove a whole list of processes in a single batch call?
  - id: Processes.batch_create_or_update
    intent: Create or update several processes in one batch
    question: Can I create new processes and update existing ones in a single batch request?
  - id: Processes.batch_restore
    intent: Restore several deleted processes in one batch
    question: Can I bring back a group of deleted processes in one call?
  phrasing_ops: 32
  slug: pipeliner-process-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Product API from Pipeliner CRM — 32 operation(s) for product.
  name: Pipeliner CRM Product API
  phrasing_intents:
  - id: Products.get
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: Products.delete
    intent: Delete a product
    question: How do I delete a product?
  - id: Products.update
    intent: Update a product
    question: How do I change a product's SKU or unit?
  - id: Products.list
    intent: List products
    question: What products are defined in my account?
  - id: Products.create
    intent: Create a product
    question: How do I add a new product to the catalog?
  - id: Products.batch_delete
    intent: Bulk delete products
    question: How do I delete several products from the catalog in one call?
  - id: Products.batch_create_or_update
    intent: Create or update products in bulk
    question: Can I create several new products and update existing ones in one request?
  - id: Products.batch_restore
    intent: Restore deleted products in bulk
    question: How do I bring back several deleted products at once?
  phrasing_ops: 50
  slug: pipeliner-product-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Product Line Items API from Pipeliner CRM — 5 operation(s) for product line items.
  name: Pipeliner CRM Product Line Items API
  phrasing_intents:
  - id: OpptyProductRelations.get
    intent: Get an opportunity product relation
    question: Can I fetch one line item from an opportunity's product relations?
  - id: OpptyProductRelations.delete
    intent: Delete an opportunity product relation
    question: How do I remove a line item from an opportunity?
  - id: OpptyProductRelations.update
    intent: Update an opportunity product relation
    question: Can I change the quantity or price of a line item on an opportunity?
  - id: OpptyProductRelations.list
    intent: List opportunity product relations
    question: Which line items are on an opportunity?
  - id: OpptyProductRelations.create
    intent: Add a product line to an opportunity
    question: How do I add a product line item to an opportunity?
  - id: OpptyProductRelations.batch_delete
    intent: Delete opportunity product relations in bulk
    question: How do I remove several opportunity line items at once?
  - id: OpptyProductRelations.batch_create_or_update
    intent: Create or update opportunity product relations in bulk
    question: Can I create or update many opportunity line items in one request?
  - id: OpptyProductRelations.batch_restore
    intent: Restore deleted opportunity product relations
    question: Can I bring back several opportunity line items that were deleted?
  phrasing_ops: 8
  slug: pipeliner-product-line-items-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Profile API from Pipeliner CRM — 11 operation(s) for profile.
  name: Pipeliner CRM Profile API
  phrasing_intents:
  - id: Profiles.get
    intent: Get a profile
    question: What does a particular profile contain?
  - id: Profiles.list
    intent: List all profiles
    question: Which profiles are defined in the system?
  - id: ProfileRelations.get
    intent: Get a profile relation
    question: How do I look up a single contact relation by its ID?
  - id: ProfileRelations.delete
    intent: Delete a profile relation
    question: How do I unlink a profile relation?
  - id: ProfileRelations.update
    intent: Update a profile relation
    question: How do I change which account a profile relation points to?
  - id: ProfileRelations.list
    intent: List all profile relations
    question: Which profile relations exist in the system?
  - id: ProfileRelations.create
    intent: Create a profile relation
    question: How do I link a profile to an account or opportunity?
  - id: ProfileRelations.batch_delete
    intent: Delete several profile relations in one batch
    question: How do I remove many profile relations in a single request?
  phrasing_ops: 14
  slug: pipeliner-profile-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Project API from Pipeliner CRM — 37 operation(s) for project.
  name: Pipeliner CRM Project API
  phrasing_intents:
  - id: Projects.get
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: Projects.delete
    intent: Delete a project
    question: How do I delete a project?
  - id: Projects.update
    intent: Update a project
    question: How do I change a project's owner or revenue goal?
  - id: Projects.list
    intent: List projects
    question: Which projects are defined in Pipeliner?
  - id: Projects.create
    intent: Create a project
    question: How do I create a new project?
  - id: Projects.batch_delete
    intent: Delete a batch of projects
    question: How can I remove a whole list of projects in a single call?
  - id: Projects.batch_create_or_update
    intent: Create or update projects in bulk
    question: Can I create or update many projects in one request?
  - id: Projects.batch_restore
    intent: Restore a batch of deleted projects
    question: How do I undelete a group of projects by ID?
  phrasing_ops: 58
  slug: pipeliner-project-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Quote API from Pipeliner CRM — 45 operation(s) for quote.
  name: Pipeliner CRM Quote API
  phrasing_intents:
  - id: Quotes.get
    intent: Get a quote
    question: How do I look up a quote by its ID?
  - id: Quotes.delete
    intent: Delete a quote
    question: How do I delete a quote?
  - id: Quotes.update
    intent: Update a quote
    question: How do I change the expiration date of a quote?
  - id: Quotes.list
    intent: List quotes
    question: Which quotes have I created?
  - id: Quotes.create
    intent: Create a quote
    question: How do I create a new quote for an opportunity?
  - id: Quotes.batch_delete
    intent: Delete several quotes at once
    question: Can I delete a batch of quotes in one call?
  - id: Quotes.batch_create_or_update
    intent: Create or update quotes in bulk
    question: Can I create or update many quotes in a single request?
  - id: Quotes.batch_restore
    intent: Restore deleted quotes
    question: How do I bring back quotes I deleted?
  phrasing_ops: 72
  slug: pipeliner-quote-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Report API from Pipeliner CRM — 13 operation(s) for report.
  name: Pipeliner CRM Report API
  phrasing_intents:
  - id: Reports.get
    intent: Get a saved report
    question: How do I look up a saved report by its ID?
  - id: Reports.list
    intent: List saved reports
    question: Which saved reports do I have?
  - id: ReportFolders.get
    intent: Get a report folder
    question: How do I look up a report folder by its ID?
  - id: ReportFolders.list
    intent: List report folders
    question: Which folders hold my saved reports?
  - id: ReportSchedules.get
    intent: Get a report schedule
    question: How do I look up a scheduled report by its ID?
  - id: ReportSchedules.delete
    intent: Delete a report schedule
    question: How do I stop a scheduled report from being sent?
  - id: ReportSchedules.update
    intent: Update a report schedule
    question: How do I change the recipients of a scheduled report?
  - id: ReportSchedules.list
    intent: List report schedules
    question: Which reports are scheduled to be emailed automatically?
  phrasing_ops: 16
  slug: pipeliner-report-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The SalesRole API from Pipeliner CRM — 5 operation(s) for salesrole.
  name: Pipeliner CRM Sales Role API
  phrasing_intents:
  - id: SalesRoles.get
    intent: Get a sales role
    question: What color and name does a particular sales role have?
  - id: SalesRoles.delete
    intent: Delete a sales role
    question: How do I remove a sales role from Pipeliner?
  - id: SalesRoles.update
    intent: Rename or recolor a sales role
    question: Can I change the color code of an existing sales role?
  - id: SalesRoles.list
    intent: List sales roles
    question: Which sales roles are defined in my account?
  - id: SalesRoles.create
    intent: Create a sales role
    question: How do I add a new sales role with a color code?
  - id: SalesRoles.batch_delete
    intent: Delete several sales roles at once
    question: How do I remove a batch of sales roles in a single request?
  - id: SalesRoles.batch_create_or_update
    intent: Create or update many sales roles
    question: Can I create or update a batch of sales roles in one request?
  - id: SalesRoles.batch_restore
    intent: Restore deleted sales roles in bulk
    question: How do I bring back a batch of deleted sales roles?
  phrasing_ops: 8
  slug: pipeliner-salesrole-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The SalesUnit API from Pipeliner CRM — 7 operation(s) for salesunit.
  name: Pipeliner CRM Sales Unit API
  phrasing_intents:
  - id: SalesUnits.get
    intent: Get a sales unit
    question: How do I look up one sales unit by ID?
  - id: SalesUnits.delete
    intent: Delete a sales unit
    question: How do I delete a sales unit?
  - id: SalesUnits.update
    intent: Rename or re-parent a sales unit
    question: How do I rename a sales unit?
  - id: SalesUnits.list
    intent: List sales units
    question: Which sales units exist in my account?
  - id: SalesUnits.create
    intent: Create a sales unit
    question: How do I create a new sales unit?
  - id: SalesUnits.batch_delete
    intent: Delete several sales units at once
    question: Can I delete a batch of sales units in one call?
  - id: SalesUnits.batch_create_or_update
    intent: Create or update many sales units at once
    question: Can I create or update a batch of sales units in one request?
  - id: SalesUnits.batch_restore
    intent: Restore deleted sales units
    question: Can I bring back several deleted sales units at once?
  phrasing_ops: 10
  slug: pipeliner-salesunit-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Step API from Pipeliner CRM — 15 operation(s) for step.
  name: Pipeliner CRM Step API
  phrasing_intents:
  - id: Steps.get
    intent: Get a step in a process
    question: How do I look up one step by its ID?
  - id: Steps.delete
    intent: Delete a step
    question: How do I remove a step from a process?
  - id: Steps.update
    intent: Update a step
    question: How do I rename a step or change its order?
  - id: Steps.list
    intent: List steps in a process
    question: Which steps are defined in my process?
  - id: Steps.create
    intent: Create a step
    question: How do I add a new step to a lead or opportunity process?
  - id: Steps.batch_delete
    intent: Delete multiple steps in one request
    question: How do I delete a whole list of steps with a single call?
  - id: Steps.batch_create_or_update
    intent: Create or update many steps at once
    question: Can I create and update multiple steps in a single request?
  - id: Steps.batch_restore
    intent: Restore multiple deleted steps in one request
    question: How do I undelete a group of steps in one go?
  phrasing_ops: 24
  slug: pipeliner-step-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Tag API from Pipeliner CRM — 10 operation(s) for tag.
  name: Pipeliner CRM Tag API
  phrasing_intents:
  - id: Tags.get
    intent: Get a tag
    question: How do I look up a tag by its ID?
  - id: Tags.delete
    intent: Delete a tag
    question: How do I delete a tag?
  - id: Tags.update
    intent: Update a tag
    question: How do I rename a tag?
  - id: Tags.list
    intent: List tags
    question: What tags are defined in my Pipeliner account?
  - id: Tags.create
    intent: Create a tag
    question: How do I create a new tag with a color?
  - id: Tags.batch_delete
    intent: Delete several tags at once
    question: Can I delete a batch of tags in one request?
  - id: Tags.batch_create_or_update
    intent: Create or update tags in bulk
    question: Can I create new tags and update existing ones in one bulk request?
  - id: Tags.batch_restore
    intent: Restore deleted tags
    question: How do I bring back tags I deleted?
  phrasing_ops: 16
  slug: pipeliner-tag-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Target API from Pipeliner CRM — 10 operation(s) for target.
  name: Pipeliner CRM Target API
  phrasing_intents:
  - id: Targets.get
    intent: Get a target
    question: How do I look up one target by its ID?
  - id: Targets.delete
    intent: Delete a target
    question: How do I permanently remove a target?
  - id: Targets.update
    intent: Update a target
    question: How do I change a target's name or owner?
  - id: Targets.list
    intent: List targets
    question: Which targets have I defined?
  - id: Targets.create
    intent: Create a target
    question: How do I create a new target for a user?
  - id: Targets.batch_delete
    intent: Delete several targets at once
    question: How do I delete many targets in one request?
  - id: Targets.batch_create_or_update
    intent: Create or update targets in bulk
    question: How do I create or update many targets in one request?
  - id: Targets.batch_restore
    intent: Restore deleted targets
    question: How do I bring back targets I deleted?
  phrasing_ops: 16
  slug: pipeliner-target-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Text API from Pipeliner CRM — 15 operation(s) for text.
  name: Pipeliner CRM Text API
  phrasing_intents:
  - id: TextMessages.get
    intent: Get a text message
    question: How do I read the content of a text message?
  - id: TextMessages.delete
    intent: Delete a text message
    question: How do I delete a single text message?
  - id: TextMessages.update
    intent: Update a text message
    question: How do I change the content of a text message?
  - id: TextMessages.list
    intent: List text messages
    question: Which text messages have been sent in a conversation?
  - id: TextMessages.create
    intent: Send a text message to a conversation
    question: How do I send an outgoing SMS to a chat conversation?
  - id: TextMessages.batch_delete
    intent: Delete several text messages
    question: How do I remove a batch of text messages at once?
  - id: TextMessages.batch_create_or_update
    intent: Create or update text messages in bulk
    question: How do I create many text messages in one request?
  - id: TextMessages.batch_restore
    intent: Restore deleted text messages
    question: How do I bring back text messages I deleted?
  phrasing_ops: 24
  slug: pipeliner-text-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Timeframe API from Pipeliner CRM — 2 operation(s) for timeframe.
  name: Pipeliner CRM Timeframe API
  phrasing_intents:
  - id: Timeframes.get
    intent: Get a timeframe
    question: What are the details of one timeframe?
  - id: Timeframes.list
    intent: List timeframes
    question: Which timeframes are defined?
  phrasing_ops: 2
  slug: pipeliner-timeframe-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Translation API from Pipeliner CRM — 5 operation(s) for translation.
  name: Pipeliner CRM Translation API
  phrasing_intents:
  - id: Translations.get
    intent: Get a translation
    question: How do I look up one translation by its ID?
  - id: Translations.delete
    intent: Delete a translation
    question: How do I delete a translation?
  - id: Translations.update
    intent: Update a translation
    question: How do I change the German text of an existing translation?
  - id: Translations.list
    intent: List translations
    question: What translations are defined in the system?
  - id: Translations.create
    intent: Create a translation
    question: How do I add a new translation for a field?
  - id: Translations.batch_delete
    intent: Delete several translations at once
    question: Can I delete many translations in one request?
  - id: Translations.batch_create_or_update
    intent: Create or update many translations
    question: Can I create new translations and update existing ones in one batch?
  - id: Translations.batch_restore
    intent: Restore several translations
    question: Can I restore deleted translations in bulk?
  phrasing_ops: 8
  slug: pipeliner-translation-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Type API from Pipeliner CRM — 2 operation(s) for type.
  name: Pipeliner CRM Type API
  phrasing_intents:
  - id: Types.get
    intent: Get an entity type
    question: How do I look up a single entity type by its ID?
  - id: Types.list
    intent: List entity types
    question: Which entity types are defined in my Pipeliner Cloud org?
  phrasing_ops: 2
  slug: pipeliner-type-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Unsubscribed API from Pipeliner CRM — 5 operation(s) for unsubscribed.
  name: Pipeliner CRM Unsubscribed API
  phrasing_intents:
  - id: UnsubscribedPhones.get
    intent: Get an unsubscribed phone
    question: How do I look up a phone number that opted out of SMS?
  - id: UnsubscribedPhones.delete
    intent: Delete an unsubscribed phone
    question: How do I remove a phone number from the unsubscribed list?
  - id: UnsubscribedPhones.update
    intent: Update an unsubscribed phone
    question: Can I change the phone number on an unsubscribed record?
  - id: UnsubscribedPhones.list
    intent: List unsubscribed phones
    question: Which phone numbers have opted out of SMS?
  - id: UnsubscribedPhones.create
    intent: Add a phone to the unsubscribed list
    question: How do I add a phone number that no longer wants SMS messages?
  - id: UnsubscribedPhones.batch_delete
    intent: Delete several unsubscribed phones
    question: Can I remove many opt-out records in one request?
  - id: UnsubscribedPhones.batch_create_or_update
    intent: Create or update many unsubscribed phones
    question: Can I add new opt-out records and update existing ones in one batch?
  - id: UnsubscribedPhones.batch_restore
    intent: Restore deleted unsubscribed phones
    question: How do I bring back opt-out records I deleted by mistake?
  phrasing_ops: 8
  slug: pipeliner-unsubscribed-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Webhook API from Pipeliner CRM — 10 operation(s) for webhook.
  name: Pipeliner CRM Webhook API
  phrasing_intents:
  - id: Webhooks.get
    intent: Get a webhook
    question: How do I look up one webhook by its ID?
  - id: Webhooks.delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: Webhooks.update
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: Webhooks.list
    intent: List webhooks
    question: Which webhooks are configured in my Pipeliner account?
  - id: Webhooks.create
    intent: Create a webhook
    question: How do I create a webhook that posts to my own URL?
  - id: Webhooks.batch_delete
    intent: Delete several webhooks at once
    question: Can I remove a batch of webhooks in one request?
  - id: Webhooks.batch_create_or_update
    intent: Create or update many webhooks at once
    question: Can I create or update a batch of webhooks in a single call?
  - id: Webhooks.batch_restore
    intent: Restore several webhooks at once
    question: Can I bring back a batch of deleted webhooks?
  phrasing_ops: 16
  slug: pipeliner-webhook-api
- baseURL: https://us-east.api.pipelinersales.com/api/v100/rest/spaces/{space_id}
  baseurl_source: declared
  description: The Webresource API from Pipeliner CRM — 5 operation(s) for webresource.
  name: Pipeliner CRM Webresource API
  phrasing_intents:
  - id: Webresources.get
    intent: Get a web resource
    question: How do I fetch a single embedded web resource by ID?
  - id: Webresources.delete
    intent: Delete a web resource
    question: How do I remove an embedded web resource?
  - id: Webresources.update
    intent: Update a web resource
    question: How do I change the URL template of an existing web resource?
  - id: Webresources.list
    intent: List web resources
    question: Which embedded web resources are defined in my Pipeliner account?
  - id: Webresources.create
    intent: Create a web resource
    question: How do I add a new embedded web resource for an account or lead?
  - id: Webresources.batch_delete
    intent: Delete several web resources at once
    question: Can I remove multiple web resources in one call?
  - id: Webresources.batch_create_or_update
    intent: Create or update web resources in bulk
    question: How do I create or update many web resources in a single request?
  - id: Webresources.batch_restore
    intent: Restore deleted web resources
    question: How do I bring back web resources I deleted?
  phrasing_ops: 8
  slug: pipeliner-webresource-api
artifact_total: 133
asyncapis:
- description: ''
  name: Pipeliner Webhooks
  slug: pipeliner-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pipeliner/plans/pipeliner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipeliner-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/capabilities/pipeliner-capability-edges.yml
  title: Pipeliner CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/pipeliner-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/llms/pipeliner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipeliner-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.coevera.com/
- group: agent
  href: https://artifacts.apis.io/pipeliner/agentic-access/pipeliner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipeliner-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/rules/pipeliner-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeliner-rules.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/json-ld/pipeliner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipeliner-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipeliner/vocabulary/pipeliner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipeliner-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/asyncapi/pipeliner-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pipeliner-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/data-model/pipeliner-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipeliner-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/conventions/pipeliner-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipeliner-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.coevera.com/security/
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pipeliner-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pipeliner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipeliner-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/security/pipeliner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipeliner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pipeliner/authentication/pipeliner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipeliner-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/errors/pipeliner-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipeliner-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipeliner/conformance/pipeliner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipeliner-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipeliner/well-known/pipeliner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipeliner-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/hosts/pipeliner-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pipeliner-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/vendors/pipeliner-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pipeliner-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pipelinersales.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pipelinersales.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.pipelinersales.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.pipelinersales.com/api-docs
- group: operate
  title: ''
  type: Support
  url: https://help.pipelinersales.com
- group: company
  title: ''
  type: Blog
  url: https://www.coevera.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coevera.com/crm/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coevera.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coevera.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.coevera.com/sales-crm/sign-up-geolocation/
- group: start
  title: ''
  type: Login
  url: https://www.coevera.com/log-in/
- group: commercial
  href: https://artifacts.apis.io/pipeliner/terms/pipeliner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pipeliner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/privacy/pipeliner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pipeliner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/compliance/pipeliner-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pipeliner-compliance.yml
- group: other
  href: https://artifacts.apis.io/pipeliner/eligibility/pipeliner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pipeliner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pipeliner/ai-preferences/pipeliner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pipeliner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pipeliner/data-license/pipeliner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pipeliner-data-license.yml
created: '2026-09-22'
description: Pipeliner CRM provides a visual sales pipeline and customer relationship management platform that helps businesses track leads, manage contacts, and automate sales processes. The solution offers customizable pipelines, activity tracking, reporting, and integration capabilities, enabling teams to improve productivity and close deals more efficiently. It serves a range of industries with a focus on sales automation and pipeline visibility, delivering a cloud‑based CRM experience.
finops:
- has_sources: true
  method: derived
  name: Pipeliner CRM Finops
  primary_unit: user
  service_category: ''
  slug: pipeliner-finops
  template: false
json_schemas:
- name: Account
  property_count: 61
  slug: pipeliner-account
- name: AccountSocialRelation
  property_count: 32
  slug: pipeliner-account-social-relation
- name: Appointment
  property_count: 57
  slug: pipeliner-appointment
- name: ApprovalApprover
  property_count: 12
  slug: pipeliner-approval-approver
- name: ApprovalProcessActivityLogLine
  property_count: 13
  slug: pipeliner-approval-process-activity-log-line
- name: ApprovalProcess
  property_count: 17
  slug: pipeliner-approval-process
- name: Approval
  property_count: 29
  slug: pipeliner-approval
- name: batchAccountInput
  property_count: 44
  slug: pipeliner-batch-account-input
- name: batchApprovalInput
  property_count: 13
  slug: pipeliner-batch-approval-input
- name: batchCallInput
  property_count: 15
  slug: pipeliner-batch-call-input
- name: batchChatConversationInput
  property_count: 4
  slug: pipeliner-batch-chat-conversation-input
- name: batchClientInput
  property_count: 15
  slug: pipeliner-batch-client-input
- name: batchCloudObjectTemplateInput
  property_count: 12
  slug: pipeliner-batch-cloud-object-template-input
- name: batchContactInput
  property_count: 48
  slug: pipeliner-batch-contact-input
- name: batchCountryCrmInput
  property_count: 4
  slug: pipeliner-batch-country-crm-input
- name: batchCustomEntityInput
  property_count: 13
  slug: pipeliner-batch-custom-entity-input
- name: batchDataInput
  property_count: 7
  slug: pipeliner-batch-data-input
- name: batchMasterRightInput
  property_count: 161
  slug: pipeliner-batch-master-right-input
- name: Call
  property_count: 29
  slug: pipeliner-call
- name: ChatConversation
  property_count: 10
  slug: pipeliner-chat-conversation
- name: ClientFavorite
  property_count: 30
  slug: pipeliner-client-favorite
- name: Client
  property_count: 38
  slug: pipeliner-client
- name: ClientStoryRead
  property_count: 16
  slug: pipeliner-client-story-read
- name: CloudObjectRelation
  property_count: 53
  slug: pipeliner-cloud-object-relation
- name: CloudObjectTemplate
  property_count: 22
  slug: pipeliner-cloud-object-template
- name: CompanyEmail
  property_count: 15
  slug: pipeliner-company-email
- name: Contact
  property_count: 60
  slug: pipeliner-contact
- name: ContactSocialRelation
  property_count: 32
  slug: pipeliner-contact-social-relation
- name: CountryCrm
  property_count: 8
  slug: pipeliner-country-crm
- name: createAccountInput
  property_count: 44
  slug: pipeliner-create-account-input
- name: createAccountSocialRelationInput
  property_count: 30
  slug: pipeliner-create-account-social-relation-input
- name: createApprovalInput
  property_count: 14
  slug: pipeliner-create-approval-input
- name: createCallInput
  property_count: 16
  slug: pipeliner-create-call-input
- name: createChatConversationInput
  property_count: 5
  slug: pipeliner-create-chat-conversation-input
- name: createClientInput
  property_count: 24
  slug: pipeliner-create-client-input
- name: createCloudObjectRelationInput
  property_count: 28
  slug: pipeliner-create-cloud-object-relation-input
- name: createCloudObjectTemplateInput
  property_count: 15
  slug: pipeliner-create-cloud-object-template-input
- name: createContactInput
  property_count: 45
  slug: pipeliner-create-contact-input
- name: createCountryCrmInput
  property_count: 5
  slug: pipeliner-create-country-crm-input
- name: createCurrencyExchangeRateInput
  property_count: 6
  slug: pipeliner-create-currency-exchange-rate-input
- name: createCurrencyExchangeRatesListInput
  property_count: 5
  slug: pipeliner-create-currency-exchange-rates-list-input
- name: createCurrencyInput
  property_count: 6
  slug: pipeliner-create-currency-input
- name: createCustomEntityInput
  property_count: 14
  slug: pipeliner-create-custom-entity-input
- name: createDataInput
  property_count: 10
  slug: pipeliner-create-data-input
- name: createMasterRightInput
  property_count: 162
  slug: pipeliner-create-master-right-input
- name: CurrencyExchangeRate
  property_count: 11
  slug: pipeliner-currency-exchange-rate
- name: CurrencyExchangeRatesList
  property_count: 8
  slug: pipeliner-currency-exchange-rates-list
- name: Currency
  property_count: 10
  slug: pipeliner-currency
- name: CustomEntity
  property_count: 23
  slug: pipeliner-custom-entity
- name: CustomEntityType
  property_count: 14
  slug: pipeliner-custom-entity-type
- name: Data
  property_count: 15
  slug: pipeliner-data
- name: Entity
  property_count: 20
  slug: pipeliner-entity
- name: Error
  property_count: 5
  slug: pipeliner-error
- name: GhostLeadOpptyContactRelation
  property_count: 16
  slug: pipeliner-ghost-lead-oppty-contact-relation
- name: MasterRight
  property_count: 165
  slug: pipeliner-master-right
- name: Opportunity
  property_count: 67
  slug: pipeliner-opportunity
- name: updateAccountInput
  property_count: 43
  slug: pipeliner-update-account-input
- name: updateCallInput
  property_count: 14
  slug: pipeliner-update-call-input
- name: updateChatConversationInput
  property_count: 3
  slug: pipeliner-update-chat-conversation-input
- name: updateClientInput
  property_count: 14
  slug: pipeliner-update-client-input
- name: updateCloudObjectTemplateInput
  property_count: 11
  slug: pipeliner-update-cloud-object-template-input
- name: updateContactInput
  property_count: 47
  slug: pipeliner-update-contact-input
- name: updateCountryCrmInput
  property_count: 3
  slug: pipeliner-update-country-crm-input
- name: updateCustomEntityInput
  property_count: 12
  slug: pipeliner-update-custom-entity-input
- name: updateDataInput
  property_count: 6
  slug: pipeliner-update-data-input
- name: updateMasterRightInput
  property_count: 160
  slug: pipeliner-update-master-right-input
jsonld:
- class_count: 120
  name: Pipeliner Context
  property_count: 255
  slug: pipeliner-context
layout: provider
modified: '2026-09-22'
name: Pipeliner CRM
nav: Providers
network: true
overview: 'Pipeliner CRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Account API, Activity API, Approval API, and 48 more. Tagged areas include CRM, Sales, Automation, Pipelines, and Cloud.


  The Pipeliner CRM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pipeliner CRM''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Pipeliner CRM Plans Pricing
  plan_count: 3
  slug: pipeliner-plans-pricing
- name: Pipeliner CRM Price Estimates
  plan_count: 0
  slug: pipeliner-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Pipeliner CRM API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: pipeliner-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.86
  coverage:
    artifact_dirs: 39
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 20.3
    discoverability: 69.6
    operational_transparency: 16.7
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 51
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pipeliner/pipeliner-2026-10-11T112558.png
security:
- kind: authentication
  name: Pipeliner CRM Authentication
  slug: pipeliner-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pipeliner CRM Domain Security
  slug: pipeliner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pipeliner CRM Vulnerability Disclosure
  slug: pipeliner-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pipeliner CRM Trust Center
  slug: pipeliner-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: pipeliner-client-list-and-fetch
  slug: pipeliner-client-list-and-fetch
  url: https://artifacts.apis.io/pipeliner/skills/pipeliner-client-list-and-fetch.md
- name: pipeliner-create-and-list-accounts
  slug: pipeliner-create-and-list-accounts
  url: https://artifacts.apis.io/pipeliner/skills/pipeliner-create-and-list-accounts.md
- name: pipeliner-create-and-list-webhook
  slug: pipeliner-create-and-list-webhook
  url: https://artifacts.apis.io/pipeliner/skills/pipeliner-create-and-list-webhook.md
- name: pipeliner-create-product
  slug: pipeliner-create-product
  url: https://artifacts.apis.io/pipeliner/skills/pipeliner-create-product.md
- name: pipeliner-manage-pipeline
  slug: pipeliner-manage-pipeline
  url: https://artifacts.apis.io/pipeliner/skills/pipeliner-manage-pipeline.md
slug: pipeliner
tags:
- CRM
- Sales
- Automation
- Pipelines
- Cloud
website: https://www.coevera.com/
---
