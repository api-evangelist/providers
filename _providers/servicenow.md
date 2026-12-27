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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: ServiceNow Agentic Access
  operation_count: 44
  slug: servicenow-agentic-access
  summary_line: 44 operations · 21 acting · 1 human-in-the-loop
api_count: 9
apis:
- description: The ServiceNow Batch API enables sending multiple REST API requests in a single HTTP call, reducing network overhead and improving integration performance. Each request in the batch is executed indepe
  name: ServiceNow Batch API
  slug: servicenow-batch-api
- description: The ServiceNow Knowledge Management REST API provides endpoints for searching and retrieving knowledge articles, including most-viewed and featured articles. It supports public and authenticated acces
  name: ServiceNow Knowledge Management API
  slug: servicenow-knowledge-management-api
- description: The ServiceNow Identification and Reconciliation API provides a REST endpoint for creating or updating configuration items (CIs) in the CMDB using the platform's identification and reconciliation engi
  name: ServiceNow Identification and Reconciliation API
  slug: servicenow-identification-reconciliation-api
- description: The ServiceNow Performance Analytics API provides REST endpoints for retrieving performance analytics data including scores, breakdowns, and widget data. It enables integration with external dashboard
  name: ServiceNow Performance Analytics API
  slug: servicenow-performance-analytics-api
- description: ServiceNow Scripted REST APIs allow developers to create custom REST API endpoints on the Now Platform using server-side JavaScript. They support custom request processing logic, authentication, and r
  name: ServiceNow Scripted REST APIs
  slug: servicenow-scripted-rest-apis
- description: The ServiceNow GraphQL API framework allows developers to create custom GraphQL API schemas on the Now Platform for querying record data from components or external systems. It supports defining resol
  name: ServiceNow GraphQL API
  slug: servicenow-graphql-api
- description: The ServiceNow Application Service API provides REST endpoints to create, modify, and update application services in the CMDB. It requires users to have the app_service_admin role and enables programm
  name: ServiceNow Application Service API
  slug: servicenow-application-service-api
- description: The ServiceNow Case API provides REST endpoints for creating, retrieving, and updating Customer Service Management (CSM) case records. It supports the full case lifecycle including case creation, assi
  name: ServiceNow Case API
  slug: servicenow-case-api
- description: The ServiceNow Account API provides REST endpoints for retrieving and managing customer account records within Customer Service Management (CSM). It enables external systems to query and update accoun
  name: ServiceNow Account API
  slug: servicenow-account-api
- description: The ServiceNow Consumer API provides REST endpoints for retrieving and updating CSM consumer records. It supports managing individual consumer profiles and can generate new social media profile record
  name: ServiceNow Consumer API
  slug: servicenow-consumer-api
- description: The ServiceNow CSM Attachment API provides REST endpoints for uploading and managing file attachments on Customer Service Management records such as cases and interactions. It extends the base Attachm
  name: ServiceNow CSM Attachment API
  slug: servicenow-csm-attachment-api
- description: The ServiceNow Email API provides REST endpoints for sending email messages from the Now Platform. It allows external systems and integrations to trigger email notifications and communications through
  name: ServiceNow Email API
  slug: servicenow-email-api
- description: The ServiceNow CI/CD API provides REST endpoints for integrating ServiceNow application development with continuous integration and continuous delivery pipelines. It supports operations such as applyi
  name: ServiceNow CI/CD API
  slug: servicenow-cicd-api
- description: The ServiceNow CI/CD Update Set API provides REST methods to create, retrieve, preview, commit, and back out update sets. It enables automated deployment workflows by allowing CI/CD pipelines to manag
  name: ServiceNow CI/CD Update Set API
  slug: servicenow-cicd-update-set-api
- description: The ServiceNow DevOps API provides REST endpoints for integrating external DevOps toolchains with ServiceNow's DevOps Change Velocity product. It enables automated change request creation, artifact an
  name: ServiceNow DevOps API
  slug: servicenow-devops-api
- description: The ServiceNow DevOps Config API provides REST endpoints for managing DevOps configuration data and policies. It supports configuration validation and compliance checks as part of the DevOps change ac
  name: ServiceNow DevOps Config API
  slug: servicenow-devops-config-api
- description: The ServiceNow CMDB Meta API provides REST endpoints for retrieving metadata about CMDB classes, including their attributes, relationships, and hierarchy. It enables developers to programmatically dis
  name: ServiceNow CMDB Meta API
  slug: servicenow-cmdb-meta-api
- description: The ServiceNow CMDB Data Ingestion API provides REST endpoints for bulk ingesting configuration item data into the CMDB from external data sources. It supports high-volume CI data loading with built-i
  name: ServiceNow CMDB Data Ingestion API
  slug: servicenow-cmdb-data-ingestion-api
- description: The ServiceNow MetricBase Time Series API (formerly Clotho) provides REST endpoints for storing, retrieving, and transforming time series metric data on the Now Platform. It is used by IT Operations M
  name: ServiceNow MetricBase Time Series API
  slug: servicenow-metricbase-time-series-api
- description: The ServiceNow Interaction Management API provides REST endpoints for creating and managing customer interactions across multiple channels. It supports omnichannel routing and enables external contact
  name: ServiceNow Interaction Management API
  slug: servicenow-interaction-management-api
- description: The ServiceNow Voice Interaction Resource API provides REST endpoints for integrating telephony and voice systems with ServiceNow. It enables Contact Center as a Service (CCaaS) providers to manage vo
  name: ServiceNow Voice Interaction Resource API
  slug: servicenow-voice-interaction-resource-api
- description: The ServiceNow User Role Inheritance API provides REST endpoints for querying the role inheritance hierarchy for users and groups. It enables external systems to determine effective roles and permissi
  name: ServiceNow User Role Inheritance API
  slug: servicenow-user-role-inheritance-api
- description: The ServiceNow HR API provides REST endpoints for managing Human Resources Service Delivery (HRSD) data including employee cases, lifecycle events, and HR service requests. It enables integration with
  name: ServiceNow HR API
  slug: servicenow-hr-api
- baseURL: https://{instance}.service-now.com/api/em/topic
  baseurl_source: declared
  description: The ServiceNow Event Management Topic Open API provides REST endpoints for managing event topics and subscriptions within IT Operations Management. It enables external monitoring tools to publish even
  name: ServiceNow Event Management Topic Open API
  slug: servicenow-event-management-topic-api
- description: The ServiceNow Predictive Intelligence API provides REST endpoints for accessing machine learning prediction models on the Now Platform. It supports classification, similarity matching, and regression
  name: ServiceNow Predictive Intelligence API
  slug: servicenow-predictive-intelligence-api
- description: The ServiceNow AWA Agent API provides REST endpoints for managing agent availability, presence, and capacity within Advanced Work Assignment (AWA). It enables external systems to query and update agen
  name: ServiceNow AWA Agent API
  slug: servicenow-awa-agent-api
- description: 'The ServiceNow AWA Offer Work API provides REST endpoints to assign or transfer work items to agents through the Advanced Work Assignment engine. It enables programmatic distribution of tasks, cases, '
  name: ServiceNow AWA Offer Work API
  slug: servicenow-awa-offer-work-api
- description: The ServiceNow Virtual Agent Bot Integration API provides REST endpoints for integrating external messaging platforms and chatbot frameworks with ServiceNow Virtual Agent. It enables sending and recei
  name: ServiceNow Virtual Agent Bot Integration API
  slug: servicenow-virtual-agent-bot-integration-api
- description: The ServiceNow Openframe API provides REST endpoints that enable Contact Center as a Service (CCaaS) providers to create and update interaction records without using the Operation Handler. It supports
  name: ServiceNow Openframe API
  slug: servicenow-openframe-api
- description: The ServiceNow AI Assets API provides REST endpoints to retrieve, update, and create AI assets such as systems, data sets, prompts, and models. It supports AI governance and inventory management by en
  name: ServiceNow AI Assets API
  slug: servicenow-ai-assets-api
- description: 'The ServiceNow Lead API provides REST endpoints to create, update, and retrieve marketing leads and their associated lead line items. It enables integration with external marketing automation and CRM '
  name: ServiceNow Lead API
  slug: servicenow-lead-api
- description: The ServiceNow Sales Agreement API provides REST methods for creating new sales agreements and retrieving existing sales agreements by sys_id. It supports contract management workflows within ServiceN
  name: ServiceNow Sales Agreement API
  slug: servicenow-sales-agreement-api
- description: The ServiceNow Agent Client Collector (ACC) API provides REST endpoints for managing agent client collectors used in IT Operations Management. It enables programmatic interaction with ACC agents for d
  name: ServiceNow Agent Client Collector API
  slug: servicenow-agent-client-collector-api
- description: The ServiceNow Agent Mapping API provides REST endpoints for managing agent mapping configurations. It enables external systems to create and manage mappings between external agent identifiers and Ser
  name: ServiceNow Agent Mapping API
  slug: servicenow-agent-mapping-api
- description: The ServiceNow Automation Center API provides REST endpoints for managing and executing automation workflows on the Now Platform. It supports programmatic control of automation tasks, enabling externa
  name: ServiceNow Automation Center API
  slug: servicenow-automation-center-api
- description: The ServiceNow AP Invoice API provides REST endpoints for managing accounts payable invoice records on the Now Platform. It enables external financial systems to create, retrieve, and update invoice d
  name: ServiceNow AP Invoice API
  slug: servicenow-ap-invoice-api
- description: The ServiceNow CSM Order API provides REST endpoints for managing order records within Customer Service Management. It enables external systems to create, retrieve, and update customer orders and asso
  name: ServiceNow CSM Order API
  slug: servicenow-csm-order-api
- description: The ServiceNow CI Lifecycle Management API provides REST endpoints for managing the lifecycle states of configuration items (CIs) in the CMDB. It enables programmatic tracking and transition of CI sta
  name: ServiceNow CI Lifecycle Management API
  slug: servicenow-ci-lifecycle-management-api
- description: The ServiceNow Alarm Management Open API provides REST endpoints for managing alarm records within IT Operations Management. It supports creating, retrieving, and updating alarm data from external mon
  name: ServiceNow Alarm Management Open API
  slug: servicenow-alarm-management-open-api
- description: The ServiceNow SAM Software Usage Data Integration API provides REST endpoints for importing software usage and metering data into Software Asset Management. It enables third-party software usage trac
  name: ServiceNow SAM Software Usage Data Integration API
  slug: servicenow-sam-software-usage-api
- description: The ServiceNow Product Catalog Open API provides REST endpoints for managing product catalog data based on the TM Forum TMF620 specification. It enables querying and managing product specifications, o
  name: ServiceNow Product Catalog Open API
  slug: servicenow-product-catalog-open-api
- description: The ServiceNow Service Catalog Open API provides REST endpoints for managing service catalog data based on the TM Forum TMF633 specification. It supports querying and managing service specifications a
  name: ServiceNow Service Catalog Open API
  slug: servicenow-service-catalog-open-api
- description: The ServiceNow Product Order Open API provides REST endpoints for managing product orders based on the TM Forum TMF622 specification. It enables creating, retrieving, and updating product orders for t
  name: ServiceNow Product Order Open API
  slug: servicenow-product-order-open-api
- description: The ServiceNow Service Order Open API provides REST endpoints for managing service orders based on the TM Forum TMF641 specification. It enables creating, retrieving, and updating service orders for t
  name: ServiceNow Service Order Open API
  slug: servicenow-service-order-open-api
- description: The ServiceNow Resource Inventory Open API provides REST endpoints for managing resource inventory data based on TM Forum specifications. It supports querying and managing physical and logical resourc
  name: ServiceNow Resource Inventory Open API
  slug: servicenow-resource-inventory-open-api
- description: The ServiceNow Product Inventory Open API provides REST endpoints for managing product inventory data based on TM Forum specifications. It supports querying and managing product instances and their li
  name: ServiceNow Product Inventory Open API
  slug: servicenow-product-inventory-open-api
- description: The ServiceNow Service Test Management Open API provides REST endpoints for managing service test records based on TM Forum specifications. It supports creating and managing service test definitions a
  name: ServiceNow Service Test Management Open API
  slug: servicenow-service-test-management-open-api
- description: The ServiceNow Project Portfolio Management API provides REST endpoints for managing projects, demands, and resource plans within Strategic Portfolio Management (SPM). It enables external systems to c
  name: ServiceNow Project Portfolio Management API
  slug: servicenow-project-portfolio-management-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for computing aggregate statistics on ServiceNow table records including count, sum, average, minimum, and maximum values.
  name: ServiceNow Aggregate Statistics API
  phrasing_intents:
  - id: getAggregateStats
    intent: Compute aggregate statistics for a table
    question: How do I get the average, sum and count of records in a table?
  phrasing_ops: 1
  slug: servicenow-aggregate-statistics-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for uploading, retrieving, listing, and deleting file attachments on ServiceNow records.
  name: ServiceNow Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List file attachments
    question: Which files are attached to a record in ServiceNow?
  - id: getAttachment
    intent: Get an attachment's metadata
    question: What are the details of one attachment?
  - id: deleteAttachment
    intent: Delete an attachment
    question: How do I remove a file attachment from a record?
  - id: downloadAttachmentFile
    intent: Download an attachment's file
    question: Can I download the actual file behind an attachment?
  - id: uploadAttachmentBinary
    intent: Upload a file as a binary stream
    question: How do I attach a file to a record by sending it as raw bytes?
  - id: uploadAttachmentMultipart
    intent: Upload a file via multipart form
    question: Can I upload a file using multipart form-data, like a browser form?
  phrasing_ops: 6
  slug: servicenow-attachments-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing the shopping cart and submitting orders.
  name: ServiceNow Cart API
  phrasing_intents:
  - id: addItemToCart
    intent: Add a catalog item to the cart
    question: How do I add a software license to my cart with a quantity?
  - id: orderItemNow
    intent: Order a catalog item immediately
    question: Can I order a catalog item without adding it to the cart?
  - id: getCart
    intent: View the current shopping cart
    question: What items are in my current cart?
  - id: emptyCart
    intent: Empty the shopping cart
    question: How do I clear everything out of my cart?
  - id: submitCartOrder
    intent: Submit the cart as a service request
    question: How do I turn everything in my cart into a service request?
  phrasing_ops: 5
  slug: servicenow-cart-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for retrieving catalog item details and variables.
  name: ServiceNow Catalog Items API
  phrasing_intents:
  - id: listCatalogItems
    intent: List catalog items
    question: Which catalog items are available to users?
  - id: getCatalogItem
    intent: Get a catalog item
    question: What variables and pricing does a catalog item have?
  phrasing_ops: 2
  slug: servicenow-catalog-items-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for browsing and retrieving service catalogs.
  name: ServiceNow Catalogs API
  phrasing_intents:
  - id: listCatalogs
    intent: List service catalogs
    question: Which service catalogs are available on my ServiceNow instance?
  - id: getCatalog
    intent: Get a service catalog and its categories
    question: What categories are in a particular service catalog?
  phrasing_ops: 2
  slug: servicenow-catalogs-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for browsing catalog categories.
  name: ServiceNow Categories API
  phrasing_intents:
  - id: getCategory
    intent: Get a catalog category
    question: What does a particular service catalog category contain?
  phrasing_ops: 1
  slug: servicenow-categories-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing tasks associated with change requests.
  name: ServiceNow Change Tasks API
  phrasing_intents:
  - id: listChangeTasks
    intent: List tasks on a change request
    question: What tasks are assigned to a change request?
  - id: createChangeTask
    intent: Add a task to a change request
    question: How do I add a task to a change request?
  phrasing_ops: 2
  slug: servicenow-change-tasks-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for retrieving configuration item instances from the CMDB by class name.
  name: ServiceNow CMDB Instances API
  phrasing_intents:
  - id: listCmdbInstances
    intent: List configuration items of a class
    question: Which servers are in my CMDB?
  - id: getCmdbInstance
    intent: Get a configuration item
    question: What are the full details of one server in the CMDB?
  phrasing_ops: 2
  slug: servicenow-cmdb-instances-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing Customer Service Management contacts
  name: ServiceNow Contact API
  phrasing_intents:
  - id: getContacts
    intent: List customer service contacts
    question: How do I find all the contacts in my customer service database?
  - id: createContact
    intent: Create a customer service contact
    question: How do I add a new contact to customer service management?
  - id: getContactById
    intent: Get one customer service contact
    question: How do I look up a single contact by sys_id?
  phrasing_ops: 3
  slug: servicenow-contact-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing emergency change requests that require expedited processing.
  name: ServiceNow Emergency Changes API
  phrasing_intents:
  - id: listEmergencyChanges
    intent: List emergency change requests
    question: Which emergency changes have been raised for urgent IT changes?
  - id: createEmergencyChange
    intent: Raise an emergency change request
    question: How do I raise an emergency change for a critical system outage?
  phrasing_ops: 2
  slug: servicenow-emergency-changes-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for inserting records into import set staging tables and triggering transform map processing.
  name: ServiceNow Import Sets API
  phrasing_intents:
  - id: insertImportSetRecord
    intent: Insert one record into an import set staging table
    question: How do I push a single record into an import set staging table?
  - id: insertMultipleImportSetRecords
    intent: Insert many records into an import set staging table
    question: Can I bulk insert several records into an import set staging table at once?
  phrasing_ops: 2
  slug: servicenow-import-sets-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing normal change requests that require full review and approval before implementation.
  name: ServiceNow Normal Changes API
  phrasing_intents:
  - id: listNormalChanges
    intent: List normal change requests
    question: Which normal changes are in progress or scheduled?
  - id: createNormalChange
    intent: Create a normal change request
    question: How do I open a normal change request that needs full assessment and approval?
  - id: getNormalChange
    intent: Get a normal change request
    question: What are the details of one normal change request?
  - id: updateNormalChange
    intent: Update a normal change request
    question: Can I change the implementation plan on a normal change after it's created?
  phrasing_ops: 4
  slug: servicenow-normal-changes-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing standard change requests based on pre-approved templates.
  name: ServiceNow Standard Changes API
  phrasing_intents:
  - id: listStandardChanges
    intent: List standard change requests
    question: Which standard changes have been created from pre-approved templates?
  - id: createStandardChange
    intent: Create a standard change from a template
    question: How do I create a standard change using a pre-approved template?
  phrasing_ops: 2
  slug: servicenow-standard-changes-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for creating, reading, updating, and deleting records in ServiceNow tables.
  name: ServiceNow Table Records API
  phrasing_intents:
  - id: listRecords
    intent: List records in a table
    question: How do I pull all incidents from a table?
  - id: createRecord
    intent: Create a record in a table
    question: How do I add a new record to a ServiceNow table?
  - id: getRecord
    intent: Retrieve a record by sys_id
    question: How do I fetch one record from a table by its sys_id?
  - id: updateRecord
    intent: Replace a record's fields
    question: How do I overwrite all the fields of an existing record?
  - id: patchRecord
    intent: Partially update a record
    question: How do I change just a few fields of a record without resending the rest?
  - id: deleteRecord
    intent: Delete a record
    question: How do I permanently delete a record from a table?
  phrasing_ops: 6
  slug: servicenow-table-records-api
- baseURL: https://{instance}.service-now.com/api/now/table
  baseurl_source: declared
  description: Operations for managing trouble tickets (Cases, Incidents, and Service Problem Cases)
  name: ServiceNow Trouble Ticket API
  phrasing_intents:
  - id: getTroubleTickets
    intent: List trouble tickets
    question: What trouble tickets are open right now?
  - id: createTroubleTicket
    intent: Open a trouble ticket
    question: How do I open a trouble ticket for a customer issue?
  - id: getTroubleTicketById
    intent: Get a trouble ticket
    question: What is the status of a specific trouble ticket?
  - id: updateTroubleTicket
    intent: Update a trouble ticket
    question: Can I change the status of an existing trouble ticket?
  phrasing_ops: 4
  slug: servicenow-trouble-ticket-api
arazzos:
- description: Find an incident by number, read it, then append a work note and reassign it.
  name: ServiceNow Add Incident Work Note
  slug: servicenow-add-incident-worknote-workflow
- description: Find the oldest unassigned task on a table, claim it, then mark it work in progress.
  name: ServiceNow Assign Open Task
  slug: servicenow-assign-open-tasks-workflow
- description: Insert multiple records into an import set staging table, then verify the first transformed row.
  name: ServiceNow Bulk Import Records
  slug: servicenow-bulk-import-records-workflow
- description: Add a catalog item to the cart, review the cart contents, then submit the order.
  name: ServiceNow Cart Checkout
  slug: servicenow-cart-checkout-workflow
- description: Create a change task on a change, list the change's tasks, then update the task.
  name: ServiceNow Add Task to Change Request
  slug: servicenow-change-add-task-workflow
- description: Find a problem by number, read it, then close it with a resolution code and notes.
  name: ServiceNow Close Problem
  slug: servicenow-close-problem-workflow
- description: Create a normal change request, read it back, then move it through approval.
  name: ServiceNow Create and Approve Normal Change
  slug: servicenow-create-change-request-then-approve-workflow
- description: Create an emergency change request, read it back, then attach an implementation task.
  name: ServiceNow Create Emergency Change With Task
  slug: servicenow-create-emergency-change-workflow
- description: Create an incident via the Table API, read it back, then update its state and assignment.
  name: ServiceNow Create Incident Then Triage
  slug: servicenow-create-incident-then-update-workflow
- description: Read a source incident, open a problem record from it, then link the incident to the problem.
  name: ServiceNow Create Problem From Incident
  slug: servicenow-create-problem-from-incident-workflow
- description: Create a trouble ticket, read it back by id, then update its status and severity.
  name: ServiceNow Create Trouble Ticket Then Update
  slug: servicenow-create-trouble-ticket-then-update-workflow
- description: Find an open trouble ticket by type, read it, then raise its severity to escalate.
  name: ServiceNow Escalate Trouble Ticket
  slug: servicenow-escalate-trouble-ticket-workflow
- description: Insert a record into an import set staging table, then read the transformed target record.
  name: ServiceNow Import Set Load and Verify
  slug: servicenow-import-set-load-workflow
- description: Count open incidents grouped by priority, then list the matching backlog records.
  name: ServiceNow Incident Backlog Report
  slug: servicenow-incident-backlog-report-workflow
- description: Create an incident, attach a file to it via multipart upload, then confirm the attachment.
  name: ServiceNow Incident With Attachment
  slug: servicenow-incident-with-attachment-workflow
- description: Find a CI by name in a CMDB class, fetch its full record, then attach it to an incident.
  name: ServiceNow Link Configuration Item to Incident
  slug: servicenow-link-ci-to-incident-workflow
- description: Create a CSM contact, fetch it by its new sys_id, then open a welcome incident for it.
  name: ServiceNow Onboard Contact
  slug: servicenow-onboard-contact-workflow
- description: Look up a catalog item, read its details, then order it immediately.
  name: ServiceNow Order Catalog Item
  slug: servicenow-order-catalog-item-workflow
- description: Create a knowledge article draft on the kb_knowledge table, read it, then publish it.
  name: ServiceNow Publish Knowledge Article
  slug: servicenow-publish-knowledge-article-workflow
- description: Find an open incident by number, read it, then resolve it with a close code and notes.
  name: ServiceNow Resolve Incident
  slug: servicenow-resolve-incident-workflow
- description: List standard change models, create a change from a template, then read it back.
  name: ServiceNow Standard Change From Template
  slug: servicenow-standard-change-from-template-workflow
- description: Exercise the full Table API CRUD lifecycle — create, read, update, then delete a record.
  name: ServiceNow Table Record Lifecycle
  slug: servicenow-table-record-crud-workflow
- description: List CIs in a class, fetch one's full record, then update its attributes via the Table API.
  name: ServiceNow Update Configuration Item Attributes
  slug: servicenow-update-ci-attributes-workflow
- description: Find a CSM contact by email and update it if it exists, otherwise create it.
  name: ServiceNow Upsert Contact
  slug: servicenow-upsert-contact-workflow
artifact_total: 327
asyncapis:
- description: ServiceNow supports outbound event-driven integrations through business rules, event management, and outbound REST messages. When records are created, updated, or deleted in ServiceNow tables, busines
  name: ServiceNow Events and Notifications
  slug: servicenow-events-asyncapi
collections:
- collection_type: postman
  name: ServiceNow Contact API
  slug: postman-contact-api
- collection_type: postman
  name: ServiceNow Aggregate API
  slug: postman-servicenow-aggregate-api
- collection_type: postman
  name: ServiceNow Attachment API
  slug: postman-servicenow-attachment-api
- collection_type: postman
  name: ServiceNow Change Management API
  slug: postman-servicenow-change-management-api
- collection_type: postman
  name: ServiceNow CMDB Instance API
  slug: postman-servicenow-cmdb-instance-api
- collection_type: postman
  name: ServiceNow Import Set API
  slug: postman-servicenow-import-set-api
- collection_type: postman
  name: ServiceNow Service Catalog API
  slug: postman-servicenow-service-catalog-api
- collection_type: postman
  name: ServiceNow Table API
  slug: postman-servicenow-table-api
- collection_type: postman
  name: ServiceNow Trouble Ticket Open API
  slug: postman-trouble-ticket
- collection_type: open
  name: ServiceNow Aggregate API
  slug: open-servicenow-aggregate-api
- collection_type: open
  name: ServiceNow Aggregate Statistics API
  slug: open-servicenow-aggregate-statistics-api
- collection_type: open
  name: ServiceNow Attachment API
  slug: open-servicenow-attachment-api
- collection_type: open
  name: ServiceNow Attachments API
  slug: open-servicenow-attachments-api
- collection_type: open
  name: ServiceNow Cart API
  slug: open-servicenow-cart-api
- collection_type: open
  name: ServiceNow Catalog Items API
  slug: open-servicenow-catalog-items-api
- collection_type: open
  name: ServiceNow Catalogs API
  slug: open-servicenow-catalogs-api
- collection_type: open
  name: ServiceNow Categories API
  slug: open-servicenow-categories-api
- collection_type: open
  name: ServiceNow Change Management API
  slug: open-servicenow-change-management-api
- collection_type: open
  name: ServiceNow Change Tasks API
  slug: open-servicenow-change-tasks-api
- collection_type: open
  name: ServiceNow CMDB Instance API
  slug: open-servicenow-cmdb-instance-api
- collection_type: open
  name: ServiceNow CMDB Instances API
  slug: open-servicenow-cmdb-instances-api
- collection_type: open
  name: ServiceNow Contact API
  slug: open-servicenow-contact-api
- collection_type: open
  name: ServiceNow Emergency Changes API
  slug: open-servicenow-emergency-changes-api
- collection_type: open
  name: ServiceNow Import Set API
  slug: open-servicenow-import-set-api
- collection_type: open
  name: ServiceNow Import Sets API
  slug: open-servicenow-import-sets-api
- collection_type: open
  name: ServiceNow Normal Changes API
  slug: open-servicenow-normal-changes-api
- collection_type: open
  name: ServiceNow Service Catalog API
  slug: open-servicenow-service-catalog-api
- collection_type: open
  name: ServiceNow Standard Changes API
  slug: open-servicenow-standard-changes-api
- collection_type: open
  name: ServiceNow Table API
  slug: open-servicenow-table-api
- collection_type: open
  name: ServiceNow Table Records API
  slug: open-servicenow-table-records-api
- collection_type: open
  name: ServiceNow Trouble Ticket API
  slug: open-servicenow-trouble-ticket-api
common:
- group: commercial
  href: https://artifacts.apis.io/servicenow/finops/servicenow-finops.yml
  title: ''
  type: FinOps
  url: finops/servicenow-finops.yml
- group: operate
  href: https://artifacts.apis.io/servicenow/rate-limits/servicenow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/servicenow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/servicenow/plans/servicenow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicenow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/servicenow/rules/servicenow-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/servicenow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/servicenow/rules/servicenow-rules.yml
  title: ''
  type: Spectral
  url: rules/servicenow-rules.yml
- group: design
  href: https://artifacts.apis.io/servicenow/rules/servicenow-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/servicenow-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/servicenow/rules/servicenow-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/servicenow-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/servicenow/vocabulary/servicenow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/servicenow-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.servicenow.com/company/trust.html
- group: operate
  href: https://artifacts.apis.io/servicenow/lifecycle/servicenow-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/servicenow-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/servicenow/hosts/servicenow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicenow-hosts.yml
- group: other
  href: https://artifacts.apis.io/servicenow/vendors/servicenow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servicenow-vendors.yml
- group: other
  href: https://artifacts.apis.io/servicenow/capabilities/servicenow-capability-edges.yml
  title: ServiceNow Business Capability Map
  type: CapabilityMap
  url: capabilities/servicenow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/servicenow/agentic-access/servicenow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/servicenow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/servicenow/security/servicenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicenow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/servicenow/authentication/servicenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servicenow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/servicenow/scopes/servicenow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/servicenow-scopes.yml
- group: build
  href: https://artifacts.apis.io/servicenow/packages/servicenow-packages.yml
  title: ''
  type: Packages
  url: packages/servicenow-packages.yml
- group: build
  href: https://artifacts.apis.io/servicenow/cli/servicenow-cli.yml
  title: ''
  type: CLI
  url: cli/servicenow-cli.yml
- group: agent
  href: https://artifacts.apis.io/servicenow/mcp/servicenow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/servicenow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/servicenow/llms/servicenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicenow-llms.txt
- group: design
  href: https://artifacts.apis.io/servicenow/conformance/servicenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servicenow-conformance.yml
- group: design
  href: https://artifacts.apis.io/servicenow/errors/servicenow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/servicenow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/servicenow/lifecycle/servicenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/servicenow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/servicenow/conventions/servicenow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/servicenow-conventions.yml
- group: operate
  href: https://artifacts.apis.io/servicenow/changelog/servicenow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/servicenow-changelog.yml
- group: design
  href: https://artifacts.apis.io/servicenow/data-model/servicenow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/servicenow-data-model.yml
- group: start
  href: https://artifacts.apis.io/servicenow/sandbox/servicenow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/servicenow-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/servicenow/security/servicenow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/servicenow-trust-center.yml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-table-api-overlay.yaml
  title: ServiceNow Table API Overlay
  type: Overlay
  url: overlays/servicenow-table-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-aggregate-api-overlay.yaml
  title: ServiceNow Aggregate API Overlay
  type: Overlay
  url: overlays/servicenow-aggregate-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-attachment-api-overlay.yaml
  title: ServiceNow Attachment API Overlay
  type: Overlay
  url: overlays/servicenow-attachment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-change-management-api-overlay.yaml
  title: ServiceNow Change Management API Overlay
  type: Overlay
  url: overlays/servicenow-change-management-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-cmdb-instance-api-overlay.yaml
  title: ServiceNow CMDB Instance API Overlay
  type: Overlay
  url: overlays/servicenow-cmdb-instance-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-import-set-api-overlay.yaml
  title: ServiceNow Import Set API Overlay
  type: Overlay
  url: overlays/servicenow-import-set-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-service-catalog-api-overlay.yaml
  title: ServiceNow Service Catalog API Overlay
  type: Overlay
  url: overlays/servicenow-service-catalog-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-contact-api-overlay.yaml
  title: ServiceNow Contact API Overlay
  type: Overlay
  url: overlays/servicenow-contact-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/servicenow/overlays/servicenow-trouble-ticket-overlay.yaml
  title: ServiceNow Trouble Ticket API Overlay
  type: Overlay
  url: overlays/servicenow-trouble-ticket-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/servicenow/overview
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-add-incident-worknote-workflow.yml
  title: ServiceNow Add Incident Work Note
  type: Arazzo
  url: arazzo/servicenow-add-incident-worknote-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-assign-open-tasks-workflow.yml
  title: ServiceNow Assign Open Task
  type: Arazzo
  url: arazzo/servicenow-assign-open-tasks-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-bulk-import-records-workflow.yml
  title: ServiceNow Bulk Import Records
  type: Arazzo
  url: arazzo/servicenow-bulk-import-records-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-cart-checkout-workflow.yml
  title: ServiceNow Cart Checkout
  type: Arazzo
  url: arazzo/servicenow-cart-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-change-add-task-workflow.yml
  title: ServiceNow Add Task to Change Request
  type: Arazzo
  url: arazzo/servicenow-change-add-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-close-problem-workflow.yml
  title: ServiceNow Close Problem
  type: Arazzo
  url: arazzo/servicenow-close-problem-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-create-change-request-then-approve-workflow.yml
  title: ServiceNow Create and Approve Normal Change
  type: Arazzo
  url: arazzo/servicenow-create-change-request-then-approve-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-create-emergency-change-workflow.yml
  title: ServiceNow Create Emergency Change With Task
  type: Arazzo
  url: arazzo/servicenow-create-emergency-change-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-create-incident-then-update-workflow.yml
  title: ServiceNow Create Incident Then Triage
  type: Arazzo
  url: arazzo/servicenow-create-incident-then-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-create-problem-from-incident-workflow.yml
  title: ServiceNow Create Problem From Incident
  type: Arazzo
  url: arazzo/servicenow-create-problem-from-incident-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-create-trouble-ticket-then-update-workflow.yml
  title: ServiceNow Create Trouble Ticket Then Update
  type: Arazzo
  url: arazzo/servicenow-create-trouble-ticket-then-update-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-escalate-trouble-ticket-workflow.yml
  title: ServiceNow Escalate Trouble Ticket
  type: Arazzo
  url: arazzo/servicenow-escalate-trouble-ticket-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-import-set-load-workflow.yml
  title: ServiceNow Import Set Load and Verify
  type: Arazzo
  url: arazzo/servicenow-import-set-load-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-incident-backlog-report-workflow.yml
  title: ServiceNow Incident Backlog Report
  type: Arazzo
  url: arazzo/servicenow-incident-backlog-report-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-incident-with-attachment-workflow.yml
  title: ServiceNow Incident With Attachment
  type: Arazzo
  url: arazzo/servicenow-incident-with-attachment-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-link-ci-to-incident-workflow.yml
  title: ServiceNow Link Configuration Item to Incident
  type: Arazzo
  url: arazzo/servicenow-link-ci-to-incident-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-onboard-contact-workflow.yml
  title: ServiceNow Onboard Contact
  type: Arazzo
  url: arazzo/servicenow-onboard-contact-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-order-catalog-item-workflow.yml
  title: ServiceNow Order Catalog Item
  type: Arazzo
  url: arazzo/servicenow-order-catalog-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-publish-knowledge-article-workflow.yml
  title: ServiceNow Publish Knowledge Article
  type: Arazzo
  url: arazzo/servicenow-publish-knowledge-article-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-resolve-incident-workflow.yml
  title: ServiceNow Resolve Incident
  type: Arazzo
  url: arazzo/servicenow-resolve-incident-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-standard-change-from-template-workflow.yml
  title: ServiceNow Standard Change From Template
  type: Arazzo
  url: arazzo/servicenow-standard-change-from-template-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-table-record-crud-workflow.yml
  title: ServiceNow Table Record Lifecycle
  type: Arazzo
  url: arazzo/servicenow-table-record-crud-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-update-ci-attributes-workflow.yml
  title: ServiceNow Update Configuration Item Attributes
  type: Arazzo
  url: arazzo/servicenow-update-ci-attributes-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/arazzo/servicenow-upsert-contact-workflow.yml
  title: ServiceNow Upsert Contact
  type: Arazzo
  url: arazzo/servicenow-upsert-contact-workflow.yml
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-context.jsonld
  title: ServiceNow JSON-LD Context
  type: JSONLD
  url: json-ld/servicenow-context.jsonld
- group: docs
  href: https://artifacts.apis.io/servicenow/json-schema/servicenow-incident-schema.json
  title: ServiceNow Incident Schema
  type: JSONSchema
  url: json-schema/servicenow-incident-schema.json
- group: docs
  href: https://artifacts.apis.io/servicenow/json-schema/servicenow-change-request-schema.json
  title: ServiceNow Change Request Schema
  type: JSONSchema
  url: json-schema/servicenow-change-request-schema.json
- group: docs
  href: https://artifacts.apis.io/servicenow/json-schema/servicenow-configuration-item-schema.json
  title: ServiceNow Configuration Item Schema
  type: JSONSchema
  url: json-schema/servicenow-configuration-item-schema.json
- group: docs
  href: https://artifacts.apis.io/servicenow/json-schema/servicenow-catalog-request-schema.json
  title: ServiceNow Catalog Request Schema
  type: JSONSchema
  url: json-schema/servicenow-catalog-request-schema.json
- group: docs
  href: https://artifacts.apis.io/servicenow/json-schema/servicenow-user-schema.json
  title: ServiceNow User Schema
  type: JSONSchema
  url: json-schema/servicenow-user-schema.json
- group: company
  title: Website
  type: Website
  url: https://www.servicenow.com/
- group: start
  title: Developer Portal
  type: Portal
  url: https://developer.servicenow.com
- group: company
  title: Developer blog - ServiceNow Community
  type: Blog
  url: https://www.servicenow.com/community/developer-blog/bg-p/developer-blog
- group: other
  title: Events - ServiceNow Community
  type: Events
  url: https://www.servicenow.com/community/events/ct-p/TopLevel_Events
- group: operate
  title: Developer forum - ServiceNow Community
  type: Forums
  url: https://www.servicenow.com/community/developer-forum/bd-p/developer-forum
- group: operate
  title: Community
  type: Community
  url: https://www.servicenow.com/community/
- group: docs
  title: Product Documentation | ServiceNow
  type: Documentation
  url: https://www.servicenow.com/docs/
- group: docs
  title: REST API Reference
  type: APIReference
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/concept/c_RESTAPI.html
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developer.servicenow.com/dev.do#!/learn/learning-plans/tokyo/new_to_servicenow/app_store_learnv2_rest_tokyo_rest_api_explorer
- group: auth
  title: OAuth 2.0 Authentication
  type: Authentication
  url: https://www.servicenow.com/docs/bundle/yokohama-platform-security/page/administer/security/concept/c_OAuthApplications.html
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/concept/c_RESTAPI.html
- group: operate
  title: ServiceNow Status
  type: StatusPage
  url: https://status.servicenow.com
- group: operate
  title: Support
  type: Support
  url: https://support.servicenow.com
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.servicenow.com/products/pricing.html
- group: commercial
  title: Website terms of use - ServiceNow
  type: TermsOfService
  url: https://www.servicenow.com/terms-of-use.html
- group: commercial
  title: Website and Events Privacy Statement - ServiceNow
  type: PrivacyPolicy
  url: https://www.servicenow.com/privacy-statement.html
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://www.servicenow.com/docs/bundle/yokohama-release-notes/page/release-notes/family-release-notes.html
- group: build
  title: ServiceNow GitHub Organization
  type: GitHubOrganization
  url: https://github.com/ServiceNow
- group: build
  title: ServiceNow Developer Program GitHub
  type: GitHubOrganization
  url: https://github.com/ServiceNowDevProgram
- group: build
  title: ServiceNow SDK
  type: GitHubRepository
  url: https://github.com/ServiceNow/sdk
- group: build
  title: ServiceNow SDK on npm
  type: SDKs
  url: https://www.npmjs.com/package/@servicenow/sdk
- group: docs
  title: ServiceNow SDK Documentation
  type: Documentation
  url: https://www.servicenow.com/docs/bundle/yokohama-application-development/page/build/servicenow-sdk/concept/servicenow-sdk-landing.html
- group: operate
  title: ServiceNow on Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/servicenow
- group: start
  title: Developer Portal Sign Up
  type: Signup
  url: https://developer.servicenow.com/dev.do
- group: start
  title: Developer Portal Login
  type: Login
  url: https://developer.servicenow.com/dev.do
- group: learn
  title: ServiceNow on YouTube
  type: YouTube
  url: https://www.youtube.com/user/serviceaborad
- group: operate
  title: Inbound REST API Rate Limiting
  type: RateLimits
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/concept/inbound-REST-API-rate-limiting.html
- group: docs
  title: REST API Explorer
  type: Documentation
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/concept/use-REST-API-Explorer.html
- group: docs
  title: Export OpenAPI Specification
  type: Documentation
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/task/export-openapi-specification.html
- group: build
  title: PySNC - Python API for ServiceNow
  type: GitHubRepository
  url: https://github.com/ServiceNow/PySNC
- group: build
  title: PySNC on PyPI
  type: SDKs
  url: https://pypi.org/project/pysnc/
- group: docs
  title: PySNC Documentation
  type: Documentation
  url: https://servicenow.github.io/PySNC/
- group: auth
  title: Enable OAuth with Inbound REST
  type: Authentication
  url: https://www.servicenow.com/docs/bundle/yokohama-api-reference/page/integrate/inbound-rest/task/t_EnableOAuthWithREST.html
- group: other
  title: ServiceNow on X
  type: X
  url: https://x.com/ServiceNow
- group: company
  title: ServiceNow on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/servicenow
- group: start
  title: Training and Certifications
  type: GettingStarted
  url: https://www.servicenow.com/university/training-and-certification.html
- group: docs
  title: APIs and Integration Tools
  type: Documentation
  url: https://www.servicenow.com/products/api-integrations.html
- group: docs
  title: Yokohama REST API Reference
  type: APIReference
  url: https://developer.servicenow.com/dev.do#!/reference/api/yokohama/rest/
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/contact-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contact-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-aggregate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-aggregate-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-attachment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-attachment-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-change-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-change-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-cmdb-instance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-cmdb-instance-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-import-set-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-import-set-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-service-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-service-catalog-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/servicenow-table-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/servicenow-table-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/json-ld/trouble-ticket-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trouble-ticket-context.jsonld
- group: design
  href: https://artifacts.apis.io/servicenow/rules/servicenow-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/servicenow-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/servicenow/vocabulary/servicenow-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/servicenow-vocabulary.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ServiceNow/saai-skill-feedback
- group: company
  title: ''
  type: Blog
  url: https://www.servicenow.com/blogs.html
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/servicenowdevprogram/ServiceNow-SDK-CC-Starter
created: '2025-01-08'
description: ServiceNow provides cloud-based platform services that automate enterprise IT operations.
examples:
- key_count: 56
  name: Contact Contact Create Example
  slug: contact-contact-create-example
- key_count: 65
  name: Contact Contact Example
  slug: contact-contact-example
- key_count: 1
  name: Contact Error Example
  slug: contact-error-example
- key_count: 2
  name: ServiceNow Aggregate Aggregate Result Example
  slug: servicenow-aggregate-aggregate-result-example
- key_count: 1
  name: ServiceNow Aggregate Error Example
  slug: servicenow-aggregate-error-example
- key_count: 16
  name: ServiceNow Attachment Attachment Example
  slug: servicenow-attachment-attachment-example
- key_count: 1
  name: ServiceNow Attachment Error Example
  slug: servicenow-attachment-error-example
- key_count: 21
  name: ServiceNow Change Management Change Request Example
  slug: servicenow-change-management-change-request-example
- key_count: 16
  name: ServiceNow Change Management Change Request Input Example
  slug: servicenow-change-management-change-request-input-example
- key_count: 8
  name: ServiceNow Change Management Change Task Example
  slug: servicenow-change-management-change-task-example
- key_count: 6
  name: ServiceNow Change Management Change Task Input Example
  slug: servicenow-change-management-change-task-input-example
- key_count: 1
  name: ServiceNow Change Management Error Example
  slug: servicenow-change-management-error-example
- key_count: 26
  name: ServiceNow Cmdb Instance Cmdb Instance Example
  slug: servicenow-cmdb-instance-cmdb-instance-example
- key_count: 2
  name: ServiceNow Cmdb Instance Cmdb Instance Summary Example
  slug: servicenow-cmdb-instance-cmdb-instance-summary-example
- key_count: 1
  name: ServiceNow Cmdb Instance Error Example
  slug: servicenow-cmdb-instance-error-example
- key_count: 1
  name: ServiceNow Import Set Error Example
  slug: servicenow-import-set-error-example
- key_count: 0
  name: ServiceNow Import Set Import Set Input Example
  slug: servicenow-import-set-import-set-input-example
- key_count: 10
  name: ServiceNow Import Set Import Set Result Example
  slug: servicenow-import-set-import-set-result-example
- key_count: 2
  name: ServiceNow Service Catalog Cart Example
  slug: servicenow-service-catalog-cart-example
- key_count: 4
  name: ServiceNow Service Catalog Cart Item Example
  slug: servicenow-service-catalog-cart-item-example
- key_count: 2
  name: ServiceNow Service Catalog Cart Item Input Example
  slug: servicenow-service-catalog-cart-item-input-example
- key_count: 5
  name: ServiceNow Service Catalog Catalog Example
  slug: servicenow-service-catalog-catalog-example
- key_count: 10
  name: ServiceNow Service Catalog Catalog Item Detail Example
  slug: servicenow-service-catalog-catalog-item-detail-example
- key_count: 6
  name: ServiceNow Service Catalog Catalog Item Example
  slug: servicenow-service-catalog-catalog-item-example
- key_count: 6
  name: ServiceNow Service Catalog Catalog Variable Example
  slug: servicenow-service-catalog-catalog-variable-example
- key_count: 5
  name: ServiceNow Service Catalog Category Example
  slug: servicenow-service-catalog-category-example
- key_count: 1
  name: ServiceNow Service Catalog Error Example
  slug: servicenow-service-catalog-error-example
- key_count: 3
  name: ServiceNow Service Catalog Order Result Example
  slug: servicenow-service-catalog-order-result-example
- key_count: 1
  name: ServiceNow Table Error Example
  slug: servicenow-table-error-example
- key_count: 8
  name: ServiceNow Table Record Example
  slug: servicenow-table-record-example
- key_count: 0
  name: ServiceNow Table Record Input Example
  slug: servicenow-table-record-input-example
- key_count: 1
  name: Trouble Ticket Channel Example
  slug: trouble-ticket-channel-example
- key_count: 1
  name: Trouble Ticket Channel Input Example
  slug: trouble-ticket-channel-input-example
- key_count: 1
  name: Trouble Ticket Error Example
  slug: trouble-ticket-error-example
- key_count: 4
  name: Trouble Ticket Note Example
  slug: trouble-ticket-note-example
- key_count: 2
  name: Trouble Ticket Note Input Example
  slug: trouble-ticket-note-input-example
- key_count: 6
  name: Trouble Ticket Related Entity Example
  slug: trouble-ticket-related-entity-example
- key_count: 2
  name: Trouble Ticket Related Entity Input Example
  slug: trouble-ticket-related-entity-input-example
- key_count: 3
  name: Trouble Ticket Related Party Example
  slug: trouble-ticket-related-party-example
- key_count: 2
  name: Trouble Ticket Related Party Input Example
  slug: trouble-ticket-related-party-input-example
- key_count: 9
  name: Trouble Ticket Trouble Ticket Create Example
  slug: trouble-ticket-trouble-ticket-create-example
- key_count: 14
  name: Trouble Ticket Trouble Ticket Example
  slug: trouble-ticket-trouble-ticket-example
- key_count: 8
  name: Trouble Ticket Trouble Ticket Update Example
  slug: trouble-ticket-trouble-ticket-update-example
features:
- description: Universal Table API for CRUD operations on any ServiceNow table including incidents, changes, and custom tables.
  name: Table-Driven Architecture
- description: Complete ITSM capabilities with dedicated APIs for incident, change, problem, and knowledge management.
  name: IT Service Management
- description: CMDB APIs for managing configuration items, relationships, and service mappings with identification and reconciliation.
  name: Configuration Management Database
- description: Service Catalog APIs for browsing items, submitting requests, and managing cart operations.
  name: Service Catalog And Self-Service
- description: CSM APIs for cases, contacts, accounts, and consumer management with omnichannel routing.
  name: Customer Service Management
- description: AWA APIs for intelligent work routing, agent management, and capacity-based assignment.
  name: Advanced Work Assignment
- description: Bot Integration APIs for connecting external messaging platforms with ServiceNow conversational AI.
  name: Virtual Agent Integration
- description: CI/CD and DevOps APIs for automated application deployment, testing, and change velocity management.
  name: CI/CD And DevOps
- description: Event Management APIs for ingesting alerts and events from external monitoring systems.
  name: Event Management
- description: ML-powered APIs for automated classification, assignment, and prioritization of records.
  name: Predictive Intelligence
finops:
- has_sources: true
  method: generated
  name: ServiceNow Finops
  primary_unit: ''
  service_category: Enterprise Workflow / Now Platform
  slug: servicenow-finops
  template: false
graphqls:
- description: The ServiceNow GraphQL API framework allows developers to create custom GraphQL API schemas on the Now Platform for querying record data from components or external systems. It supports defining resol
  name: ServiceNow GraphQL API
  slug: servicenow-graphql
image: https://www.servicenow.com/content/dam/servicenow-assets/images/meganav/servicenow-logo.svg
integrations:
- description: Bidirectional synchronization of incidents and issues between ServiceNow and Atlassian Jira.
  name: Jira
- description: Virtual Agent and notification integration for managing IT requests directly from Microsoft Teams.
  name: Microsoft Teams
- description: Conversational IT support and incident management through Slack channel integrations.
  name: Slack
- description: CI/CD pipeline integration for automated change request creation and deployment tracking.
  name: Jenkins
- description: DevOps pipeline integration for change velocity and automated deployment workflows.
  name: Azure DevOps
- description: Event and alert ingestion from Splunk for centralized IT operations monitoring.
  name: Splunk
- description: Incident alerting and on-call management integration for streamlined incident response.
  name: PagerDuty
- description: Cloud resource discovery and CMDB synchronization for AWS infrastructure management.
  name: AWS
json_schemas:
- name: ContactCreate
  property_count: 56
  slug: contact-contact-create
- name: Contact
  property_count: 65
  slug: contact-contact
- name: Error
  property_count: 1
  slug: contact-error
- name: AggregateResult
  property_count: 2
  slug: servicenow-aggregate-aggregate-result
- name: Error
  property_count: 1
  slug: servicenow-aggregate-error
- name: AggregateResult
  property_count: 2
  slug: servicenow-aggregate-result
- name: Attachment
  property_count: 16
  slug: servicenow-attachment-attachment
- name: Error
  property_count: 1
  slug: servicenow-attachment-error
- name: Attachment
  property_count: 16
  slug: servicenow-attachment
- name: CartItemInput
  property_count: 2
  slug: servicenow-cart-item-input
- name: CartItem
  property_count: 4
  slug: servicenow-cart-item
- name: Cart
  property_count: 2
  slug: servicenow-cart
- name: CatalogItemDetail
  property_count: 10
  slug: servicenow-catalog-item-detail
- name: CatalogItem
  property_count: 6
  slug: servicenow-catalog-item
- name: ServiceNow Catalog Request
  property_count: 17
  slug: servicenow-catalog-request
- name: Catalog
  property_count: 5
  slug: servicenow-catalog
- name: Category
  property_count: 5
  slug: servicenow-category
- name: ChangeRequestInput
  property_count: 16
  slug: servicenow-change-management-change-request-input
- name: ChangeRequest
  property_count: 21
  slug: servicenow-change-management-change-request
- name: ChangeTaskInput
  property_count: 6
  slug: servicenow-change-management-change-task-input
- name: ChangeTask
  property_count: 8
  slug: servicenow-change-management-change-task
- name: Error
  property_count: 1
  slug: servicenow-change-management-error
- name: ChangeRequestInput
  property_count: 16
  slug: servicenow-change-request-input
- name: ServiceNow Change Request
  property_count: 39
  slug: servicenow-change-request
- name: ChangeTaskInput
  property_count: 6
  slug: servicenow-change-task-input
- name: ChangeTask
  property_count: 8
  slug: servicenow-change-task
- name: CmdbInstance
  property_count: 26
  slug: servicenow-cmdb-instance-cmdb-instance
- name: CmdbInstanceSummary
  property_count: 2
  slug: servicenow-cmdb-instance-cmdb-instance-summary
- name: Error
  property_count: 1
  slug: servicenow-cmdb-instance-error
- name: CmdbInstance
  property_count: 26
  slug: servicenow-cmdb-instance
- name: CmdbInstanceSummary
  property_count: 2
  slug: servicenow-cmdb-instance-summary
- name: ServiceNow Configuration Item
  property_count: 44
  slug: servicenow-configuration-item
- name: ContactCreate
  property_count: 56
  slug: servicenow-contact-create
- name: Contact
  property_count: 65
  slug: servicenow-contact
- name: Error
  property_count: 1
  slug: servicenow-import-set-error
- name: ImportSetInput
  property_count: 0
  slug: servicenow-import-set-import-set-input
- name: ImportSetResult
  property_count: 10
  slug: servicenow-import-set-import-set-result
- name: ImportSetInput
  property_count: 0
  slug: servicenow-import-set-input
- name: ImportSetResult
  property_count: 10
  slug: servicenow-import-set-result
- name: ServiceNow Incident
  property_count: 45
  slug: servicenow-incident
- name: OrderResult
  property_count: 3
  slug: servicenow-order-result
- name: RecordInput
  property_count: 0
  slug: servicenow-record-input
- name: Record
  property_count: 8
  slug: servicenow-record
- name: CartItemInput
  property_count: 2
  slug: servicenow-service-catalog-cart-item-input
- name: CartItem
  property_count: 4
  slug: servicenow-service-catalog-cart-item
- name: Cart
  property_count: 2
  slug: servicenow-service-catalog-cart
- name: CatalogItemDetail
  property_count: 10
  slug: servicenow-service-catalog-catalog-item-detail
- name: CatalogItem
  property_count: 6
  slug: servicenow-service-catalog-catalog-item
- name: Catalog
  property_count: 5
  slug: servicenow-service-catalog-catalog
- name: CatalogVariable
  property_count: 6
  slug: servicenow-service-catalog-catalog-variable
- name: Category
  property_count: 5
  slug: servicenow-service-catalog-category
- name: Error
  property_count: 1
  slug: servicenow-service-catalog-error
- name: OrderResult
  property_count: 3
  slug: servicenow-service-catalog-order-result
- name: Error
  property_count: 1
  slug: servicenow-table-error
- name: RecordInput
  property_count: 0
  slug: servicenow-table-record-input
- name: Record
  property_count: 8
  slug: servicenow-table-record
- name: TroubleTicketCreate
  property_count: 9
  slug: servicenow-trouble-ticket-create
- name: TroubleTicket
  property_count: 14
  slug: servicenow-trouble-ticket
- name: TroubleTicketUpdate
  property_count: 8
  slug: servicenow-trouble-ticket-update
- name: ServiceNow User
  property_count: 30
  slug: servicenow-user
- name: ChannelInput
  property_count: 1
  slug: trouble-ticket-channel-input
- name: Channel
  property_count: 1
  slug: trouble-ticket-channel
- name: Error
  property_count: 1
  slug: trouble-ticket-error
- name: NoteInput
  property_count: 2
  slug: trouble-ticket-note-input
- name: Note
  property_count: 4
  slug: trouble-ticket-note
- name: RelatedEntityInput
  property_count: 2
  slug: trouble-ticket-related-entity-input
- name: RelatedEntity
  property_count: 6
  slug: trouble-ticket-related-entity
- name: RelatedPartyInput
  property_count: 2
  slug: trouble-ticket-related-party-input
- name: RelatedParty
  property_count: 3
  slug: trouble-ticket-related-party
- name: TroubleTicketCreate
  property_count: 9
  slug: trouble-ticket-trouble-ticket-create
- name: TroubleTicket
  property_count: 14
  slug: trouble-ticket-trouble-ticket
- name: TroubleTicketUpdate
  property_count: 8
  slug: trouble-ticket-trouble-ticket-update
json_structures:
- name: Contact Contact Create Structure
  property_count: 56
  slug: contact-contact-create-structure
- name: Contact Contact Structure
  property_count: 65
  slug: contact-contact-structure
- name: Contact Error Structure
  property_count: 1
  slug: contact-error-structure
- name: ServiceNow Aggregate Aggregate Result Structure
  property_count: 2
  slug: servicenow-aggregate-aggregate-result-structure
- name: ServiceNow Aggregate Error Structure
  property_count: 1
  slug: servicenow-aggregate-error-structure
- name: ServiceNow Attachment Attachment Structure
  property_count: 16
  slug: servicenow-attachment-attachment-structure
- name: ServiceNow Attachment Error Structure
  property_count: 1
  slug: servicenow-attachment-error-structure
- name: ServiceNow Change Management Change Request Input Structure
  property_count: 16
  slug: servicenow-change-management-change-request-input-structure
- name: ServiceNow Change Management Change Request Structure
  property_count: 21
  slug: servicenow-change-management-change-request-structure
- name: ServiceNow Change Management Change Task Input Structure
  property_count: 6
  slug: servicenow-change-management-change-task-input-structure
- name: ServiceNow Change Management Change Task Structure
  property_count: 8
  slug: servicenow-change-management-change-task-structure
- name: ServiceNow Change Management Error Structure
  property_count: 1
  slug: servicenow-change-management-error-structure
- name: ServiceNow Cmdb Instance Cmdb Instance Structure
  property_count: 26
  slug: servicenow-cmdb-instance-cmdb-instance-structure
- name: ServiceNow Cmdb Instance Cmdb Instance Summary Structure
  property_count: 2
  slug: servicenow-cmdb-instance-cmdb-instance-summary-structure
- name: ServiceNow Cmdb Instance Error Structure
  property_count: 1
  slug: servicenow-cmdb-instance-error-structure
- name: ServiceNow Import Set Error Structure
  property_count: 1
  slug: servicenow-import-set-error-structure
- name: ServiceNow Import Set Import Set Input Structure
  property_count: 0
  slug: servicenow-import-set-import-set-input-structure
- name: ServiceNow Import Set Import Set Result Structure
  property_count: 10
  slug: servicenow-import-set-import-set-result-structure
- name: ServiceNow Service Catalog Cart Item Input Structure
  property_count: 2
  slug: servicenow-service-catalog-cart-item-input-structure
- name: ServiceNow Service Catalog Cart Item Structure
  property_count: 4
  slug: servicenow-service-catalog-cart-item-structure
- name: ServiceNow Service Catalog Cart Structure
  property_count: 2
  slug: servicenow-service-catalog-cart-structure
- name: ServiceNow Service Catalog Catalog Item Detail Structure
  property_count: 10
  slug: servicenow-service-catalog-catalog-item-detail-structure
- name: ServiceNow Service Catalog Catalog Item Structure
  property_count: 6
  slug: servicenow-service-catalog-catalog-item-structure
- name: ServiceNow Service Catalog Catalog Structure
  property_count: 5
  slug: servicenow-service-catalog-catalog-structure
- name: ServiceNow Service Catalog Catalog Variable Structure
  property_count: 6
  slug: servicenow-service-catalog-catalog-variable-structure
- name: ServiceNow Service Catalog Category Structure
  property_count: 5
  slug: servicenow-service-catalog-category-structure
- name: ServiceNow Service Catalog Error Structure
  property_count: 1
  slug: servicenow-service-catalog-error-structure
- name: ServiceNow Service Catalog Order Result Structure
  property_count: 3
  slug: servicenow-service-catalog-order-result-structure
- name: ServiceNow Table Error Structure
  property_count: 1
  slug: servicenow-table-error-structure
- name: ServiceNow Table Record Input Structure
  property_count: 0
  slug: servicenow-table-record-input-structure
- name: ServiceNow Table Record Structure
  property_count: 8
  slug: servicenow-table-record-structure
- name: Trouble Ticket Channel Input Structure
  property_count: 1
  slug: trouble-ticket-channel-input-structure
- name: Trouble Ticket Channel Structure
  property_count: 1
  slug: trouble-ticket-channel-structure
- name: Trouble Ticket Error Structure
  property_count: 1
  slug: trouble-ticket-error-structure
- name: Trouble Ticket Note Input Structure
  property_count: 2
  slug: trouble-ticket-note-input-structure
- name: Trouble Ticket Note Structure
  property_count: 4
  slug: trouble-ticket-note-structure
- name: Trouble Ticket Related Entity Input Structure
  property_count: 2
  slug: trouble-ticket-related-entity-input-structure
- name: Trouble Ticket Related Entity Structure
  property_count: 6
  slug: trouble-ticket-related-entity-structure
- name: Trouble Ticket Related Party Input Structure
  property_count: 2
  slug: trouble-ticket-related-party-input-structure
- name: Trouble Ticket Related Party Structure
  property_count: 3
  slug: trouble-ticket-related-party-structure
- name: Trouble Ticket Trouble Ticket Create Structure
  property_count: 9
  slug: trouble-ticket-trouble-ticket-create-structure
- name: Trouble Ticket Trouble Ticket Structure
  property_count: 14
  slug: trouble-ticket-trouble-ticket-structure
- name: Trouble Ticket Trouble Ticket Update Structure
  property_count: 8
  slug: trouble-ticket-trouble-ticket-update-structure
jsonld:
- class_count: 0
  name: Contact Context
  property_count: 3
  slug: contact-context
- class_count: 0
  name: Servicenow Aggregate Context
  property_count: 2
  slug: servicenow-aggregate-context
- class_count: 0
  name: Servicenow Attachment Context
  property_count: 2
  slug: servicenow-attachment-context
- class_count: 0
  name: Servicenow Change Management Context
  property_count: 5
  slug: servicenow-change-management-context
- class_count: 0
  name: Servicenow Cmdb Instance Context
  property_count: 3
  slug: servicenow-cmdb-instance-context
- class_count: 7
  name: Servicenow Context
  property_count: 8
  slug: servicenow-context
- class_count: 0
  name: Servicenow Import Set Context
  property_count: 2
  slug: servicenow-import-set-context
- class_count: 0
  name: Servicenow Service Catalog Context
  property_count: 10
  slug: servicenow-service-catalog-context
- class_count: 0
  name: Servicenow Table Context
  property_count: 2
  slug: servicenow-table-context
- class_count: 0
  name: Trouble Ticket Context
  property_count: 12
  slug: trouble-ticket-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.servicenow.com over HTTP; 12 tools listed.
  name: ServiceNow MCP Server
  slug: servicenow
modified: '2026-06-20'
name: ServiceNow
nav: Providers
network: true
overview: 'ServiceNow publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Event Management Topic Open API, Aggregate Statistics API, Attachments API, and 60 more. Tagged areas include ServiceNow, Automation, Cloud Services, Digital Workflows, and Enterprise Platform.


  The ServiceNow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 10 JSON-LD contexts, and 4 Spectral governance rulesets.


  ServiceNow''s developer surface includes authentication, CLI, changelog, sandbox, developer portal, engineering blog, documentation, and 114 more developer resources.'
plans:
- name: ServiceNow Plans Pricing
  plan_count: 1
  slug: servicenow-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: ServiceNow Rate Limits
  slug: servicenow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: ServiceNow — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: servicenow-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: ServiceNow — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: servicenow-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ServiceNow API Rules
  rule_count: 16
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 2
  slug: servicenow-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: ServiceNow API Rules
  rule_count: 27
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 7
  slug: servicenow-spectral-rules
scopes:
- name: ServiceNow Scopes
  scope_count: 0
  slug: servicenow-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.78
  coverage:
    artifact_dirs: 47
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 63.1
    developer_ergonomics: 86.5
    discoverability: 69.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/servicenow/servicenow-2026-06-20T193735.png
security:
- kind: authentication
  name: ServiceNow Authentication
  slug: servicenow-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: ServiceNow Domain Security
  slug: servicenow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ServiceNow Trust Center
  slug: servicenow-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, ISO 27017, ISO 27018, FedRAMP (High P-ATO, first achieved 2019), IRAP
slug: servicenow
tags:
- ServiceNow
- Automation
- Cloud Services
- Digital Workflows
- Enterprise Platform
- ITSM
- Processes
- T1
- Workflow Automation
- Workflows
- A2A
use_cases:
- description: Automate incident creation, assignment, escalation, and resolution through Table and Predictive Intelligence APIs.
  name: Incident Management Automation
- description: Integrate external CI/CD pipelines with ServiceNow change management for automated change request workflows.
  name: Change Management Integration
- description: Keep the CMDB in sync with external discovery and monitoring tools using Identification and Reconciliation APIs.
  name: CMDB Synchronization
- description: Build custom portals that browse service catalogs, submit requests, and track order status.
  name: Self-Service Portal Integration
- description: Manage customer cases, contacts, and interactions across channels with CSM and Virtual Agent APIs.
  name: Customer Service Orchestration
- description: Ingest events and metrics from monitoring tools for centralized alert management and correlation.
  name: IT Operations Monitoring
- description: Load data from external sources using Import Set APIs with transform maps for automated field mapping.
  name: Data Migration And ETL
- description: Manage agent availability and route work items based on skills and capacity using AWA APIs.
  name: Workforce Optimization
website: https://www.servicenow.com/
---
