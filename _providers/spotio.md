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
  - sandbox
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 3
  name: SPOTIO Agentic Access
  operation_count: 295
  slug: spotio-agentic-access
  summary_line: 295 operations · 150 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling the creation, updating, and retrieval of activities. Mainly the controller allow to manage activities (current and done)
  name: SPOTIO Activities V2 API
  phrasing_intents:
  - id: postApiV2Activities
    intent: Create an activity via the v2 endpoint
    question: How do I create an activity through the v2 activities endpoint?
  - id: postApiActivitiesV2
    intent: Create an activity via the legacy ActivitiesV2 endpoint
    question: Is there an older ActivitiesV2 endpoint for creating activities?
  - id: putApiV2ActivitiesByActivityId
    intent: Replace an activity via the v2 endpoint
    question: How do I overwrite an existing activity through the v2 endpoint?
  - id: patchApiV2ActivitiesByActivityId
    intent: Partially update an activity via the v2 endpoint
    question: How do I partially update an activity through the v2 endpoint?
  - id: getApiV2ActivitiesByActivityId
    intent: Get an activity by ID via the v2 endpoint
    question: How do I fetch one activity using the v2 activities endpoint?
  - id: putApiActivitiesV2ByActivityId
    intent: Replace an activity via the legacy ActivitiesV2 endpoint
    question: How do I overwrite an existing activity through the ActivitiesV2 endpoint?
  - id: patchApiActivitiesV2ByActivityId
    intent: Update an activity
    question: How do I mark an existing activity as done?
  - id: getApiActivitiesV2ByActivityId
    intent: Get an activity by ID via the legacy ActivitiesV2 endpoint
    question: How do I fetch an activity using the legacy ActivitiesV2 endpoint?
  phrasing_ops: 12
  slug: spotio-activitiesv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: 'The controller is responsible for handling the creation, updating, deleting and retrieval of appointment. Mainly the controller allow to manage appointment (current and future). Every appointment has '
  name: SPOTIO Appointments V2 API
  phrasing_intents:
  - id: getApiV2AppointmentsByAppointmentId
    intent: Get an appointment by ID
    question: How do I look up one appointment by its ID?
  - id: putApiV2AppointmentsByAppointmentId
    intent: Replace an appointment
    question: How do I overwrite an appointment's date and activity in one full update?
  - id: patchApiV2AppointmentsByAppointmentId
    intent: Partially update an appointment
    question: Can I change just the notes on an existing appointment?
  - id: getApiV2AppointmentsByActivityByActivityId
    intent: Get the appointment for an activity
    question: Which appointment is scheduled for a given activity?
  - id: postApiV2Appointments
    intent: Create an appointment
    question: How do I schedule a new appointment for a record?
  - id: postApiV2AppointmentsBulkCreate
    intent: Create appointments for many records
    question: Can I bulk-create appointments for every record matching a filter?
  - id: postApiV2AppointmentsMultiple
    intent: Create up to 20 appointments at once
    question: Can I create several appointments in one request?
  phrasing_ops: 7
  slug: spotio-appointmentsv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller provides various endpoints for managing autoplays, which are automated workflows that can be triggered for dataObject in application. Allowed is adding / editing contacts and changing s
  name: SPOTIO Autoplays API
  phrasing_intents:
  - id: postApiAutoplaysByAutoplayIdBulkEnroll
    intent: Enroll contacts into an autoplay in bulk
    question: How do I enroll many contacts into an autoplay at once?
  - id: postApiAutoplaysByAutoplayIdDataObjects
    intent: Enroll specific contacts into an autoplay
    question: How do I add a few specific contacts to an autoplay?
  - id: getApiAutoplaysByAutoplayIdDataobjects
    intent: List contacts in an autoplay's step
    question: Which contacts are in a particular step of an autoplay?
  - id: patchApiAutoplaysDataObjectsByAutoplayContactIdStepsByAutoplayContactStepId
    intent: Change a contact's autoplay step status
    question: How do I mark a contact's autoplay step as completed?
  - id: patchApiAutoplaysContactsByAutoplayContactIdStepsByAutoplayContactStepId
    intent: Change a contact's autoplay step status (contacts path)
    question: Is there a contacts path for changing a contact's autoplay step status?
  phrasing_ops: 5
  slug: spotio-autoplays-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The Business Cards API allows managing business card and their related operations, such as fetching details, listing, creating, updating, cloning, sharing, previewing, downloading, and rendering busin
  name: SPOTIO Business Cards API
  phrasing_intents:
  - id: getApiBusinessCardsById
    intent: Get a business card
    question: How do I see the details of one business card?
  - id: putApiBusinessCardsById
    intent: Replace a business card
    question: How do I overwrite a business card's whole profile?
  - id: patchApiBusinessCardsById
    intent: Change fields on a business card
    question: How do I change just the phone number on a business card?
  - id: deleteApiBusinessCardsById
    intent: Delete a business card
    question: How do I permanently remove a business card?
  - id: getApiBusinessCards
    intent: List business cards
    question: Which business cards do I have?
  - id: postApiBusinessCards
    intent: Create a business card
    question: How do I create a new business card for a contact?
  - id: postApiBusinessCardsByIdClone
    intent: Copy a business card
    question: How do I make a duplicate of a business card?
  - id: postApiBusinessCardsByIdShareWithTeammate
    intent: Share a business card with users
    question: How do I share a business card with specific teammates?
  phrasing_ops: 14
  slug: spotio-businesscards-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for managing calendar settings. Setup for company users calendar.
  name: SPOTIO Calendar Settings API
  phrasing_intents:
  - id: getApiCalendarSettings
    intent: Get calendar settings
    question: What calendar settings are configured for my company?
  - id: putApiCalendarSettings
    intent: Update calendar settings
    question: How do I allow double bookings in the company calendar?
  phrasing_ops: 2
  slug: spotio-calendarsettings-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: API for communication activities. You can retrieve data about communication activities. You can also marks calls, emails, texts as seen/read.
  name: SPOTIO Communication API
  phrasing_intents:
  - id: getApiCommunicationV3Calls
    intent: List call activities
    question: Which phone calls has a user made?
  - id: postApiCommunicationV2CallsSeen
    intent: Mark calls as seen
    question: How do I mark a batch of calls as seen?
  - id: getApiCommunicationV3Texts
    intent: List text activities
    question: Which text messages has a user sent or received?
  - id: postApiCommunicationV2Mails
    intent: Send an email
    question: How do I send an email through the communication API?
  - id: getApiCommunicationV3Mails
    intent: List email activities
    question: Which emails has a user sent or received?
  - id: postApiCommunicationTextsByIdRead
    intent: Mark a text thread as read
    question: How do I mark a text thread as read?
  - id: postApiCommunicationMailsByIdRead
    intent: Mark an email as read
    question: How do I mark a single email as read?
  - id: getApiCommunicationV2TextsByPhone
    intent: Get a text thread for a phone
    question: How do I see the text messages between a user and a phone number?
  phrasing_ops: 12
  slug: spotio-communication-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for managing company links (connectors). The controller allows creating new connectors which user can use them on web or mobile app. Connector can can include information
  name: SPOTIO Connectors API
  phrasing_intents:
  - id: postApiConnectors
    intent: Create a company connector
    question: How do I create a new company connector for a data object type?
  - id: getApiConnectors
    intent: List company connectors
    question: Which company connectors are available for a data object type?
  - id: patchApiConnectorsById
    intent: Update a company connector
    question: How do I change the URL of an existing company connector?
  - id: deleteApiConnectorsById
    intent: Delete a company connector
    question: Can an admin delete a company connector?
  - id: getApiConnectorsById
    intent: Get a company connector
    question: What URL and scope does a specific company connector have?
  - id: getApiConnectorsProfile
    intent: Get the company connectors profile
    question: What does my company's connectors profile look like?
  - id: getApiConnectorsVariables
    intent: List connector variables for a data object type
    question: Which variables can I use when creating a connector for a data object type?
  - id: getApiConnectorsVariablesAll
    intent: List all connector variables
    question: What variables can a user use to create any connector?
  phrasing_ops: 8
  slug: spotio-connectors-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for gets information about contracts templates and signed documents / files.
  name: SPOTIO Contracts API
  phrasing_intents:
  - id: getApiEcontractsV2Templates
    intent: List e-contract templates
    question: Which e-contract templates can a customer sign?
  - id: getApiEcontractsTemplatesAll
    intent: List all e-contract templates
    question: What e-contract templates are available to sign?
  - id: postApiEcontractsTemplatesByIdSign
    intent: Send a template to a customer to sign
    question: How do I send a contract template to a customer to sign?
  - id: getApiEcontractsSignatureBySignatureIdSignurl
    intent: Get the signing URL for a signature
    question: Where does a signer open to sign a contract?
  - id: getApiEcontractsSignatureById
    intent: Get a signature's status
    question: Has a particular signature been signed yet?
  - id: getApiEcontractsSignatureDataObjectByDataObjectId
    intent: List signatures for a data object
    question: Which signatures exist for a given data object?
  - id: postApiEcontractsByIdCancel
    intent: Cancel a pending signature
    question: How do I cancel a contract signature that hasn't been signed yet?
  - id: getApiEcontractsByIdDownload
    intent: Download a signed contract
    question: Where do I download the signed contract document?
  phrasing_ops: 8
  slug: spotio-contracts-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for manages the data objects and their related operations like creating, retrieving, updating, and deleting data objects, as well as some bulk actions.
  name: SPOTIO Data Objects API
  phrasing_intents:
  - id: postApiDataObjects
    intent: Create a data object
    question: How do I create a new data object?
  - id: getApiDataObjectsByDataObjectId
    intent: Get a data object
    question: What are the details of a data object?
  - id: deleteApiDataObjectsByDataObjectId
    intent: Delete a data object
    question: How do I delete a data object?
  - id: patchApiDataObjectsByDataObjectIdJsonp
    intent: Update a data object with JSON Patch
    question: How do I update a data object with a JSON Patch?
  - id: patchApiDataObjectsByDataObjectIdJsonpWithActivity
    intent: Update a data object and log an activity
    question: How do I update a data object and record an activity at the same time?
  - id: postApiDataObjectsBulk
    intent: Bulk delete data objects
    question: How do I delete many data objects at once?
  - id: postApiDataObjectsBulkValidate
    intent: Validate a bulk communication action
    question: How do I check which data objects a bulk communication would reach?
  - id: deleteApiDataObjectsBulkImportByImportId
    intent: Delete a bulk import
    question: How do I clear a failed bulk import?
  phrasing_ops: 25
  slug: spotio-dataobjects-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: 'Bulk operations on data objects. Flow: Create job -> Upload NDJSON data -> Start processing -> Poll progress -> Download results -> Cleanup.'
  name: SPOTIO Data Objects Bulk Jobs API
  phrasing_intents:
  - id: postApiJobsDataObjectsBulk
    intent: Create a bulk job for data objects
    question: How do I bulk create or update data objects in Spotio?
  - id: getApiJobsDataObjectsBulkInprogress
    intent: List in-progress data objects bulk jobs
    question: Which data objects bulk jobs are still running?
  - id: getApiJobsDataObjectsBulkById
    intent: Get a data objects bulk job
    question: What state is a data objects bulk job in?
  - id: putApiJobsDataObjectsBulkByIdData
    intent: Upload data for a data objects bulk job
    question: How do I upload the NDJSON data for a data objects bulk job?
  - id: postApiJobsDataObjectsBulkByIdStart
    intent: Start processing a data objects bulk job
    question: How do I kick off processing for a data objects bulk job?
  - id: getApiJobsDataObjectsBulkByIdProgress
    intent: Check progress of a data objects bulk job
    question: How many records did a data objects bulk job process successfully?
  - id: getApiJobsDataObjectsBulkByIdResultsSucceeded
    intent: Download successful records from a bulk job
    question: Where do I download the records that were processed successfully?
  - id: getApiJobsDataObjectsBulkByIdResultsFailed
    intent: Download failed records from a bulk job
    question: Which records failed to process in a data objects bulk job?
  phrasing_ops: 9
  slug: spotio-dataobjectsbulkjobs-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: 'This controller is responsible for searching data objects. There are available endpoints for: * simple global searches - return only basic information about data objects * searching on lists - return '
  name: SPOTIO Data Objects Search API
  phrasing_intents:
  - id: getApiDataObjectsSearchSimple
    intent: Search data objects with a simple GET query
    question: How do I search my data objects by name with a simple GET request?
  - id: postApiDataObjectsSearchSimple
    intent: Search data objects with a POST body
    question: Can I send a search query for data objects in a POST body instead of the URL?
  - id: getApiDataObjectsSearch
    intent: Search data objects with a full GET query
    question: How do I search data objects by text and include custom fields with a GET request?
  - id: postApiDataObjectsSearch
    intent: Search data objects with a POST body
    question: Can I POST a complex object search including activities and stages?
  - id: getApiDataObjectsSearchList
    intent: Search data objects on a list
    question: How do I search the objects on a specific list?
  phrasing_ops: 5
  slug: spotio-dataobjectssearch-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling the upload and retrieval of documents. Documents can be attached to data object, activity or be available company wide.
  name: SPOTIO Documents API
  phrasing_intents:
  - id: postApiDocuments
    intent: Add a document to a data object
    question: How do I attach a new document to a data object?
  - id: getApiDocuments
    intent: List documents attached to a data object
    question: Which documents are attached to a particular data object?
  - id: getApiDocumentsPaged
    intent: List documents with pagination
    question: Can I page through all documents in the company?
  - id: postApiDocumentsPaged
    intent: Search documents with a scroll cursor
    question: How do I fetch the next page of documents after a scroll cursor?
  - id: getApiDocumentsCompany
    intent: List all company-wide documents
    question: What documents are available company-wide?
  - id: getApiDocumentsByDocumentId
    intent: Get a document by ID
    question: How do I fetch one document by its ID?
  - id: deleteApiDocumentsByDocumentId
    intent: Delete a document
    question: How do I delete a document?
  - id: getApiDocumentsByDocumentIdUrl
    intent: Get a document's download URL
    question: Where can I download a document by its ID?
  phrasing_ops: 9
  slug: spotio-documents-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for exporting data from the application, such as exporting dataObjects (leads) and activities. The result of the export is a CSV file.
  name: SPOTIO Exports API
  phrasing_intents:
  - id: postApiExportsDataObjects
    intent: Export data objects as CSV
    question: How do I export my leads as a CSV file?
  - id: postApiExportsActivities
    intent: Export activities as CSV
    question: How do I export the activity history for a territory?
  - id: postApiExportsActivitiesData
    intent: Export activity feed data
    question: Can I export activity feed data for a date range?
  - id: postApiExportsActivitiesDataFlexible
    intent: Export activity feed data with flexible filters
    question: Can I export activity feed data using a scroll cursor?
  - id: getApiExportsDataObjectsData
    intent: Export data objects with a scroll cursor
    question: Can I fetch the next page of data object export results?
  phrasing_ops: 5
  slug: spotio-exports-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on filter objects. Filter can be used throughout the system to filter data. It can be passed wherever filterId query parameter or property is avai
  name: SPOTIO Filters API
  phrasing_intents:
  - id: getApiFilters
    intent: List my saved filters
    question: Which saved filters do I have?
  - id: deleteApiFiltersByFilterId
    intent: Delete a saved filter
    question: How do I delete a saved filter by its ID?
  - id: deleteApiDashboardFiltersByFilterId
    intent: Delete a dashboard filter
    question: Can I delete a filter that is only used on the dashboard?
  - id: putApiFiltersReorderByFilterType
    intent: Reorder a filter list by type
    question: How do I reorder my filters of one type?
  - id: putApiFiltersReorder
    intent: Reorder a filter list
    question: Can I reorder all my filters in a custom order?
  - id: putApiFiltersChangeFilterTitleByFilterId
    intent: Rename a saved filter
    question: How do I rename a saved filter?
  - id: putApiFiltersChangeFilterByFilterId
    intent: Rename a filter and set sharing
    question: Can I rename a filter and change who it's shared with at the same time?
  phrasing_ops: 7
  slug: spotio-filters-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for content generating for text messages and emails.
  name: SPOTIO Generate Content API
  phrasing_intents:
  - id: getApiGeneratecontentByTypeSuggestions
    intent: Get content suggestions for a content type
    question: Can I get content suggestions for a given content type?
  - id: postApiGeneratecontentEmail
    intent: Generate an email
    question: How do I generate an email for a customer?
  - id: postApiGeneratecontentEmailTemplate
    intent: Generate an email template
    question: Can I generate a reusable email template?
  - id: postApiGeneratecontentText
    intent: Generate a text message
    question: How do I generate a text message for a customer?
  - id: postApiGeneratecontentTextTemplate
    intent: Generate a text template
    question: Can I generate a reusable text template?
  - id: postApiGeneratecontentDataObjectsByDataObjectIdSummary
    intent: Summarize a data object
    question: How do I get a summary of a data object?
  phrasing_ops: 6
  slug: spotio-generatecontent-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The Layouts API from SPOTIO — 8 operation(s) for layouts.
  name: SPOTIO Layouts API
  phrasing_intents:
  - id: getApiLayoutsAll
    intent: List all layout templates
    question: Which layout templates are available for my data objects?
  - id: getApiLayoutsDataObjectByTypeId
    intent: Get a layout template for a data object type
    question: What layout template is used for a particular data object type?
  - id: patchApiLayoutsByIdProperties
    intent: Update a layout's overall properties
    question: How do I change how many columns a layout has?
  - id: postApiLayoutsByIdSection
    intent: Add a section to a layout
    question: How do I add a new section to an existing layout?
  - id: patchApiLayoutsByIdSectionBySectionId
    intent: Rename or describe a layout section
    question: Can I rename an existing section in a layout?
  - id: deleteApiLayoutsByIdSectionBySectionId
    intent: Delete a section from a layout
    question: How do I remove a section from a layout?
  - id: postApiLayoutsByIdSectionBySectionIdMove
    intent: Move a layout section to a position
    question: How do I move a layout section to a different position?
  - id: postApiLayoutsByIdFieldByFieldIdMove
    intent: Move a field to another layout section
    question: How do I move a field from one section to another in a layout?
  phrasing_ops: 9
  slug: spotio-layouts-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for leaderboards.
  name: SPOTIO Leaderboards API
  phrasing_intents:
  - id: getApiLeaderboards
    intent: List leaderboards
    question: Which leaderboards exist in Spotio?
  - id: getApiLeaderboardsById
    intent: Render a leaderboard
    question: How do I render a leaderboard by its id?
  - id: postApiLeaderboardsById
    intent: Refresh a leaderboard
    question: Can I force a leaderboard to refresh?
  - id: postApiLeaderboardsByIdExport
    intent: Export a leaderboard
    question: How do I export a leaderboard to a file?
  phrasing_ops: 4
  slug: spotio-leaderboards-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: 'The controller is responsible for handling operations related to MCP. It provides endpoints for generating, retrieving, deactivating, and regenerating MCP keys. These keys are used for authenticating '
  name: SPOTIO MCP API
  phrasing_intents:
  - id: postApiMcpKeysGenerate
    intent: Generate a new MCP key
    question: How do I get a fresh MCP key for my company?
  - id: getApiMcpKeysCurrent
    intent: Get the current MCP key
    question: What MCP key is my company currently using?
  - id: deleteApiMcpKeysCurrent
    intent: Deactivate the current MCP key
    question: How do I deactivate my company's current MCP key?
  - id: putApiMcpKeysRegenerate
    intent: Regenerate the MCP key
    question: How do I replace my company's MCP key with a new one?
  phrasing_ops: 4
  slug: spotio-mcp-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for text messages management. Sending messages to customers
  name: SPOTIO Multi Channel Communication API
  phrasing_intents:
  - id: postApiC3V2Messages
    intent: Send a text message to contacts
    question: How do I send a text message to a customer's phone number?
  phrasing_ops: 1
  slug: spotio-multichannelcommunication-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for managing MyReports in a web application, creation, updating and rendering MyReports.
  name: SPOTIO My Reports API
  phrasing_intents:
  - id: getApiMyReports
    intent: List my saved reports
    question: Which saved reports do I have in Spotio?
  - id: postApiMyReports
    intent: Create a saved report
    question: How do I save a new report with categories and metrics?
  - id: getApiMyReportsById
    intent: Get a saved report
    question: What categories and metrics does one saved report contain?
  - id: putApiMyReportsById
    intent: Update a saved report
    question: Can I change the categories or metrics on a saved report?
  - id: deleteApiMyReportsById
    intent: Delete a saved report
    question: How do I delete a saved report I no longer need?
  - id: getApiMyReportsByIdRender
    intent: Render a saved report
    question: Can I render a saved report with a date format?
  - id: postApiMyReportsByIdRender
    intent: Render a saved report with a sort
    question: Can I sort the rows of a saved report when I render it?
  - id: postApiMyReportsPreview
    intent: Preview a saved report
    question: Can I preview a saved report before saving it?
  phrasing_ops: 10
  slug: spotio-myreports-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on notification objects. Notifications are created automatically when creating appointments with reminder property set. Push notifications are sup
  name: SPOTIO Notifications V2 API
  phrasing_intents:
  - id: getApiNotificationsV2
    intent: List notifications
    question: What reminders have been sent to a user?
  - id: getApiNotificationsV2Filtered
    intent: List notifications matching a filter
    question: Can I list notifications that match a saved filter?
  - id: getApiNotificationsV2ById
    intent: Get a notification
    question: Can I fetch one notification by id?
  phrasing_ops: 3
  slug: spotio-notificationsv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: Pins API handles searching and retrieving pins with details. It provides operations including fetching pins by viewport, getting pin details with data objects, searching for pins with specific criteri
  name: SPOTIO Pins V2 API
  phrasing_intents:
  - id: getApiPinsV2
    intent: List pins in a viewport
    question: Which pins are visible in a given map area?
  - id: getApiPinsV2ByPinId
    intent: Get a pin and its data objects
    question: What data objects are correlated with a pin?
  - id: getApiPinsV2Search
    intent: Search pins by place
    question: Can I search pins by place ID?
  - id: getApiPinsV2Nearest
    intent: Find pins near a location
    question: Which pins are closest to a given latitude and longitude?
  - id: postApiPinsV2FormatAddress
    intent: Format a pin's address
    question: How do I get a properly formatted address for a pin?
  - id: postApiPinsV2MoveSummary
    intent: Preview what a pin relocation would move
    question: Before relocating a pin, can I see which data objects would move?
  phrasing_ops: 6
  slug: spotio-pinsv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible exporting data by selected report type.
  name: SPOTIO Reports API
  phrasing_intents:
  - id: postApiReportsExportByType
    intent: Export a report chart to CSV
    question: How do I download a report chart as a CSV file?
  - id: postApiReportsByType
    intent: Get chart data for a lead
    question: How do I get funnel stage chart data for a lead?
  - id: getApiReportsByType
    intent: Get a report chart's data
    question: What does a funnel chart show for a given filter?
  - id: postApiReportsByTypeRecords
    intent: Get the records behind a report chart
    question: Which individual records make up a funnel chart?
  - id: postApiReportsDataObjectByType
    intent: Get chart data for a data object
    question: Can I get a chart for a single data object type?
  - id: getApiReportsDataObjectByType
    intent: Get a data object chart's data
    question: What does a data object chart show for a given filter?
  phrasing_ops: 6
  slug: spotio-reports-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: API for routes. You can manage routes and calculate route based on stops list. You can also start a new trip based on the route.
  name: SPOTIO Routes V2 API
  phrasing_intents:
  - id: postApiRoutesV2
    intent: Create a route
    question: How do I create a new route from a list of stops?
  - id: patchApiRoutesV2ById
    intent: Update a route
    question: How do I change the stops on an existing route?
  - id: getApiRoutesV2ById
    intent: Get a route
    question: What stops and status does a route have?
  - id: getApiRoutesV2Preview
    intent: Preview today's route
    question: What route is scheduled for me today?
  - id: postApiRoutesV2Calculate
    intent: Calculate a route from stops
    question: How do I get the best route between a list of stops?
  - id: postApiRoutesV2Enhance
    intent: Enhance a route's stops
    question: Can I get a better stop order for an existing route?
  - id: postApiRoutesV2ByIdStart
    intent: Start a trip from a route
    question: How do I start a trip based on a route?
  - id: postApiRoutesV2RecommendedStops
    intent: Get recommended stops for a route
    question: What stops should I add to my route?
  phrasing_ops: 8
  slug: spotio-routesv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on teams creating, updating, deleting, and retrieving team data. The controller also handles adding users to teams, getting a list of all teams in
  name: SPOTIO Teams API
  phrasing_intents:
  - id: postApiTeams
    intent: Create a team
    question: How do I create a new team in Spotio?
  - id: putApiTeamsByTeamId
    intent: Update a team
    question: How do I rename a team or change its parent?
  - id: deleteApiTeamsByTeamId
    intent: Delete a team
    question: How do I delete a single team?
  - id: getApiTeamsByTeamId
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: getApiTeamsList
    intent: Search teams
    question: How do I find a team by name?
  - id: putApiTeamsByTeamIdAddUsers
    intent: Add users to a team
    question: How do I add more users to an existing team?
  - id: getApiTeamsAll
    intent: List all company teams
    question: What teams exist across the whole company?
  - id: deleteApiTeamsMany
    intent: Delete several teams at once
    question: How do I delete multiple teams in one request?
  phrasing_ops: 10
  slug: spotio-teams-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for getting all territories for a company.
  name: SPOTIO Territories API
  phrasing_intents:
  - id: getApiTerritoriesAll
    intent: List all territories
    question: What territories exist in my company?
  - id: postApiTerritories
    intent: Create a territory
    question: How do I add a new territory with polygons?
  - id: getApiTerritoriesById
    intent: Get a territory
    question: What are the details of one territory?
  - id: putApiTerritoriesById
    intent: Update a territory
    question: How do I change the polygons of an existing territory?
  - id: getApiTerritoriesByIdGeojson
    intent: Get a territory as GeoJSON
    question: Can I export a territory as GeoJSON?
  phrasing_ops: 5
  slug: spotio-territories-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on trip objects. Trips are created from routes and record places that user visited during the trip. Some apis are exposed through Trips and some t
  name: SPOTIO Trips API
  phrasing_intents:
  - id: getApiTrips
    intent: List trips
    question: Which trips has a user visited on a route?
  - id: getApiTripsSummary
    intent: Summarize trip data
    question: How many trips were taken on a route?
  - id: getApiTripsActive
    intent: Get my active trip
    question: What trip is a user currently on?
  - id: getApiTripsByIdArrivingTime
    intent: Estimate a trip's arrival time
    question: How long until a user arrives at the destination of a trip?
  - id: getApiTripsByIdExportPdf
    intent: Export a trip to PDF
    question: Can I download a trip as a PDF?
  - id: getApiTripsByIdExportCsv
    intent: Export a trip to CSV
    question: Can I export a trip's details as a CSV?
  - id: postApiTripsExportByType
    intent: Export trips to a file type
    question: Can I export several trips to CSV or PDF at once?
  phrasing_ops: 7
  slug: spotio-trips-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on trip objects. Trips are created from routes and record places that user visited during the trip. Some apis are exposed through Trips and some t
  name: SPOTIO Trips V2 API
  phrasing_intents:
  - id: postApiTripsV2Start
    intent: Start a trip from a list of stops
    question: How do I start a trip from a list of stops?
  - id: deleteApiTripsV2Active
    intent: Delete the active trip
    question: How do I clear my active trip?
  - id: postApiTripsV2ByIdStopsPolygon
    intent: Add trip stops inside a polygon
    question: How do I find stops inside a polygon for a trip?
  - id: patchApiTripsV2ById
    intent: Update a trip's stops or status
    question: How do I change the stops on a trip?
  - id: getApiTripsV2ById
    intent: Get a trip's details
    question: What stops and status does a trip have?
  - id: patchApiTripsV2ByIdStopsByStopId
    intent: Update a trip stop
    question: How do I mark a stop as skipped or update its visit time?
  - id: postApiTripsV2ByIdStopsByStopIdSkip
    intent: Skip a trip stop
    question: How do I skip a stop on a trip?
  - id: postApiTripsV2PrepareDaily
    intent: Prepare a trip for today
    question: How do I prepare a trip for the current day?
  phrasing_ops: 11
  slug: spotio-tripsv2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: Handles file upload operations
  name: SPOTIO Upload Care API
  phrasing_intents:
  - id: getApiUploadCareSignature
    intent: Get an upload signature for SPOTIO storage
    question: How do I get a time-limited signature for secure file uploads to SPOTIO?
  phrasing_ops: 1
  slug: spotio-uploadcare-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling the creation, updating, deleting Spotio Users. This controller allow users to exchange of credentials for a token.
  name: SPOTIO Users API
  phrasing_intents:
  - id: postApiUsers
    intent: Create a Spotio user
    question: How do I add a new user to my company in Spotio?
  - id: postApiAuthToken
    intent: Exchange credentials for an API token
    question: How do I get an API token to call the Spotio API?
  - id: putApiUsersById
    intent: Update a user's details
    question: How do I change a user's phone number or role?
  - id: postApiUsersByIdBlock
    intent: Block a user
    question: How do I block a user from my company?
  - id: getApiUsersDetails
    intent: Get users with search
    question: How do I find users by territory or team?
  - id: getApiUsers
    intent: List users
    question: Who are the users in my company?
  - id: getApiUsersList
    intent: List users (deprecated v1)
    question: Can I still use the older v1 users list endpoint?
  - id: getApiV2UsersList
    intent: List users with filters
    question: How do I list users by role and page size?
  phrasing_ops: 16
  slug: spotio-users-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling webhooks related operations. It provides methods for retrieving available webhook scopes, getting all webhooks for the current company, creating a new webhoo
  name: SPOTIO Webhooks API
  phrasing_intents:
  - id: getApiWebhooksScopes
    intent: List webhook scopes
    question: Which webhook scopes can I subscribe to?
  - id: getApiWebhooks
    intent: List my company's webhooks
    question: Which webhooks are set up for my company?
  - id: postApiWebhooks
    intent: Create a webhook
    question: How do I send webhook events to my own endpoint?
  - id: putApiWebhooksById
    intent: Update a webhook
    question: How do I deactivate a webhook without deleting it?
  - id: deleteApiWebhooksById
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 5
  slug: spotio-webhooks-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: Activity templates are used to define type of activities in the system. To create activity from the activity template refer to the ActivitiesController. Each activity template can have multiple activi
  name: SPOTIO Workflow Activity Templates API
  phrasing_intents:
  - id: getApiWorkflowActivityTemplates
    intent: List workflow activity templates
    question: What activity templates are available for workflow activities?
  - id: postApiWorkflowActivityTemplates
    intent: Create a workflow activity template
    question: How do I create a new activity template for workflows?
  - id: putApiWorkflowActivityTemplatesById
    intent: Update a workflow activity template
    question: Can I rename or deactivate an existing activity template?
  - id: deleteApiWorkflowActivityTemplatesById
    intent: Delete a workflow activity template
    question: How do I remove an activity template I no longer use?
  phrasing_ops: 4
  slug: spotio-workflowactivitytemplates-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: This controller is responsible for managing data object definitions. Data object definition consists of field and stages definitions. To create records from the definition refer to DataObjectsControll
  name: SPOTIO Workflow Data Objects API
  phrasing_intents:
  - id: getApiWorkflowDataObjectsFull
    intent: Get all data object definitions
    question: What data object definitions exist across my whole company?
  - id: getApiWorkflowDataObjects
    intent: List data object definitions
    question: Which data object definitions are available for my company?
  - id: postApiWorkflowDataObjects
    intent: Create a data object definition
    question: How do I create a new data object definition for workflows?
  - id: getApiWorkflowDataObjectsById
    intent: Get a data object definition
    question: What fields and stages does a specific data object definition have?
  - id: putApiWorkflowDataObjectsById
    intent: Update a data object definition
    question: How do I change the fields or stages of an existing data object definition?
  - id: deleteApiWorkflowDataObjectsById
    intent: Delete a data object definition
    question: How do I delete a data object definition?
  - id: putApiWorkflowDataObjectsDefault
    intent: Set the default data object
    question: How do I set which data object is the default for my company?
  phrasing_ops: 7
  slug: spotio-workflowdataobjects-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: Api is responsible for the comprehensive management of fields associated with data objects within a workflow. This includes functionality for retrieving available and existing fields, creating new fie
  name: SPOTIO Workflow Fields API
  phrasing_intents:
  - id: getApiWorkflowDataobjectsByDataObjectIdFieldsAvailable
    intent: List fields available to a data object
    question: Which fields can I add to a data object that aren't used yet?
  - id: getApiWorkflowDataobjectsByDataObjectIdFields
    intent: List the fields on a data object
    question: What fields are already on a data object?
  - id: postApiWorkflowDataobjectsByDataObjectIdFields
    intent: Add a field to a data object
    question: How do I add a new field to a data object?
  - id: putApiWorkflowDataobjectsByDataObjectIdFieldsById
    intent: Update a field on a data object
    question: Can I change the options or constraints of a field on a data object?
  - id: deleteApiWorkflowDataobjectsByDataObjectIdFieldsById
    intent: Remove a field from a data object
    question: How do I remove a field from one data object?
  - id: deleteApiWorkflowFieldsById
    intent: Delete a field definition
    question: How do I delete a field definition so it can't be added anywhere?
  - id: postApiWorkflowDataobjectsByDataObjectIdFieldsByIdMove
    intent: Move a field on a data object
    question: How do I reorder a field on a data object?
  - id: postApiWorkflowDataobjectsFieldsByIdDeleteReference
    intent: Remove a field from several data objects
    question: How do I remove a field from many data objects at once?
  phrasing_ops: 9
  slug: spotio-workflowfields-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: Workflow Settings API provides operations including fetching full workflow settings for company as well as retrieving and updating workflow company properties.
  name: SPOTIO Workflow Settings API
  phrasing_intents:
  - id: getApiWorkflow
    intent: Get full workflow settings
    question: What internal settings, user settings, activities and permissions are configured for my company?
  - id: getApiWorkflowProperties
    intent: Get workflow company properties
    question: Which user settings and permissions are configured for my company?
  - id: putApiWorkflowProperties
    intent: Update workflow company properties
    question: How do I change the user settings or permissions in workflow properties?
  - id: patchApiWorkflowProperties
    intent: Patch workflow company properties
    question: Can I partially update workflow properties with a JSON patch?
  - id: putApiWorkflowPermissionsSales
    intent: Update sales permissions
    question: Can I allow sales reps to create communication templates?
  - id: putApiWorkflowPermissionsManager
    intent: Update manager permissions
    question: Can managers see all territories and teams?
  - id: putApiWorkflowPermissionsSecurity
    intent: Update company security settings
    question: Can I enforce strong passwords and set session durations?
  - id: getApiWorkflowCategorization
    intent: Get company categorization
    question: Which results are marked as won or lost in my company's categorization?
  phrasing_ops: 9
  slug: spotio-workflowsettings-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for managing company templates. Templates for text messages and emails. The controller allows creating new templates which can include information about dataObjects and c
  name: SPOTIO Communication Templates API
  phrasing_intents:
  - id: getApiCommunicationTemplates
    intent: List communication templates
    question: Which text and email templates are available for sending to customers?
  - id: postApiCommunicationTemplates
    intent: Create a communication template
    question: How do I create a reusable text or email template with variables?
  - id: getApiCommunicationTemplatesById
    intent: Get a communication template
    question: What content and subject does a specific communication template have?
  - id: patchApiCommunicationTemplatesById
    intent: Update a communication template
    question: Can I change the subject or content of an existing template?
  - id: deleteApiCommunicationTemplatesById
    intent: Delete a communication template
    question: How do I remove a communication template?
  - id: getApiCommunicationTemplatesSimple
    intent: List basic communication templates
    question: Can I get a lightweight list of communication templates with just name and type?
  - id: getApiCommunicationTemplatesSimpleById
    intent: Get a basic communication template
    question: Can I fetch one communication template with only basic details?
  - id: getApiCommunicationTemplatesVariables
    intent: List template variables for a data object
    question: Which variables can I use in a template for a specific data object type?
  phrasing_ops: 11
  slug: spotio-communication-templates-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: The controller is responsible for handling operations on filter objects. Filter can be used throughout the system to filter data. It can be passed wherever filterId query parameter or property is avai
  name: SPOTIO Filters V2 API
  phrasing_intents:
  - id: postApiV2Filters
    intent: Create a saved filter
    question: How do I save a date range and territory filter for later?
  - id: getApiV2FiltersByFilterId
    intent: Get a filter
    question: What date range and territories does a saved filter cover?
  - id: getApiV2FiltersOptions
    intent: List filter options
    question: What date shortcuts and territories can I use in a filter?
  - id: getApiV2FiltersShared
    intent: List shared filters
    question: Which filters have been shared with me?
  phrasing_ops: 4
  slug: spotio-filters-v2-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: User tracking API. You can configure Spotio to track users which using the app. Using the following methods you can retrieve tracking data.
  name: SPOTIO User Tracking API
  phrasing_intents:
  - id: getApiUserTrackingMapUsers
    intent: Find users in an area
    question: Which users are currently in a given area?
  - id: getApiUserTrackingMapGpstrails
    intent: Get GPS trails for users
    question: Can I pull GPS trails for tracked users?
  - id: getApiUserTrackingLastPosition
    intent: Get my last known position
    question: Where was I last seen?
  - id: getApiUserTrackingSettings
    intent: Get location sharing settings
    question: Who am I sharing my location with?
  - id: putApiUserTrackingSettings
    intent: Update location sharing settings
    question: How do I change how long my location is shared?
  phrasing_ops: 5
  slug: spotio-user-tracking-api
- baseURL: https://api.spotio2.com
  baseurl_source: declared
  description: 'This controller is responsible for managing stages definitions. You can split stages in 3 groups, each group can have different set of stages. The available groups are: active, won and lost. Stages ca'
  name: SPOTIO Workflow Stages API
  phrasing_intents:
  - id: getApiWorkflowDataObjectsByDataObjectIdStages
    intent: List the stage groups of a data object
    question: Which active, won and lost stage groups exist for a deal object?
  - id: putApiWorkflowDataObjectsByDataObjectIdStagesByGroup
    intent: Update a stage group
    question: How do I rename the stages in a won group?
  - id: postApiWorkflowDataObjectsByDataObjectIdStagesByGroup
    intent: Add a stage to a stage group
    question: How do I add a new stage to the active or won group?
  - id: putApiWorkflowDataObjectsByDataObjectIdStagesByGroupByStageId
    intent: Rename or recolor a stage
    question: Can I change a stage's name or color?
  - id: deleteApiWorkflowDataObjectsByDataObjectIdStagesByGroupByStageId
    intent: Delete a stage from a group
    question: How do I remove a stage from a workflow group?
  - id: postApiWorkflowDataObjectsByDataObjectIdStagesByGroupByStageIdMove
    intent: Move a stage to another group
    question: How do I move a stage from won back to active?
  phrasing_ops: 6
  slug: spotio-workflow-stages-api
artifact_total: 95
asyncapis:
- description: ''
  name: Spotio Webhooks
  slug: spotio-webhooks
collections:
- collection_type: open
  name: Spotio 2.0 Activities V2 API
  slug: open-spotio-activitiesv2-api
- collection_type: open
  name: Spotio 2.0 Appointments V2 API
  slug: open-spotio-appointmentsv2-api
- collection_type: open
  name: Spotio 2.0 Autoplays API
  slug: open-spotio-autoplays-api
- collection_type: open
  name: Spotio 2.0 Business Cards API
  slug: open-spotio-businesscards-api
- collection_type: open
  name: Spotio 2.0 Calendar Settings API
  slug: open-spotio-calendarsettings-api
- collection_type: open
  name: Spotio 2.0 Communication API
  slug: open-spotio-communication-api
- collection_type: open
  name: Spotio 2.0 Communication Templates API
  slug: open-spotio-communicationtemplates-api
- collection_type: open
  name: Spotio 2.0 Connectors API
  slug: open-spotio-connectors-api
- collection_type: open
  name: Spotio 2.0 Contracts API
  slug: open-spotio-contracts-api
- collection_type: open
  name: Spotio 2.0 Data Objects API
  slug: open-spotio-dataobjects-api
- collection_type: open
  name: Spotio 2.0 Data Objects Bulk Jobs API
  slug: open-spotio-dataobjectsbulkjobs-api
- collection_type: open
  name: Spotio 2.0 Data Objects Search API
  slug: open-spotio-dataobjectssearch-api
- collection_type: open
  name: Spotio 2.0 Documents API
  slug: open-spotio-documents-api
- collection_type: open
  name: Spotio 2.0 Exports API
  slug: open-spotio-exports-api
- collection_type: open
  name: Spotio 2.0 Filters API
  slug: open-spotio-filters-api
- collection_type: open
  name: Spotio 2.0 Filters V2 API
  slug: open-spotio-filtersv2-api
- collection_type: open
  name: Spotio 2.0 Generate Content API
  slug: open-spotio-generatecontent-api
- collection_type: open
  name: Spotio 2.0 Layouts API
  slug: open-spotio-layouts-api
- collection_type: open
  name: Spotio 2.0 Leaderboards API
  slug: open-spotio-leaderboards-api
- collection_type: open
  name: Spotio 2.0 MCP API
  slug: open-spotio-mcp-api
- collection_type: open
  name: Spotio 2.0 Multi Channel Communication API
  slug: open-spotio-multichannelcommunication-api
- collection_type: open
  name: Spotio 2.0 My Reports API
  slug: open-spotio-myreports-api
- collection_type: open
  name: Spotio 2.0 Notifications V2 API
  slug: open-spotio-notificationsv2-api
- collection_type: open
  name: Spotio 2.0 Pins V2 API
  slug: open-spotio-pinsv2-api
- collection_type: open
  name: Spotio 2.0 Reports API
  slug: open-spotio-reports-api
- collection_type: open
  name: Spotio 2.0 Routes V2 API
  slug: open-spotio-routesv2-api
- collection_type: open
  name: Spotio 2.0 Teams API
  slug: open-spotio-teams-api
- collection_type: open
  name: Spotio 2.0 Territories API
  slug: open-spotio-territories-api
- collection_type: open
  name: Spotio 2.0 Trips API
  slug: open-spotio-trips-api
- collection_type: open
  name: Spotio 2.0 Trips V2 API
  slug: open-spotio-tripsv2-api
- collection_type: open
  name: Spotio 2.0 Upload Care API
  slug: open-spotio-uploadcare-api
- collection_type: open
  name: Spotio 2.0 Users API
  slug: open-spotio-users-api
- collection_type: open
  name: Spotio 2.0 User Tracking API
  slug: open-spotio-usertracking-api
- collection_type: open
  name: Spotio 2.0 Webhooks API
  slug: open-spotio-webhooks-api
- collection_type: open
  name: Spotio 2.0 Workflow Activity Templates API
  slug: open-spotio-workflowactivitytemplates-api
- collection_type: open
  name: Spotio 2.0 Workflow Data Objects API
  slug: open-spotio-workflowdataobjects-api
- collection_type: open
  name: Spotio 2.0 Workflow Fields API
  slug: open-spotio-workflowfields-api
- collection_type: open
  name: Spotio 2.0 Workflow Settings API
  slug: open-spotio-workflowsettings-api
- collection_type: open
  name: Spotio 2.0 Workflow Stages API
  slug: open-spotio-workflowstages-api
common:
- group: other
  href: https://artifacts.apis.io/spotio/overlays/spotio-communicationtemplates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotio-communicationtemplates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spotio/overlays/spotio-filtersv2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotio-filtersv2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spotio/overlays/spotio-usertracking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotio-usertracking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spotio/overlays/spotio-workflowstages-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotio-workflowstages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spotio/capabilities/spotio-capability-edges.yml
  title: SPOTIO Business Capability Map
  type: CapabilityMap
  url: capabilities/spotio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spotio/agentic-access/spotio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spotio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spotio/authentication/spotio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spotio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spotio/security/spotio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spotio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spotio/security/spotio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spotio
- group: company
  title: ''
  type: Website
  url: https://spotio.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spotio2.com/
- group: design
  title: ''
  type: Webhooks
  url: https://support.spotio.com/hc/en-us/articles/360057063834-Webhooks
- group: build
  title: ''
  type: Integrations
  url: https://spotio.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/spotio/plans/spotio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spotio/mcp/spotio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spotio-mcp.yml
- group: build
  href: https://artifacts.apis.io/spotio/mcp/spotio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spotio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/spotio/llms/spotio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotio-llms.txt
- group: agent
  href: https://artifacts.apis.io/spotio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spotio/conventions/spotio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spotio-conventions.yml
- group: design
  href: https://artifacts.apis.io/spotio/errors/spotio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spotio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spotio/data-model/spotio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spotio-data-model.yml
- group: design
  href: https://artifacts.apis.io/spotio/lifecycle/spotio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spotio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spotio2.com/
- group: operate
  href: https://artifacts.apis.io/spotio/changelog/spotio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spotio-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.spotio.com/release-notes
- group: design
  href: https://artifacts.apis.io/spotio/conformance/spotio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spotio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://spotio.com/features/security-compliance/
- group: design
  href: https://artifacts.apis.io/spotio/asyncapi/spotio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spotio-webhooks.yml
- group: start
  href: https://artifacts.apis.io/spotio/sandbox/spotio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spotio-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/spotio/rate-limits/spotio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spotio-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/spotio/packages/spotio-packages.yml
  title: ''
  type: Packages
  url: packages/spotio-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spotio2.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spotio2.com/docs/spotio2/c977e70019695-spotio-2-0
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spotio2.com/docs/spotio2/a4cpj8d1knctg-quickstart-for-the-spotio-api
- group: operate
  title: ''
  type: Support
  url: https://support.spotio.com/
- group: company
  title: ''
  type: Blog
  url: https://spotio.com/resources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spotio
- group: commercial
  title: ''
  type: Pricing
  url: https://spotio.com/plans/
- group: start
  title: ''
  type: Login
  url: https://app.spotio2.com/
- group: start
  title: ''
  type: SignUp
  url: https://spotio.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spotio.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spotio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/spotio/terms/spotio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spotio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spotio/privacy/spotio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spotio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spotio/compliance/spotio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spotio-compliance.yml
- group: other
  href: https://artifacts.apis.io/spotio/eligibility/spotio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spotio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spotio/data-license/spotio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spotio-data-license.yml
created: '2026-07-04'
description: 'SPOTIO is a field sales engagement and territory management platform for outside sales teams - lead and prospect tracking, activity logging, territory mapping and assignment, route optimization, appointment setting, and pipeline visibility, delivered through a mobile-first field app and a web console. Behind that product is a substantial and genuinely public API: SPOTIO 2.0 is an OpenAPI 3.0.1 contract of 238 paths and 295 operations across 39 capabilities, published from SPOTIO''s own Stoplight project at developer.spotio2.com and exportable without authentication. Authentication is a bearer JWT minted from a clientId/secret pair; collections page on a scrollId cursor; and SPOTIO''s data model is polymorphic - there is no fixed Lead entity, only a tenant-defined DataObject whose types, stages and fields are read from a Workflow before anything can be written. SPOTIO also operates a first-party remote MCP server at app.spotio2.com/mcp, authenticated with a SPOTIO-MCP-KEY that
  the API itself mints, plus a signed outbound webhook system covering ten lead, activity and appointment events. It publishes no SDK in any language, no idempotency contract, no rate limits and no security.txt.'
finops:
- has_sources: true
  method: derived
  name: SPOTIO Finops
  primary_unit: ''
  service_category: ''
  slug: spotio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotio.png
layout: provider
mcp_servers:
- description: 'SPOTIO operates a first-party remote MCP server. Its existence is proved two ways: the published SPOTIO 2.0 OpenAPI carries a dedicated `Mcp` tag with four operations that mint, read, rotate and revok'
  name: SPOTIO MCP Server
  slug: spotio
modified: '2026-08-13'
name: SPOTIO
nav: Providers
network: true
overview: 'SPOTIO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Activities V2 API, Appointments V2 API, Autoplays API, and 36 more. Tagged areas include Field Sales, Sales Engagement, Territory Management, CRM, and Lead Tracking.


  The SPOTIO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SPOTIO''s developer surface includes authentication, documentation, changelog, sandbox, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: SPOTIO Plans Pricing
  plan_count: 3
  slug: spotio-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: SPOTIO Rate Limits
  slug: spotio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SPOTIO API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 11
  slug: spotio-rules
score:
  band: exemplar
  composite: 70.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 5.96
      facet: upsert
      mean: 7.06
      score: 66.7
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.22
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 63.0
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 40.5
  previous_composite: 70.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 66.7
screenshot: https://apis.io/screenshots/spotio/spotio-2026-08-17T082034.png
security:
- kind: authentication
  name: SPOTIO Authentication
  slug: spotio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SPOTIO Domain Security
  slug: spotio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SPOTIO Vulnerability Disclosure
  slug: spotio-vulnerability-disclosure
  summary_line: Hackerone · security.txt
- kind: trust-center
  name: SPOTIO Trust Center
  slug: spotio-trust-center
  summary_line: SOC 2, GDPR
skill_count: 6
skills:
- name: Authenticate to SPOTIO and read the tenant workflow
  slug: spotio-authenticate-and-read-workflow
  url: https://artifacts.apis.io/spotio/skills/spotio-authenticate-and-read-workflow.md
- name: Bulk import DataObjects and export to CSV
  slug: spotio-bulk-import-and-export
  url: https://artifacts.apis.io/spotio/skills/spotio-bulk-import-and-export.md
- name: Create, search and page SPOTIO DataObjects
  slug: spotio-create-and-search-dataobjects
  url: https://artifacts.apis.io/spotio/skills/spotio-create-and-search-dataobjects.md
- name: Manage SPOTIO territories, reps and teams
  slug: spotio-manage-territories-and-reps
  url: https://artifacts.apis.io/spotio/skills/spotio-manage-territories-and-reps.md
- name: Provision agent access to SPOTIO's MCP server
  slug: spotio-provision-mcp-access
  url: https://artifacts.apis.io/spotio/skills/spotio-provision-mcp-access.md
- name: Subscribe to SPOTIO webhooks and verify deliveries
  slug: spotio-subscribe-to-webhooks
  url: https://artifacts.apis.io/spotio/skills/spotio-subscribe-to-webhooks.md
slug: spotio
tags:
- Field Sales
- Sales Engagement
- Territory Management
- CRM
- Lead Tracking
- Outside Sales
- Sales Enablement
- Route Optimization
- Geospatial
- Webhook
- MCP
- Door-to-Door
website: https://spotio.com
---
