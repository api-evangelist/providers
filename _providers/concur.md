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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: SAP Concur Agentic Access
  operation_count: 55
  slug: concur-agentic-access
  summary_line: 55 operations · 28 acting
api_count: 12
apis:
- description: REST API for managing expense reports, entries, allocations, and attendees. Supports creating, updating, and submitting expense reports with receipt images, policy validation, and approval workflows.
  name: SAP Concur Expense API
  slug: expense-api
- description: REST API for managing travel itineraries, bookings, and travel profiles. Supports searching for travel options, creating bookings, and managing travel policies and preferences.
  name: SAP Concur Travel API
  slug: travel-api
- description: REST API for accounts payable invoice processing including purchase requests, vendor management, payment batches, and invoice approval workflows.
  name: SAP Concur Invoice API
  slug: invoice-api
- description: REST API for submitting and managing digital receipts from e-commerce providers, ground transportation, hotels, and other merchants directly to Concur expense.
  name: SAP Concur Receipts API
  slug: receipts-api
- description: REST API for managing pre-trip travel requests and approvals, enabling employees to submit travel requests for authorization before booking.
  name: SAP Concur Request API
  slug: request-api
- description: SCIM 2.0-compliant API for provisioning and managing Concur user accounts, roles, and profile information with support for bulk operations.
  name: SAP Concur User Provisioning API
  slug: user-provisioning-api
- description: Event subscription API enabling applications to receive real-time notifications when events occur in Concur such as expense report submissions, approvals, and status changes.
  name: SAP Concur Events API
  slug: events-api
- description: REST API for managing custom lists and list items used in expense forms, travel policies, and invoice configurations for dropdown and lookup fields.
  name: SAP Concur Lists API
  slug: lists-api
- description: Manages user accounts and profiles, including creating, updating, and retrieving user information. Supports provisioning across Identity, Spend, and Travel services with bulk operations for managing m
  name: Concur User Provisioning API
  slug: concur-user-provisioning-api
- description: Allows for the submission and management of digital receipts within Concur Expense.
  name: Concur Receipt API
  slug: concur-receipt-api
- description: Exposes budget and fiscal year data, enabling partners and clients to read and manage fiscal years, budget categories, budget items, budget tracking fields, and budget adjustments through API endpoint
  name: Concur Budget API
  slug: concur-budget-api
- description: Provides an automated integration pathway for certified partner financial networks, issuing banks, and fin-tech partners to submit credit card account and transaction data to Concur Expense in near re
  name: Concur Cards API
  slug: concur-cards-api
- description: Enables the creation of expenses with minimal information such as date, amount, and expense type, with or without a receipt image. Supports attaching receipt files including PNG, PDF, TIFF, and JPEG f
  name: Concur Quick Expense API
  slug: concur-quick-expense-api
- description: Allows users to create custom exchange rates for a company, supporting bulk uploads of exchange rate data for specified currency pairs and effective dates with a maximum of 100 rates per request.
  name: Concur Exchange Rate API
  slug: concur-exchange-rate-api
- description: Allows an external system to interact with financial documents generated from SAP Concur for financial posting into an ERP, providing an automated solution to request approved expense reports, cash ad
  name: Concur Financial Integration API
  slug: concur-financial-integration-api
- description: Creates, updates, and reads user core identity profiles following the SCIM 2.0 standard. Enables looking up SAP Concur UUIDs for accessing other v4 APIs for individual users.
  name: Concur Identity API
  slug: concur-identity-api
- description: Implements the Publish/Subscribe pattern using principles of Event Driven Architecture, notifying clients and partners when specific business events occur such as expense report status changes and tra
  name: Concur Event Subscription Service API
  slug: concur-event-subscription-service-api
- description: Allows clients to add interactions with outside systems to their users SAP Concur experience through application connectors, supporting attendee data fetch, list item fetch, event notifications, and e
  name: Concur Callouts API
  slug: concur-callouts-api
- description: Provides a method for custom hotel source suppliers to provide hotel inventory, rates, and booking related functionality to SAP Concur Online Booking Tool, supporting search, rate retrieval, reservati
  name: Concur Direct Connect Hotel Service API
  slug: concur-direct-connect-hotel-service-api
- description: Enables travel users to access ground transportation inventory from service providers, supporting search, reservation, cancellation, and update operations for ground transportation bookings.
  name: Concur Direct Connect Ground Transportation API
  slug: concur-direct-connect-ground-transportation-api
- description: Facilitates ingestion and retrieval of receipt documents for use within Concur Expense, enabling users to create and retrieve simple receipts by uploading documents with associated metadata.
  name: Concur Spend Documents API
  slug: concur-spend-documents-api
- description: Provides an automated solution for retrieving, adding, updating, and deleting list items within SAP Concur, supporting hierarchical list structures with parent-child relationships across multiple leve
  name: Concur List Item API
  slug: concur-list-item-api
- description: Enables viewing configured lists within SAP Concur products and creating new lists, supporting shared lists across Expense, Invoice, and Request applications with managed list capabilities for partner
  name: Concur Lists API
  slug: concur-lists-api
- description: Enables retrieval of travel profile information for specified users and lists of travel profile summaries, available to developers, travel suppliers, and travel management companies.
  name: Concur Travel Profile API
  slug: concur-travel-profile-api
- description: Allows extraction of travel allowance information from the SAP Concur platform, providing the ability to read travel allowance itinerary data, calculation results, and configuration settings.
  name: Concur Travel Allowance API
  slug: concur-travel-allowance-api
- description: Enables users to create, view, and issue cash advances within Concur Expense. Supports single cash advance creation, retrieval, and issuance operations for both Professional and Standard editions. Req
  name: Concur Cash Advance API
  slug: concur-cash-advance-api
- description: Gives SAP Concur clients the ability to leverage external data to create and update approved purchase orders. Enables direct connections to manage purchase orders and resolve matching exceptions on in
  name: Concur Purchase Order API
  slug: concur-purchase-order-api
- description: 'Enables SAP Concur clients to leverage external data to create purchase requests for pre-authorization of purchase orders. Organizations can establish direct connections to automatically generate and '
  name: Concur Purchase Request API
  slug: concur-purchase-request-api
- description: Provides processes for managing vendor collections used in invoicing, including adding new vendors, updating, retrieving, and deleting information for existing vendors. Supports vendor banking informa
  name: Concur Vendor API
  slug: concur-vendor-api
- description: Enables retrieval and updating of invoices for tax calculation purposes, allowing external tax systems to fetch invoices requiring tax assessment and submit calculated tax amounts and rates back to Co
  name: Concur Sales Tax Validation API
  slug: concur-sales-tax-validation-api
- description: Manages transmission of compliance documents between SAP Concur and validating vendors, enabling vendors to exchange compliance documents, validate them against relevant authoritative or regulatory so
  name: Concur Document Compliance Gateway API
  slug: concur-document-compliance-gateway-api
- description: Enables clients to manage receipt images attached to expense reports and images associated with invoices. Users can retrieve existing images by report ID, image ID, or invoice ID, and upload new image
  name: Concur Image API
  slug: concur-image-api
- description: 'Exposes receipt requests to inform E-Receipt partners which E-Receipts to send to SAP Concur and for which user. Partners receive paginated responses and can filter results using optional timestamps, '
  name: Concur Travel Receipts API
  slug: concur-travel-receipts-api
- description: Retrieves details about locations used by Concur that are valid at a user's company. Supports filtering by name, city, country, and other geographic parameters, and returns location data including IAT
  name: Concur Locations API
  slug: concur-locations-api
- description: Provides access to the configured attendee types within SAP Concur, allowing retrieval and management of attendee type resources used for categorizing attendees in expense reports.
  name: Concur Expense Attendee Types API
  slug: concur-expense-attendee-types-api
- description: Retrieve digital tax invoice data associated with expense entries for compliance and auditing in jurisdictions that require electronic invoicing (e-invoicing). Provides access to CFDI (Mexico), NF-e (
  name: Digital Tax Invoice API
  slug: digital-tax-invoice-api
- description: Retrieve expense group configurations including expense types, expense policies, payment types, and workflow settings. Used to dynamically configure expense capture UIs and enforce policy rules during
  name: Expense Group Configuration API
  slug: expense-group-configuration-api
- description: 'Manage allocation of expenses across multiple cost centers, projects, departments, or GL accounts. Supports percentage-based and amount-based allocation splits for corporate expense policy compliance '
  name: Expense Allocations API
  slug: expense-allocations-api
- description: Retrieve and manage payment batches for processed expense reports ready for reimbursement. Provides visibility into batch payment status, amounts, and payee information for integration with payroll an
  name: Payment Batch v1 API
  slug: payment-batch-v1-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting comments at the report header or individual expense level.
  name: SAP Concur Comments API
  phrasing_intents:
  - id: getReportComments
    intent: List comments on an expense report
    question: What comments have been left on an expense report header?
  - id: createReportComment
    intent: Add a comment to an expense report
    question: How do I add a comment to an expense report header?
  - id: updateReportComment
    intent: Replace the latest report comment
    question: How do I edit the most recent comment on an expense report?
  - id: deleteReportComment
    intent: Delete the latest report comment
    question: How do I remove the most recent comment from an expense report?
  - id: getExpenseComments
    intent: List comments on a single expense entry
    question: What comments have been left on a specific expense entry?
  - id: createExpenseComment
    intent: Comment on an expense
    question: How does a manager add a comment on an employee's expense?
  phrasing_ops: 6
  slug: concur-comments-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Manage individual expense line items within expense reports including itemizations, attendees, and custom fields.
  name: SAP Concur Expense Entries API
  phrasing_intents:
  - id: listExpenseEntries
    intent: List the entries on an expense report
    question: What expense lines are on a given expense report?
  - id: createExpenseEntry
    intent: Add an expense line to a report
    question: How do I add a meal or travel expense to an expense report?
  - id: getExpenseEntry
    intent: Get one expense line
    question: What amount and date are on a specific expense line?
  - id: updateExpenseEntry
    intent: Change an expense line on a draft report
    question: Can I correct the amount on an expense line that's still in draft?
  - id: deleteExpenseEntry
    intent: Remove an expense line from a draft report
    question: How do I remove a duplicate expense line from a draft report?
  phrasing_ops: 5
  slug: concur-expense-entries-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Retrieve expense group policy configurations including expense types, payment types, and workflow settings.
  name: SAP Concur Group Configurations API
  phrasing_intents:
  - id: listExpenseGroupConfigurations
    intent: List expense group configurations
    question: Which expense types, payment types and approval rules are configured for my expense groups?
  - id: getExpenseGroupConfiguration
    intent: Get one expense group configuration
    question: What approval rules and allowable business purposes does a particular expense group configuration have?
  phrasing_ops: 2
  slug: concur-group-configurations-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Retrieve payment batch information for approved expense reports ready for reimbursement processing.
  name: SAP Concur Payment Batches API
  phrasing_intents:
  - id: listPaymentBatches
    intent: List payment batches for reimbursement
    question: Which payment batches contain approved expense reports ready to be paid out?
  phrasing_ops: 1
  slug: concur-payment-batches-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Create and manage quick expenses captured outside of a formal report. Quick expenses can be promoted to full expense report entries.
  name: SAP Concur Quick Expenses API
  phrasing_intents:
  - id: listQuickExpenses
    intent: List unassigned quick expenses
    question: What quick expenses have I captured but not yet added to a report?
  - id: createQuickExpense
    intent: Create a quick expense
    question: How do I record a meal or travel cost before adding it to a report?
  - id: getQuickExpense
    intent: Get a quick expense
    question: What details are stored on one of my quick expenses?
  - id: updateQuickExpense
    intent: Update a quick expense
    question: Can I change the amount or date of a quick expense?
  - id: deleteQuickExpense
    intent: Delete a quick expense
    question: Can I remove a quick expense I no longer need?
  phrasing_ops: 5
  slug: concur-quick-expenses-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Upload and retrieve receipt images associated with expense entries. Supports PNG, JPG, PDF, and TIFF image formats.
  name: SAP Concur Receipt Images API
  phrasing_intents:
  - id: listReceiptImages
    intent: List receipt images on expense entries
    question: Which receipts have I uploaded against my expense entries?
  - id: createReceiptImage
    intent: Upload a receipt image
    question: How do I attach a scanned receipt to an expense entry?
  - id: getReceiptImage
    intent: Get a receipt image URL
    question: Where can I download the receipt image I uploaded?
  - id: deleteReceiptImage
    intent: Delete a receipt image
    question: Can I remove a receipt image I uploaded by mistake?
  phrasing_ops: 4
  slug: concur-receipt-images-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting expense reports, as well as retrieving reports pending approval.
  name: SAP Concur Reports API
  phrasing_intents:
  - id: createReport
    intent: Create an expense report
    question: How do I create a new expense report for a traveler?
  - id: getReport
    intent: Get an expense report
    question: What are the amounts and approval status of a specific expense report?
  - id: updateReport
    intent: Edit an unsubmitted expense report
    question: How do I change the business purpose on an expense report before it's submitted?
  - id: updateSubmittedReport
    intent: Edit a submitted expense report
    question: Can I add a comment to a submitted expense report?
  - id: deleteReport
    intent: Delete an unsubmitted expense report
    question: Can I delete an expense report before it's submitted?
  - id: getReportFormFields
    intent: Get the form fields for a report
    question: What fields are configured on a particular expense report?
  - id: getReportsToApprove
    intent: List expense reports awaiting approval
    question: Which expense reports are waiting for my approval?
  phrasing_ops: 7
  slug: concur-reports-api
- baseURL: https://us.api.concursolutions.com/expensereports/v4/
  baseurl_source: declared
  description: Operations for submitting, approving, recalling, and sending back expense reports through the approval workflow.
  name: SAP Concur Workflows API
  phrasing_intents:
  - id: submitReport
    intent: Submit an expense report for approval
    question: How do I kick an expense report into the approval workflow?
  - id: approveReport
    intent: Approve an expense report
    question: How do I approve an expense report as a manager?
  - id: sendBackReport
    intent: Send an expense report back for corrections
    question: How do I send an expense report back to the employee with a reason?
  - id: recallReport
    intent: Recall a submitted expense report
    question: How do I pull a submitted expense report back out of approval?
  - id: getCostObjectsForApprover
    intent: List cost objects on a report for an approver
    question: Which cost centers, departments and projects are on a report that I'm approving?
  phrasing_ops: 5
  slug: concur-workflows-api
- baseURL: https://us.api.concursolutions.com/api/v3.0
  baseurl_source: declared
  description: Operations for retrieving and updating expense allocations, which distribute expense amounts across cost centers or accounts.
  name: SAP Concur Allocations API
  phrasing_intents:
  - id: listAllocations
    intent: List allocations for an expense entry
    question: Which cost centers or projects carry a given expense entry?
  - id: getAllocations
    intent: List allocations for an expense
    question: How is an expense split across cost centers and accounts?
  - id: getAllocation
    intent: Get one expense allocation
    question: What account codes and amounts are on a specific allocation?
  - id: updateAllocation
    intent: Partially update an expense allocation
    question: Can I change just the custom fields on an allocation?
  phrasing_ops: 4
  slug: concur-allocations-api
- baseURL: https://us.api.concursolutions.com
  baseurl_source: declared
  description: Create, read, update, and submit expense reports. Manage the full report lifecycle from draft through approval and reimbursement.
  name: SAP Concur Expense Reports API
  phrasing_intents:
  - id: getExpenseReports
    intent: List a user's expense reports
    question: Which expense reports belong to a traveler or proxy user?
  - id: createExpenseReport
    intent: Create an expense report
    question: How do I create a new expense report for a traveler?
  - id: getExpenseReport
    intent: Get an expense report by ID
    question: What are the totals and approval status of a specific report?
  - id: listExpenseReports
    intent: List expense reports
    question: Which expense reports are still pending approval?
  - id: createExpenseReport
    intent: Create an expense report header
    question: How do I create a new expense report header before adding entries?
  - id: getExpenseReport
    intent: Retrieve a single expense report's header
    question: What is the approval status and total on one specific Concur expense report?
  - id: updateExpenseReport
    intent: Update an expense report header
    question: Can I edit an expense report that hasn't been submitted yet?
  - id: deleteExpenseReport
    intent: Delete an expense report
    question: Can I delete an expense report that has never been submitted?
  phrasing_ops: 8
  slug: concur-expense-reports-api
- baseURL: https://us.api.concursolutions.com
  baseurl_source: declared
  description: Operations for retrieving, updating, and deleting expense entries (line items) on a report, and retrieving itemizations.
  name: SAP Concur Expenses API
  phrasing_intents:
  - id: getExpenses
    intent: List all expenses on a report
    question: What expenses are on a given expense report?
  - id: createExpense
    intent: Add an expense to a report
    question: How do I add a meal or hotel charge to an expense report?
  - id: getExpenses
    intent: List a user's expenses on a report
    question: As an approver, how do I see all expenses on a report I'm reviewing?
  - id: getExpense
    intent: Get one expense on a report
    question: What vendor, amount and location are on a specific expense line?
  - id: getExpenseItemizations
    intent: List an expense's itemized breakdown
    question: What individual charges make up a hotel or conference expense?
  - id: updateSubmittedExpense
    intent: Edit an expense on a submitted report
    question: Can I mark an expense as rejected on a report that's already submitted?
  - id: deleteExpense
    intent: Remove an expense from a report
    question: How do I delete a duplicate or wrong expense from a report?
  - id: getExpenseFormFields
    intent: Get form fields for an expense
    question: What fields are required to record an expense of a given type?
  phrasing_ops: 8
  slug: concur-expenses-api
artifact_total: 118
collections:
- collection_type: postman
  name: SAP Concur Expense Expense Reports API
  slug: postman-concur-expense-reports-api
- collection_type: postman
  name: SAP Concur Expense Expense Reports Expenses API
  slug: postman-concur-expenses-api
- collection_type: open
  name: SAP Concur Expense Expense Reports API
  slug: open-concur-expense-reports-api
- collection_type: open
  name: SAP Concur Expense Expense Reports Expenses API
  slug: open-concur-expenses-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.concur.com/terms-of-use-2026.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.concur.com/about/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.concur.com/getting-started.html
- group: design
  href: https://artifacts.apis.io/concur/rules/concur-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/concur-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/concur/rules/concur-rules.yml
  title: ''
  type: Spectral
  url: rules/concur-rules.yml
- group: design
  href: https://artifacts.apis.io/concur/rules/concur-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/concur-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/concur/json-ld/concur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/concur-context.jsonld
- group: design
  href: https://artifacts.apis.io/concur/vocabulary/concur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/concur-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/concur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/concur/data-model/concur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/concur-data-model.yml
- group: auth
  href: https://artifacts.apis.io/concur/security/concur-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/concur-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/concur/lifecycle/concur-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/concur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/concur/lifecycle/concur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/concur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/concur/errors/concur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/concur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/concur/conformance/concur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concur-conformance.yml
- group: other
  href: https://artifacts.apis.io/concur/overlays/concur-allocations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/concur-allocations-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/concur/well-known/concur-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/concur-security.txt
- group: auth
  href: https://artifacts.apis.io/concur/well-known/concur-concur-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/concur-concur-security.txt
- group: agent
  href: https://artifacts.apis.io/concur/well-known/concur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concur-well-known.yml
- group: other
  href: https://artifacts.apis.io/concur/hosts/concur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concur-hosts.yml
- group: build
  href: https://artifacts.apis.io/concur/integrations/concur-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/concur-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/concur/vendors/concur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/concur-vendors.yml
- group: build
  href: https://artifacts.apis.io/concur/packages/concur-packages.yml
  title: ''
  type: SDKs
  url: packages/concur-packages.yml
- group: build
  href: https://artifacts.apis.io/concur/packages/concur-packages.yml
  title: ''
  type: Packages
  url: packages/concur-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.concur.com/Login
- group: auth
  href: https://artifacts.apis.io/concur/scopes/concur-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/concur-scopes.yml
- group: other
  href: https://artifacts.apis.io/concur/capabilities/concur-capability-edges.yml
  title: SAP Concur Business Capability Map
  type: CapabilityMap
  url: capabilities/concur-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/concur/plans/concur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/concur-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/concur/rate-limits/concur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/concur-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/concur/finops/concur-finops.yml
  title: ''
  type: FinOps
  url: finops/concur-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.concur.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-concur/overview
- group: agent
  href: https://artifacts.apis.io/concur/agentic-access/concur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/concur-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/concur/security/concur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/concur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/concur/security/concur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concur-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/concur/authentication/concur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concur-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sapconcur
- group: start
  title: ''
  type: Portal
  url: https://developer.concur.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.concur.com/api-reference/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.concur.com/api-reference/authentication/apidoc.html
- group: company
  title: ''
  type: Blog
  url: https://www.concur.com/blog
- group: operate
  title: ''
  type: Support
  url: https://developer.concur.com/tools-support/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.concur.com/en-us/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.concur.com/tools-support/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.concur.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/concur
- group: other
  href: https://artifacts.apis.io/concur/privacy/concur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concur-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: Provider documentation is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://developer.concur.com/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: SAP Concur provides a comprehensive suite of REST APIs for travel, expense, and invoice management. The Concur API platform enables integration with expense reporting, travel booking, invoice processing, receipt capture, and user management services used by enterprises worldwide for spend management automation.
examples:
- key_count: 6
  name: SAP Concur Createexpensereport Example
  slug: concur-createexpensereport-example
- key_count: 8
  name: SAP Concur Expense Api Expense Example
  slug: concur-expense-api-expense-example
- key_count: 10
  name: SAP Concur Expense Api Expense Report Example
  slug: concur-expense-api-expense-report-example
- key_count: 6
  name: SAP Concur Getexpensereports Example
  slug: concur-getexpensereports-example
features:
- description: Create, submit, and manage expense reports with policy validation and multi-level approval workflows.
  name: Expense Report Management
- description: Capture and process digital receipts from merchants for automatic expense matching.
  name: Receipt Digitization
- description: Search and book travel through API-connected travel management companies and booking tools.
  name: Travel Booking Integration
- description: Automate accounts payable workflows with purchase requests, vendor management, and payment processing.
  name: Invoice Processing
- description: Real-time event subscriptions for expense, travel, and invoice status changes.
  name: Event Notifications
- description: Standards-based user provisioning and management with SCIM 2.0 protocol support.
  name: SCIM User Provisioning
finops:
- has_sources: true
  method: generated
  name: SAP Concur Finops
  primary_unit: ''
  service_category: Travel & Expense Management
  slug: concur-finops
  template: false
image: /assets/icons/concur.png
integrations:
- description: Financial posting integration for automated expense and invoice data transfer to SAP ERP.
  name: SAP S/4HANA
- description: HR integration for employee data synchronization and travel policy assignment.
  name: SAP SuccessFactors
- description: Automated ride receipt submission from Uber business accounts to Concur expense.
  name: Uber for Business
- description: Ground transportation receipt integration for business ride expense automation.
  name: Lyft
- description: Approval and notification integration for expense workflows within Teams.
  name: Microsoft Teams
json_schemas:
- name: AllocationCollection
  property_count: 2
  slug: concur-allocation-collection
- name: Allocation
  property_count: 9
  slug: concur-allocation
- name: ExpenseReport
  property_count: 10
  slug: concur-expense-api-expense-report
- name: Expense
  property_count: 8
  slug: concur-expense-api-expense
- name: ExpenseCreate
  property_count: 6
  slug: concur-expense-create
- name: ExpenseDetail
  property_count: 25
  slug: concur-expense-detail
- name: ExpenseReport_2
  property_count: 17
  slug: concur-expense-report-2
- name: ExpenseReportCollection_2
  property_count: 2
  slug: concur-expense-report-collection-2
- name: ExpenseReportCreate_2
  property_count: 5
  slug: concur-expense-report-create-2
- name: ExpenseReportCreate
  property_count: 5
  slug: concur-expense-report-create
- name: ExpenseReport
  property_count: 10
  slug: concur-expense-report
- name: ExpenseReportUpdate
  property_count: 3
  slug: concur-expense-report-update
- name: Expense
  property_count: 8
  slug: concur-expense
- name: ExpenseSummary
  property_count: 9
  slug: concur-expense-summary
- name: ExpenseCollection
  property_count: 1
  slug: concur-expensecollection
- name: ExpenseCreate
  property_count: 6
  slug: concur-expensecreate
- name: ExpenseReport
  property_count: 10
  slug: concur-expensereport
- name: ExpenseReportCollection
  property_count: 1
  slug: concur-expensereportcollection
- name: ExpenseReportCreate
  property_count: 5
  slug: concur-expensereportcreate
- name: FormField
  property_count: 8
  slug: concur-form-field
- name: UpdateAllocationRequest
  property_count: 2
  slug: concur-update-allocation-request
- name: UpdateSubmittedExpense
  property_count: 5
  slug: concur-update-submitted-expense
- name: SAP Concur Expense Report Schema
  property_count: 0
  slug: sap-concur-expense-report
json_structures:
- name: SAP Concur Expense Api Expense Report Structure
  property_count: 10
  slug: concur-expense-api-expense-report-structure
- name: SAP Concur Expense Api Expense Structure
  property_count: 8
  slug: concur-expense-api-expense-structure
- name: SAP Concur Structure
  property_count: 0
  slug: concur-structure
jsonld:
- class_count: 2
  name: Concur Context
  property_count: 15
  slug: concur-context
- class_count: 0
  name: Sap Concur Context
  property_count: 15
  slug: sap-concur-context
layout: provider
modified: '2026-05-19'
name: SAP Concur
nav: Providers
network: true
overview: 'SAP Concur publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Comments API, Expense Entries API, Group Configurations API, and 47 more. Tagged areas include Expense Management, Finance, Invoices, SAP, and Travel.


  The SAP Concur catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  SAP Concur''s developer surface includes pricing, getting-started guide, authentication, developer portal, documentation, engineering blog, support, and 40 more developer resources.'
plans:
- name: SAP Concur Plans Pricing
  plan_count: 1
  slug: concur-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: SAP Concur Rate Limits
  slug: concur-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SAP Concur — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: concur-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: SAP Concur API Rules
  rule_count: 75
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 6
  slug: concur-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: SAP Concur API Rules
  rule_count: 18
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 9
  slug: concur-spectral-rules
scopes:
- name: SAP Concur Scopes
  scope_count: 3
  slug: concur-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.53
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 54.1
    discoverability: 82.1
    operational_transparency: 40.5
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 25.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/concur/concur-2026-06-20T174842.png
security:
- kind: authentication
  name: SAP Concur Authentication
  slug: concur-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SAP Concur Domain Security
  slug: concur-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SAP Concur Vulnerability Disclosure
  slug: concur-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: concur-create-and-retrieve-expense-report
  slug: concur-create-and-retrieve-expense-report
  url: https://artifacts.apis.io/concur/skills/concur-create-and-retrieve-expense-report.md
- name: concur-expense-entry-create-and-retrieve
  slug: concur-expense-entry-create-and-retrieve
  url: https://artifacts.apis.io/concur/skills/concur-expense-entry-create-and-retrieve.md
- name: concur-expenses-create-and-manage
  slug: concur-expenses-create-and-manage
  url: https://artifacts.apis.io/concur/skills/concur-expenses-create-and-manage.md
- name: concur-quick-expense-create
  slug: concur-quick-expense-create
  url: https://artifacts.apis.io/concur/skills/concur-quick-expense-create.md
- name: concur-receipt-image-upload
  slug: concur-receipt-image-upload
  url: https://artifacts.apis.io/concur/skills/concur-receipt-image-upload.md
slug: concur
tags:
- Expense Management
- Finance
- Invoices
- SAP
- Travel
- Business Travel
- Financial Services
- Invoice Management
- Travel Management
- Financial Management
- Receipts
- Reimbursement
- Reporting
use_cases:
- description: Integrate Concur expense and invoice data with ERP systems for automated financial posting.
  name: ERP Integration
- description: Build travel booking integrations connecting corporate travel policies with booking engines.
  name: Travel Management
- description: Automatically capture and match digital receipts from e-commerce and travel merchants.
  name: Receipt Automation
- description: Extract expense and travel data for spend analytics, compliance reporting, and budget tracking.
  name: Spend Analytics
- description: Automate Concur user provisioning as part of employee onboarding workflows.
  name: Employee Onboarding
website: https://www.concur.com/
---
