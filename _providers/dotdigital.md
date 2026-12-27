---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 2
  name: Dotdigital Agentic Access
  operation_count: 504
  slug: dotdigital-agentic-access
  summary_line: 504 operations · 228 acting · 2 human-in-the-loop
api_count: 43
apis:
- description: A remote MCP server that exposes the Dotdigital OpenAPI corpus and the developer-hub documentation to AI coding tools. Seven read-only tools (list-specs, list-endpoints, get-endpoint, search-endpoints
  name: Dotdigital Marketing Developer Hub MCP Server
  slug: dotdigital-marketing-developer-hub-mcp-server
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Accounts and Utilities API from Dotdigital — 3 operation(s) for accounts and utilities.
  name: Dotdigital Accounts and Utilities API
  phrasing_intents:
  - id: get-account-information
    intent: Get account status summary
    question: How many credits does my account have left?
  - id: get-server-time
    intent: Get the server time
    question: What time is it on the server right now?
  - id: empty-recycle-bin
    intent: Empty the account recycle bin
    question: How do I permanently delete everything in the recycle bin?
  phrasing_ops: 3
  slug: dotdigital-accounts-and-utilities-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The ApiAccount API from Dotdigital — 8 operation(s) for apiaccount.
  name: Dotdigital API Account API
  phrasing_intents:
  - id: ApiAccount_GetCurrentAccountInfo
    intent: Get my account summary
    question: What is the current status of my account?
  - id: ApiAccount_GetServerTime
    intent: Get the server time
    question: What time is it on the server?
  - id: ApiAccount_CreateAccount
    intent: Create an account
    question: How do I create a new account?
  - id: ApiAccount_CreateManagedUser
    intent: Create a managed user
    question: How do I add a managed user to an account?
  - id: ApiAccount_CreateOAuthToken
    intent: Add an OAuth token to an account
    question: How do I add an OAuth token to an account?
  - id: ApiAccount_UpdateTheme
    intent: Change an account's theme colors
    question: How do I change the primary and secondary colors of my account theme?
  - id: ApiAccount_CreateApiUser
    intent: Create an API user
    question: How do I create an API user for an account?
  - id: ApiAccount_EmptyRecycleBin
    intent: Empty the account recycle bin
    question: How do I permanently empty the recycle bin?
  phrasing_ops: 8
  slug: dotdigital-apiaccount-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiAddressBook API from Dotdigital — 6 operation(s) for apiaddressbook.
  name: Dotdigital API Address Book API
  phrasing_intents:
  - id: ApiAddressBook_GetAddressBookById
    intent: Get an address book
    question: How do I look up one address book by its ID?
  - id: ApiAddressBook_UpdateAddressBook
    intent: Rename or change a list's visibility
    question: Can I rename an existing address book?
  - id: ApiAddressBook_DeleteAddressBook
    intent: Delete an address book
    question: How do I delete an address book?
  - id: ApiAddressBook_GetAddressBooks
    intent: List all address books
    question: What address books do I have?
  - id: ApiAddressBook_CreateAddressBook
    intent: Create an address book
    question: How do I create a new address book?
  - id: ApiAddressBook_GetPrivateAddressBooks
    intent: List private address books
    question: Which address books are private?
  - id: ApiAddressBook_GetPublicAddressBooks
    intent: List public address books
    question: Which address books are public?
  - id: ApiAddressBook_GetAddressBooksForContact
    intent: List address books a contact belongs to
    question: Which address books is a particular contact in?
  phrasing_ops: 9
  slug: dotdigital-apiaddressbook-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiCampaign API from Dotdigital — 11 operation(s) for apicampaign.
  name: Dotdigital API Campaign API
  phrasing_intents:
  - id: ApiCampaign_GetCampaignById
    intent: Get a campaign by ID
    question: How do I look up a single email campaign by its ID?
  - id: ApiCampaign_UpdateCampaign
    intent: Update a campaign's subject and content
    question: How do I change the subject and sender of an existing campaign?
  - id: ApiCampaign_GetCampaigns
    intent: List all campaigns
    question: What campaigns do I have in my account?
  - id: ApiCampaign_CreateCampaign
    intent: Create a campaign
    question: How do I create a new email campaign?
  - id: ApiCampaign_GetCampaignsWithFilters
    intent: List campaigns matching filters
    question: Which campaigns were sent to a particular tag?
  - id: ApiCampaign_GetCampaignsWithDetails
    intent: List campaigns with type and tags
    question: Can I see each campaign's type and assigned tags?
  - id: ApiCampaign_GetCampaignsForAddressBook
    intent: List campaigns sent to a list
    question: Which campaigns have been sent to a particular address book?
  - id: ApiCampaign_GetSentCampaignsWithActivitySinceDate
    intent: List sent campaigns with activity since a date
    question: Which sent campaigns have had opens or clicks since a date?
  phrasing_ops: 13
  slug: dotdigital-apicampaign-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiCampaignFromAddress API from Dotdigital — 1 operation(s) for apicampaignfromaddress.
  name: Dotdigital API Campaign From Address API
  phrasing_intents:
  - id: ApiCampaignFromAddress_GetCustomFromAddresses
    intent: List custom from addresses for campaigns
    question: Which custom sender addresses can I use in a campaign?
  phrasing_ops: 1
  slug: dotdigital-apicampaignfromaddress-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiCampaignReporting API from Dotdigital — 24 operation(s) for apicampaignreporting.
  name: Dotdigital API Campaign Reporting API
  phrasing_intents:
  - id: ApiCampaignReporting_GetCampaignSummary
    intent: Get a campaign's reporting summary
    question: How did a campaign perform overall, with totals for opens, clicks and revenue?
  - id: ApiCampaignReporting_GetCampaignActivities
    intent: List every contact's activity on a campaign
    question: Who opened, clicked and replied to my campaign, and what did they do?
  - id: ApiCampaignReporting_GetCampaignActivitiesSinceDate
    intent: List contacts' campaign activity since a date
    question: Can I see only the contacts who engaged with my campaign after a certain date?
  - id: ApiCampaignReporting_GetCampaignContactActivity
    intent: Get one contact's activity on a campaign
    question: What did a specific contact do on my campaign?
  - id: ApiCampaignReporting_GetCampaignClicks
    intent: List all link clicks on a campaign
    question: Which links in my campaign were clicked most often?
  - id: ApiCampaignReporting_GetCampaignClicksSinceDate
    intent: List link clicks on a campaign after a date
    question: Can I see only the link clicks that happened after a certain date?
  - id: ApiCampaignReporting_GetCampaignContactClicks
    intent: List one contact's link clicks on a campaign
    question: Which links did a specific contact click in my campaign?
  - id: ApiCampaignReporting_GetCampaignOpens
    intent: List all opens of a campaign
    question: Who opened my campaign, and how many times?
  phrasing_ops: 24
  slug: dotdigital-apicampaignreporting-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiCampaignSend API from Dotdigital — 3 operation(s) for apicampaignsend.
  name: Dotdigital API Campaign Send API
  phrasing_intents:
  - id: ApiCampaignSend_SendCampaign
    intent: Send a campaign to lists or contacts
    question: How do I send a campaign to a list of contacts right away?
  - id: ApiCampaignSend_SendTimeOptimisedCampaign
    intent: Send a campaign at the best time
    question: Can I send a campaign so it lands in inboxes at the best time for each recipient?
  - id: ApiCampaignSend_GetCampaignSendProgress
    intent: Check a campaign send's progress
    question: Has my campaign send finished yet?
  phrasing_ops: 3
  slug: dotdigital-apicampaignsend-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiContact API from Dotdigital — 43 operation(s) for apicontact.
  name: Dotdigital API Contact API
  phrasing_intents:
  - id: ApiContact_GetSuppressedContacts
    intent: List contacts suppressed since a date
    question: Which contacts were suppressed after a certain date?
  - id: ApiContact_GetUnsubscribedContacts
    intent: List contacts who unsubscribed since a date
    question: Who unsubscribed from my emails after a given date?
  - id: ApiContact_GetModifiedContacts
    intent: List contacts modified since a date
    question: Which contacts were changed after a certain date?
  - id: ApiContact_GetNewContacts
    intent: List contacts created since a date
    question: Who were the new contacts added since a date?
  - id: ApiContact_GetContacts
    intent: List all contacts in the account
    question: What contacts are in my account?
  - id: ApiContact_CreateContact
    intent: Create a contact
    question: How do I add a new subscriber to my account?
  - id: ApiContact_GetContactById
    intent: Get a contact by ID
    question: How do I look up a contact's details by ID?
  - id: ApiContact_UpdateContact
    intent: Update a contact
    question: How do I change a contact's email address?
  phrasing_ops: 54
  slug: dotdigital-apicontact-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiContactImport API from Dotdigital — 8 operation(s) for apicontactimport.
  name: Dotdigital API Contact Import API
  phrasing_intents:
  - id: ApiContactImport_ImportContactsToAddressBook
    intent: Bulk import contacts into an address book
    question: How do I bulk add or update contacts into a specific address book?
  - id: ApiContactImport_ImportContactsToAddressBookWithMergeOption
    intent: Import contacts into an address book with a merge option
    question: How do I merge imported contacts into an address book?
  - id: ApiContactImport_ImportContacts
    intent: Bulk import contacts across all address books
    question: How do I bulk import contacts without picking an address book?
  - id: ApiContactImport_ImportContactsCollection
    intent: Bulk import a collection of contacts
    question: Can I import a list of contacts as a collection?
  - id: ApiContactImport_ImportContactsWithMergeOption
    intent: Bulk import contacts with a merge option
    question: How do I bulk import contacts and merge them with existing ones?
  - id: ApiContactImport_GetContactImportProgress
    intent: Check the progress of a contact import
    question: Has my contact import finished yet?
  - id: ApiContactImport_GetContactImportReport
    intent: Get a report of a contact import
    question: How many contacts were imported successfully?
  - id: ApiContactImport_GetContactImportReportFaults
    intent: Get the contacts that failed import
    question: Which contacts failed to import?
  phrasing_ops: 8
  slug: dotdigital-apicontactimport-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiDataField API from Dotdigital — 2 operation(s) for apidatafield.
  name: Dotdigital API Data Field API
  phrasing_intents:
  - id: ApiDataField_CreateDataField
    intent: Create a data field
    question: How do I add a new custom field to store a contact's loyalty tier?
  - id: ApiDataField_GetDataFields
    intent: List data fields in the account
    question: Which custom data fields are defined in my account?
  - id: ApiDataField_DeleteDataField
    intent: Delete a data field
    question: How do I remove a custom field I no longer use?
  phrasing_ops: 3
  slug: dotdigital-apidatafield-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiEcommerce API from Dotdigital — 4 operation(s) for apiecommerce.
  name: Dotdigital API Ecommerce API
  phrasing_intents:
  - id: ApiEcommerce_GetKpiMetricSummaries
    intent: Get retail KPI summaries for a date range
    question: What are my retail KPIs for a specific date range?
  - id: ApiEcommerce_RefreshSummaries
    intent: Refresh retail metric data
    question: How do I force a refresh of my retail metric data?
  - id: ApiEcommerce_GetAllKpiMetricSummaries
    intent: Get KPI summaries across all date ranges
    question: Can I see KPI summaries for every date range at once?
  - id: ApiEcommerce_GetMetricSummary
    intent: Get one KPI metric for a date range
    question: What is the value of one KPI metric over a date range?
  - id: ApiEcommerce_GetTransactionalDataByCollectionFromIdFromDate
    intent: List orders since a date
    question: How do I get all orders placed since a certain date?
  phrasing_ops: 5
  slug: dotdigital-apiecommerce-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiPreference API from Dotdigital — 14 operation(s) for apipreference.
  name: Dotdigital API Preference API
  phrasing_intents:
  - id: ApiPreference_GetPreferences
    intent: Get the preference tree
    question: What preferences are set up in my account?
  - id: ApiPreference_CreatePreference
    intent: Create a preference or category
    question: How do I create a new preference category?
  - id: ApiPreference_GetPreferencesSinceDate
    intent: Get preferences modified since a date
    question: Which preferences changed since a given date?
  - id: ApiPreference_UpdatePreference
    intent: Update a preference
    question: How do I change the name or order of an existing preference?
  - id: ApiPreference_DeletePreference
    intent: Delete a preference
    question: How do I remove a preference category?
  - id: ApiPreference_GetContactsWithPreference
    intent: List contacts subscribed to a preference
    question: Who is subscribed to a particular preference?
  - id: ApiPreference_GetContactsInAddressBookWithPreference
    intent: List contacts in a list subscribed to a preference
    question: Which contacts in a specific list subscribed to a preference?
  - id: ApiPreference_SetPreferencesForContact
    intent: Set a contact's preferences
    question: How do I set a contact's preference selections?
  phrasing_ops: 18
  slug: dotdigital-apipreference-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiProductRecommendations API from Dotdigital — 1 operation(s) for apiproductrecommendations.
  name: Dotdigital API Product Recommendations API
  phrasing_intents:
  - id: ApiProductRecommendations_GetProductRecommendations
    intent: List product recommendations
    question: What products are recommended to my subscribers?
  phrasing_ops: 1
  slug: dotdigital-apiproductrecommendations-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiProgram API from Dotdigital — 6 operation(s) for apiprogram.
  name: Dotdigital API Program API
  phrasing_intents:
  - id: ApiProgram_GetProgramById
    intent: Get an enrolment program
    question: What does a particular enrolment program contain?
  - id: ApiProgram_GetPrograms
    intent: List enrolment programs
    question: Which enrolment programs exist?
  - id: ApiProgram_GetEnrolmentsByStatus
    intent: List enrolments by status
    question: Which enrolments are still pending?
  - id: ApiProgram_GetEnrolmentById
    intent: Get an enrolment
    question: What are the details of one enrolment?
  - id: ApiProgram_GetEnrolmentReport
    intent: List contacts that failed enrolment
    question: Which contacts failed to be enrolled in a program?
  - id: ApiProgram_PostEnrolment
    intent: Enrol contacts into a program
    question: How do I enrol a batch of contacts into a program?
  phrasing_ops: 6
  slug: dotdigital-apiprogram-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiSegment API from Dotdigital — 2 operation(s) for apisegment.
  name: Dotdigital API Segment API
  phrasing_intents:
  - id: ApiSegment_RefreshSegment
    intent: Refresh a segment's data
    question: How do I force a segment to refresh its data?
  - id: ApiSegment_GetSegmentRefreshProgress
    intent: Check how far a segment refresh has progressed
    question: How far along is the refresh of a segment?
  - id: ApiSegment_GetSegments
    intent: List all segments
    question: What segments do I have?
  phrasing_ops: 3
  slug: dotdigital-apisegment-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiSms API from Dotdigital — 4 operation(s) for apisms.
  name: Dotdigital API Sms API
  phrasing_intents:
  - id: ApiSms_SendSingleSmsMessage
    intent: Send a single SMS to a number
    question: How do I send one text message to a specific phone number?
  - id: ApiSms_CreateSmsCampaign
    intent: Create an SMS campaign
    question: How do I create a new text message campaign?
  - id: ApiSms_GetSmsCampaigns
    intent: List SMS campaigns
    question: Which SMS campaigns have I created?
  - id: ApiSms_UpdateSmsCampaign
    intent: Update an SMS campaign
    question: How do I change the message in an existing SMS campaign?
  - id: ApiSms_DeleteSmsCampaign
    intent: Delete an SMS campaign
    question: How do I delete an SMS campaign I no longer need?
  - id: ApiSms_GetSmsCampaign
    intent: Get an SMS campaign
    question: What message and status does a particular SMS campaign have?
  - id: ApiSms_CopySmsCampaign
    intent: Copy an SMS campaign
    question: How do I duplicate an SMS campaign with a copy name?
  phrasing_ops: 7
  slug: dotdigital-apisms-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Apispaces API from Dotdigital — 2 operation(s) for apispaces.
  name: Dotdigital Apispaces API
  phrasing_intents:
  - id: deleteApispacesByApiSpaceIdProfilesByIdDevicesByDeviceId
    intent: Remove a device from a profile
    question: How do I remove a device from a customer's profile?
  - id: postApispacesByApiSpaceIdProfilesDevicesPushValidation
    intent: Check push capabilities for devices
    question: Which devices in my API space can receive push notifications?
  phrasing_ops: 2
  slug: dotdigital-apispaces-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiSurvey API from Dotdigital — 6 operation(s) for apisurvey.
  name: Dotdigital API Survey API
  phrasing_intents:
  - id: ApiSurvey_GetSurveys
    intent: List all surveys in the account
    question: Which surveys exist in my account?
  - id: ApiSurvey_GetSurveys2
    intent: List surveys changed since a date
    question: Which surveys were edited since a given date?
  - id: ApiSurvey_GetSurveyById
    intent: Get a survey by ID
    question: How do I look up one survey by its ID?
  - id: ApiSurvey_GetSurveyFields
    intent: List survey pages and fields
    question: What pages and fields make up a survey?
  - id: ApiSurvey_GetSurveyResponses
    intent: List all responses to a survey
    question: How do I get every response a survey has received?
  - id: ApiSurvey_GetSurveyResponses2
    intent: List survey responses changed since a date
    question: Which survey responses were updated since a given date?
  phrasing_ops: 6
  slug: dotdigital-apisurvey-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiTemplate API from Dotdigital — 2 operation(s) for apitemplate.
  name: Dotdigital API Template API
  phrasing_intents:
  - id: ApiTemplate_CreateTemplate
    intent: Create an email template
    question: How do I create a new email template with a subject and sender?
  - id: ApiTemplate_GetTemplates
    intent: List email templates
    question: What email templates are available in my account?
  - id: ApiTemplate_GetTemplateById
    intent: Get an email template
    question: How do I view one email template by its ID?
  - id: ApiTemplate_UpdateTemplate
    intent: Update an email template
    question: Can I change the subject or sender of an existing template?
  phrasing_ops: 4
  slug: dotdigital-apitemplate-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The ApiTransactionalEmail API from Dotdigital — 6 operation(s) for apitransactionalemail.
  name: Dotdigital API Transactional Email API
  phrasing_intents:
  - id: ApiTransactionalEmail_SendTransactionalEmail
    intent: Send a transactional email
    question: How do I send a one-off transactional email to a customer?
  - id: ApiTransactionalEmail_SendTransactionalEmails
    intent: Send many transactional emails in one request
    question: Can I send a batch of transactional emails in a single request?
  - id: ApiTransactionalEmail_SendTransactionalEmailTriggeredCampaign
    intent: Send a transactional email from a triggered campaign
    question: How do I send a one-off transactional email that pulls content from a triggered campaign?
  - id: ApiTransactionalEmail_SendTransactionalEmailTriggeredCampaigns
    intent: Send triggered campaigns to many people
    question: Can I send triggered campaigns to a list of recipients in one request?
  - id: ApiTransactionalEmail_GetTransactionalEmailStatistics
    intent: Get transactional email statistics
    question: How many transactional emails have been sent since a date?
  - id: ApiTransactionalEmail_GetCampaignByIdWithCompiledContentForTransactionalEmail
    intent: Get a campaign's compiled content for a transactional email
    question: How do I see the compiled content of a campaign before sending it as a transactional email?
  phrasing_ops: 6
  slug: dotdigital-apitransactionalemail-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The App Messaging API from Dotdigital — 2 operation(s) for app messaging.
  name: Dotdigital App Messaging API
  phrasing_intents:
  - id: getCpaasAnalyticsConversationmessages
    intent: Get conversation message analytics
    question: How many conversation messages were sent in a date range?
  - id: getCpaasAnalyticsSessions
    intent: Get session analytics
    question: How many sessions were active in a date range?
  phrasing_ops: 2
  slug: dotdigital-app-messaging-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Bulk validation API from Dotdigital — 3 operation(s) for bulk validation.
  name: Dotdigital Bulk validation API
  phrasing_intents:
  - id: getListValidationJobs
    intent: List bulk phone number validation jobs
    question: Which phone number validation jobs have I queued?
  - id: postBulkValidate
    intent: Bulk validate phone numbers
    question: How do I validate a list of mobile numbers against network data?
  - id: getJobDetails
    intent: Check a bulk validation job
    question: Has my bulk phone number validation finished?
  - id: getJobResults
    intent: Download bulk validation results
    question: Where do I download the results of a completed validation job?
  phrasing_ops: 4
  slug: dotdigital-bulk-validation-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Channels API from Dotdigital — 1 operation(s) for channels.
  name: Dotdigital Channels API
  phrasing_intents:
  - id: facebook-meta-data-service
    intent: Generate Facebook Messenger metadata for CPaaS
    question: How do I attach a Facebook Messenger ID to a CPaaS profile?
  phrasing_ops: 1
  slug: dotdigital-channels-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Chat API from Dotdigital — 2 operation(s) for chat.
  name: Dotdigital Chat API
  phrasing_intents:
  - id: getCpaasAnalyticsChats
    intent: Get chat analytics over a date range
    question: How many chat conversations did my team have last month?
  - id: getCpaasAnalyticsChatsLive
    intent: Get live chat analytics
    question: How many live chats are happening right now?
  phrasing_ops: 2
  slug: dotdigital-chat-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Contacts API from Dotdigital — 6 operation(s) for contacts.
  name: Dotdigital Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I pull all the contacts in my account?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to my account?
  - id: deleteContacts
    intent: Delete multiple contacts asynchronously
    question: How do I delete several contacts at once without waiting for them to finish?
  - id: getDeleteStatus
    intent: Check a bulk contact delete job
    question: Has my bulk contact delete job finished?
  - id: importContacts
    intent: Import a batch of contacts
    question: How do I import a batch of contacts from a file?
  - id: getImportStatus
    intent: Check a contacts import job
    question: Has my contacts import finished?
  - id: getContact
    intent: Get a contact by identifier
    question: How do I look up a contact's details by email?
  - id: replaceContact
    intent: Replace a contact's data
    question: How do I overwrite a contact's entire record with new data?
  phrasing_ops: 10
  slug: dotdigital-contacts-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Cpaas API from Dotdigital — 41 operation(s) for cpaas.
  name: Dotdigital Cpaas API
  phrasing_intents:
  - id: getCpaasChatsByChatId
    intent: Get one chat
    question: How do I look up a single chat by its ID?
  - id: putCpaasChatsByChatId
    intent: Rename or redescribe a chat
    question: How do I rename an existing chat?
  - id: deleteCpaasChatsByChatId
    intent: Delete a chat
    question: How do I delete a chat?
  - id: putCpaasChatsByChatIdAssign
    intent: Assign a chat to a team or agent
    question: How do I assign a chat to a team?
  - id: putCpaasChatsByChatIdClose
    intent: Close a chat
    question: How do I close a chat?
  - id: putCpaasChatsByChatIdChannel
    intent: Move a chat to a different channel
    question: How do I change the channel a chat is on?
  - id: postCpaasChatsByChatIdForm
    intent: Send a form to a chat
    question: How do I send a form to a chat?
  - id: getCpaasChats
    intent: List chats
    question: Which chats are open and active?
  phrasing_ops: 73
  slug: dotdigital-cpaas-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Custom identifiers API from Dotdigital — 2 operation(s) for custom identifiers.
  name: Dotdigital Custom identifiers API
  phrasing_intents:
  - id: getCustomIdentifiers
    intent: List custom contact identifiers
    question: What custom contact identifiers are defined on my account?
  - id: createCustomIdentifier
    intent: Create a custom contact identifier
    question: How do I add a custom identifier so I can match contacts across my account?
  - id: deleteConfigurationV3CustomIdentifiersByName
    intent: Delete a custom identifier
    question: How do I remove a custom identifier I no longer use?
  phrasing_ops: 3
  slug: dotdigital-custom-identifiers-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Data Firehose API from Dotdigital — 3 operation(s) for data firehose.
  name: Dotdigital Data Firehose API
  phrasing_intents:
  - id: getConfiguration
    intent: Get a Data Firehose configuration
    question: What events and frequency does a Data Firehose configuration include?
  - id: updateConfiguration
    intent: Update a Data Firehose configuration
    question: How do I change which events a Data Firehose config streams?
  - id: deleteConfiguration
    intent: Delete a Data Firehose configuration
    question: Can I delete a Data Firehose configuration?
  - id: updateStatus
    intent: Pause or resume a Data Firehose config
    question: How do I pause a Data Firehose configuration?
  - id: addConfiguration
    intent: Create a Data Firehose configuration
    question: How do I stream customer events into my data warehouse?
  phrasing_ops: 5
  slug: dotdigital-data-firehose-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Documents API from Dotdigital — 3 operation(s) for documents.
  name: Dotdigital Documents API
  phrasing_intents:
  - id: create-document-folder
    intent: Create a document folder
    question: How do I create a folder inside an existing folder for documents?
  - id: get-document-folders
    intent: Get the document folder tree
    question: What document folders exist in my account?
  - id: get-documents-in-folder
    intent: List documents in a folder
    question: Which documents are uploaded in a given folder?
  - id: upload-document
    intent: Upload a document to a folder
    question: How do I upload a file into a document folder?
  phrasing_ops: 4
  slug: dotdigital-documents-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Email Campaigns API from Dotdigital — 39 operation(s) for email campaigns.
  name: Dotdigital Email Campaigns API
  phrasing_intents:
  - id: create-campaign
    intent: Create an email campaign
    question: How do I create a new email campaign with a subject and HTML content?
  - id: get-all-campaigns
    intent: List all email campaigns
    question: What email campaigns have I created?
  - id: create-split-test-campaign
    intent: Create a split test campaign
    question: How do I A/B test different subject lines or from names in a campaign?
  - id: update-campaign
    intent: Update an email campaign
    question: How do I change the subject line of an existing campaign?
  - id: delete-campaign
    intent: Delete an email campaign
    question: How do I delete a campaign I no longer need?
  - id: get-campaign
    intent: Get an email campaign
    question: How do I view the subject and content of one campaign?
  - id: copy-campaign
    intent: Copy an email campaign
    question: How do I duplicate an existing campaign?
  - id: send-campaign
    intent: Send an email campaign immediately
    question: How do I send an email campaign to a segment right now?
  phrasing_ops: 43
  slug: dotdigital-email-campaigns-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Email contacts API from Dotdigital — 18 operation(s) for email contacts.
  name: Dotdigital Email contacts API
  phrasing_intents:
  - id: get-bulk-contact-deletion-progress
    intent: Check a bulk contact deletion
    question: Has my bulk contact deletion finished?
  - id: create-contact
    intent: Create or update a contact
    question: How do I add a new subscriber to my account?
  - id: get-contacts
    intent: List all contacts in the account
    question: What contacts are in my account?
  - id: create-contact-with-consent
    intent: Create a contact with consent
    question: How do I record a contact's consent when adding them?
  - id: create-contact-with-consent-and-preferences
    intent: Create a contact with consent and preferences
    question: How do I add a contact with both consent and marketing preferences?
  - id: bulk-import-contacts-collection
    intent: Bulk import contacts from a JSON collection
    question: How do I bulk import a list of contacts from a JSON array?
  - id: bulk-import-contacts
    intent: Bulk import contacts from a file
    question: How do I bulk import contacts from a CSV file?
  - id: get-contact-import-status
    intent: Check a contact import
    question: Has my contact import finished?
  phrasing_ops: 20
  slug: dotdigital-email-contacts-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Export events API from Dotdigital — 1 operation(s) for export events.
  name: Dotdigital Export events API
  phrasing_intents:
  - id: exportEvents
    intent: Retrieve queued events for an event subscription
    question: How do I pull the events queued for an event subscription?
  phrasing_ops: 1
  slug: dotdigital-export-events-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Images API from Dotdigital — 3 operation(s) for images.
  name: Dotdigital Images API
  phrasing_intents:
  - id: get-image-folders
    intent: List image folders
    question: What image folders exist in my account?
  - id: create-image-folder
    intent: Create an image folder
    question: How do I create a new folder inside an existing image folder?
  - id: get-image-folders-by-id
    intent: Get an image folder
    question: How do I look up one image folder by its ID?
  - id: get-folder-images
    intent: List images in a folder
    question: Which images are stored in a particular folder?
  - id: upload-image
    intent: Upload an image to a folder
    question: How do I upload a new image into an image folder?
  phrasing_ops: 5
  slug: dotdigital-images-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Import events API from Dotdigital — 1 operation(s) for import events.
  name: Dotdigital Import events API
  phrasing_intents:
  - id: importEvents
    intent: Import a batch of contact events
    question: How do I send a batch of events for contacts?
  phrasing_ops: 1
  slug: dotdigital-import-events-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Insight and transactional data API from Dotdigital — 9 operation(s) for insight and transactional data.
  name: Dotdigital Insight and transactional data API
  phrasing_intents:
  - id: add-transactional-data-to-contact
    intent: Add transactional data to a contact
    question: How do I store a single transactional event against a contact?
  - id: bulk-add-transactional-data-to-contacts
    intent: Bulk add transactional data to contacts
    question: Can I load many transactional events into a collection at once?
  - id: replace-transactional-data-by-key
    intent: Replace a contact's transactional data
    question: Can I overwrite an existing transactional event for a contact?
  - id: get-transactional-data-by-key
    intent: Get a contact's transactional data by key
    question: How do I read one transactional event stored for a contact?
  - id: delete-transactional-data-by-key
    intent: Delete a contact's transactional data
    question: How do I remove a single transactional event from a contact?
  - id: get-transactional-data-import-status
    intent: Check a bulk transactional data import
    question: Has my bulk load of transactional data finished?
  - id: get-transactional-data-import-report
    intent: Get a bulk transactional data import report
    question: How many records failed in my bulk load of transactional data?
  - id: get-transactional-data-collection-for-contact-by-email
    intent: Get a contact's transactional data
    question: How do I read a contact's transactional data records by email?
  phrasing_ops: 12
  slug: dotdigital-insight-and-transactional-data-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The InsightData API from Dotdigital — 17 operation(s) for insightdata.
  name: Dotdigital Insight Data API
  phrasing_intents:
  - id: importInsightData
    intent: Import a batch of Insight data records
    question: How do I bulk load custom data into an Insight data collection?
  - id: getImportStatus
    intent: Check an Insight data import's status
    question: Has my Insight data import finished?
  - id: getAsyncStatus
    intent: Check an async Insight data job
    question: Is the async job to delete an Insight collection done?
  - id: getAllInsightDataCollections
    intent: List all Insight data collections
    question: What Insight data collections exist in my account?
  - id: postCreateInsightDataCollection
    intent: Create an Insight data collection
    question: How do I create a custom Insight data collection?
  - id: delInsightDataCollection
    intent: Delete an Insight data collection
    question: How do I delete an Insight data collection?
  - id: delAccountInsightDataRecords
    intent: Delete records from an account collection
    question: Can I delete up to 5000 records from an account scoped collection in one call?
  - id: delEmptyAnyInsightDataCollection
    intent: Empty an Insight data collection
    question: How do I clear all records from an Insight collection without deleting it?
  phrasing_ops: 22
  slug: dotdigital-insightdata-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Large objects API from Dotdigital — 1 operation(s) for large objects.
  name: Dotdigital Large objects API
  phrasing_intents:
  - id: retrieveLob
    intent: Download a large object referenced in events
    question: How do I download the data behind an event field that was too large to send in the event?
  phrasing_ops: 1
  slug: dotdigital-large-objects-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Lists / Address books API from Dotdigital — 14 operation(s) for lists / address books.
  name: Dotdigital Lists / Address books API
  phrasing_intents:
  - id: get-campaigns-sent-to-address-book-or-segment
    intent: List campaigns sent to a list or segment
    question: Which campaigns have been sent to a particular list or segment?
  - id: create-address-book
    intent: Create an address book
    question: How do I create a new list for segmenting contacts?
  - id: get-address-books
    intent: List all address books
    question: What address books do I have in my account?
  - id: delete-address-book
    intent: Delete an address book
    question: How do I permanently delete a list?
  - id: update-address-book
    intent: Rename or change an address book's visibility
    question: Can I rename an existing address book?
  - id: get-address-book
    intent: Get an address book
    question: What are the details of one address book?
  - id: get-private-address-books
    intent: List private address books
    question: Which of my address books are private?
  - id: get-public-address-books
    intent: List public address books
    question: What public address books do I have?
  phrasing_ops: 17
  slug: dotdigital-lists-address-books-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Lists / Address books - Deprecated API from Dotdigital — 3 operation(s) for lists / address books - deprecated.
  name: Dotdigital Lists / Address books - Deprecated API
  phrasing_intents:
  - id: bulk-import-contacts-in-address-book-with-merge-option
    intent: Import contacts into an address book with merge
    question: How do I bulk import a CSV of contacts into an address book?
  - id: get-modified-contacts-in-address-book-since-date
    intent: List contacts modified in an address book
    question: Which contacts in an address book were changed after a certain date?
  - id: get-contacts-from-address-book
    intent: List contacts in an address book
    question: What contacts are in a given address book?
  - id: add-contact-to-address-book
    intent: Add a contact to an address book
    question: How do I add a single email to an address book?
  phrasing_ops: 4
  slug: dotdigital-lists-address-books-deprecated-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Marketing Emails API from Dotdigital — 2 operation(s) for marketing emails.
  name: Dotdigital Marketing Emails API
  phrasing_intents:
  - id: sendmarketingEmail
    intent: Send a marketing email to one recipient
    question: How do I send a single marketing email to one person?
  - id: sendmarketingEmailBatch
    intent: Send a batch of marketing emails
    question: How do I send a batch of marketing emails to many contacts at once?
  phrasing_ops: 2
  slug: dotdigital-marketing-emails-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Messaging API from Dotdigital — 2 operation(s) for messaging.
  name: Dotdigital Messaging API
  phrasing_intents:
  - id: getCpaasAnalyticsMessages
    intent: Get conversation message analytics
    question: How many conversation messages were sent through CPAAS in a date range?
  - id: getCpaasAnalyticsMessagesMetrics
    intent: Get CPAAS message metrics
    question: What are the overall message delivery metrics for CPAAS?
  phrasing_ops: 2
  slug: dotdigital-messaging-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Omnichannel API API from Dotdigital — 6 operation(s) for omnichannel api.
  name: Dotdigital Omnichannel API
  phrasing_intents:
  - id: postCpaasMessagesByMessageIdStatusesByStatus
    intent: Post a status update for an outbound message
    question: How do I record that an outbound message failed on a channel?
  - id: getCpaasMessagesByMessageId
    intent: Get the status of an outbound message
    question: Has my outbound message been delivered yet?
  - id: deleteCpaasMessagesByMessageId
    intent: Delete an outbound message
    question: How do I delete a sent message?
  - id: patchCpaasMessagesByMessageId
    intent: Redact an outbound message
    question: How do I redact a sent message?
  - id: postCpaasMessages
    intent: Send an outbound message
    question: How do I send a text message to a customer?
  - id: postCpaasMessagesBatch
    intent: Send a batch of outbound messages
    question: Can I send many messages in one request?
  - id: postCpaasMessagesInbounds
    intent: Post an inbound message
    question: How do I record a customer's reply to my message?
  - id: postCpaasMessagesInboundsByInboundMessageIdStatusesByStatus
    intent: Set a status on an inbound message
    question: Can I mark an inbound message as seen or delivered?
  phrasing_ops: 8
  slug: dotdigital-omnichannel-api-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Preferences and subscriptions API from Dotdigital — 13 operation(s) for preferences and subscriptions.
  name: Dotdigital Preferences and subscriptions API
  phrasing_intents:
  - id: unsubscribe-contact
    intent: Unsubscribe a contact from the account
    question: How do I unsubscribe a contact from my account?
  - id: bulk-suppress-contacts
    intent: Suppress a batch of contacts
    question: Can I suppress a whole list of contacts at once?
  - id: resubscribe-contact
    intent: Resubscribe a contact with a challenge email
    question: How do I resubscribe a contact who already unsubscribed?
  - id: resubscribe-contact-with-no-challenge
    intent: Resubscribe a contact without a challenge email
    question: Can I resubscribe a contact without sending them a challenge email?
  - id: get-suppressed-contacts-since-date
    intent: List contacts suppressed since a date
    question: Which contacts were suppressed from the account after a certain date?
  - id: get-subscriptions-for-contact
    intent: List a contact's subscriptions
    question: What subscriptions does a particular contact have?
  - id: get-unsubscribed-contacts-since-date
    intent: List contacts who unsubscribed since a date
    question: Which contacts unsubscribed from the account after a certain date?
  - id: create-preference
    intent: Create a preference or preference category
    question: How do I add a new preference category for my contacts?
  phrasing_ops: 16
  slug: dotdigital-preferences-and-subscriptions-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Programs API from Dotdigital — 7 operation(s) for programs.
  name: Dotdigital Programs API
  phrasing_intents:
  - id: create-program-enrolment
    intent: Enrol contacts into a program
    question: How do I enrol a batch of contacts into a program?
  - id: get-programs
    intent: List automation programs
    question: Which automation programs exist in my account?
  - id: get-program-by-id
    intent: Get an automation program
    question: What are the settings of one program?
  - id: get-program-enrolment-report-faults
    intent: Download failed enrolment contacts
    question: Which contacts failed to enrol in a program?
  - id: getProgramEnrolmentById
    intent: Get one program enrolment
    question: Can I look up a single enrolment in an automation program?
  - id: getProgramEnrolmentsByStatus
    intent: List program enrolments by status
    question: Which contacts are still pending enrolment into a program?
  phrasing_ops: 6
  slug: dotdigital-programs-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Scoring API from Dotdigital — 4 operation(s) for scoring.
  name: Dotdigital Scoring API
  phrasing_intents:
  - id: get-scoring-for-contacts
    intent: Get scoring for all contacts
    question: What is every contact's score across my account?
  - id: get-scoring-modified-since-date-for-contacts
    intent: Get contacts whose scores changed since a date
    question: Which contacts had their scores updated since a certain date?
  - id: get-scoring-for-contact-by-email
    intent: Get a contact's score by email
    question: What is the score of a contact when I only have their email?
  - id: get-scoring-for-contacts-in-address-book
    intent: Get scores for contacts in an address book
    question: What are the scores of everyone in a specific address book?
  phrasing_ops: 4
  slug: dotdigital-scoring-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Single number API from Dotdigital — 1 operation(s) for single number.
  name: Dotdigital Single number API
  phrasing_intents:
  - id: getValidateNumber
    intent: Validate a single phone number
    question: Is a given phone number valid and reachable?
  phrasing_ops: 1
  slug: dotdigital-single-number-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The SMS API from Dotdigital — 7 operation(s) for sms.
  name: Dotdigital SMS API
  phrasing_intents:
  - id: getCpaasAnalyticsSmsTracking
    intent: Get URL click tracking for SMS
    question: How many SMS links were clicked in a given period?
  - id: getCpaasAnalyticsSmsVerify
    intent: Get SMS verification analytics
    question: How many SMS verification codes were sent and delivered?
  - id: getCpaasAnalyticsSmsInbound
    intent: Get inbound SMS analytics
    question: How many inbound SMS messages did I receive?
  - id: getCpaasAnalyticsSmsOutbound
    intent: Get outbound SMS analytics
    question: How many SMS messages did I send?
  - id: get-sms-phone-number
    intent: List dedicated SMS phone numbers
    question: Which dedicated phone numbers do I have for SMS?
  - id: get-sms-shortcodes
    intent: List SMS shortcodes
    question: Which shortcodes are available for SMS?
  - id: get-sms-keywords
    intent: List SMS keywords
    question: Which keywords are set up for SMS replies?
  phrasing_ops: 7
  slug: dotdigital-sms-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The SMS campaigns API from Dotdigital — 4 operation(s) for sms campaigns.
  name: Dotdigital SMS campaigns API
  phrasing_intents:
  - id: create-sms-campaign
    intent: Create an SMS campaign
    question: How do I send a text message to a contact through an SMS campaign?
  - id: get-sms-campaigns
    intent: List SMS campaigns
    question: Which SMS campaigns have I created?
  - id: copy-sms-campaign
    intent: Copy an SMS campaign
    question: Can I duplicate an existing SMS campaign?
  - id: get-sms-campaign
    intent: Get an SMS campaign
    question: What message and sending identity does a particular SMS campaign use?
  - id: update-sms-campaign
    intent: Update an SMS campaign
    question: Can I change the message of an SMS campaign after creating it?
  - id: delete-sms-campaign
    intent: Delete an SMS campaign
    question: How do I delete an SMS campaign?
  - id: send-sms-message
    intent: Send a single SMS message
    question: Can I send one text message to a specific phone number?
  phrasing_ops: 7
  slug: dotdigital-sms-campaigns-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Subscriptions API from Dotdigital — 2 operation(s) for subscriptions.
  name: Dotdigital Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List event data subscriptions
    question: Which event data subscriptions are set up for my account?
  - id: createSubscription
    intent: Create an event data subscription
    question: How do I start receiving event data from my system?
  - id: getSubscription
    intent: Get an event data subscription
    question: What event types and filters does a given subscription have?
  - id: updateSubscription
    intent: Update an event data subscription
    question: Can I change the event types a subscription captures?
  - id: deleteSubscription
    intent: Delete an event data subscription
    question: Can I delete an event subscription I no longer need?
  phrasing_ops: 5
  slug: dotdigital-subscriptions-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Transactional email API from Dotdigital — 5 operation(s) for transactional email.
  name: Dotdigital Transactional email API
  phrasing_intents:
  - id: send-transactional-email
    intent: Send a transactional email to one recipient
    question: How do I send a one-off transactional email to a customer?
  - id: send-batch-transactional-email
    intent: Send a transactional email to many recipients
    question: How do I send one transactional email to a list of recipients?
  - id: send-transactional-email-using-a-triggered-campaign
    intent: Send a triggered-campaign email to one recipient
    question: How do I send a single transactional email using a triggered campaign?
  - id: send-batch-transactional-email-using-a-triggered-campaign
    intent: Send a triggered campaign email in batch
    question: Can I send the same triggered-campaign email to many recipients in one call?
  - id: get-transactional-email-statistics
    intent: Get transactional email statistics
    question: How many transactional emails have been sent since a date?
  phrasing_ops: 5
  slug: dotdigital-transactional-email-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The Webhooks API API from Dotdigital — 4 operation(s) for webhooks api.
  name: Dotdigital Webhooks API
  phrasing_intents:
  - id: getCpaasWebhooks
    intent: List webhook configurations
    question: Which webhooks are configured on my account?
  - id: postCpaasWebhooks
    intent: Create a webhook
    question: How do I start receiving events for a new webhook?
  - id: getCpaasWebhooksAvailableevents
    intent: List available webhook events
    question: Which events can I subscribe to in a webhook?
  - id: getCpaasWebhooksAvailabletemplates
    intent: List webhook event templates
    question: What pre-defined event templates can I use when creating a webhook?
  - id: getCpaasWebhooksByWebhookId
    intent: Get a webhook configuration
    question: How do I view one webhook's configuration?
  - id: putCpaasWebhooksByWebhookId
    intent: Update a webhook configuration
    question: How do I change the URL or subscriptions of an existing webhook?
  - id: deleteCpaasWebhooksByWebhookId
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 7
  slug: dotdigital-webhooks-api-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The WhatsApp configurations API from Dotdigital — 1 operation(s) for whatsapp configurations.
  name: Dotdigital WhatsApp configurations API
  phrasing_intents:
  - id: getCpaasChannelsWhatsappCloud
    intent: List WhatsApp Cloud configurations
    question: Which WhatsApp Cloud phone numbers are configured in my API Space?
  - id: postCpaasChannelsWhatsappCloud
    intent: Configure a WhatsApp Cloud number
    question: How do I connect a WhatsApp number to a WABA?
  phrasing_ops: 2
  slug: dotdigital-whatsapp-configurations-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The WhatsApp numbers API from Dotdigital — 2 operation(s) for whatsapp numbers.
  name: Dotdigital WhatsApp numbers API
  phrasing_intents:
  - id: getCpaasChannelsWhatsappCloudByPhoneNumber
    intent: Get a WhatsApp number configuration
    question: How do I see the WhatsApp configuration for a number?
  - id: deleteCpaasChannelsWhatsappCloudByPhoneNumber
    intent: Remove a WhatsApp number
    question: How do I remove a WhatsApp number from my account?
  - id: postCpaasChannelsWhatsappCloudRegisterByPhoneNumber
    intent: Register a WhatsApp number
    question: How do I register a WhatsApp number with my account?
  phrasing_ops: 3
  slug: dotdigital-whatsapp-numbers-api
- baseURL: https://r1-api.dotdigital.com/v2
  baseurl_source: declared
  description: The WhatsApp templates API from Dotdigital — 2 operation(s) for whatsapp templates.
  name: Dotdigital WhatsApp templates API
  phrasing_intents:
  - id: getCpaasChannelsWhatsappBusinessaccountsByWabaIdTemplates
    intent: List WhatsApp templates for a WABA
    question: Which WhatsApp message templates are registered on my WhatsApp Business Account?
  - id: getCpaasChannelsWhatsappBusinessaccountsByWabaIdTemplatesByTemplateId
    intent: Get one WhatsApp template
    question: What is the content of a specific WhatsApp template?
  phrasing_ops: 2
  slug: dotdigital-whatsapp-templates-api
- baseURL: https://marketing.developer.dotdigital.com/mcp
  baseurl_source: declared
  description: The API / Document API from Dotdigital — 5 operation(s) for api / document.
  name: Dotdigital API / Document API
  phrasing_intents:
  - id: ApiDocument_GetDocuments
    intent: List documents in a folder
    question: Which documents are uploaded in a given folder?
  - id: ApiDocument_UploadDocument
    intent: Upload a document to a folder
    question: How do I upload a file into a document folder?
  - id: ApiDocument_GetDocumentFolders
    intent: Get the document folder tree
    question: What document folders exist and how are they structured?
  - id: ApiDocument_GetCampaignAttachments
    intent: List documents attached to a campaign
    question: Which documents are attached to a campaign?
  - id: ApiDocument_AttachDocumentToCampaign
    intent: Attach a document to a campaign
    question: How do I attach an existing document to a campaign?
  - id: ApiDocument_CreateDocumentFolder
    intent: Create a document folder
    question: How do I create a new folder inside a document folder?
  - id: ApiDocument_DeleteDocumentFromCampaign
    intent: Remove a document from a campaign
    question: How do I detach a file from a campaign?
  phrasing_ops: 7
  slug: dotdigital-api-document-api
- baseURL: https://marketing.developer.dotdigital.com/mcp
  baseurl_source: declared
  description: The API Image API from Dotdigital — 3 operation(s) for api image.
  name: Dotdigital API Image API
  phrasing_intents:
  - id: ApiImage_GetImageFolders
    intent: Get the campaign image folder tree
    question: How do I see all the image folders in my account?
  - id: ApiImage_GetImageFolderById
    intent: Get an image folder
    question: How do I look up an image folder by ID?
  - id: ApiImage_CreateImageFolder
    intent: Create a campaign image folder
    question: How do I create a new folder for campaign images?
  - id: ApiImage_UploadImage
    intent: Upload a campaign image to a folder
    question: How do I upload a new image into a campaign image folder?
  phrasing_ops: 4
  slug: dotdigital-api-image-api
- baseURL: https://marketing.developer.dotdigital.com/mcp
  baseurl_source: declared
  description: The Whats App API from Dotdigital — 2 operation(s) for whats app.
  name: Dotdigital Whats App API
  phrasing_intents:
  - id: getCpaasAnalyticsWhatsappConversations
    intent: Get WhatsApp conversation analytics
    question: How many WhatsApp conversations did my business get in a date range?
  - id: getCpaasAnalyticsWhatsappDailymessagingusage
    intent: Get daily WhatsApp messaging usage
    question: How many WhatsApp messages did my business send in the last 24 hours?
  phrasing_ops: 2
  slug: dotdigital-whats-app-api
artifact_total: 118
asyncapis:
- description: ''
  name: Dotdigital Webhooks
  slug: dotdigital-webhooks
collections:
- collection_type: open
  name: Accounts and Utilities
  slug: open-dotdigital-accounts-and-utilities
- collection_type: open
  name: Analytics API
  slug: open-dotdigital-analytics
- collection_type: open
  name: Campaign Templates
  slug: open-dotdigital-campaign-templates
- collection_type: open
  name: Chat Config API
  slug: open-dotdigital-chat-config
- collection_type: open
  name: Chat Message API
  slug: open-dotdigital-chat-message
- collection_type: open
  name: Chat Presence API
  slug: open-dotdigital-chat-presence
- collection_type: open
  name: Chat API
  slug: open-dotdigital-chat
- collection_type: open
  name: Dotdigital Configuration Service
  slug: open-dotdigital-configuration-service
- collection_type: open
  name: Contact data fields
  slug: open-dotdigital-contact-data-fields
- collection_type: open
  name: Contacts
  slug: open-dotdigital-contacts
- collection_type: open
  name: Content API
  slug: open-dotdigital-content
- collection_type: open
  name: Conversation Message API
  slug: open-dotdigital-conversation-message
- collection_type: open
  name: Conversation API
  slug: open-dotdigital-conversation
- collection_type: open
  name: CPaaS API
  slug: open-dotdigital-cpaas
- collection_type: open
  name: Data Firehose
  slug: open-dotdigital-data-firehose
- collection_type: open
  name: Documents
  slug: open-dotdigital-documents
- collection_type: open
  name: Ecommerce
  slug: open-dotdigital-ecommerce
- collection_type: open
  name: Email campaigns
  slug: open-dotdigital-email-campaigns
- collection_type: open
  name: Email contacts
  slug: open-dotdigital-email-contacts
- collection_type: open
  name: Events
  slug: open-dotdigital-events
- collection_type: open
  name: Images
  slug: open-dotdigital-images
- collection_type: open
  name: Insight and transactional data
  slug: open-dotdigital-insight-and-transactional-data
- collection_type: open
  name: Insight data service
  slug: open-dotdigital-insight-data-service
- collection_type: open
  name: Lists / Address books
  slug: open-dotdigital-lists-address-books
- collection_type: open
  name: Marketing Email API
  slug: open-dotdigital-marketing-email
- collection_type: open
  name: Message History API
  slug: open-dotdigital-message-history
- collection_type: open
  name: Message Rules API
  slug: open-dotdigital-message-rules
- collection_type: open
  name: Omnichannel API
  slug: open-dotdigital-omnichannel
- collection_type: open
  name: Pages and forms
  slug: open-dotdigital-pages-and-forms
- collection_type: open
  name: Phone Number Validation API
  slug: open-dotdigital-phone-number-validation
- collection_type: open
  name: Preferences and subscriptions
  slug: open-dotdigital-preferences-and-subscriptions
- collection_type: open
  name: Product recommendations
  slug: open-dotdigital-product-recommendations
- collection_type: open
  name: Profile API
  slug: open-dotdigital-profile
- collection_type: open
  name: Programs
  slug: open-dotdigital-programs
- collection_type: open
  name: Scoring
  slug: open-dotdigital-scoring
- collection_type: open
  name: Segments
  slug: open-dotdigital-segments
- collection_type: open
  name: Session API
  slug: open-dotdigital-session
- collection_type: open
  name: SMS campaigns
  slug: open-dotdigital-sms-campaigns
- collection_type: open
  name: Templates API
  slug: open-dotdigital-templates
- collection_type: open
  name: Transactional email
  slug: open-dotdigital-transactional-email
- collection_type: open
  name: apiconnector.com
  slug: open-dotdigital-v2-api-full
- collection_type: open
  name: Webhook API
  slug: open-dotdigital-webhook
- collection_type: open
  name: WhatsApp Channel API
  slug: open-dotdigital-whatsapp-channel
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://dotdigital.com/get-started/
- group: other
  href: https://artifacts.apis.io/dotdigital/capabilities/dotdigital-capability-edges.yml
  title: Dotdigital Business Capability Map
  type: CapabilityMap
  url: capabilities/dotdigital-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dotdigital/overlays/dotdigital-v2-api-full-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotdigital-v2-api-full-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dotdigital/overlays/dotdigital-contacts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotdigital-contacts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dotdigital/overlays/dotdigital-omnichannel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotdigital-omnichannel-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://dotdigital.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dotdigital.com/
- group: docs
  title: ''
  type: Documentation
  url: https://marketing.developer.dotdigital.com/docs/getting-started-with-the-api
- group: docs
  title: ''
  type: APIReference
  url: https://marketing.developer.dotdigital.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://marketing.developer.dotdigital.com/docs/getting-started-with-the-api
- group: operate
  title: ''
  type: Support
  url: https://support.dotdigital.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.dotdigital.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dotmailer
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dotmailer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dotdigital
- group: other
  title: ''
  type: X
  url: https://x.com/dotdigital
- group: company
  title: ''
  type: Blog
  url: https://dotdigital.com/blog/
- group: company
  href: https://artifacts.apis.io/dotdigital/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: start
  title: ''
  type: Login
  url: https://login.dotdigital.com/login.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dotdigital.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dotdigital.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://dotdigitalstatus.com
- group: commercial
  href: https://artifacts.apis.io/dotdigital/plans/dotdigital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotdigital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dotdigital/rate-limits/dotdigital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dotdigital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dotdigital/finops/dotdigital-finops.yml
  title: ''
  type: FinOps
  url: finops/dotdigital-finops.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/json-ld/dotdigital-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/dotdigital-context.jsonld
- group: docs
  title: ''
  type: OpenAPICatalog
  url: https://developer.dotdigital.com/openapi
- group: auth
  href: https://artifacts.apis.io/dotdigital/authentication/dotdigital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotdigital-authentication.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/conventions/dotdigital-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dotdigital-conventions.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/errors/dotdigital-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dotdigital-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/errors/dotdigital-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/dotdigital-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/lifecycle/dotdigital-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dotdigital-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dotdigital/changelog/dotdigital-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dotdigital-changelog.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/data-model/dotdigital-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotdigital-data-model.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/conformance/dotdigital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotdigital-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://dotdigital.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/dotdigital/security/dotdigital-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dotdigital-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://dotdigital.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/dotdigital/security/dotdigital-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dotdigital-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dotdigital/well-known/dotdigital-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dotdigital-security.txt
- group: auth
  href: https://artifacts.apis.io/dotdigital/security/dotdigital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotdigital-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dotdigital/well-known/dotdigital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotdigital-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotdigital/well-known/dotdigital-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/dotdigital-api-catalog.json
- group: build
  href: https://artifacts.apis.io/dotdigital/packages/dotdigital-packages.yml
  title: ''
  type: Packages
  url: packages/dotdigital-packages.yml
- group: build
  href: https://artifacts.apis.io/dotdigital/packages/dotdigital-packages.yml
  title: ''
  type: SDKs
  url: packages/dotdigital-packages.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/components/dotdigital-components.yml
  title: ''
  type: Components
  url: components/dotdigital-components.yml
- group: design
  href: https://artifacts.apis.io/dotdigital/asyncapi/dotdigital-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dotdigital-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dotdigital/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dotdigital/agentic-access/dotdigital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotdigital-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/dotdigital/llms/dotdigital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotdigital-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dotdigital/terms/dotdigital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dotdigital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dotdigital/privacy/dotdigital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dotdigital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dotdigital/compliance/dotdigital-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dotdigital-compliance.yml
- group: other
  href: https://artifacts.apis.io/dotdigital/eligibility/dotdigital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dotdigital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dotdigital/ai-preferences/dotdigital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dotdigital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dotdigital/data-license/dotdigital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dotdigital-data-license.yml
created: '2026-06-13'
description: 'Dotdigital is a UK-headquartered customer engagement platform (LSE: DOTD) whose Marketing product combines email, SMS, MMS, WhatsApp, push, app messaging, chat and web personalization behind one contact database. Its API estate is unusually large and unusually well published: 42 OpenAPI descriptions are served from a public catalog at developer.dotdigital.com/openapi and enumerated in an RFC 9727 api-catalog linkset, spanning contacts, lists, segments, preferences and consent, email and SMS campaigns, transactional email, programs, pages and forms, insight data, ecommerce, product recommendations, scoring, and the whole CPaaS omnichannel messaging stack. Two frameworks run side by side — legacy v2 at /v2/* and the current v3 services at /<service>/v3/* built around unified contacts — and most integrations need both. Everything authenticates with HTTP Basic API-user credentials against a mandatory regional host (r1 Europe, r2 North America, r3 Asia Pacific). Dotdigital also
  runs a remote MCP server over its developer hub and publishes webhooks, a durable Events in/out API and a Data Firehose for streaming engagement data to cloud storage.'
finops:
- has_sources: true
  method: derived
  name: Dotdigital Finops
  primary_unit: ''
  service_category: ''
  slug: dotdigital-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dotdigital.png
jsonld:
- class_count: 0
  name: Dotdigital Context
  property_count: 10
  slug: dotdigital-context
layout: provider
mcp_servers:
- description: 'Dotdigital hosts a remote MCP server for the Marketing Developer Hub. It is a documentation-and-specification discovery server, not a data-plane server: the seven tools read the published OpenAPI desc'
  name: Dotdigital MCP Server
  slug: dotdigital-api
modified: '2026-08-13'
name: Dotdigital
nav: Providers
network: true
overview: 'Dotdigital publishes 43 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Accounts and Utilities API, API Account API, API Address Book API, and 55 more. Tagged areas include Marketing Automation, Email Marketing, SMS, MMS, and WhatsApp.


  The Dotdigital catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Dotdigital''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, authentication, and 49 more developer resources.'
plans:
- name: Dotdigital Plans Pricing
  plan_count: 1
  slug: dotdigital-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Dotdigital Rate Limits
  slug: dotdigital-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Dotdigital API Rules
  rule_count: 45
  severity_counts:
    error: 28
    hint: 0
    info: 5
    warn: 12
  slug: dotdigital-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 63.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.88
  coverage:
    artifact_dirs: 43
    catalog_earned: 60.5
    catalog_earned_first_party: 8.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 66.5
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 49.1
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/dotdigital/dotdigital-2026-06-20T180203.png
security:
- kind: authentication
  name: Dotdigital Authentication
  slug: dotdigital-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dotdigital Domain Security
  slug: dotdigital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dotdigital Vulnerability Disclosure
  slug: dotdigital-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Dotdigital Trust Center
  slug: dotdigital-trust-center
  summary_line: ISO 27001, ISO 27701, Cyber Essentials Plus, CSA STAR
skill_count: 5
skills:
- name: Consume Dotdigital events with a durable subscription
  slug: dotdigital-consume-events
  url: https://artifacts.apis.io/dotdigital/skills/dotdigital-consume-events.md
- name: Manage consent, preferences and suppression in Dotdigital
  slug: dotdigital-manage-consent
  url: https://artifacts.apis.io/dotdigital/skills/dotdigital-manage-consent.md
- name: Receive and verify Dotdigital webhooks
  slug: dotdigital-receive-webhooks
  url: https://artifacts.apis.io/dotdigital/skills/dotdigital-receive-webhooks.md
- name: Send transactional email through Dotdigital
  slug: dotdigital-send-transactional-email
  url: https://artifacts.apis.io/dotdigital/skills/dotdigital-send-transactional-email.md
- name: Sync contacts into Dotdigital (v3 unified contacts)
  slug: dotdigital-sync-contacts
  url: https://artifacts.apis.io/dotdigital/skills/dotdigital-sync-contacts.md
slug: dotdigital
tags:
- Marketing Automation
- Email Marketing
- SMS
- MMS
- WhatsApp
- Contacts
- Campaigns
- Push Notifications
- Transactional Email
- Engagement
- Automation
- CPaaS
- Omnichannel
- Customer Data
- Consent Management
- Personalization
- Loyalty
- E-Commerce
- Event
- Webhook
website: https://dotdigital.com
---
