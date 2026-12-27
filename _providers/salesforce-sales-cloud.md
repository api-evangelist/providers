---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Salesforce Sales Cloud Agentic Access
  operation_count: 101
  slug: salesforce-sales-cloud-agentic-access
  summary_line: 101 operations · 36 acting
api_count: 8
apis:
- description: Comprehensive SOAP-based API for enterprise integrations with full CRUD operations on Salesforce objects. Uses WSDL files to define parameters for accessing data through the API.
  name: Salesforce SOAP API
  slug: salesforce-soap-api
- description: API for retrieving, deploying, creating, updating, or deleting customization information such as custom object definitions and page layouts. Essential for managing org configuration and deployment wor
  name: Metadata API
  slug: metadata-api
- description: Push notification API using Bayeux protocol to receive near real-time updates when data changes in Salesforce. Enables event-driven integrations without polling.
  name: Streaming API
  slug: streaming-api
- description: gRPC-based API for publishing and subscribing to platform events, change data capture events, and real-time event monitoring events. Uses Apache Avro format for efficient binary event message delivery
  name: Salesforce Pub/Sub API
  slug: salesforce-pubsub-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Change event metadata and schema operations
  name: Salesforce Sales Cloud Change Events API
  phrasing_intents:
  - id: describeChangeEvent
    intent: Describe a change event object
    question: What fields does a change event object have?
  - id: describeChangeEventFull
    intent: Get full change event metadata
    question: Which fields changed in a record update?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-change-events-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Community (Experience Cloud) operations
  name: Salesforce Sales Cloud Communities API
  phrasing_intents:
  - id: listCommunities
    intent: List Experience Cloud communities
    question: Which Experience Cloud sites can my app access?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-communities-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Apex code completions
  name: Salesforce Sales Cloud Completions API
  phrasing_intents:
  - id: getApexCompletions
    intent: Get Apex system type completions
    question: What system type information can I get for Apex code completions?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-completions-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Custom Apex REST endpoints defined by @RestResource annotated classes
  name: Salesforce Sales Cloud Custom Endpoints API
  phrasing_intents:
  - id: getApexRestResource
    intent: Read a custom Apex REST resource
    question: How do I fetch a custom REST resource I built on Salesforce?
  - id: postApexRestResource
    intent: Create a custom Apex REST resource
    question: How do I create a new record through a custom REST endpoint?
  - id: patchApexRestResource
    intent: Partially update a custom Apex REST resource
    question: How do I partially update a custom REST resource without resending everything?
  - id: putApexRestResource
    intent: Replace a custom Apex REST resource
    question: How do I fully replace a custom REST resource with a PUT?
  - id: deleteApexRestResource
    intent: Delete a custom Apex REST resource
    question: How do I delete a record exposed by a custom REST endpoint?
  phrasing_ops: 5
  slug: salesforce-sales-cloud-custom-endpoints-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations for listing, describing, and refreshing dashboards
  name: Salesforce Sales Cloud Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List recently used dashboards
    question: Which dashboards have I used recently?
  - id: getDashboard
    intent: Get a dashboard's metadata and cached results
    question: Can I see the cached results and component data for a dashboard?
  - id: refreshDashboard
    intent: Refresh a dashboard's components
    question: How do I force a dashboard to re-run its component reports?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: Can I delete a dashboard I no longer need?
  - id: getDashboardStatus
    intent: Check a dashboard's refresh status
    question: When did a dashboard last refresh, and did its components succeed?
  phrasing_ops: 5
  slug: salesforce-sales-cloud-dashboards-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Retrieve event schema definitions
  name: Salesforce Sales Cloud Event Schema API
  phrasing_intents:
  - id: getChangeEventSchema
    intent: Get the Avro schema for a change event
    question: What does the Avro schema look like for the AccountChangeEvent?
  - id: getEventSchemaById
    intent: Look up an event schema by ID
    question: How do I resolve the schema ID from a change event message at runtime?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-event-schema-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Execute anonymous Apex code
  name: Salesforce Sales Cloud Execute Anonymous API
  phrasing_intents:
  - id: executeAnonymousApex
    intent: Run anonymous Apex code
    question: How do I run a few lines of Apex code without saving it as a class?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-execute-anonymous-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Individual feed item operations
  name: Salesforce Sales Cloud Feed Items API
  phrasing_intents:
  - id: postFeedElement
    intent: Post on a user, group or record feed
    question: How do I post a text update on a contact's Chatter feed?
  - id: getFeedElement
    intent: Get a feed post
    question: Who posted a given Chatter update and when?
  - id: deleteFeedElement
    intent: Delete a Chatter feed element
    question: Can I delete a post I made on Chatter?
  - id: getFeedElementComments
    intent: List comments on a feed post
    question: What comments have been left on a Chatter post?
  - id: postComment
    intent: Comment on a feed post
    question: How do I reply to a post on a user's feed?
  phrasing_ops: 5
  slug: salesforce-sales-cloud-feed-items-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Chatter feed operations
  name: Salesforce Sales Cloud Feeds API
  phrasing_intents:
  - id: getNewsFeed
    intent: Get the current user's news feed
    question: What is on my Chatter news feed right now?
  - id: getRecordFeed
    intent: Get the feed for a record
    question: How do I see the posts and comments on a specific account or opportunity?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-feeds-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: File sharing and management
  name: Salesforce Sales Cloud Files API
  phrasing_intents:
  - id: getMyFiles
    intent: List files owned by the current user
    question: Which files have I uploaded to Salesforce?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-files-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Chatter group operations
  name: Salesforce Sales Cloud Groups API
  phrasing_intents:
  - id: listGroups
    intent: List Chatter groups
    question: Which Chatter groups can I see?
  - id: getGroup
    intent: Get a Chatter group
    question: How many members does a Chatter group have?
  - id: getGroupMembers
    intent: List members of a Chatter group
    question: Who belongs to a particular Chatter group?
  phrasing_ops: 3
  slug: salesforce-sales-cloud-groups-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Upload CSV data to ingest jobs and retrieve results
  name: Salesforce Sales Cloud Ingest Data API
  phrasing_intents:
  - id: uploadIngestJobData
    intent: Upload CSV data for a bulk ingest job
    question: How do I load a CSV of accounts into Salesforce in bulk?
  - id: getIngestJobSuccessfulResults
    intent: Download successful records from a bulk job
    question: Which records were successfully processed in my bulk job?
  - id: getIngestJobFailedResults
    intent: Download failed records from a bulk job
    question: Why did some records fail in my bulk job?
  - id: getIngestJobUnprocessedRecords
    intent: Download records not processed by a bulk job
    question: Which records were skipped because the bulk job was aborted?
  phrasing_ops: 4
  slug: salesforce-sales-cloud-ingest-data-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Create and manage bulk ingest jobs for insert, update, upsert, and delete operations
  name: Salesforce Sales Cloud Ingest Jobs API
  phrasing_intents:
  - id: listIngestJobs
    intent: List bulk ingest jobs
    question: Which bulk ingest jobs are still running in my org?
  - id: createIngestJob
    intent: Create a bulk ingest job
    question: How do I bulk load data into Accounts or Contacts?
  - id: getIngestJobInfo
    intent: Get an ingest job's status
    question: Has my bulk ingest job finished processing?
  - id: updateIngestJobState
    intent: Close or abort an ingest job
    question: How do I start processing the data I uploaded to an ingest job?
  - id: deleteIngestJob
    intent: Delete a finished ingest job
    question: Can I delete an ingest job that's already complete?
  phrasing_ops: 5
  slug: salesforce-sales-cloud-ingest-jobs-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Page layout metadata
  name: Salesforce Sales Cloud Layouts API
  phrasing_intents:
  - id: getRecordLayout
    intent: Get the layout metadata for an sObject
    question: How is the layout of an object like Account or Contact arranged on the page?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-layouts-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Org limits and usage information
  name: Salesforce Sales Cloud Limits API
  phrasing_intents:
  - id: getOrgLimits
    intent: Check my org's usage limits
    question: How close am I to my org's API limits?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-limits-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: List view metadata and records
  name: Salesforce Sales Cloud List Views API
  phrasing_intents:
  - id: getListViewRecords
    intent: Get records from a list view
    question: How do I fetch the records shown in a list view?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-list-views-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Lookup field search
  name: Salesforce Sales Cloud Lookups API
  phrasing_intents:
  - id: lookupFieldSearch
    intent: Search records for a lookup field
    question: How do I find account records to populate a lookup field?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-lookups-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Object and field metadata for UI rendering
  name: Salesforce Sales Cloud Object Info API
  phrasing_intents:
  - id: getObjectInfo
    intent: Get metadata for an sObject for UI rendering
    question: What fields, record types and child relationships does an object have for my form?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-object-info-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Picklist field values with record type awareness
  name: Salesforce Sales Cloud Picklist Values API
  phrasing_intents:
  - id: getPicklistValues
    intent: Get all picklist values for an object
    question: What values can I pick from on an object's fields?
  - id: getPicklistValuesByField
    intent: Get picklist values for one field
    question: What values are valid for a single picklist field?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-picklist-values-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Process approval operations
  name: Salesforce Sales Cloud Process Approvals API
  phrasing_intents:
  - id: getProcessApprovals
    intent: List pending process approvals
    question: Which approval requests are waiting on a decision?
  - id: submitProcessApproval
    intent: Submit a record for approval or approve/reject requests
    question: How do I submit an opportunity for approval?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-process-approvals-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: SOQL query execution
  name: Salesforce Sales Cloud Query API
  phrasing_intents:
  - id: executeSOQLQuery
    intent: Run a SOQL query on accounts, contacts and leads
    question: How do I find all accounts with a certain industry?
  - id: executeSOQLQueryAll
    intent: Query deleted and archived records
    question: Can I search the Recycle Bin for deleted accounts?
  - id: getNextQueryResults
    intent: Get the next batch of query results
    question: How do I page through a large SOQL result set?
  phrasing_ops: 3
  slug: salesforce-sales-cloud-query-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Create and manage bulk query jobs for extracting large data sets
  name: Salesforce Sales Cloud Query Jobs API
  phrasing_intents:
  - id: listQueryJobs
    intent: List all query jobs
    question: Which data export jobs have run in my org, including the failed ones?
  - id: createQueryJob
    intent: Start a large data export
    question: How do I export millions of records with a SOQL query?
  - id: getQueryJobInfo
    intent: Get a query job's status and progress
    question: Has my large data export finished, and how many records were processed?
  - id: abortQueryJob
    intent: Abort a running query job
    question: How do I stop a large data export that's still running?
  - id: deleteQueryJob
    intent: Delete a finished query job
    question: Can I clean up a query job that's already completed?
  phrasing_ops: 5
  slug: salesforce-sales-cloud-query-jobs-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Retrieve results from completed query jobs
  name: Salesforce Sales Cloud Query Results API
  phrasing_intents:
  - id: getQueryJobResults
    intent: Get the results of a bulk query job
    question: How do I download the results of a bulk query I ran?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-query-results-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Recently viewed items
  name: Salesforce Sales Cloud Recently Viewed API
  phrasing_intents:
  - id: getRecentlyViewedItems
    intent: List recently viewed items
    question: What have I looked at most recently across accounts, contacts and opportunities?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-recently-viewed-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Complete record page data including layout and metadata
  name: Salesforce Sales Cloud Record UI API
  phrasing_intents:
  - id: getRecordUI
    intent: Get record UI data for rendering
    question: How do I get record data and layout for a detail page in one call?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-record-ui-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Record CRUD operations with UI metadata
  name: Salesforce Sales Cloud Records API
  phrasing_intents:
  - id: getRecord
    intent: Get a record with its UI metadata
    question: How do I fetch a record along with the fields and layout it would show in Lightning?
  - id: updateRecord
    intent: Update a record
    question: How do I change a few fields on a record and get the updated layout back?
  - id: deleteRecord
    intent: Delete a record
    question: How do I delete a record through the API?
  - id: createRecord
    intent: Create a record
    question: How do I create a new record and get its new ID back?
  phrasing_ops: 4
  slug: salesforce-sales-cloud-records-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Asynchronous report execution and results retrieval
  name: Salesforce Sales Cloud Report Instances API
  phrasing_intents:
  - id: listReportInstances
    intent: List a report's async run instances
    question: Which asynchronous runs of a report have been completed?
  - id: executeReportAsync
    intent: Run a report asynchronously
    question: How do I run a report without waiting for the results?
  - id: getReportInstanceResults
    intent: Get a report's async run results
    question: Where do I fetch the results of an async report run?
  phrasing_ops: 3
  slug: salesforce-sales-cloud-report-instances-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Report type metadata and discovery
  name: Salesforce Sales Cloud Report Types API
  phrasing_intents:
  - id: listReportTypes
    intent: List report types available in the org
    question: Which report types can I run in my org?
  - id: describeReportType
    intent: Describe a report type's fields and filters
    question: What fields can I filter on in a given report type?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-report-types-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations for listing, describing, and running reports
  name: Salesforce Sales Cloud Reports API
  phrasing_intents:
  - id: listReports
    intent: List recently used reports
    question: Which reports have I used most recently?
  - id: getReport
    intent: Get a report's metadata
    question: What report type and format does a saved report use?
  - id: updateReport
    intent: Update a report's filters and groupings
    question: Can I change the filters on a saved report?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report I no longer need?
  - id: describeReport
    intent: Describe a report's structure
    question: What grouping and summary fields does a report have?
  - id: executeReportSync
    intent: Run a report and return results
    question: How do I get the actual rows of a report right now?
  phrasing_ops: 6
  slug: salesforce-sales-cloud-reports-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Available REST resources for a given API version
  name: Salesforce Sales Cloud Resources API
  phrasing_intents:
  - id: listAvailableResources
    intent: List the REST resources of the API version
    question: Which REST resources does the current API version expose?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-resources-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Execute Apex tests
  name: Salesforce Sales Cloud Run Tests API
  phrasing_intents:
  - id: runTestsAsync
    intent: Run Apex tests asynchronously
    question: How do I kick off a long-running Apex test run and check results later?
  - id: runTestsSync
    intent: Run Apex tests synchronously
    question: Can I run a few Apex tests and get the results right away?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-run-tests-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: SOSL search execution
  name: Salesforce Sales Cloud Search API
  phrasing_intents:
  - id: executeSOSLSearch
    intent: Search across multiple objects with SOSL
    question: How do I search across accounts, contacts and leads in one SOSL query?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-search-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations on Salesforce standard and custom objects
  name: Salesforce Sales Cloud SObject API
  phrasing_intents:
  - id: listSObjects
    intent: List the objects available in the org
    question: Which objects can I query in my Salesforce org?
  - id: getSObjectBasicInfo
    intent: Describe an sObject's metadata
    question: What are the default field values and child relationships of an object?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-sobject-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Bulk CRUD on collections of same-type records
  name: Salesforce Sales Cloud SObject Collections API
  phrasing_intents:
  - id: createSObjectCollection
    intent: Create many records of the same type
    question: How do I insert up to 200 accounts or leads in one request?
  - id: updateSObjectCollection
    intent: Update many records in one request
    question: How do I update up to 200 records in a single request?
  - id: deleteSObjectCollection
    intent: Delete many records by ID
    question: How do I delete up to 200 records in one call?
  phrasing_ops: 3
  slug: salesforce-sales-cloud-sobject-collections-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Metadata description of sObjects
  name: Salesforce Sales Cloud SObject Describe API
  phrasing_intents:
  - id: describeSObject
    intent: Describe an sObject's metadata
    question: What fields, relationships and record types does the Account object have?
  - id: getSObjectLayouts
    intent: List page layouts for an sObject
    question: Which page layouts exist for the Contact object?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-sobject-describe-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CRUD operations on individual sObject records
  name: Salesforce Sales Cloud SObject Rows API
  phrasing_intents:
  - id: createSObjectRecord
    intent: Create a record on an sObject
    question: How do I create a new Account or Contact record?
  - id: getSObjectRecord
    intent: Get an sObject record by ID
    question: How do I fetch a single Account or Contact record by its ID?
  - id: updateSObjectRecord
    intent: Update an sObject record
    question: How do I change existing values on an Account or Contact record?
  - id: deleteSObjectRecord
    intent: Delete an sObject record
    question: How do I delete a single Account or Contact record?
  - id: getSObjectRecordByExternalId
    intent: Look up an sObject record by external ID
    question: How do I find an Account record using an external ID field?
  - id: upsertSObjectRecordByExternalId
    intent: Upsert an sObject record by external ID
    question: How do I create a record or update it if the external ID already exists?
  phrasing_ops: 6
  slug: salesforce-sales-cloud-sobject-rows-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Tab metadata
  name: Salesforce Sales Cloud Tabs API
  phrasing_intents:
  - id: getTabs
    intent: List tabs available to the user
    question: Which tabs are available to me in the app?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-tabs-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Theme information
  name: Salesforce Sales Cloud Themes API
  phrasing_intents:
  - id: getTheme
    intent: Get the org's theme and branding
    question: What colors and icons are used for standard and custom objects in my org?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-themes-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Execute SOQL queries against Tooling API objects
  name: Salesforce Sales Cloud Tooling Query API
  phrasing_intents:
  - id: executeToolingQuery
    intent: Run a Tooling API SOQL query
    question: How do I query Apex classes and triggers through the Tooling API?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-tooling-query-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Metadata about Tooling API sObjects
  name: Salesforce Sales Cloud Tooling SObject Describe API
  phrasing_intents:
  - id: describeToolingSObject
    intent: Describe a Tooling API sObject
    question: What fields and relationships does the ApexTrigger Tooling object have?
  phrasing_ops: 1
  slug: salesforce-sales-cloud-tooling-sobject-describe-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: CRUD operations on Tooling API sObjects
  name: Salesforce Sales Cloud Tooling SObjects API
  phrasing_intents:
  - id: listToolingSObjects
    intent: List Tooling API sObjects
    question: Which sObjects can I create or query with the Tooling API?
  - id: getToolingSObjectBasicInfo
    intent: Get basic info for a Tooling sObject
    question: What default field values and recent records does a Tooling sObject have?
  - id: createToolingSObjectRecord
    intent: Create a Tooling API record
    question: Can I create a new Apex class record through the Tooling API?
  - id: getToolingSObjectRecord
    intent: Get a Tooling API record
    question: How do I read the source code of an Apex class record?
  - id: updateToolingSObjectRecord
    intent: Update a Tooling API record
    question: Can I update an existing Apex class record and recompile it?
  - id: deleteToolingSObjectRecord
    intent: Delete a Tooling API record
    question: Can I delete an Apex class record through the Tooling API?
  phrasing_ops: 6
  slug: salesforce-sales-cloud-tooling-sobjects-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: User profile and photo operations
  name: Salesforce Sales Cloud Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user's Chatter profile
    question: What is my own Chatter profile and activity?
  - id: getUser
    intent: Get another user's Chatter profile
    question: How do I look up a colleague's Chatter profile?
  phrasing_ops: 2
  slug: salesforce-sales-cloud-users-api
arazzos:
- description: Resolve an Account by name, then pull its related Contacts and open Opportunities.
  name: Salesforce Sales Cloud Account 360 Enrichment
  slug: salesforce-sales-cloud-account-360-enrichment-workflow
- description: Create an Account and its child Contacts in one tree call, then read the Account back.
  name: Salesforce Sales Cloud Account Tree With Contacts
  slug: salesforce-sales-cloud-account-tree-with-contacts-workflow
- description: Create a batch of Accounts in one collection call, then verify the count with SOQL.
  name: Salesforce Sales Cloud Bulk Import Accounts
  slug: salesforce-sales-cloud-bulk-import-accounts-workflow
- description: Move an Opportunity to Closed Won, then read it back and log a follow-up Task.
  name: Salesforce Sales Cloud Close Opportunity Won
  slug: salesforce-sales-cloud-close-opportunity-won-workflow
- description: Capture a Lead, then realize the conversion by creating Account, Contact, and Opportunity records.
  name: Salesforce Sales Cloud Create And Convert Lead
  slug: salesforce-sales-cloud-create-and-convert-lead-workflow
- description: Create a Contact, then read it back by id to confirm the persisted field values.
  name: Salesforce Sales Cloud Create Then Retrieve Contact
  slug: salesforce-sales-cloud-create-then-retrieve-contact-workflow
- description: Find an unconverted Lead by email via SOQL, then delete the matched record.
  name: Salesforce Sales Cloud Delete Stale Lead
  slug: salesforce-sales-cloud-delete-stale-lead-workflow
- description: Describe an sObject to confirm it is creatable, then create a record of that type.
  name: Salesforce Sales Cloud Describe Then Create Record
  slug: salesforce-sales-cloud-describe-then-create-record-workflow
- description: Find an Account by SOQL, then create a follow-up Task linked to it.
  name: Salesforce Sales Cloud Log Task On Account
  slug: salesforce-sales-cloud-log-task-on-account-workflow
- description: Create an Account, attach a primary Contact, then open an Opportunity against it.
  name: Salesforce Sales Cloud New Customer Onboarding
  slug: salesforce-sales-cloud-new-customer-onboarding-workflow
- description: Open an Opportunity, then attach a Contact to it as an OpportunityContactRole.
  name: Salesforce Sales Cloud Opportunity With Contact Role
  slug: salesforce-sales-cloud-opportunity-with-contact-role-workflow
- description: Run a large SOQL query, then page to the next batch when the first is not complete.
  name: Salesforce Sales Cloud Paginated SOQL Export
  slug: salesforce-sales-cloud-paginated-soql-export-workflow
- description: Find an Account with a SOQL query, then patch the matched record's fields.
  name: Salesforce Sales Cloud Query Then Update Account
  slug: salesforce-sales-cloud-query-then-update-account-workflow
- description: Look up a Contact and a target Account by SOQL, then move the Contact under that Account.
  name: Salesforce Sales Cloud Reparent Contact To Account
  slug: salesforce-sales-cloud-reparent-contact-to-account-workflow
- description: Find a Contact by email, then create a calendar Event linked to that Contact.
  name: Salesforce Sales Cloud Schedule Event With Contact
  slug: salesforce-sales-cloud-schedule-event-with-contact-workflow
- description: Run a SOSL search across objects, then fetch the full record for the top hit.
  name: Salesforce Sales Cloud Search Then Retrieve Record
  slug: salesforce-sales-cloud-search-then-retrieve-record-workflow
- description: Create an Opportunity, then submit that record into its approval process.
  name: Salesforce Sales Cloud Submit Opportunity For Approval
  slug: salesforce-sales-cloud-submit-opportunity-for-approval-workflow
- description: Upsert an Account on an external ID field, then attach a Contact to it.
  name: Salesforce Sales Cloud Upsert Account By External ID
  slug: salesforce-sales-cloud-upsert-account-by-external-id-workflow
artifact_total: 232
collections:
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Analytics REST API
  slug: postman-salesforce-sales-cloud-analytics-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Apex REST API
  slug: postman-salesforce-sales-cloud-apex-rest-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Bulk API 2.0
  slug: postman-salesforce-sales-cloud-bulk-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Change Data Capture API
  slug: postman-salesforce-sales-cloud-change-data-capture-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Composite API
  slug: postman-salesforce-sales-cloud-composite-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Connect REST API
  slug: postman-salesforce-sales-cloud-connect-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce GraphQL API
  slug: postman-salesforce-sales-cloud-graphql-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Platform Events API
  slug: postman-salesforce-sales-cloud-platform-events-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce REST API
  slug: postman-salesforce-sales-cloud-rest-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce Tooling API
  slug: postman-salesforce-sales-cloud-tooling-api
- collection_type: postman
  name: Salesforce Sales Cloud Salesforce User Interface API
  slug: postman-salesforce-sales-cloud-ui-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST API
  slug: open-salesforce-sales-cloud-analytics-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Apex REST API
  slug: open-salesforce-sales-cloud-apex-rest-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Bulk API 2.0
  slug: open-salesforce-sales-cloud-bulk-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Change Data Capture API
  slug: open-salesforce-sales-cloud-change-data-capture-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events API
  slug: open-salesforce-sales-cloud-change-events-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Communities API
  slug: open-salesforce-sales-cloud-communities-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Completions API
  slug: open-salesforce-sales-cloud-completions-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Composite API
  slug: open-salesforce-sales-cloud-composite-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Composite Batch API
  slug: open-salesforce-sales-cloud-composite-batch-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Composite Graph API
  slug: open-salesforce-sales-cloud-composite-graph-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Connect REST API
  slug: open-salesforce-sales-cloud-connect-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Custom Endpoints API
  slug: open-salesforce-sales-cloud-custom-endpoints-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Dashboards API
  slug: open-salesforce-sales-cloud-dashboards-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Event Schema API
  slug: open-salesforce-sales-cloud-event-schema-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Execute Anonymous API
  slug: open-salesforce-sales-cloud-execute-anonymous-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Feed Items API
  slug: open-salesforce-sales-cloud-feed-items-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Feeds API
  slug: open-salesforce-sales-cloud-feeds-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Files API
  slug: open-salesforce-sales-cloud-files-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events GraphQL API
  slug: open-salesforce-sales-cloud-graphql-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Groups API
  slug: open-salesforce-sales-cloud-groups-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Ingest Data API
  slug: open-salesforce-sales-cloud-ingest-data-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Ingest Jobs API
  slug: open-salesforce-sales-cloud-ingest-jobs-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Layouts API
  slug: open-salesforce-sales-cloud-layouts-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Limits API
  slug: open-salesforce-sales-cloud-limits-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events List Views API
  slug: open-salesforce-sales-cloud-list-views-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Lookups API
  slug: open-salesforce-sales-cloud-lookups-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Object Info API
  slug: open-salesforce-sales-cloud-object-info-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Picklist Values API
  slug: open-salesforce-sales-cloud-picklist-values-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Platform Events API
  slug: open-salesforce-sales-cloud-platform-events-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Process Approvals API
  slug: open-salesforce-sales-cloud-process-approvals-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Query API
  slug: open-salesforce-sales-cloud-query-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Query Jobs API
  slug: open-salesforce-sales-cloud-query-jobs-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Query Results API
  slug: open-salesforce-sales-cloud-query-results-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Recently Viewed API
  slug: open-salesforce-sales-cloud-recently-viewed-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Record UI API
  slug: open-salesforce-sales-cloud-record-ui-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Records API
  slug: open-salesforce-sales-cloud-records-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Report Instances API
  slug: open-salesforce-sales-cloud-report-instances-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Report Types API
  slug: open-salesforce-sales-cloud-report-types-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Reports API
  slug: open-salesforce-sales-cloud-reports-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Resources API
  slug: open-salesforce-sales-cloud-resources-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce REST API
  slug: open-salesforce-sales-cloud-rest-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Run Tests API
  slug: open-salesforce-sales-cloud-run-tests-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Search API
  slug: open-salesforce-sales-cloud-search-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events SObject API
  slug: open-salesforce-sales-cloud-sobject-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events SObject Collections API
  slug: open-salesforce-sales-cloud-sobject-collections-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events SObject Describe API
  slug: open-salesforce-sales-cloud-sobject-describe-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events SObject Rows API
  slug: open-salesforce-sales-cloud-sobject-rows-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events SObject Tree API
  slug: open-salesforce-sales-cloud-sobject-tree-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Tabs API
  slug: open-salesforce-sales-cloud-tabs-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Themes API
  slug: open-salesforce-sales-cloud-themes-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Tooling API
  slug: open-salesforce-sales-cloud-tooling-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Tooling Query API
  slug: open-salesforce-sales-cloud-tooling-query-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Tooling SObject Describe API
  slug: open-salesforce-sales-cloud-tooling-sobject-describe-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Tooling SObjects API
  slug: open-salesforce-sales-cloud-tooling-sobjects-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce User Interface API
  slug: open-salesforce-sales-cloud-ui-api
- collection_type: open
  name: Salesforce Sales Cloud Salesforce Analytics REST Change Events Users API
  slug: open-salesforce-sales-cloud-users-api
common:
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/rules/salesforce-sales-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/salesforce-sales-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/rules/salesforce-sales-cloud-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/salesforce-sales-cloud-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-ld/salesforce-sales-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesforce-sales-cloud-context.jsonld
- group: agent
  href: https://artifacts.apis.io/salesforce-sales-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/data-model/salesforce-sales-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesforce-sales-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/salesforce-sales-cloud/cli/salesforce-sales-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/salesforce-sales-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/conventions/salesforce-sales-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/salesforce-sales-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/conventions/salesforce-sales-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesforce-sales-cloud-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.salesforce.com/s/articleView?id=000381744&type=1
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/lifecycle/salesforce-sales-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesforce-sales-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/errors/salesforce-sales-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesforce-sales-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/conformance/salesforce-sales-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesforce-sales-cloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/salesforce-sales-cloud/overlays/salesforce-sales-cloud-change-events-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salesforce-sales-cloud-change-events-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salesforce-sales-cloud/llms/salesforce-sales-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesforce-sales-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/salesforce-sales-cloud/mcp/salesforce-sales-cloud-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/salesforce-sales-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-sales-cloud/mcp/salesforce-sales-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesforce-sales-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-sales-cloud/well-known/salesforce-sales-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesforce-sales-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/salesforce-sales-cloud/hosts/salesforce-sales-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesforce-sales-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/salesforce-sales-cloud/integrations/salesforce-sales-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/salesforce-sales-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/salesforce-sales-cloud/vendors/salesforce-sales-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salesforce-sales-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/salesforce-sales-cloud/packages/salesforce-sales-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/salesforce-sales-cloud-packages.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-sales-cloud/plans/salesforce-sales-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-sales-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salesforce-sales-cloud/rate-limits/salesforce-sales-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesforce-sales-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-sales-cloud/finops/salesforce-sales-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/salesforce-sales-cloud-finops.yml
- group: other
  href: https://artifacts.apis.io/salesforce-sales-cloud/capabilities/salesforce-sales-cloud-capability-edges.yml
  title: Salesforce Sales Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/salesforce-sales-cloud-capability-edges.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/salesforce-sales-cloud/agentic-access/salesforce-sales-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-sales-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-sales-cloud/security/salesforce-sales-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-sales-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-sales-cloud/authentication/salesforce-sales-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-sales-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-sales-cloud/scopes/salesforce-sales-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-sales-cloud-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-sales-cloud/overview
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-account-360-enrichment-workflow.yml
  title: Salesforce Sales Cloud Account 360 Enrichment
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-account-360-enrichment-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-account-tree-with-contacts-workflow.yml
  title: Salesforce Sales Cloud Account Tree With Contacts
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-account-tree-with-contacts-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-bulk-import-accounts-workflow.yml
  title: Salesforce Sales Cloud Bulk Import Accounts
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-bulk-import-accounts-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-close-opportunity-won-workflow.yml
  title: Salesforce Sales Cloud Close Opportunity Won
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-close-opportunity-won-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-create-and-convert-lead-workflow.yml
  title: Salesforce Sales Cloud Create And Convert Lead
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-create-and-convert-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-create-then-retrieve-contact-workflow.yml
  title: Salesforce Sales Cloud Create Then Retrieve Contact
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-create-then-retrieve-contact-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-delete-stale-lead-workflow.yml
  title: Salesforce Sales Cloud Delete Stale Lead
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-delete-stale-lead-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-describe-then-create-record-workflow.yml
  title: Salesforce Sales Cloud Describe Then Create Record
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-describe-then-create-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-log-task-on-account-workflow.yml
  title: Salesforce Sales Cloud Log Task On Account
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-log-task-on-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-new-customer-onboarding-workflow.yml
  title: Salesforce Sales Cloud New Customer Onboarding
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-new-customer-onboarding-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-opportunity-with-contact-role-workflow.yml
  title: Salesforce Sales Cloud Opportunity With Contact Role
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-opportunity-with-contact-role-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-paginated-soql-export-workflow.yml
  title: Salesforce Sales Cloud Paginated SOQL Export
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-paginated-soql-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-query-then-update-account-workflow.yml
  title: Salesforce Sales Cloud Query Then Update Account
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-query-then-update-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-reparent-contact-to-account-workflow.yml
  title: Salesforce Sales Cloud Reparent Contact To Account
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-reparent-contact-to-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-schedule-event-with-contact-workflow.yml
  title: Salesforce Sales Cloud Schedule Event With Contact
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-schedule-event-with-contact-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-search-then-retrieve-record-workflow.yml
  title: Salesforce Sales Cloud Search Then Retrieve Record
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-search-then-retrieve-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-submit-opportunity-for-approval-workflow.yml
  title: Salesforce Sales Cloud Submit Opportunity For Approval
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-submit-opportunity-for-approval-workflow.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/arazzo/salesforce-sales-cloud-upsert-account-by-external-id-workflow.yml
  title: Salesforce Sales Cloud Upsert Account By External ID
  type: Arazzo
  url: arazzo/salesforce-sales-cloud-upsert-account-by-external-id-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/salesforcesalescloud
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/quickstart.htm
- group: auth
  title: ''
  type: Authentication
  url: https://help.salesforce.com/s/articleView?id=sf.remoteaccess_authenticate.htm
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: operate
  title: ''
  type: Community
  url: https://trailhead.salesforce.com/en/trailblazercommunity
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/products/sales-cloud/
- group: start
  title: ''
  type: Login
  url: https://login.salesforce.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.salesforce.com/signup
- group: build
  title: ''
  type: SDKs
  url: https://developer.salesforce.com/tools/sdk
- group: start
  title: ''
  type: Console
  url: https://workbench.developerforce.com/
- group: learn
  title: ''
  type: Trailhead Learning
  url: https://trailhead.salesforce.com/en/content/learn/modules/api_basics
- group: other
  title: ''
  type: API Limits
  url: https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/salesforce_app_limits_platform_api.htm
- group: build
  title: ''
  type: API Library
  url: https://developer.salesforce.com/docs/apis
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/salesforce-developers/workspace/salesforce-developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/rest_rns.htm
- group: docs
  title: ''
  type: SOQL and SOSL Reference
  url: https://developer.salesforce.com/docs/atlas.en-us.soql_sosl.meta/soql_sosl/sforce_api_calls_soql_sosl_intro.htm
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-ld/salesforce-sales-cloud-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/salesforce-sales-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/rules/salesforce-sales-cloud-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-sales-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-sales-cloud/vocabulary/salesforce-sales-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-sales-cloud-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-account-schema.json
  title: Account Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-account-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-contact-schema.json
  title: Contact Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-contact-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-lead-schema.json
  title: Lead Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-lead-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-opportunity-schema.json
  title: Opportunity Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-opportunity-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-task-schema.json
  title: Task Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-task-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-case-schema.json
  title: Case Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-case-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-sales-cloud/json-schema/salesforce-sales-cloud-campaign-schema.json
  title: Campaign Schema
  type: JSONSchema
  url: json-schema/salesforce-sales-cloud-campaign-schema.json
- group: other
  href: https://artifacts.apis.io/salesforce-sales-cloud/privacy/salesforce-sales-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-sales-cloud-privacy-policy.yml
created: '2024-01-15'
description: Enterprise CRM platform providing sales automation, customer relationship management, and business intelligence capabilities through REST and SOAP APIs.
examples:
- key_count: 7
  name: Salesforce Sales Cloud Create Opportunity Example
  slug: salesforce-sales-cloud-create-opportunity-example
- key_count: 7
  name: Salesforce Sales Cloud Soql Query Example
  slug: salesforce-sales-cloud-soql-query-example
finops:
- has_sources: true
  method: derived
  name: Salesforce Sales Cloud Finops
  primary_unit: ''
  service_category: ''
  slug: salesforce-sales-cloud-finops
  template: true
graphqls:
- description: Query Salesforce data using GraphQL, allowing clients to request exactly the fields they need in a single request. Reduces payload size and supports aggregation across object relationships.
  name: Salesforce Sales Cloud GraphQL API
  slug: salesforce-sales-cloud-graphql
image: https://www.salesforce.com/content/dam/web/en_us/www/images/salesforce-logo.svg
json_schemas:
- name: Salesforce Account
  property_count: 52
  slug: salesforce-sales-cloud-account
- name: ApiError
  property_count: 2
  slug: salesforce-sales-cloud-apierror
- name: Salesforce Campaign
  property_count: 32
  slug: salesforce-sales-cloud-campaign
- name: Salesforce Case
  property_count: 36
  slug: salesforce-sales-cloud-case
- name: ChangeEventMessage
  property_count: 3
  slug: salesforce-sales-cloud-changeeventmessage
- name: ChatterGroup
  property_count: 7
  slug: salesforce-sales-cloud-chatter-group
- name: ChatterGroup
  property_count: 7
  slug: salesforce-sales-cloud-chattergroup
- name: Comment
  property_count: 4
  slug: salesforce-sales-cloud-comment
- name: Community
  property_count: 17
  slug: salesforce-sales-cloud-community
- name: CompositeBatchRequest
  property_count: 2
  slug: salesforce-sales-cloud-compositebatchrequest
- name: CompositeBatchResponse
  property_count: 2
  slug: salesforce-sales-cloud-compositebatchresponse
- name: CompositeGraphRequest
  property_count: 1
  slug: salesforce-sales-cloud-compositegraphrequest
- name: CompositeGraphResponse
  property_count: 1
  slug: salesforce-sales-cloud-compositegraphresponse
- name: CompositeRequest
  property_count: 3
  slug: salesforce-sales-cloud-compositerequest
- name: CompositeResponse
  property_count: 1
  slug: salesforce-sales-cloud-compositeresponse
- name: Salesforce Contact
  property_count: 57
  slug: salesforce-sales-cloud-contact
- name: CreateIngestJobRequest
  property_count: 7
  slug: salesforce-sales-cloud-create-ingest-job-request
- name: CreateQueryJobRequest
  property_count: 4
  slug: salesforce-sales-cloud-create-query-job-request
- name: CreateRecordResult
  property_count: 3
  slug: salesforce-sales-cloud-create-record-result
- name: CreateIngestJobRequest
  property_count: 7
  slug: salesforce-sales-cloud-createingestjobrequest
- name: CreateQueryJobRequest
  property_count: 4
  slug: salesforce-sales-cloud-createqueryjobrequest
- name: CreateRecordResult
  property_count: 3
  slug: salesforce-sales-cloud-createrecordresult
- name: DashboardListItem
  property_count: 6
  slug: salesforce-sales-cloud-dashboard-list-item
- name: Dashboard
  property_count: 7
  slug: salesforce-sales-cloud-dashboard
- name: DashboardListItem
  property_count: 6
  slug: salesforce-sales-cloud-dashboardlistitem
- name: ErrorResponse
  property_count: 0
  slug: salesforce-sales-cloud-errorresponse
- name: FeedElementInput
  property_count: 3
  slug: salesforce-sales-cloud-feed-element-input
- name: FeedElementPage
  property_count: 3
  slug: salesforce-sales-cloud-feed-element-page
- name: FeedElement
  property_count: 10
  slug: salesforce-sales-cloud-feed-element
- name: FeedElement
  property_count: 10
  slug: salesforce-sales-cloud-feedelement
- name: FeedElementInput
  property_count: 3
  slug: salesforce-sales-cloud-feedelementinput
- name: FeedElementPage
  property_count: 3
  slug: salesforce-sales-cloud-feedelementpage
- name: FieldDescribe
  property_count: 56
  slug: salesforce-sales-cloud-fielddescribe
- name: FileReference
  property_count: 9
  slug: salesforce-sales-cloud-file-reference
- name: FileReference
  property_count: 9
  slug: salesforce-sales-cloud-filereference
- name: GraphQLError
  property_count: 4
  slug: salesforce-sales-cloud-graphqlerror
- name: GraphQLErrorResponse
  property_count: 1
  slug: salesforce-sales-cloud-graphqlerrorresponse
- name: GraphQLRequest
  property_count: 3
  slug: salesforce-sales-cloud-graphqlrequest
- name: GraphQLResponse
  property_count: 2
  slug: salesforce-sales-cloud-graphqlresponse
- name: IngestJobInfo
  property_count: 21
  slug: salesforce-sales-cloud-ingest-job-info
- name: IngestJobInfo
  property_count: 21
  slug: salesforce-sales-cloud-ingestjobinfo
- name: Salesforce Lead
  property_count: 52
  slug: salesforce-sales-cloud-lead
- name: MessageBody
  property_count: 1
  slug: salesforce-sales-cloud-message-body
- name: MessageBody
  property_count: 1
  slug: salesforce-sales-cloud-messagebody
- name: ObjectInfo
  property_count: 19
  slug: salesforce-sales-cloud-object-info
- name: ObjectInfo
  property_count: 19
  slug: salesforce-sales-cloud-objectinfo
- name: Salesforce Opportunity
  property_count: 38
  slug: salesforce-sales-cloud-opportunity
- name: PicklistValue
  property_count: 4
  slug: salesforce-sales-cloud-picklist-value
- name: PicklistValue
  property_count: 4
  slug: salesforce-sales-cloud-picklistvalue
- name: PublishResult
  property_count: 3
  slug: salesforce-sales-cloud-publishresult
- name: QueryJobInfo
  property_count: 16
  slug: salesforce-sales-cloud-query-job-info
- name: QueryResult
  property_count: 4
  slug: salesforce-sales-cloud-query-result
- name: QueryJobInfo
  property_count: 16
  slug: salesforce-sales-cloud-queryjobinfo
- name: QueryResult
  property_count: 4
  slug: salesforce-sales-cloud-queryresult
- name: RecordRepresentation
  property_count: 11
  slug: salesforce-sales-cloud-record-representation
- name: RecordRepresentation
  property_count: 11
  slug: salesforce-sales-cloud-recordrepresentation
- name: ReportFilter
  property_count: 5
  slug: salesforce-sales-cloud-report-filter
- name: ReportInstance
  property_count: 6
  slug: salesforce-sales-cloud-report-instance
- name: ReportListItem
  property_count: 5
  slug: salesforce-sales-cloud-report-list-item
- name: ReportMetadata
  property_count: 23
  slug: salesforce-sales-cloud-report-metadata
- name: ReportResults
  property_count: 7
  slug: salesforce-sales-cloud-report-results
- name: ReportFilter
  property_count: 5
  slug: salesforce-sales-cloud-reportfilter
- name: ReportInstance
  property_count: 6
  slug: salesforce-sales-cloud-reportinstance
- name: ReportListItem
  property_count: 5
  slug: salesforce-sales-cloud-reportlistitem
- name: ReportMetadata
  property_count: 23
  slug: salesforce-sales-cloud-reportmetadata
- name: ReportResults
  property_count: 7
  slug: salesforce-sales-cloud-reportresults
- name: SaveResult
  property_count: 3
  slug: salesforce-sales-cloud-save-result
- name: SaveResult
  property_count: 3
  slug: salesforce-sales-cloud-saveresult
- name: SearchResult
  property_count: 1
  slug: salesforce-sales-cloud-search-result
- name: SearchResult
  property_count: 1
  slug: salesforce-sales-cloud-searchresult
- name: SObjectDescribeBrief
  property_count: 24
  slug: salesforce-sales-cloud-sobject-describe-brief
- name: SObjectDescribe
  property_count: 33
  slug: salesforce-sales-cloud-sobject-describe
- name: SObjectRecord
  property_count: 2
  slug: salesforce-sales-cloud-sobject-record
- name: SObjectDescribe
  property_count: 33
  slug: salesforce-sales-cloud-sobjectdescribe
- name: SObjectDescribeBrief
  property_count: 24
  slug: salesforce-sales-cloud-sobjectdescribebrief
- name: SObjectRecord
  property_count: 2
  slug: salesforce-sales-cloud-sobjectrecord
- name: SObjectTreeRecord
  property_count: 1
  slug: salesforce-sales-cloud-sobjecttreerecord
- name: Salesforce Task
  property_count: 30
  slug: salesforce-sales-cloud-task
- name: UserDetail
  property_count: 17
  slug: salesforce-sales-cloud-user-detail
- name: UserSummary
  property_count: 8
  slug: salesforce-sales-cloud-user-summary
- name: UserDetail
  property_count: 17
  slug: salesforce-sales-cloud-userdetail
- name: UserSummary
  property_count: 8
  slug: salesforce-sales-cloud-usersummary
json_structures:
- name: Salesforce Sales Cloud Account Structure
  property_count: 0
  slug: salesforce-sales-cloud-account-structure
- name: Salesforce Sales Cloud Opportunity Structure
  property_count: 0
  slug: salesforce-sales-cloud-opportunity-structure
- name: Salesforce Sales Cloud Structure
  property_count: 0
  slug: salesforce-sales-cloud-structure
jsonld:
- class_count: 2
  name: Salesforce Sales Cloud Context
  property_count: 11
  slug: salesforce-sales-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.salesforce.com requiring OAuth; 11 tools listed.
  name: Salesforce Hosted MCP Servers (SObject All)
  slug: salesforce-hosted-mcp-servers-sobject-all
modified: '2026-08-21'
name: Salesforce Sales Cloud
nav: Providers
network: true
overview: 'Salesforce Sales Cloud publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Change Events API, Communities API, Completions API, and 43 more. Tagged areas include Cloud, CRM, Customer Management, Enterprise, and Sales.


  The Salesforce Sales Cloud catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Sales Cloud''s developer surface includes CLI, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 76 more developer resources.'
plans:
- name: Salesforce Sales Cloud Plans Pricing
  plan_count: 0
  slug: salesforce-sales-cloud-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: Salesforce Sales Cloud Rate Limits
  slug: salesforce-sales-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Salesforce Sales Cloud — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: salesforce-sales-cloud-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Salesforce Sales Cloud API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 4
  slug: salesforce-sales-cloud-rules
scopes:
- name: Salesforce Sales Cloud Scopes
  scope_count: 4
  slug: salesforce-sales-cloud-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.6
  coverage:
    artifact_dirs: 48
    catalog_earned: 65.5
    catalog_earned_first_party: 12.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 78.2
    developer_ergonomics: 85.5
    discoverability: 66.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/salesforce-sales-cloud/salesforce-sales-cloud-2026-06-20T193350.png
security:
- kind: authentication
  name: Salesforce Sales Cloud Authentication
  slug: salesforce-sales-cloud-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Salesforce Sales Cloud Domain Security
  slug: salesforce-sales-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: query-and-update-record
  slug: salesforce-sales-cloud-query-and-update-record
  url: https://artifacts.apis.io/salesforce-sales-cloud/skills/salesforce-sales-cloud-query-and-update-record.md
- name: search-then-create-record
  slug: salesforce-sales-cloud-search-then-create-record
  url: https://artifacts.apis.io/salesforce-sales-cloud/skills/salesforce-sales-cloud-search-then-create-record.md
slug: salesforce-sales-cloud
tags:
- Cloud
- CRM
- Customer Management
- Enterprise
- Sales
website: https://www.salesforce.com/products/sales-cloud/
---
