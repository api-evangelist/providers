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
    cli: full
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 0
  name: Cordial Agentic Access
  operation_count: 189
  slug: cordial-agentic-access
  summary_line: 189 operations · 124 acting
api_count: 2
apis:
- description: 'Cordial''s hosted Model Context Protocol server, which gives any MCP client secure read access to a Cordial account: audiences, messages, analytics, content, orchestrations, sculpt blocks and templates'
  name: Cordial MCP Server
  slug: cordial-mcp
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account attributes API from Cordial — 4 operation(s) for account attributes.
  name: Cordial account attributes API
  phrasing_intents:
  - id: getListAccountAttributes
    intent: List account contact attributes (v1)
    question: What contact attributes exist in my account?
  - id: addattribute
    intent: Create a contact attribute (v1)
    question: How do I add a new contact attribute through the v1 API?
  - id: getAttribute
    intent: Get a contact attribute (v1)
    question: How do I look up one contact attribute by its key?
  - id: updateAttribute
    intent: Update a contact attribute (v1)
    question: How do I rename an existing contact attribute?
  - id: deleteattribute
    intent: Delete a contact attribute (v1)
    question: How do I remove a contact attribute I no longer use?
  - id: getV2Accountcontactattributes
    intent: List contact attributes (v2)
    question: Which contact attributes are indexed in my account?
  - id: postV2Accountcontactattributes
    intent: Create a contact attribute (v2)
    question: How do I add a contact attribute through the v2 API?
  - id: getV2AccountcontactattributesByKey
    intent: Get a contact attribute (v2)
    question: How do I read one contact attribute by its key?
  phrasing_ops: 10
  slug: cordial-account-attributes-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account lists API from Cordial — 7 operation(s) for account lists.
  name: Cordial account lists API
  phrasing_intents:
  - id: getlist
    intent: Get a v1 account list
    question: How do I look up a single account list by its id in the v1 API?
  - id: updatelist
    intent: Rename a v1 account list
    question: How do I rename an existing account list in the v1 API?
  - id: deletelist
    intent: Delete a v1 account list
    question: How do I delete an account list using the v1 API?
  - id: clearlist
    intent: Clear a v1 account list
    question: How do I empty the contacts out of an account list without deleting the list itself in v1?
  - id: addList
    intent: Create a v1 account list
    question: How do I create a new account list in the v1 API?
  - id: getLists
    intent: List v1 account lists
    question: What account lists exist in the v1 API?
  - id: getV2AccountlistsById
    intent: Get a v2 account list
    question: How do I retrieve an account list by id in the v2 API?
  - id: putV2AccountlistsById
    intent: Rename a v2 account list
    question: How do I rename an account list in the v2 API?
  phrasing_ops: 13
  slug: cordial-account-lists-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The account monitor export API from Cordial — 1 operation(s) for account monitor export.
  name: Cordial account monitor export API
  phrasing_intents:
  - id: exportAccountMonitor
    intent: Export account monitor logs
    question: How do I export account monitor logs for a time range?
  phrasing_ops: 1
  slug: cordial-account-monitor-export-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The alerts API from Cordial — 2 operation(s) for alerts.
  name: Cordial Alerts API
  phrasing_intents:
  - id: getalert
    intent: Get an alert
    question: How do I look up one alert by its ID?
  - id: updatealert
    intent: Update an alert
    question: Can I change the conditions or notify email of an existing alert?
  - id: removealert
    intent: Delete an alert
    question: How do I delete an alert?
  - id: addalert
    intent: Create an alert
    question: How do I create a new alert that notifies an email when conditions are met?
  - id: getincludes
    intent: List alerts
    question: Which alerts are set up for a particular message send?
  phrasing_ops: 5
  slug: cordial-alerts-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The analytics audiences API from Cordial — 2 operation(s) for analytics audiences.
  name: Cordial analytics audiences API
  phrasing_intents:
  - id: audiencetrendsexport
    intent: Export audience trends (v1)
    question: How do I export audience trend data to a file destination?
  - id: postV2Audiencetrendsexport
    intent: Export audience trends (v2)
    question: Can I export audience trends with the v2 endpoint?
  phrasing_ops: 2
  slug: cordial-analytics-audiences-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The analytics messages API from Cordial — 2 operation(s) for analytics messages.
  name: Cordial analytics messages API
  phrasing_intents:
  - id: exportMessageAnalytics
    intent: Export message analytics (v1)
    question: How do I export message analytics from the older v1 API?
  - id: postV2Messageanalyticsexport
    intent: Export message analytics to a file
    question: How do I download message analytics for a time range as JSON or CSV?
  phrasing_ops: 2
  slug: cordial-analytics-messages-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The audiencecount API from Cordial — 1 operation(s) for audiencecount.
  name: Cordial Audiencecount API
  phrasing_intents:
  - id: audiencecount
    intent: Count contacts matching an audience
    question: How many contacts match a given audience?
  phrasing_ops: 1
  slug: cordial-audiencecount-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The automation templates API from Cordial — 15 operation(s) for automation templates.
  name: Cordial automation templates API
  phrasing_intents:
  - id: gettemplate
    intent: Get an automation template (v1)
    question: How do I fetch a single automation template by its key?
  - id: updateTemplate
    intent: Update an automation template (v1)
    question: How do I change the message in an existing automation template?
  - id: deleteTemplate
    intent: Delete an automation template (v1)
    question: How do I delete an automation template I no longer use?
  - id: addTemplate
    intent: Create an automation template (v1)
    question: How do I create a new automation template for a channel?
  - id: getTemplates
    intent: List automation templates (v1)
    question: Which automation templates exist in my account?
  - id: sentMessage
    intent: Send a batch message from an automation template (v1)
    question: How do I send a batch email from an automation template using the v1 API?
  - id: sentDraftMessage
    intent: Send a draft of an automation template (v1)
    question: How do I preview an automation template by sending its draft?
  - id: publishTemplate
    intent: Publish an automation template (v1)
    question: How do I publish a v1 automation template draft so it can be sent?
  phrasing_ops: 21
  slug: cordial-automation-templates-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The batch messages API from Cordial — 18 operation(s) for batch messages.
  name: Cordial batch messages API
  phrasing_intents:
  - id: addBatch
    intent: Create a batch message (v1)
    question: How do I create a new batch message through the v1 API?
  - id: getBatch
    intent: List batch messages (v1)
    question: Which batch messages were sent in a given time window?
  - id: updateBatch
    intent: Update a batch message (v1)
    question: How do I change the message body of a batch message I already created?
  - id: getSingleBatch
    intent: Get a batch message (v1)
    question: What are the details of one batch message by its v1 ID?
  - id: deleteSingleBatch
    intent: Delete a batch message (v1)
    question: How do I delete a batch message I no longer need?
  - id: sendSingleBatch
    intent: Send a batch message now (v1)
    question: How do I send a batch message immediately instead of scheduling it?
  - id: sendTestSingleBatch
    intent: Send a test of a batch message (v1)
    question: How do I send a test of a batch message to a few contacts?
  - id: renderPreviewSingleBatch
    intent: Preview a batch message (v1)
    question: How do I see what a batch message will look like to a specific contact?
  phrasing_ops: 24
  slug: cordial-batch-messages-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact activities API from Cordial — 2 operation(s) for contact activities.
  name: Cordial contact activities API
  phrasing_intents:
  - id: getActivityList
    intent: List contact activities (v1)
    question: How do I see all the opens, clicks and sends for a contact?
  - id: addActivity
    intent: Record a contact activity (v1)
    question: How do I log a custom event for a contact in the v1 API?
  - id: getV2Contactactivities
    intent: List contact activities (v2)
    question: How do I see a contact's activity history in the v2 API?
  - id: postV2Contactactivities
    intent: Record a custom contact event
    question: How do I record a custom action, like a browse or order, for a contact?
  phrasing_ops: 4
  slug: cordial-contact-activities-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact activity exports API from Cordial — 2 operation(s) for contact activity exports.
  name: Cordial contact activity exports API
  phrasing_intents:
  - id: createExportCAJob
    intent: Export contact activity data (v1)
    question: How do I export contact activity data through the older v1 API?
  - id: postV2Contactactivityexport
    intent: Export contact activity data (v2)
    question: How do I export contact activity data through the v2 API?
  phrasing_ops: 2
  slug: cordial-contact-activity-exports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact exports API from Cordial — 2 operation(s) for contact exports.
  name: Cordial contact exports API
  phrasing_intents:
  - id: createExportJob
    intent: Export contacts to a destination
    question: How do I export a list of contacts to a file?
  - id: postV2Contactexports
    intent: Export contacts to S3, FTP or email
    question: How do I export my contacts to an S3 or Google Cloud bucket?
  phrasing_ops: 2
  slug: cordial-contact-exports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contact imports API from Cordial — 2 operation(s) for contact imports.
  name: Cordial contact imports API
  phrasing_intents:
  - id: createImportJob
    intent: Import contacts from a file (v1)
    question: How do I load a CSV of contacts into Cordial from a file?
  - id: postV2Contactimports
    intent: Import a batch of contacts
    question: How do I bulk load a CSV of contacts into Cordial?
  phrasing_ops: 2
  slug: cordial-contact-imports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The contacts API from Cordial — 17 operation(s) for contacts.
  name: Cordial Contacts API
  phrasing_intents:
  - id: buildcontactprofile
    intent: Export a contact's profile to a destination
    question: Can I download a contact's profile to a file or email destination?
  - id: addContact
    intent: Add a new contact
    question: How do I add a new person to the contact database?
  - id: getContacts
    intent: List contacts in a segment
    question: Which contacts belong to a particular audience?
  - id: updateContacts
    intent: Update an existing contact
    question: How do I change a contact's channels or attributes?
  - id: getsinglecontact
    intent: Get one contact's details
    question: What are the details of a single contact?
  - id: deletesinglecontact
    intent: Delete a single contact
    question: How do I permanently remove one contact?
  - id: unsubscribecontact
    intent: Unsubscribe a contact from a channel
    question: How do I unsubscribe a contact from email or SMS?
  - id: savecartcontact
    intent: Add a cart to a contact
    question: How do I add a new cart to a contact?
  phrasing_ops: 27
  slug: cordial-contacts-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The data jobs API from Cordial — 5 operation(s) for data jobs.
  name: Cordial data jobs API
  phrasing_intents:
  - id: runTransformation
    intent: Run an advanced data transformation
    question: How do I run the advanced transformation script for a data job automation?
  - id: runTrigger
    intent: Trigger a published data job
    question: How do I fire off a published data job automation?
  - id: onetimeStats
    intent: Get stats for a one-time data job
    question: How do I see how a one-time data job performed?
  - id: statsForSingleAggregation
    intent: Get stats for one run of a recurring data job
    question: How do I see the stats for a single run of a recurring data job?
  - id: listOfRunsForDataAutomation
    intent: List runs of a recurring data job
    question: Which runs have been run for a recurring data job?
  phrasing_ops: 5
  slug: cordial-data-jobs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The jobs API from Cordial — 4 operation(s) for jobs.
  name: Cordial Jobs API
  phrasing_intents:
  - id: getsinglejob
    intent: Get a single v1 job
    question: How do I look up one job by id in the v1 API?
  - id: getjobs
    intent: List v1 jobs
    question: Which jobs have run in the v1 API?
  - id: getV2JobsById
    intent: Get a single job (v2)
    question: How do I fetch one job record from the v2 API?
  - id: getV2Jobs
    intent: List automation jobs
    question: What campaigns have been run through Cordial Data Automation?
  phrasing_ops: 4
  slug: cordial-jobs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The message content includes API from Cordial — 4 operation(s) for message content includes.
  name: Cordial message content includes API
  phrasing_intents:
  - id: getinclude
    intent: Get a message content include (v1)
    question: How do I fetch a message include by its key in the v1 API?
  - id: updateinclude
    intent: Update a message content include (v1)
    question: How do I change the content of an existing include in the v1 API?
  - id: removeinclude
    intent: Delete a message content include (v1)
    question: How do I delete an include from the v1 API?
  - id: addinclude
    intent: Add a message content include (v1)
    question: How do I add a new include to the v1 API?
  - id: getincludes
    intent: List message content includes (v1)
    question: Which message includes exist in the v1 API?
  - id: getV2IncludesByKey
    intent: Get an HTML include from the content library
    question: How do I fetch a named HTML include from the content library?
  - id: putV2IncludesByKey
    intent: Update an HTML include
    question: How do I change the name and content of an existing HTML include?
  - id: deleteV2IncludesByKey
    intent: Delete an HTML include
    question: How do I remove a stale HTML include from the library?
  phrasing_ops: 10
  slug: cordial-message-content-includes-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The orchestrations API from Cordial — 4 operation(s) for orchestrations.
  name: Cordial Orchestrations API
  phrasing_intents:
  - id: getOrchestration
    intent: Get an orchestration
    question: How do I look up one orchestration by its ID?
  - id: getOrchestrations
    intent: List orchestrations
    question: Which orchestrations exist in my account?
  - id: triggerOrchestration
    intent: Trigger an orchestration
    question: How do I run an orchestration for a contact?
  - id: orchestrationActions
    intent: List an orchestration's actions
    question: What actions does an orchestration contain?
  phrasing_ops: 4
  slug: cordial-orchestrations-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The orders API from Cordial — 4 operation(s) for orders.
  name: Cordial Orders API
  phrasing_intents:
  - id: putV1OrdersById
    intent: Update an order (v1)
    question: How do I change an order's status or items in the v1 API?
  - id: getorder
    intent: Get an order (v1)
    question: How do I look up one order by its ID in the v1 API?
  - id: deleteorder
    intent: Delete an order (v1)
    question: How do I delete an order in the v1 API?
  - id: addorders
    intent: Create an order (v1)
    question: How do I create a new order in the v1 API?
  - id: getorders
    intent: List orders (v1)
    question: How do I list all orders for one contact in the v1 API?
  - id: putV2OrdersById
    intent: Update an order in the Cordial database
    question: Can I change the items in an order after it's entered?
  - id: getV2OrdersById
    intent: Get an order (v2)
    question: How do I retrieve a single order by its ID in the v2 API?
  - id: deleteV2OrdersById
    intent: Delete an order (v2)
    question: How do I delete an order in the v2 API?
  phrasing_ops: 10
  slug: cordial-orders-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The ordersimport API from Cordial — 2 operation(s) for ordersimport.
  name: Cordial Ordersimport API
  phrasing_intents:
  - id: ordersimport
    intent: Import a batch of orders from a file
    question: How do I load a large batch of orders into Cordial from a file?
  - id: postV2Ordersimport
    intent: Import orders from a JSONL file
    question: Can I import orders as JSONL instead of CSV?
  phrasing_ops: 2
  slug: cordial-ordersimport-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The productimports API from Cordial — 2 operation(s) for productimports.
  name: Cordial Productimports API
  phrasing_intents:
  - id: productimport
    intent: Import products from a file (v1)
    question: How do I load a batch of products from a CSV into Cordial?
  - id: postV2Productimports
    intent: Create a product import job
    question: What file types can I use to bulk upload products to Cordial from an external location?
  phrasing_ops: 2
  slug: cordial-productimports-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The products API from Cordial — 4 operation(s) for products.
  name: Cordial Products API
  phrasing_intents:
  - id: getproduct
    intent: Get a product (v1)
    question: How do I look up one product by ID in the v1 API?
  - id: updateproducts
    intent: Update a product (v1)
    question: How do I change a product's price or description in the v1 API?
  - id: deleteproducts
    intent: Delete a product (v1)
    question: How do I delete a product with the v1 API?
  - id: addproducts
    intent: Add a product (v1)
    question: How do I add a new product with the v1 API?
  - id: getproducts
    intent: List products (v1)
    question: How do I list all products in the v1 API?
  - id: getV2ProductsByProductID
    intent: Get a product (v2)
    question: How do I fetch one product by ID in the v2 API?
  - id: putV2ProductsByProductID
    intent: Update a product (v2)
    question: How do I update a product's price or sale price in the v2 API?
  - id: deleteV2ProductsByProductID
    intent: Delete a product (v2)
    question: How do I delete a product with the v2 API?
  phrasing_ops: 10
  slug: cordial-products-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The programs API from Cordial — 2 operation(s) for programs.
  name: Cordial Programs API
  phrasing_intents:
  - id: getProgramSummary
    intent: Get a program's summary stats
    question: How many messages and deliveries did a program send over a period?
  - id: getProgramStats
    intent: Get a program's time series stats
    question: How did a program's message volume trend day by day?
  phrasing_ops: 2
  slug: cordial-programs-api
- baseURL: https://api.cordial.io/v2
  baseurl_source: declared
  description: The supplements API from Cordial — 12 operation(s) for supplements.
  name: Cordial Supplements API
  phrasing_intents:
  - id: getsupplement
    intent: Get a v1 supplement
    question: How do I look up a single supplement by its key in v1?
  - id: updatesupplement
    intent: Update a v1 supplement
    question: How do I rename a supplement and change its indexes in v1?
  - id: deletesupplements
    intent: Delete a v1 supplement
    question: How do I delete a supplement collection in v1?
  - id: addsupplement
    intent: Add a v1 supplement
    question: How do I create a new supplement in v1?
  - id: getsupplements
    intent: List v1 supplements
    question: What supplements exist in v1?
  - id: clearsupplement
    intent: Clear a v1 supplement
    question: How do I clear all values out of a v1 supplement?
  - id: getsupplementrecords
    intent: List records of a v1 supplement
    question: How do I list the records inside a v1 supplement?
  - id: addsupplementrecord
    intent: Add records to a v1 supplement
    question: How do I add records to a v1 supplement?
  phrasing_ops: 24
  slug: cordial-supplements-api
artifact_total: 77
asyncapis:
- description: ''
  name: Cordial Webhooks
  slug: cordial-webhooks
collections:
- collection_type: open
  name: Cordial account attributes API
  slug: open-cordial-account-attributes-api
- collection_type: open
  name: Cordial account lists API
  slug: open-cordial-account-lists-api
- collection_type: open
  name: Cordial account monitor export API
  slug: open-cordial-account-monitor-export-api
- collection_type: open
  name: Cordial Alerts API
  slug: open-cordial-alerts-api
- collection_type: open
  name: Cordial analytics audiences API
  slug: open-cordial-analytics-audiences-api
- collection_type: open
  name: Cordial analytics messages API
  slug: open-cordial-analytics-messages-api
- collection_type: open
  name: Cordial Audiencecount API
  slug: open-cordial-audiencecount-api
- collection_type: open
  name: Cordial automation templates API
  slug: open-cordial-automation-templates-api
- collection_type: open
  name: Cordial batch messages API
  slug: open-cordial-batch-messages-api
- collection_type: open
  name: Cordial contact activities API
  slug: open-cordial-contact-activities-api
- collection_type: open
  name: Cordial contact activity exports API
  slug: open-cordial-contact-activity-exports-api
- collection_type: open
  name: Cordial contact exports API
  slug: open-cordial-contact-exports-api
- collection_type: open
  name: Cordial contact imports API
  slug: open-cordial-contact-imports-api
- collection_type: open
  name: Cordial Contacts API
  slug: open-cordial-contacts-api
- collection_type: open
  name: Cordial data jobs API
  slug: open-cordial-data-jobs-api
- collection_type: open
  name: Cordial Jobs API
  slug: open-cordial-jobs-api
- collection_type: open
  name: Cordial message content includes API
  slug: open-cordial-message-content-includes-api
- collection_type: open
  name: Cordial Orchestrations API
  slug: open-cordial-orchestrations-api
- collection_type: open
  name: Cordial Orders API
  slug: open-cordial-orders-api
- collection_type: open
  name: Cordial Ordersimport API
  slug: open-cordial-ordersimport-api
- collection_type: open
  name: Cordial Productimports API
  slug: open-cordial-productimports-api
- collection_type: open
  name: Cordial Products API
  slug: open-cordial-products-api
- collection_type: open
  name: Cordial Programs API
  slug: open-cordial-programs-api
- collection_type: open
  name: Cordial Supplements API
  slug: open-cordial-supplements-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://cordial.com/feed/
- group: other
  href: https://artifacts.apis.io/cordial/capabilities/cordial-capability-edges.yml
  title: Cordial Business Capability Map
  type: CapabilityMap
  url: capabilities/cordial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cordial/agentic-access/cordial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cordial-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/cordial/overlays/cordial-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cordial-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cordial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cordial.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.cordial.com/hc/en-us/categories/12092749097741-Developer-resources
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cordial.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.cordial.com/hc/en-us/articles/360001897772-Get-started-for-developers
- group: operate
  title: ''
  type: Support
  url: https://support.cordial.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.cordial.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://cordial.com/resource-library/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CordialExperience
- group: start
  title: ''
  type: SignUp
  url: https://cordial.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://admin.cordial.io/#login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cordial.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.cordial.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cordial.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.cordial.com/hc/en-us/sections/115000944092-Monthly-release-notes
- group: auth
  title: ''
  type: Compliance
  url: https://cordial.com/security/
- group: auth
  href: https://artifacts.apis.io/cordial/security/cordial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cordial-trust-center.yml
- group: build
  title: ''
  type: Integrations
  url: https://cordial.com/platform-integrations/
- group: auth
  href: https://artifacts.apis.io/cordial/authentication/cordial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cordial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cordial/scopes/cordial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cordial-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cordial/security/cordial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cordial-domain-security.yml
- group: build
  href: https://artifacts.apis.io/cordial/packages/cordial-packages.yml
  title: ''
  type: Packages
  url: packages/cordial-packages.yml
- group: build
  href: https://artifacts.apis.io/cordial/packages/cordial-packages.yml
  title: ''
  type: SDKs
  url: packages/cordial-packages.yml
- group: build
  href: https://artifacts.apis.io/cordial/cli/cordial-cli.yml
  title: ''
  type: CLI
  url: cli/cordial-cli.yml
- group: design
  href: https://artifacts.apis.io/cordial/components/cordial-components.yml
  title: ''
  type: Components
  url: components/cordial-components.yml
- group: agent
  href: https://artifacts.apis.io/cordial/well-known/cordial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cordial-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cordial/llms/cordial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cordial-llms.txt
- group: agent
  href: https://artifacts.apis.io/cordial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cordial/conventions/cordial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cordial-conventions.yml
- group: design
  href: https://artifacts.apis.io/cordial/errors/cordial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cordial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cordial/errors/cordial-error-keys.yml
  title: ''
  type: ErrorCodes
  url: errors/cordial-error-keys.yml
- group: design
  href: https://artifacts.apis.io/cordial/lifecycle/cordial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cordial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cordial/conformance/cordial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cordial-conformance.yml
- group: design
  href: https://artifacts.apis.io/cordial/data-model/cordial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cordial-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cordial/changelog/cordial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cordial-changelog.yml
- group: design
  href: https://artifacts.apis.io/cordial/asyncapi/cordial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cordial-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cordial/rate-limits/cordial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cordial-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/cordial/sandbox/cordial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cordial-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/plans/cordial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cordial-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/terms/cordial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cordial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cordial/privacy/cordial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cordial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cordial/compliance/cordial-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cordial-compliance.yml
- group: other
  href: https://artifacts.apis.io/cordial/eligibility/cordial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cordial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cordial/ai-preferences/cordial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cordial-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cordial/data-license/cordial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cordial-data-license.yml
created: '2026-08-04'
description: 'Cordial is a cross-channel marketing and customer data platform headquartered in San Diego, California, used by consumer brands to unify customer data and orchestrate personalized messaging across email, SMS/MMS, RCS, mobile app (push, in-app, mobile inbox), website, and any external channel reachable over REST. The platform combines a native customer data platform built on a document database, real-time journey orchestration, identity resolution, and the Cordial Edge AI suite of brand-specific predictive models. Cordial is API-first: a documented Swagger 2.0 REST API at api.cordial.io exposes 106 operations across 24 resource groups covering contacts, contact activities, orders, products, supplements, lists, attributes, batch messages, automation templates, orchestrations, data jobs, imports/exports, alerts, and analytics. Alongside REST it publishes a hosted Model Context Protocol server with 56 read tools over 17 domains, a first-party npm CLI, mobile SDKs for iOS, Android,
  React Native and Expo, an embedded JavaScript listener, configurable outbound webhooks, and an open-source cookbook of packaged Claude Agent Skills.'
finops:
- has_sources: true
  method: derived
  name: Cordial Finops
  primary_unit: ''
  service_category: ''
  slug: cordial-finops
  template: true
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/companies/cordial.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cordial.io over HTTP; 56 tools listed.
  name: Cordial MCP Server
  slug: cordial
modified: '2026-10-06'
name: Cordial
nav: Providers
network: true
overview: 'Cordial publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including account attributes API, account lists API, account monitor export API, and 22 more. Tagged areas include Company, Marketing, Marketing Automation, Messaging, and Email.


  The Cordial catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cordial''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 42 more developer resources.'
plans:
- name: Cordial Plans Pricing
  plan_count: 0
  slug: cordial-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Cordial Rate Limits
  slug: cordial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Cordial API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 13
  slug: cordial-rules
scopes:
- name: Cordial Scopes
  scope_count: 2
  slug: cordial-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 44
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 76.7
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/cordial/cordial-2026-08-07T163810.png
security:
- kind: authentication
  name: Cordial Authentication
  slug: cordial-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cordial Domain Security
  slug: cordial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cordial Vulnerability Disclosure
  slug: cordial-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Cordial Trust Center
  slug: cordial-trust-center
  summary_line: SOC 2 Type II
skill_count: 16
skills:
- name: ai-model-profiler
  slug: cordial-ai-model-profiler
  url: https://artifacts.apis.io/cordial/skills/cordial-ai-model-profiler.md
- name: audience-ai-breakdown
  slug: cordial-audience-ai-breakdown
  url: https://artifacts.apis.io/cordial/skills/cordial-audience-ai-breakdown.md
- name: audience-count-snapshot
  slug: cordial-audience-count-snapshot
  url: https://artifacts.apis.io/cordial/skills/cordial-audience-count-snapshot.md
- name: audience-overlap-diff
  slug: cordial-audience-overlap-diff
  url: https://artifacts.apis.io/cordial/skills/cordial-audience-overlap-diff.md
- name: capability-adoption-audit
  slug: cordial-capability-adoption-audit
  url: https://artifacts.apis.io/cordial/skills/cordial-capability-adoption-audit.md
- name: contact-360-trace
  slug: cordial-contact-360-trace
  url: https://artifacts.apis.io/cordial/skills/cordial-contact-360-trace.md
- name: data-dependency-trace
  slug: cordial-data-dependency-trace
  url: https://artifacts.apis.io/cordial/skills/cordial-data-dependency-trace.md
- name: experiment-report
  slug: cordial-experiment-report
  url: https://artifacts.apis.io/cordial/skills/cordial-experiment-report.md
- name: frequency-volume-revenue
  slug: cordial-frequency-volume-revenue
  url: https://artifacts.apis.io/cordial/skills/cordial-frequency-volume-revenue.md
- name: list-growth-churn-trend
  slug: cordial-list-growth-churn-trend
  url: https://artifacts.apis.io/cordial/skills/cordial-list-growth-churn-trend.md
- name: orchestration-performance-report
  slug: cordial-orchestration-performance-report
  url: https://artifacts.apis.io/cordial/skills/cordial-orchestration-performance-report.md
- name: personalization-discovery
  slug: cordial-personalization-discovery
  url: https://artifacts.apis.io/cordial/skills/cordial-personalization-discovery.md
- name: program-performance-report
  slug: cordial-program-performance-report
  url: https://artifacts.apis.io/cordial/skills/cordial-program-performance-report.md
- name: send-health-diagnostic
  slug: cordial-send-health-diagnostic
  url: https://artifacts.apis.io/cordial/skills/cordial-send-health-diagnostic.md
- name: tag-coverage-audit
  slug: cordial-tag-coverage-audit
  url: https://artifacts.apis.io/cordial/skills/cordial-tag-coverage-audit.md
- name: where-used-lookup
  slug: cordial-where-used-lookup
  url: https://artifacts.apis.io/cordial/skills/cordial-where-used-lookup.md
slug: cordial
tags:
- Company
- Marketing
- Marketing Automation
- Messaging
- Email
- SMS
- Push Notifications
- Customer Data Platform
- Personalization
- Customer Engagement
- Artificial Intelligence
- Retail
- E-Commerce
website: https://cordial.com/
---
