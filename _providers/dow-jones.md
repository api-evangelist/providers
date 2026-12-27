---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Dow Jones Agentic Access
  operation_count: 218
  slug: dow-jones-agentic-access
  summary_line: 218 operations · 87 acting
api_count: 17
apis:
- description: Snapshots, Streams, Time Series, and Explain endpoints for bulk and streaming access to the Factiva news archive (33,000+ sources). Streams delivers events over Google Cloud Pub/Sub subscriptions. Aut
  name: Factiva Analytics APIs
  slug: factiva-analytics
- description: Retrieval endpoint for grounding generative-AI applications (RAG) in licensed Factiva content. No public OpenAPI is published; access requires a Factiva Retrieval agreement.
  name: Factiva Retrieval API
  slug: factiva-retrieval-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Alert API allows clients to interact with alerts that have been raised through continuous monitoring.
  name: Dow Jones Alert API
  phrasing_intents:
  - id: alertClose
    intent: Close an alert
    question: How do I close an alert that has been resolved?
  - id: alertAssign
    intent: Assign an alert to a user
    question: How do I assign an alert to a specific analyst?
  - id: alertAssignPrevious
    intent: Reassign an alert to its previous owner
    question: How do I hand an alert back to the person who had it before?
  - id: alertReopen
    intent: Reopen a closed alert
    question: How do I reopen an alert that was closed by mistake?
  - id: alertStatus
    intent: Change the workflow status of an alert
    question: How do I move an alert to a different workflow status?
  - id: alertBulkAssign
    intent: Bulk assign alerts to a user
    question: How do I assign many alerts to one analyst at once?
  - id: alertEvidenceAssess
    intent: Assess evidence on an alert
    question: How do I mark an item of evidence on an alert as relevant or not?
  phrasing_ops: 7
  slug: dow-jones-alert-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Alert Export API allows clients to export details of alerts, alert evidence and alert activities.
  name: Dow Jones Alert Export API
  phrasing_intents:
  - id: alertExport
    intent: Export filtered alerts as JSONL
    question: How do I export alerts that match a filter?
  - id: alertExportActivity
    intent: Export alert activities as JSONL
    question: Can I export the activity history of alerts?
  - id: alertEvidenceExport
    intent: Export filtered evidence as JSONL
    question: How do I export evidence records for alerts?
  phrasing_ops: 3
  slug: dow-jones-alert-export-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Fetch a news article by id, or stream news articles linked to an entity as JSON-L.
  name: Dow Jones Articles API
  phrasing_intents:
  - id: articlesGetById
    intent: Get one news article by id
    question: How do I fetch a single news article by its document id?
  - id: articlesGetByEntityId
    intent: Stream news articles linked to an entity
    question: How do I stream news articles linked to a company or person?
  phrasing_ops: 2
  slug: dow-jones-articles-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Assessment API allows clients to create and interact with assessments.
  name: Dow Jones Assessment API
  phrasing_intents:
  - id: assessmentGet
    intent: List screening assessments
    question: Which screening assessments exist in my account?
  - id: assessmentCreate
    intent: Start a screening assessment
    question: How do I start a screening assessment for a new entity?
  - id: assessmentBulkDelete
    intent: Delete several screening assessments
    question: Can I delete many screening assessments at once?
  - id: assessmentSearch
    intent: Search screening assessments
    question: How do I find screening assessments that match a filter?
  - id: assessmentCreateSync
    intent: Start a screening assessment and wait for it
    question: Can I create a screening assessment and wait until it finishes?
  - id: assessmentSingleGet
    intent: Get one screening assessment
    question: What are the details of a single screening assessment?
  - id: AssessmentDelete
    intent: Delete one screening assessment
    question: How do I delete a single screening assessment?
  - id: assessmentClose
    intent: Close a screening assessment
    question: How do I close a screening assessment?
  phrasing_ops: 19
  slug: dow-jones-assessment-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Assessment Export API allows clients to export details of assessments, assessment evidence and assessment activities.
  name: Dow Jones Assessment Export API
  phrasing_intents:
  - id: assessmentExport
    intent: Export assessments as JSON-L
    question: How do I download all my assessments as JSON-L?
  - id: assessmentEvidenceExport
    intent: Export evidence as JSON-L
    question: How do I export evidence for assessments as JSON-L?
  - id: assessmentActivityExport
    intent: Export assessment activity as JSONL
    question: Can I export a client's assessment activity as JSONL?
  phrasing_ops: 3
  slug: dow-jones-assessment-export-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Attachment API allows clients to upload attachment files to alerts
  name: Dow Jones Attachment API
  phrasing_intents:
  - id: attachmentPost
    intent: Upload an attachment to an alert
    question: How do I attach a file to an alert?
  phrasing_ops: 1
  slug: dow-jones-attachment-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Calendar Events API from Dow Jones — 4 operation(s) for calendar events.
  name: Dow Jones Calendar Events API
  phrasing_intents:
  - id: getCalendarEventsById
    intent: Look up one calendar event
    question: Can I fetch a single economic event by its ID?
  - id: getCalendarEventsSearch
    intent: Search economic calendar events
    question: Which central bank meetings or GDP releases are scheduled in the US?
  - id: postCalendarEventsSearch
    intent: Search calendar events with a POST body
    question: Can I send a complex calendar event search in a JSON body?
  - id: getCalendarEvents
    intent: Get calendar events by ID list
    question: Can I fetch several calendar events by their IDs in one request?
  - id: postCalendarEvents
    intent: Search events with a POST body
    question: Can I send a bulk event search request in a POST body?
  - id: getCalendarEvents
    intent: Look up Calendar Live events by ID with a GET
    question: How do I look up specific Calendar Live events when I already have their event IDs?
  - id: postCalendarEvents
    intent: Look up Calendar Live events using a POST body
    question: Can I look up Calendar Live events by sending the request as a POST body rather than query parameters?
  phrasing_ops: 7
  slug: dow-jones-calendar-events-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Calendar Taxonomy API from Dow Jones — 15 operation(s) for calendar taxonomy.
  name: Dow Jones Calendar Taxonomy API
  phrasing_intents:
  - id: getTaxonomyCalendarEventsCountries
    intent: List countries for calendar events
    question: Which country codes can I use for economic calendar events?
  - id: getTaxonomyCalendarEventsCountriesByCode
    intent: Look up a calendar event country
    question: What does a specific country code mean for calendar events?
  - id: getTaxonomyCalendarEventsRegions
    intent: List regions for calendar events
    question: Which region codes are available for calendar events?
  - id: getTaxonomyCalendarEventsRegionsByCode
    intent: Look up a calendar event region
    question: What does a specific region code mean for calendar events?
  - id: getTaxonomyCalendarEventsLanguages
    intent: List languages for calendar events
    question: Which language codes can I use for calendar events?
  - id: getTaxonomyCalendarEventsLanguagesByCode
    intent: Look up a calendar event language
    question: What does a specific language code mean for calendar events?
  - id: getTaxonomyCalendarEventsEventcodes
    intent: List event type codes for calendar events
    question: Which event type codes are available for calendar events?
  - id: getTaxonomyCalendarEventsEventcodesByCode
    intent: Look up a calendar event type
    question: What does a specific event type code mean for calendar events?
  phrasing_ops: 15
  slug: dow-jones-calendar-taxonomy-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Client Delete endpoint allows clients to hard delete client records in the system.
  name: Dow Jones Client Delete API
  phrasing_intents:
  - id: deleteClientRecords
    intent: Delete client records
    question: How do I permanently remove a list of client records?
  - id: clientDeleteJobErrors
    intent: Get errors for a client delete job
    question: Which records failed to delete in a client delete job?
  - id: clientDeleteReportFilter
    intent: List client deletion jobs
    question: Who has created client deletion jobs across the account?
  phrasing_ops: 3
  slug: dow-jones-client-delete-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Client Import API allows clients to bulk load client records representing entities to be screened as part of continuous monitoring.
  name: Dow Jones Client Import API
  phrasing_intents:
  - id: clientImportList
    intent: List client import jobs
    question: Which client import jobs have run in Labyrinth Screening?
  - id: clientBulkImport
    intent: Bulk import client records
    question: How do I load a batch of clients to monitor?
  - id: clientImportSyncronous
    intent: Import one client and wait for screening
    question: How do I import a single client record and wait for screening?
  - id: clientReload
    intent: Reload all clients
    question: How do I reload every client in the system?
  - id: clientImportSearch
    intent: Search client import jobs
    question: Which client import jobs were run under a given name?
  - id: clientImportJobGet
    intent: Get a client import job
    question: What are the details of one client import job?
  - id: clientImportJobReport
    intent: Get a client import job report
    question: Where do I see the errors from a client import job?
  - id: clientImportReportStream
    intent: Stream a client import job report
    question: Can I stream the errors of a client import job?
  phrasing_ops: 11
  slug: dow-jones-client-import-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve the Connection Details of a R&C Profile
  name: Dow Jones Connection Details API
  phrasing_intents:
  - id: getRelationshipsFromProfile
    intent: Get a profile's connection details
    question: Which connections are on a company profile?
  phrasing_ops: 1
  slug: dow-jones-connection-details-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Content API from Dow Jones — 17 operation(s) for content.
  name: Dow Jones Content API
  phrasing_intents:
  - id: getAlertsById
    intent: Get a news alert by ID
    question: How do I fetch a single news alert when I know its ID?
  - id: getRefsByRef
    intent: Get an article by its reference
    question: How do I retrieve a news article when I have its DRN reference?
  - id: getRefs
    intent: Get articles by reference
    question: How do I fetch several articles from a list of references?
  - id: getRefsByRefRedirect
    intent: Get the redirect URL for an article reference
    question: How do I get the web URL that an article reference points to?
  - id: getRefsByRefBinary
    intent: Download an article's binary file
    question: How do I download the full image or PDF file behind an article reference?
  - id: Collection_Get
    intent: Get a newsletter edition
    question: How do I read a specific edition of a newsletter?
  - id: getNewsplusCollectionsByCode
    intent: Get a News+ collection
    question: How do I fetch a News+ collection by its code?
  - id: Search_Get
    intent: Search content with a GET query
    question: How do I search content with a simple GET request?
  phrasing_ops: 18
  slug: dow-jones-content-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Content Search API from Dow Jones — 1 operation(s) for content search.
  name: Dow Jones Content Search API
  phrasing_intents:
  - id: postContentRealtimeSearch
    intent: Search the PIB content database
    question: How do I search the PIB content database for a term?
  phrasing_ops: 1
  slug: dow-jones-content-search-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations related to the custom sources
  name: Dow Jones Custom Sources API
  phrasing_intents:
  - id: getProfileSourcesUsingGET
    intent: List custom sources
    question: Which custom sources are set up on my account?
  - id: createProfileSourceUsingPOST
    intent: Create a custom source
    question: How do I add a new custom source to a risk profile?
  - id: retrieveGroupInfoUsingGET
    intent: Get a custom source
    question: What attributes does one custom source have?
  - id: deleteProfileSourceUsingDELETE
    intent: Delete a custom source
    question: How do I remove a custom source from a risk profile?
  - id: updateSourceNameUsingPATCH
    intent: Rename a custom source
    question: Can I rename a custom source?
  phrasing_ops: 5
  slug: dow-jones-custom-sources-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Default section
  name: Dow Jones Default API
  phrasing_intents:
  - id: getSwagger
    intent: Get the API's Swagger JSON
    question: Where is the Swagger document for the API?
  phrasing_ops: 1
  slug: dow-jones-default-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Disposition API allows clients to create, retrieve, update and delete historical dispositions representing prior adjudication decisions.
  name: Dow Jones Disposition API
  phrasing_intents:
  - id: dispositionCreate
    intent: Record a historical disposition
    question: How do I record a historical disposition for a client?
  - id: dispositionList
    intent: List historical dispositions
    question: Which historical dispositions were recorded for a client?
  - id: dispositionGetById
    intent: Get a historical disposition
    question: What are the details of one historical disposition?
  - id: dispositionUpdate
    intent: Update a historical disposition
    question: Can I change the client linked to a historical disposition?
  - id: dispositionDelete
    intent: Delete a historical disposition
    question: Can I delete a historical disposition?
  - id: dispositionBulkDelete
    intent: Bulk delete historical dispositions
    question: Can I delete several historical dispositions at once?
  phrasing_ops: 6
  slug: dow-jones-disposition-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Editions API from Dow Jones — 2 operation(s) for editions.
  name: Dow Jones Editions API
  phrasing_intents:
  - id: EditionsRead
    intent: List editions of a newsletter
    question: What editions has a particular newsletter published?
  - id: EditionReadById
    intent: Get one newsletter edition
    question: How do I open a single edition of a newsletter?
  phrasing_ops: 2
  slug: dow-jones-editions-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Entity API allows clients to retrieve details of and reconcile entities (i.e. clients, risk profiles and internal list entities) stored in the system.
  name: Dow Jones Entity API
  phrasing_intents:
  - id: entityClientCount
    intent: Count clients in the system
    question: How many clients are in the entity system?
  - id: entityClientQuery
    intent: Stream filtered clients
    question: How do I stream clients matching a query?
  - id: entityRiskProfileQuery
    intent: Get full profiles for IDs
    question: How do I fetch the full profile details for a list of entity IDs?
  - id: clientExport
    intent: Stream all clients modified since a date
    question: How do I export every client modified since a date?
  - id: entityMultipleDelete
    intent: Hard delete many clients
    question: How do I hard delete several clients at once?
  - id: entitySingleDelete
    intent: Hard delete one client
    question: How do I hard delete a single client?
  - id: entityValidateData
    intent: Validate entity or client data
    question: How do I check that imported client data matches what's in the system?
  phrasing_ops: 7
  slug: dow-jones-entity-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Excel Export API allows clients to create Excel spreadsheets containing client screening results and evidence.
  name: Dow Jones Excel Export API
  phrasing_intents:
  - id: createExcelExport
    intent: Export screening results to Excel
    question: How do I export screening results to Excel for a date range?
  - id: getExcelExportStatus
    intent: Check an Excel export job
    question: Has my Excel export finished?
  - id: downloadExcelExport
    intent: Download an Excel export
    question: How do I download the completed Excel export?
  phrasing_ops: 3
  slug: dow-jones-excel-export-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Field API from Dow Jones — 2 operation(s) for field.
  name: Dow Jones Field API
  phrasing_intents:
  - id: GetFields
    intent: List third-party risk fields
    question: What fields are defined for third parties in RiskCenter?
  - id: GetFieldList
    intent: Get a list of values for a field
    question: What values can I pick for a given field?
  phrasing_ops: 2
  slug: dow-jones-field-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The File API from Dow Jones — 2 operation(s) for file.
  name: Dow Jones File API
  phrasing_intents:
  - id: getFilesByFileId
    intent: Download a file
    question: How do I download a file from RiskCenter?
  - id: postFiles
    intent: Upload a file
    question: How do I upload a file to RiskCenter?
  phrasing_ops: 2
  slug: dow-jones-file-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Group API from Dow Jones — 1 operation(s) for group.
  name: Dow Jones Group API
  phrasing_intents:
  - id: GetGroups
    intent: List risk groups
    question: Which risk groups exist in RiskCenter?
  phrasing_ops: 1
  slug: dow-jones-group-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve R&C Images
  name: Dow Jones Images API
  phrasing_intents:
  - id: getOneImage
    intent: Get one image by reference
    question: How do I fetch a single image when I know its reference id?
  phrasing_ops: 1
  slug: dow-jones-images-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The IPO Calendar Events API from Dow Jones — 2 operation(s) for ipo calendar events.
  name: Dow Jones IPO Calendar Events API
  phrasing_intents:
  - id: getCalendarIpoEventsByIds
    intent: Get IPO events by ID
    question: Can I fetch several IPO events at once by their IDs?
  - id: getCalendarIpoEventsSearch
    intent: Search IPO events by date range
    question: Which IPOs are scheduled for a given date range?
  - id: postCalendarIpoEventsSearch
    intent: Search IPO events with a POST body
    question: Is there a POST version of the IPO event search?
  phrasing_ops: 3
  slug: dow-jones-ipo-calendar-events-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The IPO Calendar Taxonomy API from Dow Jones — 4 operation(s) for ipo calendar taxonomy.
  name: Dow Jones IPO Calendar Taxonomy API
  phrasing_intents:
  - id: getTaxonomyCalendarIpoEventsCountries
    intent: List countries in the IPO calendar taxonomy
    question: Which countries are available for IPO events in the calendar taxonomy?
  - id: getTaxonomyCalendarIpoEventsCountriesByCode
    intent: Look up an IPO calendar country by code
    question: What does the IPO calendar taxonomy say about a specific country code?
  - id: getTaxonomyCalendarIpoEventsExchanges
    intent: List exchanges in the IPO calendar taxonomy
    question: Which exchanges are in the IPO calendar taxonomy?
  - id: getTaxonomyCalendarIpoEventsExchangesByCode
    intent: Look up an IPO calendar exchange by code
    question: What does the IPO calendar taxonomy say about a specific exchange code?
  phrasing_ops: 4
  slug: dow-jones-ipo-calendar-taxonomy-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The List API from Dow Jones — 2 operation(s) for list.
  name: Dow Jones List API
  phrasing_intents:
  - id: GetLists
    intent: List all third-party lists
    question: What third-party lists are available for screening?
  - id: GetList
    intent: Get a third-party list
    question: What does a specific third-party list contain?
  phrasing_ops: 2
  slug: dow-jones-list-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The List API allows clients to bulk load internal list entities into the Screening system.
  name: Dow Jones List Import API
  phrasing_intents:
  - id: listImport
    intent: Add or update a list entity
    question: How do I add a new entity to a watchlist?
  phrasing_ops: 1
  slug: dow-jones-list-import-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Newsletters API from Dow Jones — 2 operation(s) for newsletters.
  name: Dow Jones Newsletters API
  phrasing_intents:
  - id: NewslettersRead
    intent: List newsletters
    question: Which newsletters are available to me?
  - id: NewsletterReadById
    intent: Get a newsletter by ID
    question: How do I read one newsletter by its ID?
  phrasing_ops: 2
  slug: dow-jones-newsletters-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The PDF Export API allows clients to create PDF documents of Alerts, Assessments and Searches.
  name: Dow Jones PDF Export API
  phrasing_intents:
  - id: createAlertPDFExport
    intent: Export an alert as a PDF
    question: How do I export an alert to PDF with its evidence sorted?
  - id: createAssessmentPDFExport
    intent: Export an assessment as a PDF
    question: How do I generate a PDF of an assessment with its evidence sorted?
  - id: createSearchPDFExport
    intent: Export a keyword search as a PDF
    question: How do I turn a keyword search into a PDF?
  - id: listPDFExport
    intent: List PDF export jobs
    question: Which PDF exports have I requested?
  - id: statusPDFExport
    intent: Check a PDF export job's status
    question: Has my PDF export finished?
  - id: downloadPDFExport
    intent: Download a finished PDF export
    question: How do I download the PDF once my export job is done?
  phrasing_ops: 6
  slug: dow-jones-pdf-export-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The Process API from Dow Jones — 1 operation(s) for process.
  name: Dow Jones Process API
  phrasing_intents:
  - id: GetProcesses
    intent: List third-party processes
    question: Which third-party processes are configured in RiskCenter?
  phrasing_ops: 1
  slug: dow-jones-process-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations to retrieve R&C Profiles
  name: Dow Jones Profiles API
  phrasing_intents:
  - id: getProfiles
    intent: Get a risk profile
    question: How do I look up a company's risk profile by its ID?
  - id: getProfileNotes
    intent: Get notes on a risk profile
    question: Where are the notes attached to a company's risk profile?
  - id: retrieveAllProfilesOnACustomSourceUsingGET
    intent: List profiles on a custom source
    question: Which profiles are stored on a custom source?
  - id: insertProfileUsingPOST
    intent: Add profiles to a custom source
    question: How do I add new profiles to a custom source?
  - id: retrieveProfileUsingGET
    intent: Get a profile on a custom source
    question: How do I read one profile from a custom source?
  - id: updateProfileUsingPUT
    intent: Update a profile on a custom source
    question: How do I change an existing profile on a custom source?
  - id: removeProfileUsingDELETE
    intent: Remove a profile from a custom source
    question: How do I delete a profile from a custom source?
  phrasing_ops: 7
  slug: dow-jones-profiles-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Revisions API from Dow Jones — 1 operation(s) for revisions.
  name: Dow Jones Revisions API
  phrasing_intents:
  - id: getProfileRevisionsFromProfile
    intent: List a profile's revision history
    question: What changes have been made to a company profile over time?
  phrasing_ops: 1
  slug: dow-jones-revisions-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: APIs for screening and monitoring third parties against Dow Jones Risk & Compliance data.
  name: Dow Jones Risk and Compliance Screening and Monitoring API
  phrasing_intents:
  - id: getAssociationsUsingGET
    intent: List all risk entity associations
    question: Which risk entity associations does my account have?
  - id: postAssociationUsingPOST
    intent: Create a risk entity association
    question: How do I create a new association between a person and an entity?
  - id: getAssociationUsingGET
    intent: Get a risk entity association
    question: What details are stored on one risk entity association?
  - id: deleteAssociationUsingDELETE
    intent: Remove a risk entity association
    question: How do I delete an association I no longer need?
  - id: patchAssociationUsingPATCH
    intent: Update a risk entity association
    question: Can I correct a mistake in an existing association?
  - id: getAllCasesUsingGET
    intent: List screening cases
    question: How do I see every screening case on my account?
  - id: postCaseUsingPOST
    intent: Create a risk entity screening case
    question: How do I open a new screening case for a person or entity?
  - id: saveCaseUsingPOST
    intent: Create a case with all associations
    question: Can I create a case and add every association to it in one request?
  phrasing_ops: 25
  slug: dow-jones-risk-and-compliance-screening-and-monitoring-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Risk and Compliance search API from Dow Jones — 1 operation(s) for risk and compliance search.
  name: Dow Jones Risk and Compliance search API
  phrasing_intents:
  - id: searchRandC
    intent: Screen entities for risk and compliance
    question: Can I screen a company or person against sanctions and PEP lists?
  phrasing_ops: 1
  slug: dow-jones-risk-and-compliance-search-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Risk and Compliance - Taxonomy API from Dow Jones — 1 operation(s) for risk and compliance - taxonomy.
  name: Dow Jones Risk and Compliance - Taxonomy API
  phrasing_intents:
  - id: getLists
    intent: List taxonomy lists
    question: What taxonomy lists are available for adverse media and sanctions?
  phrasing_ops: 1
  slug: dow-jones-risk-and-compliance-taxonomy-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: API
  name: Dow Jones Risk Reports API
  phrasing_intents:
  - id: getBillingAccounts
    intent: List billing accounts and report types
    question: Which billing accounts can I request risk reports through?
  - id: getReportRequestComments
    intent: List comments on a report request
    question: What comments have been left on a particular report request?
  - id: createReportRequestComment
    intent: Add a comment to a report request
    question: How do I add a comment to a risk report request?
  - id: getCommentsbyId
    intent: Get one comment on a report request
    question: Can I fetch a single comment on a report request by its comment id?
  - id: getReportRequestDocuments
    intent: List documents attached to a report request
    question: What documents have been uploaded for a risk report request?
  - id: postReportrequestsByReportRequestIdDocuments
    intent: Upload a support document to a report request
    question: How do I upload a document to a report request?
  - id: getReportRequestDocumentById
    intent: Get one document on a report request
    question: Can I fetch a single document attached to a report request?
  - id: postEstimate
    intent: Get a price estimate for a report request
    question: How much will a risk report cost before I submit it?
  phrasing_ops: 19
  slug: dow-jones-risk-reports-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Search API allows clients to run ad-hoc, low-latency searches. Results from searches are not persisted in the system.
  name: Dow Jones Search API
  phrasing_intents:
  - id: searchStrategy
    intent: Look up entities by identifier
    question: How do I find the company records that match a given ticker or CUSIP?
  - id: searchProfile
    intent: Get a full entity profile
    question: How do I fetch the full record behind a profile ID from a search?
  phrasing_ops: 2
  slug: dow-jones-search-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyProperties API from Dow Jones — 3 operation(s) for thirdpartyproperties.
  name: Dow Jones Third Party Properties API
  phrasing_intents:
  - id: GetThirdPartyProperties
    intent: List a third party's properties
    question: What properties does a third-party vendor have?
  - id: PutThirdPartyProperties
    intent: Update one property of a third party
    question: How do I change one property on a third-party vendor?
  - id: PutBatchThirdPartyProperties
    intent: Update many properties of a third party
    question: Can I update several properties of a third-party vendor at once?
  phrasing_ops: 3
  slug: dow-jones-thirdpartyproperties-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyScreening API from Dow Jones — 2 operation(s) for thirdpartyscreening.
  name: Dow Jones Third Party Screening API
  phrasing_intents:
  - id: GetMonitoredEntities
    intent: List monitored entities for a third party
    question: Which entities are on a third party's monitoring list?
  - id: PostMonitoredEntities
    intent: Add an entity to a third party's monitoring list
    question: How do I start monitoring a new entity for a third party?
  - id: DeleteMonitoredEntities
    intent: Remove an entity from a third party's monitoring list
    question: How do I stop monitoring an entity for a third party?
  phrasing_ops: 3
  slug: dow-jones-thirdpartyscreening-api
- baseURL: https://api-thirdparty.riskcenter.dowjones.com
  baseurl_source: contract
  description: The ThirdPartyScreeningTypes API from Dow Jones — 2 operation(s) for thirdpartyscreeningtypes.
  name: Dow Jones Third Party Screening Types API
  phrasing_intents:
  - id: GetMonitoredEntitiesIdTypes
    intent: List monitored entity ID types
    question: Which ID types are monitored for third-party screening?
  - id: GetMonitoredEntitiesEntityTypes
    intent: List monitored entity types
    question: Which entity types are monitored for third-party screening?
  phrasing_ops: 2
  slug: dow-jones-thirdpartyscreeningtypes-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: Operations related to the transactions
  name: Dow Jones Transaction API
  phrasing_intents:
  - id: retrieveTransactionsUsingGET
    intent: Check the status of a transaction
    question: Has my transaction finished processing?
  phrasing_ops: 1
  slug: dow-jones-transaction-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The User API allows clients to import and manage user accounts in the system.
  name: Dow Jones User API
  phrasing_intents:
  - id: userSearch
    intent: Search user accounts
    question: How do I find a user by email or username?
  - id: userImport
    intent: Bulk import users into Labyrinth Screening
    question: How do I load many new users into Screening at once?
  - id: usersDelete
    intent: Delete a batch of users
    question: How do I remove several users from the system in one call?
  - id: usersSync
    intent: Replace all users with a new set
    question: Does a full user sync delete users I leave out of the payload?
  phrasing_ops: 4
  slug: dow-jones-user-api
- baseURL: https://api.dowjones.com
  baseurl_source: declared
  description: The Versions API from Dow Jones — 1 operation(s) for versions.
  name: Dow Jones Versions API
  phrasing_intents:
  - id: getVersionsFromProfile
    intent: List a profile's version history
    question: When were the versions of a company profile changed?
  phrasing_ops: 1
  slug: dow-jones-versions-api
- description: 'The original Factiva integration surface, in production since 2000 and still published: an XML/SOAP 1.1 web-service suite exposing Search, Retrieval, Taxonomy, Membership, Registration, Newsstand, Tra'
  name: Factiva Developer Kit (SOAP)
  slug: factiva-developer-kit
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Business Unit API from Dow Jones — 1 operation(s) for business unit.
  name: Dow Jones Business Unit API
  phrasing_intents:
  - id: GetBusinessUnits
    intent: List business units
    question: Which business units exist in RiskCenter?
  phrasing_ops: 1
  slug: dow-jones-business-unit-api
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Content Collections API from Dow Jones — 2 operation(s) for content collections.
  name: Dow Jones Content Collections API
  phrasing_intents:
  - id: GetContentCollectionByRef
    intent: Get the content of an entitled content collection
    question: How do I read the full content of a content collection I am entitled to?
  - id: GetCollectionIdList
    intent: List entitled content collection IDs
    question: Which content collection IDs am I entitled to?
  phrasing_ops: 2
  slug: dow-jones-content-collections-api
- baseURL: https://api.dowjones.com/alpha
  baseurl_source: declared
  description: The Third Party API from Dow Jones — 2 operation(s) for third party.
  name: Dow Jones Third Party API
  phrasing_intents:
  - id: PostThirdParty
    intent: Add a third-party vendor
    question: How do I add a new vendor to RiskCenter?
  - id: GetThirdParties
    intent: List third-party vendors
    question: Which third-party vendors are on file?
  - id: PatchThirdParty
    intent: Update a third-party vendor
    question: How do I change the risk level of an existing vendor?
  - id: DeleteThirdParty
    intent: Delete a third-party vendor
    question: How do I remove a vendor from RiskCenter?
  - id: GetThirdParty
    intent: Get a third-party vendor
    question: What risk level and status does a specific third party have?
  phrasing_ops: 5
  slug: dow-jones-third-party-api
artifact_total: 80
asyncapis:
- description: ''
  name: Dow Jones Riskcenter Third Party Webhooks
  slug: dow-jones-riskcenter-third-party-webhooks
collections:
- collection_type: open
  name: Advanced Screening and Monitoring API
  slug: open-dow-jones-advanced-screening-and-monitoring-api
- collection_type: open
  name: Calendar Live API
  slug: open-dow-jones-calendar-live-api
- collection_type: open
  name: API for Search realtime Content resource
  slug: open-dow-jones-company-news-radar-api
- collection_type: open
  name: Content API
  slug: open-dow-jones-content-api-swagger
- collection_type: open
  name: Risk & Compliance Risk Reports
  slug: open-dow-jones-due-diligence-reports-api
- collection_type: open
  name: DJ Factiva Newsletters API
  slug: open-dow-jones-newsletters-api
- collection_type: open
  name: Content API Endpoint to Retrieve Article
  slug: open-dow-jones-newswires-content-api
- collection_type: open
  name: Dow Jones Newswires Real-time API
  slug: open-dow-jones-newswires-real-time-api
- collection_type: open
  name: Dow Jones Risk and Compliance Profile Version History API
  slug: open-dow-jones-profile-version-history-api
- collection_type: open
  name: Dow Jones R&C Profile API
  slug: open-dow-jones-risk-profiles-api
- collection_type: open
  name: Risk and Compliance APIs
  slug: open-dow-jones-risk-search-api
- collection_type: open
  name: Risk and Compliance Taxonomy API
  slug: open-dow-jones-risk-taxonomy-api
- collection_type: open
  name: RiskCenter Third Party Platform API 0.1
  slug: open-dow-jones-riskcenter-third-party-api-0-1
- collection_type: open
  name: RiskCenter Third Party Platform API 0.2
  slug: open-dow-jones-riskcenter-third-party-api-0-2
- collection_type: open
  name: Screening and Monitoring API
  slug: open-dow-jones-screening-and-monitoring-api
- collection_type: open
  name: Screening and Monitoring Private Lists API
  slug: open-dow-jones-screening-and-monitoring-private-lists-api
- collection_type: open
  name: Top Stories API
  slug: open-dow-jones-top-stories-api
common:
- group: other
  href: https://artifacts.apis.io/dow-jones/capabilities/dow-jones-capability-edges.yml
  title: Dow Jones Business Capability Map
  type: CapabilityMap
  url: capabilities/dow-jones-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-screening-and-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-screening-and-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-screening-and-monitoring-private-lists-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-screening-and-monitoring-private-lists-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-advanced-screening-and-monitoring-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-advanced-screening-and-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-profiles-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-profiles-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-risk-taxonomy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-risk-taxonomy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-profile-version-history-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-profile-version-history-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-due-diligence-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-due-diligence-reports-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-riskcenter-third-party-api-0-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-riskcenter-third-party-api-0-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newswires-real-time-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newswires-real-time-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-top-stories-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-top-stories-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-calendar-live-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-calendar-live-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newswires-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newswires-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-newsletters-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-newsletters-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dow-jones/overlays/dow-jones-company-news-radar-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dow-jones-company-news-radar-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dowjones.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dowjones.com/documents
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dowjones.com/documents/site-docs-getting_started-api_essentials
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dowjones.com/documents/site-docs-getting_started
- group: operate
  title: ''
  type: Support
  url: https://developer.dowjones.com/support
- group: start
  title: ''
  type: SignUp
  url: https://developer.dowjones.com/request-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dowjones.com/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dowjones.com/privacy-notice/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-factiva-products
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-r-c-products
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dj-cse/workspace/devportal-newswires-products
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dowjones
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dow-jones
- group: other
  title: ''
  type: XProfile
  url: https://x.com/dowjones
- group: company
  title: ''
  type: Website
  url: https://www.dowjones.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dowjones.com/press-room/feed/
- group: auth
  href: https://artifacts.apis.io/dow-jones/authentication/dow-jones-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dow-jones-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/scopes/dow-jones-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dow-jones-scopes.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/agentic-access/dow-jones-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dow-jones-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dow-jones-domain-security.yml
- group: build
  href: https://artifacts.apis.io/dow-jones/packages/dow-jones-packages.yml
  title: ''
  type: Packages
  url: packages/dow-jones-packages.yml
- group: build
  href: https://artifacts.apis.io/dow-jones/packages/dow-jones-packages.yml
  title: ''
  type: SDKs
  url: packages/dow-jones-packages.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/well-known/dow-jones-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dow-jones-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/mcp/dow-jones-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dow-jones-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/llms/dow-jones-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dow-jones-llms.txt
- group: design
  href: https://artifacts.apis.io/dow-jones/conformance/dow-jones-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dow-jones-conformance.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/errors/dow-jones-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dow-jones-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/lifecycle/dow-jones-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dow-jones-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.dowjones.com/documents/site-docs-getting_started-deprecation_and_sunset_policies
- group: operate
  href: https://artifacts.apis.io/dow-jones/changelog/dow-jones-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dow-jones-changelog.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/conventions/dow-jones-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dow-jones-conventions.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/data-model/dow-jones-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dow-jones-data-model.yml
- group: design
  href: https://artifacts.apis.io/dow-jones/asyncapi/dow-jones-riskcenter-third-party-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dow-jones-riskcenter-third-party-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dow-jones/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dow-jones/rate-limits/dow-jones-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dow-jones-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dow-jones/plans/dow-jones-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dow-jones-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dow-jones-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dow-jones-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dow-jones-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dow-jones/security/dow-jones-trust-center.yml
  title: ''
  type: Compliance
  url: security/dow-jones-trust-center.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/privacy/dow-jones-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dow-jones-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dow-jones/compliance/dow-jones-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dow-jones-compliance.yml
created: '2026-05-05'
description: Dow Jones is a financial news and information company, publisher of The Wall Street Journal, Barron's, MarketWatch, and Dow Jones Newswires, and operator of the Factiva news archive and the Risk & Compliance data business. Its Developer Platform (developer.dowjones.com) publishes REST APIs for entity screening and monitoring, third-party risk, due-diligence reports, risk profile search, and news content (Newswires real-time search, top stories, calendars, newsletters), secured by the Dow Jones Identity Service (OAuth 2.0 / OIDC) or Factiva user keys.
finops:
- has_sources: true
  method: derived
  name: Dow Jones Finops
  primary_unit: ''
  service_category: ''
  slug: dow-jones-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dow-jones.png
layout: provider
modified: '2026-08-13'
name: Dow Jones
nav: Providers
network: true
overview: 'Dow Jones publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Alert API, Alert Export API, Articles API, and 46 more. Tagged areas include Finance, Market Data, News, Publishing, and Risk and Compliance.


  The Dow Jones catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dow Jones'' developer surface includes documentation, API reference, getting-started guide, support, signup flow, engineering blog, authentication, and 52 more developer resources.'
plans:
- name: Dow Jones Plans Pricing
  plan_count: 0
  slug: dow-jones-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Dow Jones Rate Limits
  slug: dow-jones-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Dow Jones API Rules
  rule_count: 50
  severity_counts:
    error: 31
    hint: 0
    info: 5
    warn: 14
  slug: dow-jones-rules
scopes:
- name: Dow Jones Scopes
  scope_count: 7
  slug: dow-jones-scopes
  summary_line: 7 scopes · authorizationCode/implicit/password/jwt-bearer/refresh_token
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 20.6
      score: 44.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 58.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.14
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.9
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 67.4
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 44.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/dow-jones/dow-jones-2026-06-20T180210.png
security:
- kind: authentication
  name: Dow Jones Authentication
  slug: dow-jones-authentication
  summary_line: oauth2/http bearer/apiKey · 5 schemes
- kind: domain-security
  name: Dow Jones Domain Security
  slug: dow-jones-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dow Jones Vulnerability Disclosure
  slug: dow-jones-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Dow Jones Trust Center
  slug: dow-jones-trust-center
  summary_line: ISO/IEC 27001, ISAE 3000 (Revised) — Sanctions Assurance
skill_count: 3
skills:
- name: Onboard and monitor a third party in RiskCenter
  slug: dow-jones-onboard-third-party
  url: https://artifacts.apis.io/dow-jones/skills/dow-jones-onboard-third-party.md
- name: Screen entities against Dow Jones Risk & Compliance data
  slug: dow-jones-screen-entities
  url: https://artifacts.apis.io/dow-jones/skills/dow-jones-screen-entities.md
- name: Search Risk & Compliance profiles and retrieve details
  slug: dow-jones-search-risk-profiles
  url: https://artifacts.apis.io/dow-jones/skills/dow-jones-search-risk-profiles.md
slug: dow-jones
tags:
- Finance
- Market Data
- News
- Publishing
- Risk and Compliance
- Screening
- Due Diligence
- Media Monitoring
website: https://www.dowjones.com/
---
