---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 209
  human_in_the_loop: 15
  name: Rockwell Automation Agentic Access
  operation_count: 500
  slug: rockwell-automation-agentic-access
  summary_line: 500 operations · 209 acting · 15 human-in-the-loop
api_count: 2
apis:
- description: FactoryTalk DataMosaix is an Industrial DataOps solution that provides REST API access for industrial data management, contextualization, and analytics. Supports machine-to-machine (M2M) communication
  name: Rockwell Automation FactoryTalk DataMosaix API
  slug: factorytalk-datamosaix-api
- description: FactoryTalk Remote Access (FTRA) Web API provides RESTful HTTP interface for remote access management, enabling developers to integrate industrial device remote access capabilities into third-party ap
  name: Rockwell Automation FactoryTalk Remote Access Web API
  slug: factorytalk-remote-access-api
- description: The Studio 5000 Logix Designer Software Development Kit (LDSDK) provides programmatic access to Logix controller programming for CI/CD pipeline automation, version control integration, and export of L
  name: Rockwell Automation Logix Designer SDK
  slug: logix-designer-api
- description: Emulate3D Core API provides programmatic access to 3D simulation and digital twin capabilities for factory automation. Enables integration with Nvidia Omniverse and custom automation workflows via scr
  name: Rockwell Automation Emulate3D API
  slug: emulate3d-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Accounts Payable Invoices API is used to retrieve Accounts Payable invoices, Accounts Payable invoice lines, and Accounts Payable invoice tax data.
  name: Rockwell Automation Accounts Payable Invoices API
  phrasing_intents:
  - id: createApInvoice
    intent: Create an accounts payable invoice
    question: How do I record a new supplier invoice in accounts payable?
  - id: listApInvoices
    intent: List accounts payable invoices
    question: Which supplier invoices were paid in a given period?
  - id: getApInvoice
    intent: Get an accounts payable invoice
    question: How do I look up one AP invoice by its ID?
  - id: updateApInvoice
    intent: Update an accounts payable invoice
    question: Can I change the due date or status of an existing AP invoice?
  - id: linkReceiptsWithApInvoice
    intent: Link receipts to an AP invoice
    question: How do I attach receiving or consignment receipts to an AP invoice?
  - id: unlinkReceiptsFromApInvoice
    intent: Unlink receipts from an AP invoice
    question: How do I detach receipts from an AP invoice I linked earlier?
  phrasing_ops: 6
  slug: rockwell-automation-accounts-payable-invoices-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Accounts Payable Payments API is used to retrieve Accounts Payable Payments, Accounts Payable Payment Lines and Accounts Payable Payment Checks data.
  name: Rockwell Automation Accounts Payable Payments API
  phrasing_intents:
  - id: getApPayment
    intent: Get an accounts payable payment
    question: How do I look up one AP payment by ID?
  - id: listApPayments
    intent: List accounts payable payments
    question: Which AP payments were issued in a given period?
  phrasing_ops: 2
  slug: rockwell-automation-accounts-payable-payments-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Account Receivable Deposits API is used to retrieve Account Receivable Deposits and Account Receivable Deposit Lines data.
  name: Rockwell Automation Accounts Receivable Deposits API
  phrasing_intents:
  - id: getArDeposit
    intent: Get an accounts receivable deposit
    question: How do I look up one AR deposit by its ID?
  - id: listArDeposits
    intent: List accounts receivable deposits
    question: Which AR deposits were booked in a period?
  phrasing_ops: 2
  slug: rockwell-automation-accounts-receivable-deposits-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Accounts Receivable Invoices API is used to retrieve Accounts Receivable invoices, Accounts Receivable invoice lines, and Accounts Receivable invoice tax data.
  name: Rockwell Automation Accounts Receivable Invoices API
  phrasing_intents:
  - id: createArInvoice
    intent: Create an accounts receivable invoice
    question: How do I bill a customer for goods shipped in a period?
  - id: listArInvoices
    intent: List accounts receivable invoices
    question: Which customer invoices were issued in a given period?
  - id: getArInvoice
    intent: Get an accounts receivable invoice
    question: What are the details of one AR invoice?
  - id: updateArInvoice
    intent: Update an accounts receivable invoice
    question: Can I change the due date or lines on an existing AR invoice?
  phrasing_ops: 4
  slug: rockwell-automation-accounts-receivable-invoices-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Activity Manager API is used to manage activity data.
  name: Rockwell Automation Activity Manager API
  phrasing_intents:
  - id: createActivity
    intent: Create an activity
    question: How do I create a new follow-up activity?
  - id: listActivities
    intent: List activities
    question: Which activities are assigned to me?
  - id: getActivity
    intent: Get an activity
    question: What are the details of a specific activity?
  - id: updateActivity
    intent: Update an activity
    question: How do I change an activity's due date?
  phrasing_ops: 4
  slug: rockwell-automation-activity-manager-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Approved Suppliers API is used to retrieve approved suppliers and pricing information.
  name: Rockwell Automation Approved Suppliers API
  phrasing_intents:
  - id: getApprovedSupplier
    intent: Get an approved supplier
    question: What are the details of a supplier on my approved supplier list?
  - id: getEdiDetails
    intent: Get EDI details for an approved supplier
    question: What EDI settings does an approved supplier use?
  - id: getMrpDetails
    intent: Get MRP details for an approved supplier
    question: What MRP settings does an approved supplier have?
  - id: listApprovedSuppliers
    intent: List approved suppliers
    question: Which suppliers are on my approved supplier list?
  - id: listPrices
    intent: List prices from an approved supplier
    question: What prices does an approved supplier charge for a part?
  phrasing_ops: 5
  slug: rockwell-automation-approved-suppliers-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The BOM API is used to manage BOM Data.
  name: Rockwell Automation BOM API
  phrasing_intents:
  - id: createBomComponent
    intent: Add a component to a BOM
    question: How do I add a raw material to a bill of materials?
  - id: listBomComponents
    intent: List components of a BOM
    question: Which components make up a particular bill of materials?
  - id: deactivateBomComponent
    intent: Deactivate a BOM component
    question: How do I remove a component from a BOM without deleting it?
  - id: getBomComponent
    intent: Get a BOM component
    question: What quantity and position are set on one BOM component?
  - id: patchBomComponent
    intent: Update a BOM component
    question: Can I change the quantity on a BOM component?
  phrasing_ops: 5
  slug: rockwell-automation-bom-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Building API is used to manage building data.
  name: Rockwell Automation Buildings API
  phrasing_intents:
  - id: getBuilding
    intent: Get a building by ID
    question: How do I look up one building's details from its ID?
  - id: listBuildings
    intent: List buildings
    question: Which buildings are in my facility database?
  phrasing_ops: 2
  slug: rockwell-automation-buildings-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Chart of Accounts API is used to manage the chart of accounts master data.
  name: Rockwell Automation Chart of Accounts API
  phrasing_intents:
  - id: activateAccount
    intent: Activate a chart of accounts account
    question: How do I reactivate an inactive chart of accounts account?
  - id: createAccount
    intent: Create a chart of accounts account
    question: How do I add a new account to the chart of accounts?
  - id: listAccounts
    intent: List chart of accounts accounts
    question: Which chart of accounts accounts exist in my company?
  - id: deactivateAccount
    intent: Deactivate a chart of accounts account
    question: How do I deactivate a chart of accounts account?
  - id: getAccount
    intent: Get a chart of accounts account
    question: What category type and account number does a chart of accounts account have?
  - id: updateAccount
    intent: Update a chart of accounts account
    question: How do I change the category type of an existing chart of accounts account?
  - id: syncAccounts
    intent: Sync accounts from another system
    question: How do I import ledger accounts from an external system into Plex?
  phrasing_ops: 7
  slug: rockwell-automation-chart-of-accounts-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Checksheets API is used to manage checksheet data.
  name: Rockwell Automation Checksheet API
  phrasing_intents:
  - id: createChecksheet
    intent: Create a quality checksheet for an inspection
    question: How do I create a checksheet to record inspection results for a control plan line?
  - id: getChecksheet
    intent: Get a checksheet
    question: How do I look up a checksheet by its number?
  phrasing_ops: 2
  slug: rockwell-automation-checksheet-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Checksheet Types API is used to manage checksheet type data.
  name: Rockwell Automation Checksheet Type API
  phrasing_intents:
  - id: listChecksheetTypes
    intent: List checksheet types
    question: What kinds of checksheets can I create in Plex Quality?
  phrasing_ops: 1
  slug: rockwell-automation-checksheet-type-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Contacts API is used to manage contact master data.
  name: Rockwell Automation Contacts API
  phrasing_intents:
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to a customer?
  - id: listContacts
    intent: List contacts
    question: How do I find the contact for a customer?
  - id: deactivateContact
    intent: Deactivate a contact
    question: How do I deactivate a contact without deleting it?
  - id: deleteContact
    intent: Delete a contact
    question: How do I permanently remove a contact?
  - id: getContact
    intent: Get a contact
    question: What are the details of a specific contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change an existing contact's phone number?
  - id: syncContacts
    intent: Sync contacts from another system
    question: How do I import contacts from another system?
  phrasing_ops: 7
  slug: rockwell-automation-contacts-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Control Plan Types API is used to manage control plan type data.
  name: Rockwell Automation Control Plan Types API
  phrasing_intents:
  - id: listControlPlanTypes
    intent: List control plan types
    question: What types of control plans are defined for quality inspections?
  phrasing_ops: 1
  slug: rockwell-automation-control-plan-types-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Control Plans API is used to manage control plan data.
  name: Rockwell Automation Control Plans API
  phrasing_intents:
  - id: getControlPlanLine
    intent: Get one line of a control plan
    question: What does a single line of a control plan contain?
  - id: getControlPlan
    intent: Get a control plan
    question: What are the details of a control plan?
  - id: listControlPlanLines
    intent: List lines of a control plan
    question: Which inspection lines are in a control plan?
  - id: listControlPlans
    intent: List active control plans
    question: Which control plans are currently active?
  phrasing_ops: 4
  slug: rockwell-automation-control-plans-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The custom fields API to query standard objects, field definitions, field types
  name: Rockwell Automation Custom Fields API
  phrasing_intents:
  - id: deleteFieldValues
    intent: Delete custom field values from records
    question: How do I remove custom field values from several records in one transaction?
  - id: getFieldDefinition
    intent: Get a custom field definition
    question: What type and constraints does a particular custom field have?
  - id: getFieldType
    intent: Look up a custom field type
    question: What constraints are available for a given custom field type?
  - id: getStandardObject
    intent: Get a standard object
    question: What property keys identify records of a standard object?
  - id: listFieldDefinitions
    intent: List custom field definitions
    question: Which custom fields have been added to a standard object?
  - id: listFieldTypes
    intent: List custom field data types
    question: What data types can I assign to a custom field?
  - id: listStandardObjects
    intent: List standard objects
    question: Which standard objects exist and how do I identify their records?
  - id: saveFieldValues
    intent: Add or update custom field values
    question: How do I set custom field values on many records in one transaction?
  phrasing_ops: 10
  slug: rockwell-automation-custom-fields-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The custom objects API to query custom objects, custom object field definitions, and data records of custom objects.
  name: Rockwell Automation Custom Objects API
  phrasing_intents:
  - id: createCustomObjectDataInBulk
    intent: Create many records in a custom object
    question: How do I bulk add records to a custom object?
  - id: createCustomObjectData
    intent: Create one record in a custom object
    question: How do I add a single record to a custom object?
  - id: listAllCustomObjectData
    intent: List all records of a custom object
    question: What records exist in a custom object?
  - id: deleteCustomObjectDataInBulk
    intent: Delete many records from a custom object
    question: How do I bulk delete records from a custom object?
  - id: deleteCustomObjectData
    intent: Delete one record from a custom object
    question: How do I delete a single custom object record?
  - id: getCustomObjectData
    intent: Get one record from a custom object
    question: How do I fetch a single custom object record?
  - id: updateCustomObjectData
    intent: Update one record in a custom object
    question: How do I edit a single custom object record?
  - id: getFieldDefinition_customObjectsApi
    intent: Get a custom object field definition
    question: What are the definition and type of a field in a custom object?
  phrasing_ops: 12
  slug: rockwell-automation-custom-objects-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Customer Parts API is used to manage customer part master data.
  name: Rockwell Automation Customer Parts API
  phrasing_intents:
  - id: createCustomerPart
    intent: Create a customer part
    question: How do I add a new customer part to the master data?
  - id: listCustomerParts
    intent: List customer parts
    question: Which customer parts have been modified since a given date?
  - id: deleteCustomerPart
    intent: Delete a customer part
    question: How do I remove a customer part from master data?
  - id: getCustomerPart
    intent: Get a customer part
    question: What part number and description does a customer part have?
  - id: updateCustomerPart
    intent: Update a customer part
    question: How do I change the description of an existing customer part?
  - id: syncCustomerParts
    intent: Sync customer parts from another system
    question: How do I bring customer parts from another system into master data?
  phrasing_ops: 6
  slug: rockwell-automation-customer-parts-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Customer Shippers API is used to manage customer shipper data.
  name: Rockwell Automation Customer Shippers API
  phrasing_intents:
  - id: createShipper
    intent: Create a customer shipper
    question: How do I create a shipper for a customer order?
  - id: getCustomerShipperLine
    intent: Get a customer shipper line
    question: What are the details of one line on a customer shipper?
  - id: getCustomerShipper
    intent: Get a customer shipper
    question: How do I look up a customer shipper by ID?
  - id: listCustomerShipperLineContainers
    intent: List containers on a shipper line
    question: Which containers are loaded on a shipper line?
  - id: listCustomerShipperLineReleases
    intent: List releases scheduled on a shipper line
    question: Which releases are scheduled on a shipper line?
  - id: listCustomerShipperLines
    intent: List lines on a customer shipper
    question: What lines make up a customer shipper?
  - id: listCustomerShippers
    intent: List customer shippers
    question: Which customer shippers have been shipped to a particular carrier?
  - id: loadContainer
    intent: Load a container onto a shipper line
    question: How do I load a container onto a shipper line?
  phrasing_ops: 12
  slug: rockwell-automation-customer-shippers-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Customer Trucks API is used to manage customer truck data.
  name: Rockwell Automation Customer Trucks API
  phrasing_intents:
  - id: createCustomerTruck
    intent: Create a customer truck
    question: How do I record a new customer truck with its freight terms and truck type?
  - id: getCustomerTruck
    intent: Get a customer truck
    question: What freight terms and truck type does a customer truck have?
  - id: listCustomerTrucks
    intent: List customer trucks
    question: Which customer trucks were shipped by a given carrier?
  - id: shipTruck
    intent: Ship a customer truck
    question: How do I mark a customer truck as shipped?
  - id: updateCustomerTruck
    intent: Update a customer truck
    question: Can I change the freight terms or truck type of an existing customer truck?
  phrasing_ops: 5
  slug: rockwell-automation-customer-trucks-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Customers API is used to manage customer master data, including financial information and addresses.
  name: Rockwell Automation Customers API
  phrasing_intents:
  - id: createCustomerAddress
    intent: Add an address to a customer
    question: How do I add a new shipping address for a customer?
  - id: listCustomerAddresses
    intent: List a customer's addresses
    question: Which addresses are set up for a customer?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to the master data?
  - id: listCustomers
    intent: List customers
    question: Who are our customers?
  - id: deactivateCustomer
    intent: Deactivate a customer
    question: How do I deactivate a customer?
  - id: deleteCustomerAddress
    intent: Delete a customer address
    question: How do I remove an address from a customer?
  - id: getCustomerAddress
    intent: Get one customer address
    question: What are the details of a specific customer address?
  - id: updateCustomerAddress
    intent: Update a customer address
    question: How do I change the phone number on a customer address?
  phrasing_ops: 15
  slug: rockwell-automation-customers-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Deviation Status API is used to manage deviation status data.
  name: Rockwell Automation Deviation Status API
  phrasing_intents:
  - id: listDeviationStatus
    intent: List deviation statuses
    question: What deviation statuses are configured in Plex Quality?
  phrasing_ops: 1
  slug: rockwell-automation-deviation-status-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Deviations API is used to manage deviation data.
  name: Rockwell Automation Deviations API
  phrasing_intents:
  - id: getDeviation
    intent: Get a quality deviation
    question: What details are recorded on a quality deviation?
  - id: listDeviations
    intent: List quality deviations with filters
    question: Which quality deviations have been recorded against a particular job?
  phrasing_ops: 2
  slug: rockwell-automation-deviations-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Digital Work Instructions API provides endpoints for managing and retrieving process groups, process steps, and reporting on process step execution information for digital work instructions.
  name: Rockwell Automation Digital Work Instructions API
  phrasing_intents:
  - id: createProcessGroup
    intent: Create a work instructions process group
    question: How do I add a new process group to a work instructions process group?
  - id: listProcessGroups
    intent: List work instructions process groups
    question: Which work instructions process groups exist for a part operation?
  - id: createProcessStepInstallBomComponents
    intent: Add components to a process step's Install BOM
    question: How do I add new components to a process step's Install BOM?
  - id: deleteProcessStepInstallBomComponents
    intent: Remove components from a process step's Install BOM
    question: How do I remove components from a process step's Install BOM?
  - id: listProcessStepInstallBomComponents
    intent: List components of a process step's Install BOM
    question: What components are installed on a process step?
  - id: updateProcessStepInstallBomComponents
    intent: Update a process step's Install BOM components
    question: How do I change the quantity of components on a process step's Install BOM?
  - id: createProcessStep
    intent: Create a process step in a process group
    question: How do I add a new process step to a work instructions process group?
  - id: listProcessSteps
    intent: List process steps in a process group
    question: What process steps are in a process group?
  phrasing_ops: 22
  slug: rockwell-automation-digital-work-instructions-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Document Control System (DCS) API is used retrieve documents and list attachments.
  name: Rockwell Automation Document Control System API
  phrasing_intents:
  - id: createWebAttachment
    intent: Attach a web address to a record
    question: How do I link a web URL to a deviation or SOP record?
  - id: getDocumentFile
    intent: Download a document's file
    question: How do I download the actual file behind a document?
  - id: listAttachmentGroups
    intent: List document attachment groups
    question: Which attachment groups exist for linking documents to records?
  - id: listAttachments
    intent: List file attachments on a record
    question: What files are attached to a deviation or SOP record?
  phrasing_ops: 4
  slug: rockwell-automation-document-control-system-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Dynamic Multi Out Sets API is used to manage dynamic multi out set data.
  name: Rockwell Automation Dynamic Multi Out Sets API
  phrasing_intents:
  - id: createDynamicMultiOutSet
    intent: Create a dynamic multi out set
    question: How do I create a dynamic multi out set for a group of job operations?
  - id: listDynamicMultiOutSets
    intent: List dynamic multi out sets
    question: Which dynamic multi out sets are planned to start in a given date range?
  - id: getDynamicMultiOutSet
    intent: Get a dynamic multi out set
    question: What job operations are tied to a dynamic multi out set?
  phrasing_ops: 3
  slug: rockwell-automation-dynamic-multi-out-sets-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Dynamic Multi Out Templates API is used to manage dynamic multi out template data.
  name: Rockwell Automation Dynamic Multi Out Templates API
  phrasing_intents:
  - id: getDynamicMultiOutTemplatePartOperation
    intent: Get one part operation on a multi-out template
    question: How do I read a single part operation attached to a dynamic multi-out template?
  - id: getDynamicMultiOutTemplate
    intent: Get a dynamic multi-out template
    question: What does a dynamic multi-out template contain?
  - id: listDynamicMultiOutTemplatePartOperations
    intent: List part operations on a multi-out template
    question: Which part operations belong to a dynamic multi-out template?
  - id: listDynamicMultiOutTemplates
    intent: List dynamic multi-out templates
    question: Which dynamic multi-out templates exist?
  phrasing_ops: 4
  slug: rockwell-automation-dynamic-multi-out-templates-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The EDI API is used to manage EDI data.
  name: Rockwell Automation EDI API
  phrasing_intents:
  - id: clearLogLoadError
    intent: Clear a load error from an EDI log
    question: How do I clear a load error I already recorded on an EDI log?
  - id: createLogLoadError
    intent: Record a load error on an EDI log
    question: How do I log that an EDI document failed to load?
  - id: clearLogProblem
    intent: Clear a problem from an EDI log
    question: How do I clear a problem I already recorded on an EDI log?
  - id: createLogProblem
    intent: Record a problem on an EDI log
    question: How do I log that an EDI document has a problem?
  - id: createDocument
    intent: Add an EDI document to a log
    question: How do I add a raw EDI document to an EDI log?
  - id: getEdiDocument
    intent: Get an EDI document
    question: How do I fetch the raw EDI document behind a log entry?
  - id: createLogXmlRepresentation
    intent: Add an XML representation to an EDI log
    question: How do I store the canonical XML form of an EDI document on a log?
  - id: createLog
    intent: Create an EDI log record
    question: How do I create a new EDI log record for a document?
  phrasing_ops: 27
  slug: rockwell-automation-edi-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: 'The Employees API is used to manage employee and user master data. Note: Any endpoints that alter data cannot be used if your PCN has been fully migrated to IAM. The Get and List endpoints are still a'
  name: Rockwell Automation Employees API
  phrasing_intents:
  - id: activateEmployee
    intent: Activate an employee and their user account
    question: How do I reactivate an employee who left and needs a user account again?
  - id: createEmployee
    intent: Create an employee and user account
    question: How do I add a new employee and their user account in one step?
  - id: listEmployees
    intent: Find employees by name, badge, email or supervisor
    question: Can I find employees by badge number or email address?
  - id: deactivateEmployee
    intent: Deactivate an employee and their user account
    question: How do I deactivate an employee and disable their user account?
  - id: getEmployee
    intent: Get an employee record
    question: What department and shift is a specific employee in?
  - id: updateEmployee
    intent: Update an existing employee record
    question: How do I change an employee's department or shift?
  - id: syncEmployees
    intent: Create and update employees from another system
    question: How do I bring employees from my HR system into Plex?
  - id: transferEmployee
    intent: Transfer an employee to another tenant
    question: How do I move an employee to a different tenant in the same enterprise?
  phrasing_ops: 8
  slug: rockwell-automation-employees-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Equipment API is used to manage equipment data.
  name: Rockwell Automation Equipment API
  phrasing_intents:
  - id: createEquipmentAttribute
    intent: Create an equipment attribute
    question: How do I add a new attribute to a unit's equipment?
  - id: listEquipmentAttributes
    intent: List equipment attributes
    question: What attributes are defined for equipment, like length or temperature?
  - id: getEquipmentAttributes
    intent: Get an equipment attribute
    question: What unit and values does a specific equipment attribute have?
  - id: updateEquipmentAttribute
    intent: Update an equipment attribute
    question: How do I rename an existing equipment attribute?
  - id: getEquipmentTypes
    intent: Get an equipment type
    question: What are the details of a specific equipment type?
  - id: getEquipment
    intent: Get equipment
    question: What is the status and location of a specific piece of equipment?
  - id: listEquipmentTypes
    intent: List equipment types
    question: What equipment types are defined in the maintenance system?
  - id: listEquipment
    intent: List equipment
    question: Which equipment is located in a particular workcenter?
  phrasing_ops: 8
  slug: rockwell-automation-equipment-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Fiscal Period Statuses API is used to retrieve Fiscal Period Status data.
  name: Rockwell Automation Fiscal Period Statuses API
  phrasing_intents:
  - id: listFiscalPeriodStatuses
    intent: List fiscal period statuses
    question: Which fiscal periods are open, closed or locked?
  phrasing_ops: 1
  slug: rockwell-automation-fiscal-period-statuses-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Formula Types API is used to manage formula types data.
  name: Rockwell Automation Formula Types API
  phrasing_intents:
  - id: listFormulaTypes
    intent: List formula types
    question: What formula types are available for creating quality formulas?
  phrasing_ops: 1
  slug: rockwell-automation-formula-types-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The General Ledger Transactions API is used to retrieve General Ledger Transactions data.
  name: Rockwell Automation General Ledger Transactions API
  phrasing_intents:
  - id: listGlTransactionLinesForApInvoices
    intent: List AP invoice lines for a GL account
    question: Which general ledger lines were posted against my AP invoices?
  - id: listGlTransactionLinesForApPayments
    intent: List AP payment lines for a GL account
    question: Where did my AP payments post in the general ledger?
  - id: listGlTransactionLinesForArDeposits
    intent: List AR deposit lines for a GL account
    question: Which AR deposit lines hit a particular GL account?
  - id: listGlTransactionLinesForArInvoices
    intent: List AR invoice lines for a GL account
    question: Where did my AR invoices post in the general ledger?
  - id: listGlTransactionLinesForJournals
    intent: List journal entry lines for a GL account
    question: Which journal entries posted to a GL account?
  phrasing_ops: 5
  slug: rockwell-automation-general-ledger-transactions-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Identity Mappings API is used to retrieve a list of IDs for a specified standard object by searching against keys or retrieves a list of identity keys and their values that uniquely identify a sta
  name: Rockwell Automation Id Conversion API
  phrasing_intents:
  - id: listIds
    intent: Convert identity keys to IDs
    question: How do I turn a list of machine serial numbers into their IDs?
  - id: listKeys
    intent: Convert IDs to identity keys
    question: How do I get the serial number of a machine from its ID?
  phrasing_ops: 2
  slug: rockwell-automation-id-conversion-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Inspection Modes API is used to manage inspection modes data.
  name: Rockwell Automation Inspection Modes API
  phrasing_intents:
  - id: listInspectionModes
    intent: List inspection modes
    question: Which inspection modes are set up for quality checks?
  phrasing_ops: 1
  slug: rockwell-automation-inspection-modes-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: 'Manage and monitor inventory of purchased components, WIP, and Finished Goods. Disclaimer: This API contains a mixture of stable and beta endpoints. Some endpoints have been recently added as a part o'
  name: Rockwell Automation Inventory Operations Management API
  phrasing_intents:
  - id: adjustSupplyItems
    intent: Adjust supply item quantities
    question: How do I adjust the quantity of a supply item in a location?
  - id: createInventoryReceiptLot
    intent: Create a lot on an inventory receipt
    question: How do I create a new lot for an inventory receipt?
  - id: listInventoryReceiptLots
    intent: List lots on an inventory receipt
    question: Which lots are on a particular inventory receipt?
  - id: createInventoryReceipt
    intent: Create an inventory receipt
    question: How do I record a new inventory receipt?
  - id: listInventoryReceipts
    intent: List inventory receipts
    question: What inventory receipts have come in for a part?
  - id: createInventoryShipment
    intent: Create an inventory shipment
    question: How do I create a new inventory shipment?
  - id: listInventoryShipments
    intent: List inventory shipments
    question: Which inventory shipments have been shipped?
  - id: getContainer
    intent: Get an active container
    question: What is the status of a container by its serial number?
  phrasing_ops: 32
  slug: rockwell-automation-inventory-operations-management-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Inventory Tracking API is used to manage Inventory Data.
  name: Rockwell Automation Inventory Tracking API
  phrasing_intents:
  - id: getContainerBySerialNumber
    intent: Get an inventory container by serial number
    question: How do I look up a container's record from its serial number?
  - id: getMasterUnit
    intent: Get a master unit record
    question: How do I retrieve a master unit's record by ID?
  - id: listMasterUnits
    intent: List master unit records
    question: Which master units are in my inventory?
  - id: updateContainerRfid
    intent: Update a container's RFID tag
    question: How do I change the RFID on a container?
  - id: updateMasterUnitRfid
    intent: Update a master unit's RFID tag
    question: How do I change the RFID on a master unit?
  phrasing_ops: 5
  slug: rockwell-automation-inventory-tracking-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: Manage and schedule production jobs.
  name: Rockwell Automation Job Scheduling API
  phrasing_intents:
  - id: addJob
    intent: Create a production job
    question: How do I create a new production job for a part?
  - id: listJobs
    intent: List production jobs
    question: Which production jobs are due this week?
  - id: addUpdateJobBom
    intent: Add or update a job's BOM components
    question: How do I add a component to a job's bill of materials?
  - id: backwardsSchedule
    intent: Backward-schedule a job's operations
    question: How do I reschedule a job's operations after changing its due date?
  - id: cancelJob
    intent: Cancel a production job
    question: How do I cancel a production job?
  - id: getJobOperationBatch
    intent: Get a job operation's batch
    question: What are the details of one batch on a job operation?
  - id: getJobOperation
    intent: Get a job operation
    question: What are the details of one operation on a job?
  - id: getJob
    intent: Get a production job
    question: What are the details of a production job?
  phrasing_ops: 15
  slug: rockwell-automation-job-scheduling-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Journal Entries API is used to retrieve journal entries and journal entry lines.
  name: Rockwell Automation Journal Entries API
  phrasing_intents:
  - id: createJournalEntry
    intent: Create a general ledger journal entry
    question: How do I post a journal entry for a period?
  - id: listJournalEntriesV2
    intent: List accounting journal entries (v2)
    question: Which general ledger journal entries were posted in a given period?
  - id: getJournalEntryV2
    intent: Get a journal entry (v2)
    question: What lines and totals make up a specific journal entry?
  - id: updateJournalEntry
    intent: Update a journal entry (v2)
    question: Can I change the status or lines of an existing journal entry?
  - id: getJournalEntryV1
    intent: Get a journal entry by resource ID (v1)
    question: Can I fetch a journal entry using its resource ID from the older v1 API?
  - id: listJournalEntriesV1
    intent: List journal entries (v1)
    question: Which journal entries were created by a particular user?
  - id: listJournalEntryLines
    intent: List lines of a journal entry
    question: What debit and credit lines make up a journal entry?
  phrasing_ops: 7
  slug: rockwell-automation-journal-entries-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Just In Sequence API is used to manage sequenced shipping data.
  name: Rockwell Automation Just In Sequence API
  phrasing_intents:
  - id: auditJisRelease
    intent: Confirm a sequenced release
    question: How do I confirm a sequenced release after packing?
  - id: createJisKit
    intent: Create a sequenced kit
    question: How do I create a sequenced kit on a rack?
  - id: listJisKits
    intent: List sequenced kits
    question: Which sequenced kits are ready to ship?
  - id: createJisRack
    intent: Create a sequenced rack
    question: How do I create a sequenced rack for a line sequence?
  - id: listJisRacks
    intent: List sequenced racks
    question: Which sequenced racks are on a given truck?
  - id: createJisRelease
    intent: Create a sequenced release
    question: How do I create a sequenced release for a kit?
  - id: listJisReleases
    intent: List sequenced releases
    question: Which sequenced releases have been shipped?
  - id: createPlannedJisRack
    intent: Create a planned sequenced rack with kits and releases
    question: Can I create a sequenced rack and its kits and releases in Planned status at once?
  phrasing_ops: 17
  slug: rockwell-automation-just-in-sequence-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Key Measurables API is used to manage key measurable (metric) data displayed on the Business Function Dashboard in Plex.
  name: Rockwell Automation Key Measurables API
  phrasing_intents:
  - id: getMetricData
    intent: Get the data behind a metric
    question: How do I pull the actual data points for a metric?
  - id: getMetric
    intent: Look up a metric by its ID
    question: How do I fetch one metric definition by its ID?
  - id: listDataSetDimensions
    intent: List dimensions of a data set
    question: What dimensions does a data set have?
  - id: listDataSetMeasures
    intent: List measures of a data set
    question: What measures are defined on a data set?
  - id: listDataSets
    intent: List data sets
    question: Which data sets are available to me?
  - id: listMetricBenchmarks
    intent: List benchmarks for a metric
    question: What benchmarks are set for a metric?
  - id: listMetrics
    intent: List metrics
    question: What metrics are defined in my environment?
  - id: uploadDataSetFile
    intent: Upload data into a data set
    question: How do I load a file of data into a data set?
  phrasing_ops: 8
  slug: rockwell-automation-key-measurables-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Kit Recommendations API is used to manage BOM recommendations for Material Kitting.
  name: Rockwell Automation Kit Recommendations API
  phrasing_intents:
  - id: createKitRecommendationBomAssociation
    intent: Add BOMs to a kit recommendation
    question: How do I add bill of materials to a kit recommendation?
  - id: deleteKitRecommendationBomAssociation
    intent: Remove BOMs from a kit recommendation
    question: How do I remove bill of materials from a kit recommendation?
  - id: getKitRecommendationBomAssociation
    intent: List BOMs on a kit recommendation
    question: Which bill of materials are attached to a kit recommendation?
  - id: createKitRecommendation
    intent: Create a kit recommendation
    question: How do I start a kit recommendation for a part?
  - id: listKitRecommendations
    intent: List kit recommendations
    question: What kit recommendations exist in engineering?
  - id: getKitRecommendation
    intent: Get a kit recommendation
    question: What does a specific kit recommendation contain?
  phrasing_ops: 6
  slug: rockwell-automation-kit-recommendations-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Operating Parameters API is used to manage operating parameters data. The Operating Parameters module must be enabled.
  name: Rockwell Automation Operating Parameters API
  phrasing_intents:
  - id: getOperatingParameterById
    intent: Get one operating parameter
    question: What is the value of a specific operating parameter?
  - id: listOperatingParameterGroups
    intent: List operating parameter groups
    question: Which operating parameter groups exist for a part operation?
  - id: listOperatingParameters
    intent: List operating parameters
    question: What operating parameters are defined for a unit?
  phrasing_ops: 3
  slug: rockwell-automation-operating-parameters-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Part Specifications API is used to manage part specifications data.
  name: Rockwell Automation Part Specifications API
  phrasing_intents:
  - id: addOrUpdatePartSpecification
    intent: Define or update a quality inspection spec
    question: How do I add a process dimension spec to a part for Quality Control?
  - id: listPartSpecifications
    intent: List part specifications
    question: Which dimensional specifications are set up for a particular part?
  - id: deletePartSpecification
    intent: Delete a part specification
    question: How do I remove a part specification I no longer use?
  - id: getPartSpecification
    intent: Get a part specification
    question: What tolerance and unit does a specific part specification use?
  phrasing_ops: 4
  slug: rockwell-automation-part-specifications-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Parts API is used to manage part master data.
  name: Rockwell Automation Parts API
  phrasing_intents:
  - id: createPartV2
    intent: Create a part (v2)
    question: How do I create a new part in MDM v2?
  - id: listPartsV2
    intent: List parts (v2)
    question: How do I list all parts in the MDM v2 API?
  - id: createPartV1
    intent: Create a part (v1)
    question: How do I create a part with the MDM v1 API?
  - id: listPartsV1
    intent: List parts (v1)
    question: How do I list parts using the older MDM v1 API?
  - id: deletePartV2
    intent: Delete a part (v2)
    question: How do I delete a part with the MDM v2 API?
  - id: getPartV2
    intent: Get a part (v2)
    question: How do I look up a part by its v2 MDM ID?
  - id: updatePartV2
    intent: Update a part (v2)
    question: How do I change a part's status or lead time in MDM v2?
  - id: deletePartV1
    intent: Delete a part (v1)
    question: How do I delete a part with the MDM v1 API?
  phrasing_ops: 12
  slug: rockwell-automation-parts-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The 'Plex APM API' is used to fetch equipment(assets) and parameters(tags) data from Plex APM(IIoT).
  name: Rockwell Automation Plex APM API
  phrasing_intents:
  - id: getAssetList
    intent: List equipment assets in APM
    question: Which machines are configured as equipment assets in my APM system?
  - id: getAssetNumericalData
    intent: Get numerical data from assets
    question: How do I pull numeric asset data between two dates?
  - id: getAssetStatuses
    intent: Get equipment status events
    question: What status events happened on my equipment between two dates?
  - id: getElapsedTimeByAssets
    intent: Get event elapsed time by equipment
    question: How long did equipment events run, grouped by equipment?
  - id: getElapsedTimeByTags
    intent: Get event elapsed time by tag
    question: How much time did each tag spend in events, grouped by tag?
  - id: getLatestTagValue
    intent: Get the latest tag value for equipment
    question: What is the most recent value of a tag on my equipment?
  - id: getTagValueAtSpecifiedTime
    intent: Get tag value for equipment at a past time
    question: What was a tag's value on my equipment at a specific past time?
  phrasing_ops: 7
  slug: rockwell-automation-plex-apm-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: Tag Data Endpoint You can use this to query the data points(numerical tags data) and events(boolean and string tags data) from Plex APM. In order to query the data, currently, only $filter, $select an
  name: Rockwell Automation Plex APM OData API
  phrasing_intents:
  - id: getTagData
    intent: Get tag data and events
    question: How do I pull numerical tag data and boolean events from Plex?
  phrasing_ops: 1
  slug: rockwell-automation-plex-apm-odata-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Price Adjustments API is used to manage price adjustment data.
  name: Rockwell Automation Price Adjustments API
  phrasing_intents:
  - id: createPriceAdjustment
    intent: Create a price adjustment
    question: How do I give a customer a discount by creating a price adjustment?
  - id: listPriceAdjustments
    intent: List price adjustments
    question: Which price adjustments apply to a particular part number?
  - id: getPriceAdjustment
    intent: Get a price adjustment
    question: What are the details of one price adjustment?
  phrasing_ops: 3
  slug: rockwell-automation-price-adjustments-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Process Control Plans API is used to manage process control recipe control plans data.
  name: Rockwell Automation Process Control Plans API
  phrasing_intents:
  - id: getProcessControlRecipePlanLine
    intent: Get one control plan line
    question: How do I read a single inspection step from a process control plan?
  - id: getProcessControlRecipePlan
    intent: Get a process control plan
    question: How do I retrieve a process control plan by its id?
  - id: listProcessControlRecipePlanLines
    intent: List inspection steps in a control plan
    question: Which inspection steps are in a process control plan?
  - id: listProcessControlRecipePlans
    intent: List process control plans
    question: Which process control plans exist for a recipe family?
  phrasing_ops: 4
  slug: rockwell-automation-process-control-plans-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Process Control Recipe Family API is used to manage process control recipe family data.
  name: Rockwell Automation Process Control Recipe Family API
  phrasing_intents:
  - id: getProcessControlRecipeFamily
    intent: Get a process control recipe family
    question: What does a process control recipe family contain?
  - id: getProcessControlRecipe
    intent: Get a process control recipe
    question: How do I read one process control recipe?
  - id: listProcessControlRecipeFamilies
    intent: List process control recipe families
    question: Which process control recipe families exist?
  - id: listProcessControlRecipes
    intent: List process control recipes
    question: What recipes are in a recipe family?
  phrasing_ops: 4
  slug: rockwell-automation-process-control-recipe-family-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Process Control Recipe Family Types API is used to manage process control recipe family types data.
  name: Rockwell Automation Process Control Recipe Family Types API
  phrasing_intents:
  - id: listProcessControlRecipeFamilyTypes
    intent: List process control recipe family types
    question: What process control recipe family types exist?
  phrasing_ops: 1
  slug: rockwell-automation-process-control-recipe-family-types-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Process Routings API is used to manage part operations.
  name: Rockwell Automation Process Routings API
  phrasing_intents:
  - id: createPartOperation
    intent: Add an operation to a routing
    question: How do I add a new operation to a part's routing?
  - id: listPartOperations
    intent: List part operations
    question: Which operations are set up for a given part?
  - id: deactivatePartOperation
    intent: Deactivate a routing operation
    question: How do I deactivate an operation on a routing?
  - id: getNote
    intent: Get a routing operation's note
    question: What note is attached to a routing operation?
  - id: updateNote
    intent: Update a routing operation's note
    question: How do I change the note on a routing operation?
  - id: getOperation
    intent: Get an operation
    question: What are the details of a given operation?
  - id: getPartOperationDescription
    intent: Get a routing operation's description
    question: What description is on a routing operation?
  - id: updatePartOperationDescription
    intent: Update a routing operation's description
    question: How do I change the description on a routing operation?
  phrasing_ops: 17
  slug: rockwell-automation-process-routings-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Process Specifications API is used to manage process specification data.
  name: Rockwell Automation Process Specifications API
  phrasing_intents:
  - id: getProcessSpecification
    intent: Get one process specification
    question: How do I look up a single process specification by ID?
  - id: listProcessSpecifications
    intent: List process specifications
    question: Which process specifications exist for a recipe family?
  phrasing_ops: 2
  slug: rockwell-automation-process-specifications-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: 'Manage and monitor shop floor activities. Disclaimer: This API contains a mixture of stable and beta endpoints. Some endpoints have been recently added as a part of a limited beta release for our comm'
  name: Rockwell Automation Production Operations Management API
  phrasing_intents:
  - id: activateTankEventsLocationIgnoreForLotTrace
    intent: Ignore a lot on tank events at a location
    question: How do I stop tank events from tracking a lot at a specific location?
  - id: activateTankEventsWorkcenterIgnoreForLotTrace
    intent: Ignore a lot on tank events at a workcenter
    question: How do I stop tank events from tracking a lot at a workcenter?
  - id: addSourceInventory
    intent: Load a container into a workcenter's source inventory
    question: How do I load a container into a workcenter's loaded source inventory?
  - id: getLoadedSourceInventory
    intent: List inventory loaded on a workcenter
    question: What source inventory is currently loaded on a workcenter?
  - id: unloadAllSourceInventory
    intent: Unload all source inventory from a workcenter
    question: How do I clear every container out of a workcenter's loaded source inventory?
  - id: assignLot
    intent: Assign a lot to a workcenter setup
    question: How do I assign a lot to a workcenter setup for a job operation?
  - id: clearLotFromSetupContainer
    intent: Clear the lot from a workcenter setup
    question: How do I clear the lot off a workcenter's setup container?
  - id: clockInOperator
    intent: Clock an operator into a workcenter
    question: How do I clock an operator into a workcenter by their account ID?
  phrasing_ops: 51
  slug: rockwell-automation-production-operations-management-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Purchase Order Releases API is used to retrieve and modify purchase order releases.
  name: Rockwell Automation Purchase Order Releases API
  phrasing_intents:
  - id: cancelRelease
    intent: Cancel a purchase order release
    question: How do I cancel a purchase order release?
  - id: createReleaseV2-BETA1
    intent: Create a purchase order release (v2-beta1)
    question: How do I create a purchase order release through the v2-beta1 API?
  - id: listReleasesV2-BETA1
    intent: List purchase order releases (v2-beta1)
    question: Which purchase order releases are planned for a given supplier?
  - id: createReleaseV1
    intent: Create a purchase order release (v1)
    question: How do I create a purchase order release with the v1 API?
  - id: listReleasesV1
    intent: List purchase order releases (v1)
    question: Which purchase order releases have a planned status?
  - id: createReleases
    intent: Create several purchase order releases at once
    question: Can I insert multiple purchase order releases in one request?
  - id: deleteRelease
    intent: Delete a purchase order release
    question: How do I delete a purchase order release?
  - id: getReleaseV1
    intent: Get a purchase order release (v1)
    question: What is the due date and quantity of a purchase order release?
  phrasing_ops: 12
  slug: rockwell-automation-purchase-order-releases-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: Use the Purchase Order Releases Batch API to send a large number of release Create, Update, or Cancel requests to Plex for processing. Send a POST request to a batch endpoint and Plex will process the
  name: Rockwell Automation Purchase Order Releases Batch API
  phrasing_intents:
  - id: cancelReleaseBatch
    intent: Cancel a batch of purchase order releases
    question: How do I cancel a batch of purchase order releases that are still in progress?
  - id: createReleaseBatchV2-BETA1
    intent: Create a batch of purchase order releases (v2-beta1)
    question: How do I create a batch of purchase order releases using the v2-beta1 API?
  - id: createReleaseBatchV1
    intent: Create a batch of purchase order releases (v1)
    question: How do I create a batch of purchase order releases with the v1 API?
  - id: deleteReleaseBatchV2-BETA1
    intent: Delete a batch of purchase order releases (v2-beta1)
    question: How do I delete a batch of purchase order releases with the v2-beta1 API?
  - id: deleteReleaseBatchV1
    intent: Delete a batch of purchase order releases
    question: How do I delete a batch of purchase order releases that haven't shipped?
  - id: getReleaseBatchV2-BETA1
    intent: Get a batch of purchase order releases (v2-beta1)
    question: How do I check the progress of a batch of purchase order releases with the v2-beta1 API?
  - id: getReleaseBatchV1
    intent: Check a batch of release deletions
    question: Has my batch of release deletions finished?
  - id: updateReleaseBatchV2-BETA1
    intent: Update a batch of purchase order releases (v2-beta1)
    question: How do I change the due date and quantity of a batch of purchase order releases with the v2-beta1 API?
  phrasing_ops: 9
  slug: rockwell-automation-purchase-order-releases-batch-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Purchase Orders API is used to retrieve purchase order information, including line items. This API exposes endpoints to retrieve purchase orders and their sub-resources in the context of Purchasin
  name: Rockwell Automation Purchase Orders API
  phrasing_intents:
  - id: getLineItem
    intent: Get one line item on a purchase order
    question: How do I see the details of a single PO line item?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: How do I look up a purchase order by its ID?
  - id: listLineItems
    intent: List line items on a purchase order
    question: Which line items are on a purchase order?
  - id: listPurchaseOrderPrices
    intent: List price history for a PO line item
    question: What price has a line item on a purchase order carried over time?
  - id: listPurchaseOrderStatuses
    intent: List purchase order statuses
    question: What statuses can a purchase order be in?
  - id: listPurchaseOrderTypes
    intent: List purchase order types
    question: What types of purchase orders exist, like blanket or direct materials?
  - id: listPurchaseOrders
    intent: List purchase orders
    question: How do I find purchase orders from a particular supplier?
  phrasing_ops: 7
  slug: rockwell-automation-purchase-orders-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Receipts API is used to retrieve receipts.
  name: Rockwell Automation Receipts API
  phrasing_intents:
  - id: getReceipt
    intent: Get a purchase receipt
    question: How do I look up one receipt by its ID?
  - id: listReceipts
    intent: List purchase receipts
    question: Which receipts came in on a given date?
  phrasing_ops: 2
  slug: rockwell-automation-receipts-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Sales Orders API is used to manage sales order data.
  name: Rockwell Automation Sales Orders API
  phrasing_intents:
  - id: createCustomerPurchaseOrder
    intent: Create a customer purchase order
    question: How do I create a new customer purchase order?
  - id: listSalesOrders
    intent: List sales orders
    question: How do I find sales orders for a customer?
  - id: createOrderLine
    intent: Add a line to a sales order
    question: How do I add a new line item to an existing customer purchase order?
  - id: listSalesOrderLines
    intent: List lines on a sales order
    question: What lines are on a given sales order?
  - id: createSalesOrderLineApprovedShipTo
    intent: Approve a ship-to address on an order line
    question: How do I approve a ship-to address for a line on a customer purchase order?
  - id: listSalesOrderLineApprovedShipTos
    intent: List approved ship-to addresses for an order line
    question: Which ship-to addresses are approved for a line on a customer purchase order?
  - id: createSalesOrderLinePrice
    intent: Add a price to an order line
    question: How do I set a price on a line of a customer purchase order?
  - id: listSalesOrderLinePrices
    intent: List prices on an order line
    question: What prices are set on a line of a customer purchase order?
  phrasing_ops: 16
  slug: rockwell-automation-sales-orders-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Sales Releases API is used to manage sales release data.
  name: Rockwell Automation Sales Releases API
  phrasing_intents:
  - id: createRelease
    intent: Create a sales release
    question: How do I create a new sales release for a kit?
  - id: listReleases
    intent: List sales releases
    question: Which sales releases are due before a certain date?
  - id: getReleaseEdiDetails
    intent: Get a sales release's EDI details
    question: What EDI line numbers and dock code are on a sales release?
  - id: updateReleaseEdiDetails
    intent: Update a sales release's EDI details
    question: How do I change the dock code on a sales release?
  - id: getRelease
    intent: Get a sales release
    question: What is the status and due date of a sales release?
  - id: updateRelease
    intent: Update a sales release
    question: How do I change the due date and quantity of a sales release?
  phrasing_ops: 6
  slug: rockwell-automation-sales-releases-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Sample Plans API is used to manage sample plan data.
  name: Rockwell Automation Sample Plans API
  phrasing_intents:
  - id: listSamplePlans
    intent: List sample plans
    question: Which sample plans exist for quality testing?
  phrasing_ops: 1
  slug: rockwell-automation-sample-plans-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Shipping Inventory API is used to manage shipping inventory data.
  name: Rockwell Automation Shipping Inventory API
  phrasing_intents:
  - id: getContainerShippingDetails
    intent: Get shipping details for a container
    question: Where is a container being shipped to and when?
  - id: getMasterUnit_shippingInventoryApi
    intent: Get master unit shipping details
    question: What are the shipping details of a master unit?
  - id: getPartShippingDetails
    intent: Get shipping details for a part
    question: Has a particular part been shipped yet?
  - id: listShippableContainers
    intent: List containers ready to ship
    question: Which containers at a location are ready to ship?
  phrasing_ops: 4
  slug: rockwell-automation-shipping-inventory-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Specification Types API is used to manage specification type data.
  name: Rockwell Automation Specification Types API
  phrasing_intents:
  - id: listSpecificationTypes
    intent: List specification types
    question: What specification types are available for quality checks?
  phrasing_ops: 1
  slug: rockwell-automation-specification-types-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Supplier Returns API is used to retrieve supplier returns, including line items.
  name: Rockwell Automation Supplier Returns API
  phrasing_intents:
  - id: getSupplierReturn
    intent: Get a supplier return
    question: How do I look up one supplier return by its ID?
  - id: listSupplierReturnLines
    intent: List the lines of a supplier return
    question: Which items were included in a supplier return?
  - id: listSupplierReturns
    intent: List supplier returns
    question: Which supplier returns have I issued?
  phrasing_ops: 3
  slug: rockwell-automation-supplier-returns-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Suppliers API is used to manage supplier master data, including financial information, addresses, and purchasing information.
  name: Rockwell Automation Suppliers API
  phrasing_intents:
  - id: createSupplierAddress
    intent: Add an address to a supplier
    question: How do I add a billing or shipping address to a supplier?
  - id: listSupplierAddresses
    intent: List a supplier's addresses
    question: What addresses are recorded for a supplier?
  - id: createSupplier
    intent: Create a supplier
    question: How do I add a new supplier to the master data?
  - id: listSuppliers
    intent: List suppliers
    question: Which suppliers are set up in Plex?
  - id: deactivateSupplier
    intent: Deactivate a supplier
    question: How do I deactivate a supplier that is no longer used?
  - id: deleteSupplierAddress
    intent: Delete a supplier address
    question: How do I remove an address from a supplier?
  - id: getSupplierAddress
    intent: Get one supplier address
    question: How do I lookup a single address on a supplier?
  - id: updateSupplierAddress
    intent: Update a supplier address
    question: How do I change the phone number on a supplier's address?
  phrasing_ops: 16
  slug: rockwell-automation-suppliers-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Supply Item Suppliers API is used to retrieve supply item suppliers and pricing information.
  name: Rockwell Automation Supply Item Suppliers API
  phrasing_intents:
  - id: getSupplyItemSupplier
    intent: Get a supply item's supplier
    question: Which supplier is set up for a supply item?
  - id: listPrices_supplyItemSuppliersApi
    intent: List a supply item's supplier prices
    question: What prices does a supplier charge for a supply item?
  - id: listSupplierItemSuppliers
    intent: List supply item suppliers
    question: Which suppliers carry a supply item?
  phrasing_ops: 3
  slug: rockwell-automation-supply-item-suppliers-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Supply Items API is used to manage supply item master data.
  name: Rockwell Automation Supply Items API
  phrasing_intents:
  - id: activateSupplyItem
    intent: Activate a supply item
    question: How do I activate a supply item so it can be ordered?
  - id: createSupplyItem
    intent: Create a supply item
    question: How do I add a new supply item to the catalog?
  - id: listSupplyItems_supplyItemsApi
    intent: List supply items
    question: Which supply items are in a given category or priority?
  - id: deactivateSupplyItem
    intent: Deactivate a supply item
    question: How do I stop a supply item from being ordered?
  - id: deleteSupplyItem
    intent: Delete a supply item
    question: How do I permanently remove a supply item from the catalog?
  - id: getSupplyItem_supplyItemsApi
    intent: Get a supply item
    question: What are the details of one supply item?
  - id: updateSupplyItem
    intent: Update a supply item
    question: How do I change the unit price of an existing supply item?
  - id: syncSupplyItem
    intent: Bulk add or update supply items
    question: How do I load a batch of supply items with their sub-resources into Plex in one call?
  phrasing_ops: 8
  slug: rockwell-automation-supply-items-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Tenant Directory API is used to retrieve tenant information for use with other Plex APIs.
  name: Rockwell Automation Tenant Directory API
  phrasing_intents:
  - id: getTenant
    intent: Get one manufacturing tenant
    question: How do I look up a single manufacturing tenant by ID?
  - id: listTenants
    intent: List manufacturing tenants
    question: Which manufacturing tenants exist in my tenant directory?
  phrasing_ops: 2
  slug: rockwell-automation-tenant-directory-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Time Clock Entries API is used to retrieve time clock entries.
  name: Rockwell Automation Time Clock Entries API
  phrasing_intents:
  - id: listTimeClockEntries
    intent: List time clock entries
    question: How do I pull time clock entries for one employee?
  phrasing_ops: 1
  slug: rockwell-automation-time-clock-entries-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Tolerance Types API is used to manage tolerance types data.
  name: Rockwell Automation Tolerance Types API
  phrasing_intents:
  - id: listToleranceTypes
    intent: List tolerance types
    question: What tolerance types are defined in Plex Quality?
  phrasing_ops: 1
  slug: rockwell-automation-tolerance-types-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Transfer Orders API is used to manage transfer order data.
  name: Rockwell Automation Transfer Orders API
  phrasing_intents:
  - id: cancelTransferOrder
    intent: Cancel a transfer order
    question: How do I cancel a transfer order that is no longer needed?
  - id: createTransferOrder
    intent: Create a transfer order
    question: How do I create a transfer order to move stock between buildings?
  - id: listTransferOrders
    intent: List transfer orders
    question: Which transfer orders are still in progress?
  - id: getTransferOrder
    intent: Get a transfer order
    question: What are the details of one transfer order?
  - id: updateTransferOrder
    intent: Update a transfer order
    question: Can I change the quantity or ship date of an existing transfer order?
  phrasing_ops: 5
  slug: rockwell-automation-transfer-orders-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The Trial Balances API is used to retrieve Trial Balance data.
  name: Rockwell Automation Trial Balances API
  phrasing_intents:
  - id: getTrialBalance
    intent: Generate a trial balance report
    question: How do I pull a trial balance for a date range?
  phrasing_ops: 1
  slug: rockwell-automation-trial-balances-api-api
- baseURL: https://connect.plex.com
  baseurl_source: declared
  description: The User Accounts API is used to manage user account master data.
  name: Rockwell Automation User Accounts API
  phrasing_intents:
  - id: getUserAccount
    intent: Get a user account by ID
    question: How do I look up a user account by its ID?
  - id: listUserAccounts
    intent: Find user accounts by email or name
    question: Can I find a user account by email address?
  phrasing_ops: 2
  slug: rockwell-automation-user-accounts-api-api
artifact_total: 155
common:
- group: other
  href: https://artifacts.apis.io/rockwell-automation/capabilities/rockwell-automation-capability-edges.yml
  title: Rockwell Automation Business Capability Map
  type: CapabilityMap
  url: capabilities/rockwell-automation-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://engage.rockwellautomation.com/HigherLogic/Security/SAML/localSAMLLoginService.aspx?ReturnUrl=https%3a%2f%2fengage.rockwellautomation.com%2fhome
- group: agent
  href: https://artifacts.apis.io/rockwell-automation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rockwell-automation/agentic-access/rockwell-automation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rockwell-automation-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rockwell-automation/rate-limits/rockwell-automation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rockwell-automation-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/rules/rockwell-automation-rules.yml
  title: ''
  type: Spectral
  url: rules/rockwell-automation-rules.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/rules/rockwell-automation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/rockwell-automation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/json-ld/rockwell-automation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rockwell-automation-context.jsonld
- group: design
  href: https://artifacts.apis.io/rockwell-automation/data-model/rockwell-automation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rockwell-automation-data-model.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/conventions/rockwell-automation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rockwell-automation-conventions.yml
- group: start
  href: https://artifacts.apis.io/rockwell-automation/sandbox/rockwell-automation-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rockwell-automation-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/errors/rockwell-automation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rockwell-automation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rockwell-automation/conformance/rockwell-automation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rockwell-automation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rockwell-automation/llms/rockwell-automation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rockwell-automation-llms.txt
- group: auth
  href: https://artifacts.apis.io/rockwell-automation/well-known/rockwell-automation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rockwell-automation-security.txt
- group: auth
  href: https://artifacts.apis.io/rockwell-automation/well-known/rockwell-automation-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rockwell-automation-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/rockwell-automation/well-known/rockwell-automation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rockwell-automation-well-known.yml
- group: other
  href: https://artifacts.apis.io/rockwell-automation/hosts/rockwell-automation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rockwell-automation-hosts.yml
- group: build
  href: https://artifacts.apis.io/rockwell-automation/integrations/rockwell-automation-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rockwell-automation-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rockwell-automation/vendors/rockwell-automation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rockwell-automation-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-automation/authentication/rockwell-automation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rockwell-automation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-automation/security/rockwell-automation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rockwell-automation-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/rockwell-automation/finops/rockwell-automation-finops.yml
  title: ''
  type: FinOps
  url: finops/rockwell-automation-finops.yml
- group: auth
  href: https://artifacts.apis.io/rockwell-automation/security/rockwell-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rockwell-automation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rockwell-automation
- group: company
  title: ''
  type: Website
  url: https://www.rockwellautomation.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.rockwellautomation.com/en-us/support/documentation.html
- group: start
  title: ''
  type: Portal
  url: https://developers.plex.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RockwellAutomation
- group: operate
  title: ''
  type: Support
  url: https://www.rockwellautomation.com/en-us/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rockwellautomation.com/en-us/company/about-us/legal-notices/privacy-and-cookies-policy.html
- group: company
  title: ''
  type: Blog
  url: https://www.rockwellautomation.com/en-us/company/news/blogs/
- group: docs
  href: https://artifacts.apis.io/rockwell-automation/json-schema/rockwell-automation-plex-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/rockwell-automation-plex-order-schema.json
- group: design
  href: https://artifacts.apis.io/rockwell-automation/json-structure/rockwell-automation-plex-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/rockwell-automation-plex-structure.json
- group: design
  href: https://artifacts.apis.io/rockwell-automation/json-ld/rockwell-automation-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/rockwell-automation-context.jsonld
- group: design
  href: https://artifacts.apis.io/rockwell-automation/vocabulary/rockwell-automation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rockwell-automation-vocabulary.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.plex.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engage.rockwellautomation.com/termsandconditions
- group: commercial
  href: https://artifacts.apis.io/rockwell-automation/terms/rockwell-automation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rockwell-automation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rockwell-automation/eligibility/rockwell-automation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rockwell-automation-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rockwell-automation/data-license/rockwell-automation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rockwell-automation-data-license.yml
created: '2026-03-21'
description: Rockwell Automation is a global provider of industrial automation and digital transformation solutions, helping manufacturers boost productivity, sustainability, and agility. The company offers a portfolio of hardware, software, and services including programmable logic controllers (PLCs), industrial networking, motor control, safety systems, and the FactoryTalk software suite for MES, SCADA, historian, remote access, and industrial data management.
finops:
- has_sources: false
  method: generated
  name: Rockwell Automation Finops
  primary_unit: request
  service_category: API
  slug: rockwell-automation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rockwell-automation.png
json_schemas:
- name: AccountsPayableInvoiceDto
  property_count: 48
  slug: rockwell-automation-accounts-payable-invoice-dto
- name: AccountsPayableInvoiceReceiptsDto
  property_count: 1
  slug: rockwell-automation-accounts-payable-invoice-receipts-dto
- name: AccountsPayablePaymentDto
  property_count: 27
  slug: rockwell-automation-accounts-payable-payment-dto
- name: AccountsReceivableDepositDto
  property_count: 20
  slug: rockwell-automation-accounts-receivable-deposit-dto
- name: AccountsReceivableInvoiceDto
  property_count: 47
  slug: rockwell-automation-accounts-receivable-invoice-dto
- name: ActivityDto
  property_count: 38
  slug: rockwell-automation-activity-dto
- name: AddAccountsPayableInvoiceDto
  property_count: 39
  slug: rockwell-automation-add-accounts-payable-invoice-dto
- name: AddAccountsReceivableInvoiceDto
  property_count: 40
  slug: rockwell-automation-add-accounts-receivable-invoice-dto
- name: AddActivityRequestDto
  property_count: 27
  slug: rockwell-automation-add-activity-request-dto
- name: AddActivityResponseDto
  property_count: 28
  slug: rockwell-automation-add-activity-response-dto
- name: AddBomComponentDto
  property_count: 16
  slug: rockwell-automation-add-bom-component-dto
- name: AddChecksheetDto
  property_count: 19
  slug: rockwell-automation-add-checksheet-dto
- name: AddPartSpecificationDto
  property_count: 44
  slug: rockwell-automation-add-part-specification-dto
- name: ApprovedSupplierDto
  property_count: 10
  slug: rockwell-automation-approved-supplier-dto
- name: ApprovedSupplierEdiDto
  property_count: 2
  slug: rockwell-automation-approved-supplier-edi-dto
- name: ApprovedSupplierMrpDto
  property_count: 3
  slug: rockwell-automation-approved-supplier-mrp-dto
- name: BomComponentDto
  property_count: 31
  slug: rockwell-automation-bom-component-dto
- name: BuildingDto
  property_count: 16
  slug: rockwell-automation-building-dto
- name: ChartOfAccountDto
  property_count: 9
  slug: rockwell-automation-chart-of-account-dto
- name: ContactDTO
  property_count: 25
  slug: rockwell-automation-contact-dto
- name: CreateChartOfAccountDto
  property_count: 4
  slug: rockwell-automation-create-chart-of-account-dto
- name: CreateContactDTO
  property_count: 21
  slug: rockwell-automation-create-contact-dto
- name: CreateCustomerPartDTO
  property_count: 6
  slug: rockwell-automation-create-customer-part-dto
- name: CreateTruckDto
  property_count: 30
  slug: rockwell-automation-create-truck-dto
- name: CustomObjectData
  property_count: 1
  slug: rockwell-automation-custom-object-data
- name: CustomObjectFieldDefinition
  property_count: 5
  slug: rockwell-automation-custom-object-field-definition
- name: CustomObjectRecord
  property_count: 5
  slug: rockwell-automation-custom-object-record
- name: CustomObject
  property_count: 1
  slug: rockwell-automation-custom-object
- name: CustomObjectSearchBody
  property_count: 6
  slug: rockwell-automation-custom-object-search-body
- name: CustomerPartDTO
  property_count: 8
  slug: rockwell-automation-customer-part-dto
- name: Either
  property_count: 0
  slug: rockwell-automation-either
- name: FieldDefinition
  property_count: 6
  slug: rockwell-automation-field-definition
- name: FieldType
  property_count: 3
  slug: rockwell-automation-field-type
- name: FieldValuesSearchBody
  property_count: 6
  slug: rockwell-automation-field-values-search-body
- name: GetChecksheetTypeResponseDto
  property_count: 12
  slug: rockwell-automation-get-checksheet-type-response-dto
- name: GetControlPlanLineResponseDto
  property_count: 31
  slug: rockwell-automation-get-control-plan-line-response-dto
- name: GetControlPlanResponseDto
  property_count: 16
  slug: rockwell-automation-get-control-plan-response-dto
- name: GetControlPlanTypeResponseDto
  property_count: 3
  slug: rockwell-automation-get-control-plan-type-response-dto
- name: GetDeviationResponseDto
  property_count: 22
  slug: rockwell-automation-get-deviation-response-dto
- name: GetDeviationStatusResponseDto
  property_count: 7
  slug: rockwell-automation-get-deviation-status-response-dto
- name: ListActivitiesResponseDto
  property_count: 33
  slug: rockwell-automation-list-activities-response-dto
- name: Rockwell Automation Plex Customer Order
  property_count: 11
  slug: rockwell-automation-plex-order
- name: PriceDto
  property_count: 11
  slug: rockwell-automation-price-dto
- name: ProcessGroupResponseDto
  property_count: 16
  slug: rockwell-automation-process-group-response-dto
- name: ProcessSpecificationDto
  property_count: 17
  slug: rockwell-automation-process-specification-dto
- name: ProcessStepResponseDto
  property_count: 19
  slug: rockwell-automation-process-step-response-dto
- name: ProcessStepValidateComponentResponseDto
  property_count: 16
  slug: rockwell-automation-process-step-validate-component-response-dto
- name: ProcessStepsReportResponseDto
  property_count: 20
  slug: rockwell-automation-process-steps-report-response-dto
- name: ShipperDto
  property_count: 48
  slug: rockwell-automation-shipper-dto
- name: SpecificationDto
  property_count: 46
  slug: rockwell-automation-specification-dto
- name: StandardObjectInstance
  property_count: 2
  slug: rockwell-automation-standard-object-instance
- name: StandardObjectRecord
  property_count: 3
  slug: rockwell-automation-standard-object-record
- name: StandardObject
  property_count: 4
  slug: rockwell-automation-standard-object
- name: SyncChartOfAccountDto
  property_count: 4
  slug: rockwell-automation-sync-chart-of-account-dto
- name: SyncContactDTO
  property_count: 21
  slug: rockwell-automation-sync-contact-dto
- name: SyncCustomerDTO
  property_count: 87
  slug: rockwell-automation-sync-customer-dto
- name: SyncCustomerPartDTO
  property_count: 6
  slug: rockwell-automation-sync-customer-part-dto
- name: TruckDto
  property_count: 40
  slug: rockwell-automation-truck-dto
- name: UpdateAccountsPayableInvoiceDto
  property_count: 40
  slug: rockwell-automation-update-accounts-payable-invoice-dto
- name: UpdateAccountsReceivableInvoiceDto
  property_count: 33
  slug: rockwell-automation-update-accounts-receivable-invoice-dto
- name: UpdateActivityRequestDto
  property_count: 27
  slug: rockwell-automation-update-activity-request-dto
- name: UpdateActivityResponseDto
  property_count: 28
  slug: rockwell-automation-update-activity-response-dto
- name: UpdateBomComponentDto
  property_count: 14
  slug: rockwell-automation-update-bom-component-dto
- name: UpdateChartOfAccountDto
  property_count: 3
  slug: rockwell-automation-update-chart-of-account-dto
- name: UpdateContactDTO
  property_count: 21
  slug: rockwell-automation-update-contact-dto
- name: UpdateCustomerPartDTO
  property_count: 4
  slug: rockwell-automation-update-customer-part-dto
- name: UpdateTruckDto
  property_count: 27
  slug: rockwell-automation-update-truck-dto
json_structures:
- name: Rockwell Automation Plex Structure
  property_count: 0
  slug: rockwell-automation-plex-structure
jsonld:
- class_count: 7
  name: Rockwell Automation Context
  property_count: 15
  slug: rockwell-automation-context
layout: provider
modified: '2026-10-20'
name: Rockwell Automation
nav: Providers
network: true
overview: 'Rockwell Automation publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Accounts Payable Invoices API, Accounts Payable Payments API, Accounts Receivable Deposits API, and 73 more. Tagged areas include Industrial Automation, Manufacturing, PLC, SCADA, and Industrial IoT.


  The Rockwell Automation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rockwell Automation''s developer surface includes sandbox, authentication, documentation, developer portal, support, engineering blog, and 35 more developer resources.'
plans:
- name: Rockwell Automation Plans Pricing
  plan_count: 0
  slug: rockwell-automation-plans-pricing
press:
- date: ''
  title: ROCKWELL AUTOMATION TO ADVANCE INDUSTRIAL ...
  url: https://www.prnewswire.com/news-releases/rockwell-automation-to-advance-industrial-intelligence-through-edge-based-generative-ai-with-nvidia-nemotron-302614991.html
- date: ''
  title: Rockwell Automation Showcases AI Orchestrated Factory ...
  url: https://www.rockwellautomation.com/en-dk/company/news/press-releases/ai-orchestrated-factory-design-at-hannover-messe.html
- date: ''
  title: Press Releases | Rockwell Automation | US
  url: https://www.rockwellautomation.com/en-us/company/news/press-releases.html
- date: ''
  title: Industrial AI | Rockwell Automation | US
  url: https://www.rockwellautomation.com/en-us/future-trends-industrial-operations/industrial-ai.html
- date: ''
  title: Press Releases & News
  url: https://www.rockwellautomation.com/en-us/company/investor-relations/news.html
random_paper: 1
rate_limits:
- limit_count: 1
  name: Rockwell Automation Rate Limits
  slug: rockwell-automation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rockwell Automation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rockwell-automation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Rockwell Automation API Rules
  rule_count: 16
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 2
  slug: rockwell-automation-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.43
  coverage:
    artifact_dirs: 39
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 72
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/rockwell-automation/rockwell-automation-2026-06-20T193157.png
security:
- kind: authentication
  name: Rockwell Automation Authentication
  slug: rockwell-automation-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rockwell Automation Domain Security
  slug: rockwell-automation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rockwell Automation Vulnerability Disclosure
  slug: rockwell-automation-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: manage-plex-customers
  slug: rockwell-automation-manage-plex-customers
  url: https://artifacts.apis.io/rockwell-automation/skills/rockwell-automation-manage-plex-customers.md
slug: rockwell-automation
tags:
- Industrial Automation
- Manufacturing
- PLC
- SCADA
- Industrial IoT
- Fortune 500
- Industrial
website: https://www.rockwellautomation.com
---
