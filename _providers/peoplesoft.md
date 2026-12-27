---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: PeopleSoft Agentic Access
  operation_count: 60
  slug: peoplesoft-agentic-access
  summary_line: 60 operations · 15 acting
api_count: 21
apis:
- description: Framework for extracting and flattening PeopleSoft data for machine learning and analytics purposes. Uses PeopleSoft Search Framework technology with OpenSearch to build, index, and register data mode
  name: PeopleSoft Data Distribution Framework API
  slug: data-distribution-framework-api
- description: REST API for retrieving employee details by name or employee ID, and for looking up direct reports based on manager name or ID. Supports the Employee Directory chatbot skill and integration with exter
  name: PeopleSoft Employee Directory API
  slug: employee-directory-api
- description: REST API for creating, updating, and retrieving absence requests, viewing employee absence balances by type, and retrieving absence configuration rules. Supports Absence Management chatbot skill and s
  name: PeopleSoft Absence Management API
  slug: absence-management-api
- description: Delivered REST API endpoints for retrieving paycheck header details, earnings, deductions, taxes, direct deposits, employer paid benefits, garnishments, and year-end forms for North American payroll p
  name: PeopleSoft Payroll for North America API
  slug: payroll-for-north-america-api
- description: REST API endpoints for the Global Payroll skill, providing access to payroll data, product profile information, and chatbot framework resources for international payroll processing across multiple cou
  name: PeopleSoft Global Payroll API
  slug: global-payroll-api
- description: REST API for retrieving employee country and business partner contact details. Shared utility services used across all delivered HCM skills and integration scenarios.
  name: PeopleSoft HR Common Utility Services API
  slug: hr-common-utility-services-api
- description: 'Delivered REST API endpoints for expense report management including fetching expense reports by status, creation date, or sheet name, retrieving transaction details, managing wallet entries, expense '
  name: PeopleSoft Expenses API
  slug: expenses-api
- description: Delivered REST API endpoints for invoice and payment management including fetching disputed invoices, invoice status inquiries, payment status tracking, payment inquiries, and payment difference resol
  name: PeopleSoft eSettlements API
  slug: esettlements-api
- description: Delivered REST API endpoints for requisition management including retrieving requisitions for items, getting requester lists and names, and checking requisition status. Supports the full procure-to-pa
  name: PeopleSoft eProcurement API
  slug: eprocurement-api
- description: Comprehensive REST API for the Supplier Portal providing access to bid details, managed content such as announcements and events, overdue shipment tracking, purchase order acknowledgement, invoice and
  name: PeopleSoft Supplier Portal API
  slug: supplier-portal-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Accounts payable operations
  name: PeopleSoft Accounts Payable API
  phrasing_intents:
  - id: listVouchers
    intent: List accounts payable vouchers
    question: Which invoices have been paid in accounts payable?
  phrasing_ops: 1
  slug: peoplesoft-accounts-payable-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Accounts receivable operations
  name: PeopleSoft Accounts Receivable API
  phrasing_intents:
  - id: listARItems
    intent: List accounts receivable items
    question: Which customer invoices are still open in accounts receivable?
  phrasing_ops: 1
  slug: peoplesoft-accounts-receivable-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Admissions operations
  name: PeopleSoft Admissions API
  phrasing_intents:
  - id: listAdmissionApplications
    intent: List admission applications
    question: Which students have applied to our program?
  phrasing_ops: 1
  slug: peoplesoft-admissions-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Analytics and reporting operations
  name: PeopleSoft Analytics API
  phrasing_intents:
  - id: listAnalyticsReports
    intent: List performance analytics reports
    question: Which performance analytics reports are available?
  phrasing_ops: 1
  slug: peoplesoft-analytics-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Approval workflow operations
  name: PeopleSoft Approvals API
  phrasing_intents:
  - id: listPendingApprovals
    intent: List my pending approvals
    question: Which approval requests are waiting for me to act?
  - id: processApproval
    intent: Approve, deny or push back an approval
    question: How do I approve an approval request?
  phrasing_ops: 2
  slug: peoplesoft-approvals-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Benefits administration operations
  name: PeopleSoft Benefits API
  phrasing_intents:
  - id: listBenefitEnrollments
    intent: List benefit enrollments
    question: Which employees are enrolled in which benefits?
  phrasing_ops: 1
  slug: peoplesoft-benefits-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Branding and theme operations
  name: PeopleSoft Branding API
  phrasing_intents:
  - id: listThemes
    intent: List branding themes
    question: Which branding themes are available for my portal?
  phrasing_ops: 1
  slug: peoplesoft-branding-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Budget management operations
  name: PeopleSoft Budgets API
  phrasing_intents:
  - id: listBudgets
    intent: List budget definitions and data
    question: What budget definitions exist for a fiscal year?
  phrasing_ops: 1
  slug: peoplesoft-budgets-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Candidate and application operations
  name: PeopleSoft Candidates API
  phrasing_intents:
  - id: submitApplication
    intent: Apply for a job as a candidate
    question: How do I apply for a job through the candidate gateway?
  phrasing_ops: 1
  slug: peoplesoft-candidates-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Case management operations
  name: PeopleSoft Cases API
  phrasing_intents:
  - id: listCases
    intent: List support and service cases
    question: What support cases are open for a customer?
  - id: createCase
    intent: Open a new support case
    question: How do I open a new support case for a customer?
  phrasing_ops: 2
  slug: peoplesoft-cases-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Chatbot integration operations
  name: PeopleSoft Chatbot API
  phrasing_intents:
  - id: listIntents
    intent: List chatbot intents
    question: Which chatbot intents are configured for my bot?
  - id: fulfillIntent
    intent: Fulfill a chatbot intent
    question: How does the bot process a user's intent?
  phrasing_ops: 2
  slug: peoplesoft-chatbot-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Component interface operations
  name: PeopleSoft Component Interfaces API
  phrasing_intents:
  - id: getComponentData
    intent: Read a PeopleSoft component interface
    question: How do I read the data behind a PeopleSoft component interface?
  - id: createComponentData
    intent: Create a record via a PeopleSoft component interface
    question: How do I create a new record using a PeopleSoft component interface?
  - id: updateComponentData
    intent: Update a PeopleSoft component interface
    question: How do I change existing data through a PeopleSoft component interface?
  phrasing_ops: 3
  slug: peoplesoft-component-interfaces-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Content management operations
  name: PeopleSoft Content API
  phrasing_intents:
  - id: listContent
    intent: List portal content items
    question: What content items are published on the portal?
  - id: createContent
    intent: Create a portal content item
    question: How do I add a new page or announcement to the portal?
  phrasing_ops: 2
  slug: peoplesoft-content-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Customer data operations
  name: PeopleSoft Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I find a customer by name or ID?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up one customer's details?
  phrasing_ops: 2
  slug: peoplesoft-customers-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Employee data operations
  name: PeopleSoft Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Which employees work in a given department?
  - id: getEmployee
    intent: Get an employee's record
    question: What are the details of a specific employee?
  phrasing_ops: 2
  slug: peoplesoft-employees-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Enrollment operations
  name: PeopleSoft Enrollment API
  phrasing_intents:
  - id: listClasses
    intent: List class schedules and enrollment data
    question: What classes are offered in a given term?
  phrasing_ops: 1
  slug: peoplesoft-enrollment-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Environment provisioning and management
  name: PeopleSoft Environments API
  phrasing_intents:
  - id: listEnvironments
    intent: List provisioned PeopleSoft environments
    question: Which PeopleSoft environments have been provisioned on OCI?
  - id: provisionEnvironment
    intent: Provision a new PeopleSoft environment
    question: How do I provision a new PeopleSoft environment on OCI?
  phrasing_ops: 2
  slug: peoplesoft-environments-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Expense management operations
  name: PeopleSoft Expenses API
  phrasing_intents:
  - id: listExpenseReports
    intent: List expense reports
    question: Which expense reports have I submitted?
  phrasing_ops: 1
  slug: peoplesoft-expenses-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Financial aid operations
  name: PeopleSoft Financial Aid API
  phrasing_intents:
  - id: listFinancialAidAwards
    intent: List financial aid awards
    question: Which financial aid awards have been granted to a student?
  phrasing_ops: 1
  slug: peoplesoft-financial-aid-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Forecasting operations
  name: PeopleSoft Forecasts API
  phrasing_intents:
  - id: listForecasts
    intent: List forecasts and projections
    question: What forecasts and projections are available?
  phrasing_ops: 1
  slug: peoplesoft-forecasts-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: General ledger operations
  name: PeopleSoft General Ledger API
  phrasing_intents:
  - id: listJournalEntries
    intent: List general ledger journal entries
    question: How do I pull the general ledger journal entries for a business unit?
  phrasing_ops: 1
  slug: peoplesoft-general-ledger-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Inventory management operations
  name: PeopleSoft Inventory API
  phrasing_intents:
  - id: listInventoryItems
    intent: List inventory items and stock levels
    question: What stock levels do we have for each item in a business unit?
  phrasing_ops: 1
  slug: peoplesoft-inventory-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Job posting and search operations
  name: PeopleSoft Jobs API
  phrasing_intents:
  - id: searchJobs
    intent: Search job postings
    question: Which open jobs match a keyword and location?
  - id: getJobDetails
    intent: Get a job posting's details
    question: What are the details of a specific job posting?
  phrasing_ops: 2
  slug: peoplesoft-jobs-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Notification management operations
  name: PeopleSoft Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my notifications
    question: What notifications have been sent to me?
  - id: sendNotification
    intent: Send a notification
    question: How do I send an email or text notification to a user?
  phrasing_ops: 2
  slug: peoplesoft-notifications-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Order fulfillment operations
  name: PeopleSoft Orders API
  phrasing_intents:
  - id: listOrders
    intent: List order fulfillment records
    question: Which orders are currently being fulfilled?
  phrasing_ops: 1
  slug: peoplesoft-orders-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Payroll operations
  name: PeopleSoft Payroll API
  phrasing_intents:
  - id: listPayrollRuns
    intent: List payroll runs and their status
    question: Which payroll runs have been processed and what is their status?
  phrasing_ops: 1
  slug: peoplesoft-payroll-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Pivot grid and dashboard operations
  name: PeopleSoft Pivot Grids API
  phrasing_intents:
  - id: listPivotGrids
    intent: List pivot grid definitions
    question: Which pivot grids are available for reporting?
  - id: getPivotGridData
    intent: Get data for a pivot grid
    question: How do I pull the data behind a pivot grid?
  phrasing_ops: 2
  slug: peoplesoft-pivot-grids-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Process scheduling and monitoring operations
  name: PeopleSoft Processes API
  phrasing_intents:
  - id: listProcesses
    intent: List scheduled batch processes
    question: Which batch processes are scheduled in PeopleSoft right now?
  - id: submitProcess
    intent: Submit a new batch process request
    question: How do I schedule a new batch process to run at a later time?
  - id: getProcessStatus
    intent: Get the status of a batch process
    question: Has my batch process finished running yet?
  phrasing_ops: 3
  slug: peoplesoft-processes-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Procurement and purchasing operations
  name: PeopleSoft Procurement API
  phrasing_intents:
  - id: listRequisitions
    intent: List procurement requisitions
    question: What requisitions have I raised for procurement?
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been issued?
  phrasing_ops: 2
  slug: peoplesoft-procurement-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Query execution and management operations
  name: PeopleSoft Queries API
  phrasing_intents:
  - id: listQueries
    intent: List available PeopleSoft queries
    question: Which PeopleSoft queries are available to run?
  - id: executeQuery
    intent: Run a PeopleSoft query and get results
    question: How do I run a PeopleSoft query by name and get its results?
  phrasing_ops: 2
  slug: peoplesoft-queries-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: PeopleSoft REST resource operations
  name: PeopleSoft Resources API
  phrasing_intents:
  - id: getResource
    intent: Get PeopleSoft resource data
    question: How do I read PeopleSoft data through the REST API?
  - id: createResource
    intent: Create a PeopleSoft resource
    question: How do I create a new PeopleSoft record through REST?
  phrasing_ops: 2
  slug: peoplesoft-resources-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Sales operations
  name: PeopleSoft Sales API
  phrasing_intents:
  - id: listOpportunities
    intent: List sales opportunities
    question: What sales opportunities do we have in PeopleSoft CRM?
  phrasing_ops: 1
  slug: peoplesoft-sales-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Search and indexing operations
  name: PeopleSoft Search API
  phrasing_intents:
  - id: searchContent
    intent: Search PeopleSoft content
    question: How do I search PeopleSoft content for a keyword?
  - id: triggerIndexBuild
    intent: Build or rebuild a search index
    question: How do I rebuild the PeopleSoft search index?
  phrasing_ops: 2
  slug: peoplesoft-search-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Integration Broker service operations
  name: PeopleSoft Service Operations API
  phrasing_intents:
  - id: getServiceOperation
    intent: Invoke a synchronous service operation via GET
    question: How do I call a synchronous Integration Broker service operation over GET?
  - id: postServiceOperation
    intent: Invoke an Integration Broker service operation
    question: How do I call an Integration Broker service operation over REST?
  phrasing_ops: 2
  slug: peoplesoft-service-operations-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: ASF service operations
  name: PeopleSoft Services API
  phrasing_intents:
  - id: getServiceResource
    intent: Get a PeopleSoft service resource
    question: How do I read data from a PeopleSoft service using its OpenAPI name?
  - id: createServiceResource
    intent: Create a resource through a PeopleSoft service
    question: How do I create a new record through an ASF-defined PeopleSoft service?
  phrasing_ops: 2
  slug: peoplesoft-services-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Student record operations
  name: PeopleSoft Students API
  phrasing_intents:
  - id: listStudents
    intent: List student records
    question: Which students are enrolled in a given term?
  - id: getStudent
    intent: Get a student's record
    question: What are the details for one student?
  phrasing_ops: 2
  slug: peoplesoft-students-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Provisioning template operations
  name: PeopleSoft Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List provisioning templates
    question: Which provisioning templates are available for my PeopleSoft environments?
  phrasing_ops: 1
  slug: peoplesoft-templates-api
- baseURL: https://{hostname}:{port}/psft/api/v1
  baseurl_source: declared
  description: Update and patch management operations
  name: PeopleSoft Updates API
  phrasing_intents:
  - id: listUpdates
    intent: List available updates and change packages
    question: Which PeopleSoft updates and change packages are available to apply?
  - id: applyUpdate
    intent: Apply an update or change package
    question: How do I apply a specific change package to my PeopleSoft instance?
  phrasing_ops: 2
  slug: peoplesoft-updates-api
arazzos:
- description: List the user's pending approvals and approve, deny, or push back the first one when present.
  name: PeopleSoft Process a Pending Approval
  slug: peoplesoft-approval-process-workflow
- description: Read a Component Interface record and branch to update it if it exists, otherwise create it.
  name: PeopleSoft Component Interface Upsert
  slug: peoplesoft-component-upsert-workflow
- description: Search CRM customers, pull the matched customer record, then create a service case for them.
  name: PeopleSoft Find a Customer and Open a Case
  slug: peoplesoft-customer-case-workflow
- description: Find an employee in a department, pull their full record, then review payroll runs and benefit enrollments.
  name: PeopleSoft Employee Payroll and Benefits Review
  slug: peoplesoft-employee-payroll-review-workflow
- description: Pick a provisioning template, provision a Cloud Manager environment, poll until ready, then notify recipients.
  name: PeopleSoft Provision Environment and Notify
  slug: peoplesoft-env-provision-notify-workflow
- description: Pull general ledger journals for a date range, then gather AP vouchers and AR items for the same period.
  name: PeopleSoft Financial Period Review
  slug: peoplesoft-financial-period-review-workflow
- description: List available pivot grid definitions, then retrieve the data for the first grid with optional filters.
  name: PeopleSoft Pivot Grid Dashboard Pull
  slug: peoplesoft-pivot-grid-dashboard-workflow
- description: List available PS Query definitions, confirm the requested query exists, then execute it with paging.
  name: PeopleSoft List and Execute a Query
  slug: peoplesoft-query-export-workflow
- description: Search recruiting postings by keyword, pull the matched job details, then submit a candidate application.
  name: PeopleSoft Search Jobs and Submit Application
  slug: peoplesoft-recruiting-apply-workflow
- description: Submit a Process Scheduler request, poll its instance until it finishes, then list the recent process queue.
  name: PeopleSoft Submit Process and Poll to Completion
  slug: peoplesoft-scheduled-process-poll-workflow
- description: Trigger a Search Framework index build, then run a full-text search to verify content is searchable.
  name: PeopleSoft Rebuild Search Index and Verify
  slug: peoplesoft-search-reindex-workflow
- description: Find a student in a term, pull their record, then review class enrollment and financial aid awards.
  name: PeopleSoft Student Enrollment and Aid Review
  slug: peoplesoft-student-enrollment-review-workflow
artifact_total: 209
collections:
- collection_type: postman
  name: PeopleSoft Application Services Framework API
  slug: postman-application-services-framework
- collection_type: postman
  name: PeopleSoft Approval Workflow Engine API
  slug: postman-approval-workflow-engine
- collection_type: postman
  name: PeopleSoft Campus Solutions API
  slug: postman-campus-solutions
- collection_type: postman
  name: PeopleSoft Chatbot Integration Framework API
  slug: postman-chatbot-integration
- collection_type: postman
  name: PeopleSoft Cloud Manager API
  slug: postman-cloud-manager
- collection_type: postman
  name: PeopleSoft Component Interface API
  slug: postman-component-interface
- collection_type: postman
  name: PeopleSoft CRM API
  slug: postman-crm
- collection_type: postman
  name: PeopleSoft Enterprise Performance Management API
  slug: postman-enterprise-performance-management
- collection_type: postman
  name: PeopleSoft Financials API
  slug: postman-financials
- collection_type: postman
  name: PeopleSoft HCM API
  slug: postman-hcm
- collection_type: postman
  name: PeopleSoft Integration Broker
  slug: postman-integration-broker
- collection_type: postman
  name: PeopleSoft Interaction Hub API
  slug: postman-interaction-hub
- collection_type: postman
  name: PeopleSoft Notification Framework API
  slug: postman-notification-framework
- collection_type: postman
  name: PeopleSoft Pivot Grid API
  slug: postman-pivot-grid
- collection_type: postman
  name: PeopleSoft Process Scheduler API
  slug: postman-process-scheduler
- collection_type: postman
  name: PeopleSoft Query API
  slug: postman-query
- collection_type: postman
  name: PeopleSoft Recruiting and Talent Management API
  slug: postman-recruiting-talent-management
- collection_type: postman
  name: PeopleSoft REST API
  slug: postman-rest-api
- collection_type: postman
  name: PeopleSoft Search Framework API
  slug: postman-search-framework
- collection_type: postman
  name: PeopleSoft Supply Chain Management API
  slug: postman-supply-chain-management
- collection_type: postman
  name: PeopleSoft Update Manager API
  slug: postman-update-manager
- collection_type: open
  name: PeopleSoft Application Services Framework API
  slug: open-application-services-framework
- collection_type: open
  name: PeopleSoft Approval Workflow Engine API
  slug: open-approval-workflow-engine
- collection_type: open
  name: PeopleSoft Campus Solutions API
  slug: open-campus-solutions
- collection_type: open
  name: PeopleSoft Chatbot Integration Framework API
  slug: open-chatbot-integration
- collection_type: open
  name: PeopleSoft Cloud Manager API
  slug: open-cloud-manager
- collection_type: open
  name: PeopleSoft Component Interface API
  slug: open-component-interface
- collection_type: open
  name: PeopleSoft CRM API
  slug: open-crm
- collection_type: open
  name: PeopleSoft Enterprise Performance Management API
  slug: open-enterprise-performance-management
- collection_type: open
  name: PeopleSoft Financials API
  slug: open-financials
- collection_type: open
  name: PeopleSoft HCM API
  slug: open-hcm
- collection_type: open
  name: PeopleSoft Integration Broker
  slug: open-integration-broker
- collection_type: open
  name: PeopleSoft Interaction Hub API
  slug: open-interaction-hub
- collection_type: open
  name: PeopleSoft Notification Framework API
  slug: open-notification-framework
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable API
  slug: open-peoplesoft-accounts-payable-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Accounts Receivable API
  slug: open-peoplesoft-accounts-receivable-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Admissions API
  slug: open-peoplesoft-admissions-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Analytics API
  slug: open-peoplesoft-analytics-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Approvals API
  slug: open-peoplesoft-approvals-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Benefits API
  slug: open-peoplesoft-benefits-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Branding API
  slug: open-peoplesoft-branding-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Budgets API
  slug: open-peoplesoft-budgets-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Candidates API
  slug: open-peoplesoft-candidates-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Cases API
  slug: open-peoplesoft-cases-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Chatbot API
  slug: open-peoplesoft-chatbot-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Component Interfaces API
  slug: open-peoplesoft-component-interfaces-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Content API
  slug: open-peoplesoft-content-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Customers API
  slug: open-peoplesoft-customers-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Employees API
  slug: open-peoplesoft-employees-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Enrollment API
  slug: open-peoplesoft-enrollment-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Environments API
  slug: open-peoplesoft-environments-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Expenses API
  slug: open-peoplesoft-expenses-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Financial Aid API
  slug: open-peoplesoft-financial-aid-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Forecasts API
  slug: open-peoplesoft-forecasts-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable General Ledger API
  slug: open-peoplesoft-general-ledger-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Inventory API
  slug: open-peoplesoft-inventory-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Jobs API
  slug: open-peoplesoft-jobs-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Notifications API
  slug: open-peoplesoft-notifications-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Orders API
  slug: open-peoplesoft-orders-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Payroll API
  slug: open-peoplesoft-payroll-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Pivot Grids API
  slug: open-peoplesoft-pivot-grids-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Processes API
  slug: open-peoplesoft-processes-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Procurement API
  slug: open-peoplesoft-procurement-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Queries API
  slug: open-peoplesoft-queries-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Resources API
  slug: open-peoplesoft-resources-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Sales API
  slug: open-peoplesoft-sales-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Search API
  slug: open-peoplesoft-search-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Service Operations API
  slug: open-peoplesoft-service-operations-api
- collection_type: open
  name: PeopleSoft Application Framework Accounts Payable Services API
  slug: open-peoplesoft-services-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Students API
  slug: open-peoplesoft-students-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Templates API
  slug: open-peoplesoft-templates-api
- collection_type: open
  name: PeopleSoft Application Services Framework Accounts Payable Updates API
  slug: open-peoplesoft-updates-api
- collection_type: open
  name: PeopleSoft Pivot Grid API
  slug: open-pivot-grid
- collection_type: open
  name: PeopleSoft Process Scheduler API
  slug: open-process-scheduler
- collection_type: open
  name: PeopleSoft Query API
  slug: open-query
- collection_type: open
  name: PeopleSoft Recruiting and Talent Management API
  slug: open-recruiting-talent-management
- collection_type: open
  name: PeopleSoft REST API
  slug: open-rest-api
- collection_type: open
  name: PeopleSoft Search Framework API
  slug: open-search-framework
- collection_type: open
  name: PeopleSoft Supply Chain Management API
  slug: open-supply-chain-management
- collection_type: open
  name: PeopleSoft Update Manager API
  slug: open-update-manager
common:
- group: design
  href: https://artifacts.apis.io/peoplesoft/rules/peoplesoft-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplesoft-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/rules/peoplesoft-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplesoft-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/rules/peoplesoft-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/peoplesoft-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/json-ld/peoplesoft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peoplesoft-context.jsonld
- group: design
  href: https://artifacts.apis.io/peoplesoft/vocabulary/peoplesoft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peoplesoft-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/peoplesoft/security/peoplesoft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peoplesoft-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/errors/peoplesoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peoplesoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/conformance/peoplesoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peoplesoft-conformance.yml
- group: other
  href: https://artifacts.apis.io/peoplesoft/hosts/peoplesoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peoplesoft-hosts.yml
- group: build
  href: https://artifacts.apis.io/peoplesoft/integrations/peoplesoft-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/peoplesoft-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peoplesoft/vendors/peoplesoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peoplesoft-vendors.yml
- group: build
  href: https://artifacts.apis.io/peoplesoft/packages/peoplesoft-packages.yml
  title: ''
  type: SDKs
  url: packages/peoplesoft-packages.yml
- group: build
  href: https://artifacts.apis.io/peoplesoft/packages/peoplesoft-packages.yml
  title: ''
  type: Packages
  url: packages/peoplesoft-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: commercial
  href: https://artifacts.apis.io/peoplesoft/plans/peoplesoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peoplesoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peoplesoft/rate-limits/peoplesoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peoplesoft-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peoplesoft/finops/peoplesoft-finops.yml
  title: ''
  type: FinOps
  url: finops/peoplesoft-finops.yml
- group: other
  href: https://artifacts.apis.io/peoplesoft/capabilities/peoplesoft-capability-edges.yml
  title: PeopleSoft Business Capability Map
  type: CapabilityMap
  url: capabilities/peoplesoft-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: agent
  href: https://artifacts.apis.io/peoplesoft/agentic-access/peoplesoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peoplesoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/peoplesoft/security/peoplesoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoplesoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/peoplesoft/authentication/peoplesoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peoplesoft-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/peoplesoft/overview
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-approval-process-workflow.yml
  title: PeopleSoft Process a Pending Approval
  type: Arazzo
  url: arazzo/peoplesoft-approval-process-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-component-upsert-workflow.yml
  title: PeopleSoft Component Interface Upsert
  type: Arazzo
  url: arazzo/peoplesoft-component-upsert-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-customer-case-workflow.yml
  title: PeopleSoft Find a Customer and Open a Case
  type: Arazzo
  url: arazzo/peoplesoft-customer-case-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-employee-payroll-review-workflow.yml
  title: PeopleSoft Employee Payroll and Benefits Review
  type: Arazzo
  url: arazzo/peoplesoft-employee-payroll-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-env-provision-notify-workflow.yml
  title: PeopleSoft Provision Environment and Notify
  type: Arazzo
  url: arazzo/peoplesoft-env-provision-notify-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-financial-period-review-workflow.yml
  title: PeopleSoft Financial Period Review
  type: Arazzo
  url: arazzo/peoplesoft-financial-period-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-pivot-grid-dashboard-workflow.yml
  title: PeopleSoft Pivot Grid Dashboard Pull
  type: Arazzo
  url: arazzo/peoplesoft-pivot-grid-dashboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-query-export-workflow.yml
  title: PeopleSoft List and Execute a Query
  type: Arazzo
  url: arazzo/peoplesoft-query-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-recruiting-apply-workflow.yml
  title: PeopleSoft Search Jobs and Submit Application
  type: Arazzo
  url: arazzo/peoplesoft-recruiting-apply-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-scheduled-process-poll-workflow.yml
  title: PeopleSoft Submit Process and Poll to Completion
  type: Arazzo
  url: arazzo/peoplesoft-scheduled-process-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-search-reindex-workflow.yml
  title: PeopleSoft Rebuild Search Index and Verify
  type: Arazzo
  url: arazzo/peoplesoft-search-reindex-workflow.yml
- group: design
  href: https://artifacts.apis.io/peoplesoft/arazzo/peoplesoft-student-enrollment-review-workflow.yml
  title: PeopleSoft Student Enrollment and Aid Review
  type: Arazzo
  url: arazzo/peoplesoft-student-enrollment-review-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/peoplesoft-inc
- group: start
  title: ''
  type: Portal
  url: https://www.oracle.com/applications/peoplesoft/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/applications/peoplesoft/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/applications/peoplesoft/peopletools/index.html
- group: start
  title: ''
  type: Information Portal
  url: https://docs.oracle.com/cd/E52319_01/infoportal/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/cd/F30998_01/pt858pbr2/eng/pt/tsec/concept_UnderstandingOAuth2_0.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.oracle.com/peoplesoft/
- group: operate
  title: ''
  type: ChangeLog
  url: https://blogs.oracle.com/peoplesoft/category/ps-image-and-release-updates
- group: docs
  title: ''
  type: PeopleCode API Reference
  url: https://docs.oracle.com/cd/E25688_01/pt852pbr0/eng/psbooks/tpcr/book.htm
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security-alerts/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/
- group: other
  title: ''
  type: Knowledge Base
  url: https://docs.oracle.com/en/applications/peoplesoft/
- group: operate
  title: ''
  type: Community
  url: https://community.oracle.com/customerconnect/categories/peoplesoft
- group: operate
  title: ''
  type: Forums
  url: https://forums.oracle.com/ords/apexds/domain/dev-community/category/peoplesoft_enterprise
- group: other
  title: ''
  type: PeopleSoft on OCI
  url: https://docs.oracle.com/cd/E52319_01/infoportal/opc.html
- group: learn
  title: ''
  type: Training
  url: https://education.oracle.com/peoplesoft
- group: learn
  title: ''
  type: Videos
  url: https://docs.oracle.com/cd/E52319_01/infoportal/videos.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/corporate/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/contracts/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/services-privacy-policy/
- group: company
  title: ''
  type: News
  url: https://docs.oracle.com/cd/E52319_01/infoportal/news.html
- group: operate
  title: ''
  type: StatusPage
  url: https://ocistatus.oraclecloud.com/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/applications/peoplesoft/
- group: start
  title: ''
  type: Login
  url: https://cloud.oracle.com/
- group: start
  title: ''
  type: Signup
  url: https://cloud.oracle.com/
- group: other
  title: ''
  type: REST API Endpoints
  url: https://docs.oracle.com/cd/G36917_01/ps91pbr20/eng/ps/eccp/UnderstandingRestApiEndpointsForPeoplesoft.html
created: '2024-01-15'
description: Collection of Oracle PeopleSoft Enterprise application APIs for Human Capital Management, Financial Management, Supply Chain Management, CRM, Campus Solutions, and engineering intelligence across PeopleTools platform services.
examples:
- key_count: 10
  name: PeopleSoft Campus Solutions Class Enrollment Example
  slug: peoplesoft-campus-solutions-class-enrollment-example
- key_count: 13
  name: PeopleSoft Campus Solutions Student Example
  slug: peoplesoft-campus-solutions-student-example
- key_count: 10
  name: PeopleSoft Crm Case Example
  slug: peoplesoft-crm-case-example
- key_count: 10
  name: PeopleSoft Financials Journal Entry Example
  slug: peoplesoft-financials-journal-entry-example
- key_count: 9
  name: PeopleSoft Financials Voucher Example
  slug: peoplesoft-financials-voucher-example
- key_count: 15
  name: PeopleSoft Hcm Employee Example
  slug: peoplesoft-hcm-employee-example
- key_count: 9
  name: PeopleSoft Hcm Position Example
  slug: peoplesoft-hcm-position-example
- key_count: 9
  name: PeopleSoft Supply Chain Management Purchase Order Example
  slug: peoplesoft-supply-chain-management-purchase-order-example
features:
- description: RESTful APIs via PeopleTools Integration Broker for JSON-based integration with external systems.
  name: REST Web Services
- description: Modern REST API layer with OpenAPI spec generation, proper HTTP status codes, and JSON payloads.
  name: Application Services Framework
- description: Enterprise messaging and integration platform supporting SOAP, REST, and asynchronous messaging.
  name: Integration Broker
- description: Programmatic access to PeopleSoft component business logic for data entry and validation.
  name: Component Interface API
- description: Execute PeopleSoft queries and retrieve results via REST for reporting and analytics.
  name: Query API
- description: Human Capital Management APIs for workforce administration, benefits, payroll, and talent management.
  name: HCM APIs
- description: APIs for general ledger, accounts payable/receivable, asset management, and procurement.
  name: Financial Management APIs
- description: APIs for inventory, purchasing, order management, and supplier collaboration.
  name: Supply Chain Management APIs
- description: APIs for student records, admissions, financial aid, and academic advisement.
  name: Campus Solutions APIs
- description: Standards-based OAuth 2.0 authentication for secure API access.
  name: OAuth 2.0 Authentication
- description: APIs for integrating with PeopleSoft Fluid user interface framework.
  name: Fluid UI Integration
- description: Digital assistant and chatbot framework APIs for conversational PeopleSoft interactions.
  name: Chatbot Integration
finops:
- has_sources: true
  method: generated
  name: PeopleSoft Finops
  primary_unit: ''
  service_category: Enterprise Software
  slug: peoplesoft-finops
  template: false
image: https://www.oracle.com/a/ocom/img/cb71-psft-logo.jpg
json_schemas:
- name: ClassEnrollment
  property_count: 10
  slug: peoplesoft-campus-solutions-class-enrollment
- name: Student
  property_count: 13
  slug: peoplesoft-campus-solutions-student
- name: Case
  property_count: 10
  slug: peoplesoft-case
- name: ClassEnrollment
  property_count: 10
  slug: peoplesoft-classenrollment
- name: Case
  property_count: 10
  slug: peoplesoft-crm-case
- name: Employee
  property_count: 26
  slug: peoplesoft-employee
- name: JournalEntry
  property_count: 10
  slug: peoplesoft-financials-journal-entry
- name: Voucher
  property_count: 9
  slug: peoplesoft-financials-voucher
- name: Employee
  property_count: 26
  slug: peoplesoft-hcm-employee
- name: Position
  property_count: 9
  slug: peoplesoft-hcm-position
- name: JournalEntry
  property_count: 10
  slug: peoplesoft-journalentry
- name: Position
  property_count: 9
  slug: peoplesoft-position
- name: PurchaseOrder
  property_count: 9
  slug: peoplesoft-purchaseorder
- name: Student
  property_count: 13
  slug: peoplesoft-student
- name: PurchaseOrder
  property_count: 9
  slug: peoplesoft-supply-chain-management-purchase-order
- name: Voucher
  property_count: 9
  slug: peoplesoft-voucher
json_structures:
- name: PeopleSoft Campus Solutions Class Enrollment Structure
  property_count: 10
  slug: peoplesoft-campus-solutions-class-enrollment-structure
- name: PeopleSoft Campus Solutions Student Structure
  property_count: 13
  slug: peoplesoft-campus-solutions-student-structure
- name: PeopleSoft Crm Case Structure
  property_count: 10
  slug: peoplesoft-crm-case-structure
- name: PeopleSoft Financials Journal Entry Structure
  property_count: 10
  slug: peoplesoft-financials-journal-entry-structure
- name: PeopleSoft Financials Voucher Structure
  property_count: 9
  slug: peoplesoft-financials-voucher-structure
- name: PeopleSoft Hcm Employee Structure
  property_count: 26
  slug: peoplesoft-hcm-employee-structure
- name: PeopleSoft Hcm Position Structure
  property_count: 9
  slug: peoplesoft-hcm-position-structure
- name: PeopleSoft Structure
  property_count: 0
  slug: peoplesoft-structure
- name: PeopleSoft Supply Chain Management Purchase Order Structure
  property_count: 9
  slug: peoplesoft-supply-chain-management-purchase-order-structure
jsonld:
- class_count: 8
  name: Peoplesoft Context
  property_count: 77
  slug: peoplesoft-context
layout: provider
modified: '2026-08-21'
name: PeopleSoft
nav: Providers
network: true
overview: 'PeopleSoft publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Accounts Payable API, Accounts Receivable API, Admissions API, and 45 more. Tagged areas include Campus Solutions, CRM, Enterprise Software, ERP, and Financial Management.


  The PeopleSoft catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  PeopleSoft''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, changelog, support, and 55 more developer resources.'
plans:
- name: PeopleSoft Plans Pricing
  plan_count: 1
  slug: peoplesoft-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: PeopleSoft Rate Limits
  slug: peoplesoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PeopleSoft — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: peoplesoft-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: PeopleSoft API Rules
  rule_count: 71
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 10
  slug: peoplesoft-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: PeopleSoft API Rules
  rule_count: 23
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 9
  slug: peoplesoft-spectral-rules
scopes:
- name: PeopleSoft Scopes
  scope_count: 0
  slug: peoplesoft-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.37
      facet: regulatory
      mean: 18.8
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.3
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peoplesoft/peoplesoft-2026-06-20T191552.png
security:
- kind: authentication
  name: PeopleSoft Authentication
  slug: peoplesoft-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: PeopleSoft Domain Security
  slug: peoplesoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PeopleSoft Vulnerability Disclosure
  slug: peoplesoft-vulnerability-disclosure
  summary_line: contact published
slug: peoplesoft
solutions:
- description: Human Capital Management for workforce administration, benefits, payroll, talent, and workforce planning.
  name: PeopleSoft HCM
- description: Financial and Supply Chain Management for general ledger, AP/AR, procurement, and inventory.
  name: PeopleSoft FSCM
- description: Higher education platform for student records, admissions, financial aid, and academic management.
  name: PeopleSoft Campus Solutions
- description: Customer Relationship Management for sales, marketing, and service automation.
  name: PeopleSoft CRM
tags:
- Campus Solutions
- CRM
- Enterprise Software
- ERP
- Financial Management
- HCM
- Supply Chain Management
use_cases:
- description: Integrate HCM data with payroll, benefits, and talent management platforms.
  name: HR System Integration
- description: Exchange financial transactions and reporting data with external ERP and accounting systems.
  name: Financial Data Exchange
- description: Integrate campus solutions with learning management and student portal systems.
  name: Student Information System
- description: Automate procurement, inventory, and supplier management workflows.
  name: Supply Chain Automation
- description: Build employee and student self-service applications using PeopleSoft APIs.
  name: Self-Service Portals
- description: Power mobile apps for employee self-service, approvals, and time entry.
  name: Mobile Applications
- description: Connect PeopleSoft with Oracle Integration Cloud and other cloud platforms.
  name: Cloud Integration
- description: Extract data via Query API for business intelligence and analytics platforms.
  name: Reporting and Analytics
website: https://www.oracle.com/applications/peoplesoft/
---
