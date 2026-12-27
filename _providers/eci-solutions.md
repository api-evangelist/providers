---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
api_count: 18
apis:
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Account API from ECI Solutions — 9 operation(s) for account.
  name: ECI Solutions Account API
  phrasing_intents:
  - id: postApiV1AccountAuthenticate
    intent: Authenticate an API user (v1)
    question: How do I authenticate a user against the v1 account API?
  - id: getApiV21UserInfo
    intent: Get the current user's info (v2.1)
    question: What information is available about the user I'm currently logged in as on v2.1?
  - id: getApiV2UserInfo
    intent: Get the current user's info (v2)
    question: Which user am I logged in as on the v2 user-info endpoint?
  - id: postApiAccountAuthenticate
    intent: Authenticate an API user (legacy)
    question: Is there an older legacy endpoint for authenticating API users?
  - id: postApiAccountRegister
    intent: Register a new Payment API user and company
    question: How do I register a new user and company for the Payment API?
  - id: postApiAccountVerifypayamerchantaccount
    intent: Verify a Paya merchant account
    question: How do I verify a Paya merchant account for a location?
  - id: postApiAccountResendconfirmationemail
    intent: Resend the registration confirmation email
    question: How do I resend the registration confirmation email to a user?
  - id: postApiAccountVerifymerchantaccountandauthenticateuser
    intent: Verify a merchant account and authenticate the user
    question: How do I verify a Paya merchant account and check the user credentials at the same time?
  phrasing_ops: 9
  slug: eci-solutions-account-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The AccountVault API from ECI Solutions — 1 operation(s) for accountvault.
  name: ECI Solutions Account Vault API
  phrasing_intents:
  - id: getApiAccountvault
    intent: Get an account vault record
    question: How do I look up a saved card or bank account vault?
  - id: putApiAccountvault
    intent: Update an account vault
    question: How do I change the expiry date of a saved card?
  - id: deleteApiAccountvault
    intent: Delete an account vault
    question: How do I remove a saved card from a vault?
  phrasing_ops: 3
  slug: eci-solutions-accountvault-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ActivationCode API from ECI Solutions — 2 operation(s) for activationcode.
  name: ECI Solutions Activation Code API
  phrasing_intents:
  - id: ListActivationCode
    intent: List activation codes
    question: Which activation codes are still active?
  - id: AddActivationCode
    intent: Register an activation code
    question: How do I register a new activation code?
  - id: GenerateActivationCode
    intent: Generate bulk activation codes
    question: Can I generate a batch of activation codes?
  phrasing_ops: 3
  slug: eci-solutions-activationcode-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Addresses API from ECI Solutions — 1 operation(s) for addresses.
  name: ECI Solutions Addresses API
  phrasing_intents:
  - id: CreateAddress
    intent: Create a shipping address
    question: How do I add a new shipping address for a customer?
  phrasing_ops: 1
  slug: eci-solutions-addresses-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Analytics API from ECI Solutions — 1 operation(s) for analytics.
  name: ECI Solutions Analytics API
  phrasing_intents:
  - id: GetAnalyticsData
    intent: Get usage analytics for integrations
    question: How many API calls did each application make over the last 90 days?
  phrasing_ops: 1
  slug: eci-solutions-analytics-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The AP Checks API from ECI Solutions — 2 operation(s) for ap checks.
  name: ECI Solutions AP Checks API
  phrasing_intents:
  - id: getApiV1ApChecks
    intent: List accounts payable checks
    question: Which vendor checks have been issued in accounts payable?
  - id: postApiV1ApChecks
    intent: Create an accounts payable check
    question: How do I issue a new check to a vendor?
  - id: getApiV1ApChecksByCheckNumber
    intent: Get an accounts payable check
    question: What are the details of a specific vendor check?
  phrasing_ops: 3
  slug: eci-solutions-ap-checks-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Application API from ECI Solutions — 3 operation(s) for application.
  name: ECI Solutions Application API
  phrasing_intents:
  - id: GetApplications
    intent: List applications
    question: Which OAuth applications are registered in the integration engine?
  - id: CreateApplication
    intent: Create an application
    question: How do I register a new OAuth application for a partner?
  - id: GetApplicationById
    intent: Get an application
    question: What role and redirect URIs does a specific application have?
  - id: UpdateApplicationById
    intent: Update an application
    question: Can I deactivate an application without deleting it?
  - id: DeleteApplicationById
    intent: Delete an application
    question: How do I remove an OAuth application I no longer use?
  - id: GetApplicationClientSecretValue
    intent: Get an application's client secret
    question: Where do I get the client secret for an application?
  phrasing_ops: 6
  slug: eci-solutions-application-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The AR Invoice Details API from ECI Solutions — 1 operation(s) for ar invoice details.
  name: ECI Solutions AR Invoice Details API
  phrasing_intents:
  - id: getApiV1ArInvoiceDetails
    intent: List accounts receivable invoice details
    question: What line items are on my open customer invoices?
  phrasing_ops: 1
  slug: eci-solutions-ar-invoice-details-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The AR Invoices API from ECI Solutions — 1 operation(s) for ar invoices.
  name: ECI Solutions AR Invoices API
  phrasing_intents:
  - id: getApiV1ArInvoices
    intent: List accounts receivable invoices
    question: Which of my customers' invoices are overdue?
  phrasing_ops: 1
  slug: eci-solutions-ar-invoices-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Attendance Ticket Details API from ECI Solutions — 3 operation(s) for attendance ticket details.
  name: ECI Solutions Attendance Ticket Details API
  phrasing_intents:
  - id: getApiV1AttendanceTicketDetails
    intent: List attendance ticket details
    question: Can I pull attendance clock-in and clock-out times for a date?
  - id: patchApiV1AttendanceTicketDetailsById
    intent: Edit an attendance ticket detail
    question: Can I correct a clock-out time on an attendance ticket detail?
  - id: postApiV1AttendanceTicketsByTicketDateEmployeesByEmployeeCodeAttendanceTicketDetails
    intent: Record an attendance ticket detail
    question: How do I record a shift for an employee on a given date?
  phrasing_ops: 3
  slug: eci-solutions-attendance-ticket-details-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Attendance Tickets API from ECI Solutions — 2 operation(s) for attendance tickets.
  name: ECI Solutions Attendance Tickets API
  phrasing_intents:
  - id: getApiV1AttendanceTickets
    intent: List attendance tickets
    question: How do I pull attendance tickets for a date range?
  - id: postApiV1AttendanceTickets
    intent: Record an attendance ticket
    question: How do I record an employee's attendance for a day?
  - id: getApiV1AttendanceTicketsByTicketDateEmployeesByEmployeeCode
    intent: Get an attendance ticket
    question: How do I look up one attendance ticket by date and employee?
  phrasing_ops: 3
  slug: eci-solutions-attendance-tickets-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Authentication API from ECI Solutions — 1 operation(s) for authentication.
  name: ECI Solutions Authentication API
  phrasing_intents:
  - id: postApiV1Oauth2Exchange
    intent: Exchange a code for an API token
    question: How do I turn an authorization code into an API access token?
  phrasing_ops: 1
  slug: eci-solutions-authentication-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Bin Locations API from ECI Solutions — 1 operation(s) for bin locations.
  name: ECI Solutions Bin Locations API
  phrasing_intents:
  - id: getApiV1BinLocations
    intent: List bin locations
    question: Which bins hold a given part number?
  phrasing_ops: 1
  slug: eci-solutions-bin-locations-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/CORE API from ECI Solutions — 6 operation(s) for bom/core.
  name: ECI Solutions BOM/CORE API
  phrasing_intents:
  - id: BOMCore_GetPartClassesAllAsync
    intent: List active part classes
    question: What part classes are defined in the BOM core?
  - id: BOMCore_GetPartGroupsAllAsync
    intent: List active part groups
    question: Which part groups exist in the BOM core?
  - id: BOMCore_GetProcessesAllAsync
    intent: List active processes
    question: What manufacturing processes are defined in the BOM core?
  - id: BOMCore_GetWorkCentersAllAsync
    intent: List active work centers
    question: Which work centers are defined in the BOM core?
  - id: BOMCore_GetWarehousesAllAsync
    intent: List active warehouses
    question: What warehouses are defined in the BOM core?
  - id: BOMCore_GetWarehouseBinsAllAsync
    intent: List active warehouse bins
    question: Which warehouse bins are defined in the BOM core?
  phrasing_ops: 6
  slug: eci-solutions-bom-core-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/JOB API from ECI Solutions — 24 operation(s) for bom/job.
  name: ECI Solutions BOM/JOB API
  phrasing_intents:
  - id: BOMJob_GetJobGUIDsAsync
    intent: Look up BOM GUIDs for a job and part
    question: Can I get the BOM GUIDs for a job and part?
  - id: BOMJob_GetJobMethodAsync
    intent: Get the BOM method for a job
    question: What BOM method is used for a job?
  - id: BOMJob_GetAllJobAsync
    intent: List all BOM jobs
    question: What BOM jobs exist in the system?
  - id: BOMJob_GetJobAsync
    intent: Get a BOM job
    question: Can I fetch one BOM job by its ID?
  - id: BOMJob_PostJobAsync
    intent: Create a BOM job
    question: How do I create a BOM job for an assembly?
  - id: BOMJob_UpdateSchedulingDetailsAsync
    intent: Update a BOM job's scheduling
    question: Can I reschedule a BOM job?
  - id: BOMJobAssemblies_GetJobAssemblyAsync
    intent: Get one BOM assembly of a job
    question: Can I fetch a single assembly of a BOM job?
  - id: getApiBOMJobGetJobAssembliesByJobId
    intent: List BOM assemblies of a job
    question: Which assemblies make up a BOM job?
  phrasing_ops: 24
  slug: eci-solutions-bom-job-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/ORGANIZATION API from ECI Solutions — 8 operation(s) for bom/organization.
  name: ECI Solutions BOM/ORGANIZATION API
  phrasing_intents:
  - id: BomOrganization_GetAllOrganizationsAsync
    intent: List all organizations
    question: Which organizations exist in my BOM setup?
  - id: BomOrganization_GetOrganizationAsync
    intent: Get an organization
    question: What details are stored for one organization?
  - id: BOMOrganizationContacts_GetAllOrganizationContactAsync
    intent: List organization contacts
    question: Who are the contacts for my organizations?
  - id: BOMOrganizationContacts_GetOrganizationContactAsync
    intent: Get an organization contact
    question: What are the details of a contact at one location of an organization?
  - id: BOMOrganizationContacts_PostOrganizationContactAsync
    intent: Add an organization contact
    question: How do I add a new contact to an organization location?
  - id: BOMOrganizationLocations_GetAllOrganizationLocationAsync
    intent: List organization locations
    question: Which locations does my organization have?
  - id: BOMOrganizationLocations_GetOrganizationLocationAsync
    intent: Get an organization location
    question: What address and phone does a location of my organization have?
  - id: BOMOrganizationLocations_PostOrganizationLocationAsync
    intent: Add an organization location
    question: How do I add a new location to an organization?
  phrasing_ops: 8
  slug: eci-solutions-bom-organization-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/PART API from ECI Solutions — 23 operation(s) for bom/part.
  name: ECI Solutions BOM/PART API
  phrasing_intents:
  - id: BOMPart_GetPartsByIdAsync
    intent: Get a part by id or GUID
    question: How do I look up a part's details from its M1 part id?
  - id: BOMPart_GetAllPartsAsync
    intent: List all parts with pagination
    question: How do I page through every part in the BOM?
  - id: BOMPart_PostPartAsync
    intent: Create a part
    question: How do I create a new part in the BOM?
  - id: BOMPart_GetPartRevisionsAsync
    intent: Get a part's revisions
    question: What revisions exist for a part?
  - id: BOMPart_PostPartRevisionsAsync
    intent: Create a part with its revisions
    question: How do I create a part along with its revisions in one call?
  - id: BOMPart_GetPartAssemblyAsync
    intent: Get a part assembly by method id and revision
    question: How do I get a part assembly using its method id and revision?
  - id: getApiBOMPartGetPartAssemblyByMethodAsmGuid
    intent: Get a part assembly by GUID
    question: How do I fetch a part assembly using its GUID?
  - id: BOMPart_PostPartAssemblyAsync
    intent: Create a part assembly
    question: How do I add a new assembly to a method?
  phrasing_ops: 23
  slug: eci-solutions-bom-part-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/SALES API from ECI Solutions — 25 operation(s) for bom/sales.
  name: ECI Solutions BOM/SALES API
  phrasing_intents:
  - id: BOMQuoteAssemblies_GetAllQuoteAssemblyAsync
    intent: List all quote assemblies
    question: How do I page through every assembly in all my sales quotes?
  - id: BOMQuoteAssemblies_GetQuoteAssemblyAsync
    intent: List assemblies for a quote
    question: Which assemblies make up a sales quote?
  - id: getApiBOMSalesGetQuoteAssembliesByQuoteIdByQuoteLineId
    intent: List assemblies on a quote line
    question: What assemblies are on a particular line of a sales quote?
  - id: BOMQuoteAssemblies_PostQuoteAssemblyAsync
    intent: Add an assembly to a quote
    question: How do I add a sub-assembly to a sales quote?
  - id: BOMQuoteLines_GetAllQuoteLineAsync
    intent: List all quote lines
    question: How do I page through every line of all my sales quotes?
  - id: BOMQuoteLines_GetQuoteLinesAsync
    intent: Get a quote and its lines
    question: What does a sales quote contain, line by line?
  - id: BOMQuoteLines_GetQuoteLineAsync
    intent: Get one quote line
    question: How do I read a single line of a sales quote?
  - id: BOMQuoteLines_PostQuoteLineAsync
    intent: Add a line to a quote
    question: How do I add a new line to a sales quote?
  phrasing_ops: 25
  slug: eci-solutions-bom-sales-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The BOM/TRANSACTION API from ECI Solutions — 10 operation(s) for bom/transaction.
  name: ECI Solutions BOM/TRANSACTION API
  phrasing_intents:
  - id: BOMMaterialIssueLines_GetAllMaterialIssueLineAsync
    intent: List material issue lines
    question: Which material issue lines have been made in the BOM transaction?
  - id: BOMMaterialIssueLines_GetMaterialIssueLinesAsync
    intent: List lines of a material issue
    question: What material was issued in a particular material issue?
  - id: BOMMaterialIssues_GetAllMaterialIssuesAsync
    intent: List material issues
    question: What material issues exist in M1?
  - id: BOMMaterialIssues_GetMaterialIssueAsync
    intent: Get a material issue
    question: What are the details of one material issue?
  - id: BOMMfgReceipts_GetAllMfgReceiptAsync
    intent: List manufacturing receipts
    question: Which manufacturing receipts have been recorded?
  - id: BOMMfgReceipts_GetMfgReceiptAsync
    intent: Get a manufacturing receipt
    question: What are the details of one manufacturing receipt?
  - id: BOMReceipt_GetAllReceiptsAsync
    intent: List receipts
    question: What receipts have been recorded in M1?
  - id: BOMReceipt_GetReceiptAsync
    intent: Get a materials receipt
    question: Where can I look up a materials receipt by its id?
  phrasing_ops: 10
  slug: eci-solutions-bom-transaction-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Carriers API from ECI Solutions — 3 operation(s) for carriers.
  name: ECI Solutions Carriers API
  phrasing_intents:
  - id: GetCarrierTypeServiceLevels
    intent: List service levels for a carrier type
    question: What service levels are available for a given carrier type?
  - id: GetCarriersList
    intent: List carriers available for shipping
    question: Which carriers can I ship with?
  - id: GetCarrierById
    intent: Get a carrier by ID
    question: How do I look up one carrier's details by its ID?
  phrasing_ops: 3
  slug: eci-solutions-carriers-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Company API from ECI Solutions — 20 operation(s) for company.
  name: ECI Solutions Company API
  phrasing_intents:
  - id: getApiV1Company
    intent: Get the current company profile
    question: What details are returned for my company by default?
  - id: GetCompanies
    intent: List companies
    question: Which companies are set up in the system?
  - id: CreateCompany
    intent: Create a company
    question: How do I add a new company to the system?
  - id: GetCompanyDetailById
    intent: Get a company's details
    question: What are the details of a specific company?
  - id: UpdateCompany
    intent: Update a company
    question: How do I rename a company or change its customer ID?
  - id: DeleteCompany
    intent: Delete a company
    question: How do I delete a company and its properties?
  - id: ApiLogsCompany
    intent: List a company's API logs
    question: What API calls has a company made recently?
  - id: ListCompanyApiUsers
    intent: List a company's API credentials
    question: Who has API credentials for a company?
  phrasing_ops: 26
  slug: eci-solutions-company-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Company Calendar API from ECI Solutions — 1 operation(s) for company calendar.
  name: ECI Solutions Company Calendar API
  phrasing_intents:
  - id: getApiV1CompanyCalendars
    intent: List company calendars
    question: Which company calendars are set up for scheduling?
  phrasing_ops: 1
  slug: eci-solutions-company-calendar-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Connection API from ECI Solutions — 12 operation(s) for connection.
  name: ECI Solutions Connection API
  phrasing_intents:
  - id: GetConnection
    intent: Get a connection by credential
    question: Which connection is set up for a given client ID?
  - id: DeleteConnection
    intent: Remove a connection by credential
    question: How do I remove a connection for a client ID?
  - id: UpdateExternalCompanyDetailConnection
    intent: Update an external connection's details
    question: Can I update the company details on an external connection after the user inputs them?
  - id: FinancialCompanyConnection
    intent: Remove an external connection
    question: How do I remove an external connection and its API credentials?
  - id: GetPostValidateDetailConnection
    intent: Get external data for a connection
    question: Can I fetch data from the connected system after validation?
  - id: SaveAuth
    intent: Save OAuth tokens for a connection
    question: How do I generate and save access and refresh tokens from an OAuth code?
  - id: CompleteConnection
    intent: Complete a connection with an OAuth code
    question: How do I validate an OAuth code and create an API credential?
  - id: InitiateConnection
    intent: Start a connection to a financial system
    question: How do I connect to QBO, Xero or MYOB without logging in as the company manager?
  phrasing_ops: 15
  slug: eci-solutions-connection-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Contact API from ECI Solutions — 45 operation(s) for contact.
  name: ECI Solutions Contact API
  phrasing_intents:
  - id: postApiV21Contacts
    intent: Create a contact in the ERP system
    question: How do I add a new contact to the ERP system?
  - id: getApiV21Contacts
    intent: List contacts from the ERP system
    question: How do I list contacts from the ERP system?
  - id: getApiV21ContactsById
    intent: Get a contact by unique ID
    question: How do I look up a contact by its unique ID?
  - id: deleteApiContactBillById
    intent: Delete a bill
    question: How do I delete a bill from the accounting system?
  - id: deleteApiContactCreditMemoById
    intent: Delete a credit memo
    question: How do I delete a credit memo?
  - id: deleteApiContactCustomerById
    intent: Delete a customer
    question: How do I delete a customer?
  - id: deleteApiContactEmployeeById
    intent: Delete an employee
    question: How do I delete an employee?
  - id: getApiContactGetBillById
    intent: Get a bill by ID
    question: How do I look up a single bill by its ID?
  phrasing_ops: 47
  slug: eci-solutions-contact-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Contacts API from ECI Solutions — 2 operation(s) for contacts.
  name: ECI Solutions Contacts API
  phrasing_intents:
  - id: getApiV1Contacts
    intent: List contacts
    question: How do I list all contacts in JobBOSS²?
  - id: postApiV1Contacts
    intent: Create a contact
    question: How do I add a new contact to JobBOSS²?
  - id: getApiV1ContactsByObjectByContactCodeByContact
    intent: Get a contact by code
    question: How do I look up a contact by its contact code?
  - id: patchApiV1ContactsByObjectByContactCodeByContact
    intent: Update a contact
    question: How do I change a contact's phone number?
  phrasing_ops: 4
  slug: eci-solutions-contacts-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Corrective Preventative Actions API from ECI Solutions — 2 operation(s) for corrective preventative actions.
  name: ECI Solutions Corrective Preventative Actions API
  phrasing_intents:
  - id: getApiV1CorrectivePreventiveActions
    intent: List corrective and preventive actions
    question: What corrective actions have been logged for a product?
  - id: getApiV1CorrectivePreventiveActionsByCorrectiveActionNumber
    intent: Get one corrective action
    question: What are the details of a specific corrective action?
  phrasing_ops: 2
  slug: eci-solutions-corrective-preventative-actions-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Currency API from ECI Solutions — 3 operation(s) for currency.
  name: ECI Solutions Currency API
  phrasing_intents:
  - id: GetSupportedCurrencyList
    intent: List currencies with rates
    question: Which currency codes can I get conversion rates for?
  - id: GetConversionRatesListByCode
    intent: List conversion rates for a currency
    question: What are the conversion rates for a given currency?
  - id: GetConversionRateByCodes
    intent: Get one conversion rate between two currencies
    question: What is the exchange rate from one currency to another?
  phrasing_ops: 3
  slug: eci-solutions-currency-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Customer API from ECI Solutions — 13 operation(s) for customer.
  name: ECI Solutions Customer API
  phrasing_intents:
  - id: GetCustomers
    intent: List customers
    question: How do I list all customers in the ECI system?
  - id: CreateCustomer
    intent: Create a customer
    question: How do I add a new customer with a billing address?
  - id: GetCustomerById
    intent: Get a customer by ID
    question: How do I look up a customer record by its customer ID?
  - id: UpdateCustomer
    intent: Update a customer
    question: How do I change a customer's contact name or address?
  - id: DeleteCustomer
    intent: Delete a customer
    question: How do I delete a customer record?
  - id: CreateCustomerInvoice
    intent: Create a customer invoice
    question: How do I create an invoice for a customer?
  - id: GetCustomerInvoiceById
    intent: Get a customer invoice
    question: How do I view one customer invoice?
  - id: UpdateCustomerInvoice
    intent: Update a customer invoice
    question: How do I change the due date on an existing customer invoice?
  phrasing_ops: 25
  slug: eci-solutions-customer-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Customer Return Line Items API from ECI Solutions — 1 operation(s) for customer return line items.
  name: ECI Solutions Customer Return Line Items API
  phrasing_intents:
  - id: getApiV1CustomerReturnLineItems
    intent: List customer return line items
    question: Which parts did a customer return on a given RMA?
  phrasing_ops: 1
  slug: eci-solutions-customer-return-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Customer Return Releases API from ECI Solutions — 1 operation(s) for customer return releases.
  name: ECI Solutions Customer Return Releases API
  phrasing_intents:
  - id: getApiV1CustomerReturnReleases
    intent: List customer return releases
    question: Which customer return releases have been processed?
  phrasing_ops: 1
  slug: eci-solutions-customer-return-releases-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Customer Returns API from ECI Solutions — 1 operation(s) for customer returns.
  name: ECI Solutions Customer Returns API
  phrasing_intents:
  - id: getApiV1CustomerReturns
    intent: List customer returns
    question: Which customer returns have been issued?
  phrasing_ops: 1
  slug: eci-solutions-customer-returns-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The CustomerPayment API from ECI Solutions — 2 operation(s) for customerpayment.
  name: ECI Solutions Customer Payment API
  phrasing_intents:
  - id: GetCustomerPayments
    intent: List a customer's payments
    question: How do I see all payments made by a customer?
  - id: GetCustomerPaymentById
    intent: Get a customer payment
    question: How do I look up one payment by its ID?
  phrasing_ops: 2
  slug: eci-solutions-customerpayment-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Customers API from ECI Solutions — 2 operation(s) for customers.
  name: ECI Solutions Customers API
  phrasing_intents:
  - id: getApiV1Customers
    intent: List customers
    question: Which customers are set up in JobBOSS²?
  - id: postApiV1Customers
    intent: Create a customer
    question: How do I add a new customer to JobBOSS²?
  - id: getApiV1CustomersByCustomerCode
    intent: Get a customer by code
    question: What are the details of a customer with a given customer code?
  - id: patchApiV1CustomersByCustomerCode
    intent: Update a customer
    question: How do I change a customer's credit limit or terms code?
  phrasing_ops: 4
  slug: eci-solutions-customers-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Department API from ECI Solutions — 2 operation(s) for department.
  name: ECI Solutions Department API
  phrasing_intents:
  - id: getApiV21Departments
    intent: List departments in the ERP
    question: Which departments exist in our ERP system?
  - id: getApiV21DepartmentsById
    intent: Get a department by unique ID
    question: How do I look up one department by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-department-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Departments API from ECI Solutions — 1 operation(s) for departments.
  name: ECI Solutions Departments API
  phrasing_intents:
  - id: getApiV1Departments
    intent: List departments
    question: Which departments exist in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-departments-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Device API from ECI Solutions — 4 operation(s) for device.
  name: ECI Solutions Device API
  phrasing_intents:
  - id: ListDevices
    intent: List devices pending or activated for a product
    question: Which devices are pending activation for a product?
  - id: DeleteDevice
    intent: Delete a device (not implemented)
    question: Can I delete a device through the API?
  - id: AuthorizeDevice
    intent: Authorize a device activation with an activation code
    question: How do I activate a device using the code shown on it?
  - id: GetPendingDevice
    intent: Look up a device by its authorization code
    question: What device is requesting authorization for a given code?
  phrasing_ops: 4
  slug: eci-solutions-device-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Document API from ECI Solutions — 4 operation(s) for document.
  name: ECI Solutions Document API
  phrasing_intents:
  - id: GetDocuments
    intent: List processed e-invoices and documents
    question: How do I list the e-invoices and other documents my customers processed over a date range?
  - id: PostInvoiceDocument
    intent: Submit an invoice to a mandate
    question: How do I submit an invoice to a mandate?
  - id: PostCreditNoteDocument
    intent: Submit a credit note to a mandate
    question: How do I submit a credit note to a mandate?
  - id: GetDocument
    intent: Get a submitted document
    question: How do I look up one submitted document by id?
  - id: GetDocumentByIdWithDownloadType
    intent: Download a submitted document in a format
    question: How do I download a submitted document as a PDF?
  phrasing_ops: 5
  slug: eci-solutions-document-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Document Controls API from ECI Solutions — 1 operation(s) for document controls.
  name: ECI Solutions Document Controls API
  phrasing_intents:
  - id: getApiV1DocumentControls
    intent: List document controls
    question: Which document controls are on file in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-document-controls-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Document Histories API from ECI Solutions — 1 operation(s) for document histories.
  name: ECI Solutions Document Histories API
  phrasing_intents:
  - id: getApiV1DocumentHistories
    intent: List document history records
    question: Which revisions exist for a document in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-document-histories-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Document Review API from ECI Solutions — 1 operation(s) for document review.
  name: ECI Solutions Document Review API
  phrasing_intents:
  - id: getApiV1DocumentReview
    intent: List document review records
    question: Which vendor invoices have been reviewed for a job?
  phrasing_ops: 1
  slug: eci-solutions-document-review-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Drive API from ECI Solutions — 2 operation(s) for drive.
  name: ECI Solutions Drive API
  phrasing_intents:
  - id: GetDrives
    intent: List drives from the storage provider
    question: Which OneDrive, SharePoint and Teams Site drives can I access?
  - id: GetDriveItems
    intent: List items in a drive
    question: What files and folders are in a particular drive?
  phrasing_ops: 2
  slug: eci-solutions-drive-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Employee API from ECI Solutions — 2 operation(s) for employee.
  name: ECI Solutions Employee API
  phrasing_intents:
  - id: getApiV21Employees
    intent: List employees from the ERP
    question: How do I pull all employees from the ERP?
  - id: getApiV21EmployeesById
    intent: Get an employee by unique ID
    question: How do I look up one employee by their unique ID?
  phrasing_ops: 2
  slug: eci-solutions-employee-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Employee Trainings API from ECI Solutions — 1 operation(s) for employee trainings.
  name: ECI Solutions Employee Trainings API
  phrasing_intents:
  - id: getApiV1EmployeeTrainings
    intent: List employee training records
    question: Which employees have completed a training and what did it cost?
  phrasing_ops: 1
  slug: eci-solutions-employee-trainings-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Employees API from ECI Solutions — 2 operation(s) for employees.
  name: ECI Solutions Employees API
  phrasing_intents:
  - id: getApiV1Employees
    intent: List employees
    question: Which employees are set up in JobBOSS²?
  - id: patchApiV1EmployeesByEmployeeCode
    intent: Update an employee
    question: How do I change an employee's rate or shift?
  phrasing_ops: 2
  slug: eci-solutions-employees-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/CALCULATORS API from ECI Solutions — 8 operation(s) for erp/calculators.
  name: ECI Solutions ERP/CALCULATORS API
  phrasing_intents:
  - id: ERPLaserCalculatorLines_GetAllLaserCalculatorLineAsync
    intent: List laser cutting calculator lines
    question: What laser cutting time and quantity does each laser calculator line record hold?
  - id: ERPLaserCalculatorLines_PutLaserCalculatorLineAsync
    intent: Create or update a laser calculator line
    question: How do I record the cut time and quantity for a laser-cut part?
  - id: ERPLaserCalculatorLines_GetLaserCalculatorLineAsync
    intent: Get a laser calculator line
    question: How do I look up one laser calculator line by its unique ID?
  - id: ERPLaserCalculatorLines_DeleteLaserCalculatorLineAsync
    intent: Delete a laser calculator line
    question: How do I remove a laser calculator line I no longer need?
  - id: ERPLaserCalculators_GetAllLaserCalculatorAsync
    intent: List laser cutting calculators
    question: What laser cutting time and hole count does each laser calculator hold?
  - id: ERPLaserCalculators_PutLaserCalculatorAsync
    intent: Create or update a laser calculator
    question: How do I record the hole count and lead-in/out time for a laser-cut part?
  - id: ERPLaserCalculators_GetLaserCalculatorAsync
    intent: Get a laser calculator
    question: How do I look up one laser calculator by its unique ID?
  - id: ERPLaserCalculators_DeleteLaserCalculatorAsync
    intent: Delete a laser calculator
    question: How do I remove a laser calculator I no longer need?
  phrasing_ops: 16
  slug: eci-solutions-erp-calculators-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/CONFIGURATOR API from ECI Solutions — 2 operation(s) for erp/configurator.
  name: ECI Solutions ERP/CONFIGURATOR API
  phrasing_intents:
  - id: ERPPartRules_GetAllPartRuleAsync
    intent: List part rules
    question: Which part rules exist in M1?
  - id: ERPPartRules_PutPartRuleAsync
    intent: Create or update a part rule
    question: How do I create a part rule for a material or assembly?
  - id: ERPPartRules_GetPartRuleAsync
    intent: Get a part rule
    question: What field and method does a given part rule use?
  - id: ERPPartRules_DeletePartRuleAsync
    intent: Delete a part rule
    question: Can I delete a part rule that is still in use?
  phrasing_ops: 4
  slug: eci-solutions-erp-configurator-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/CRM API from ECI Solutions — 64 operation(s) for erp/crm.
  name: ECI Solutions ERP/CRM API
  slug: eci-solutions-erp-crm-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/CUSTOM API from ECI Solutions — 2 operation(s) for erp/custom.
  name: ECI Solutions ERP/CUSTOM API
  phrasing_intents:
  - id: ERPCustomTables_GetAllCustomTableAsync
    intent: List records in a custom table
    question: How do I pull all the records from a custom table in M1?
  - id: ERPCustomTables_PutCustomTableAsync
    intent: Create or update a custom table record
    question: How do I create a record in a custom table?
  - id: ERPCustomTables_GetCustomTableAsync
    intent: Get one custom table record
    question: How do I fetch a single custom table record by its unique ID?
  - id: ERPCustomTables_DeleteCustomTableAsync
    intent: Delete a custom table record
    question: How do I delete a record from a custom table?
  phrasing_ops: 4
  slug: eci-solutions-erp-custom-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/DATACOLLECTION API from ECI Solutions — 9 operation(s) for erp/datacollection.
  name: ECI Solutions ERP/DATACOLLECTION API
  phrasing_intents:
  - id: ERPExpenses_GetAllExpenseAsync
    intent: List expense records
    question: How do I pull all the expense records from M1?
  - id: ERPExpenses_PutExpenseAsync
    intent: Create or update an expense record
    question: How do I create an expense record in M1?
  - id: ERPExpenses_GetExpenseAsync
    intent: Get an expense record
    question: How do I look up one expense by its unique ID?
  - id: ERPExpenses_DeleteExpenseAsync
    intent: Delete an expense record
    question: How do I delete an expense record?
  - id: ERPIndirectLaborCodes_GetAllIndirectLaborCodeAsync
    intent: List indirect labor codes
    question: How do I get the indirect labor codes?
  - id: ERPIndirectLaborCodes_PutIndirectLaborCodeAsync
    intent: Create or update an indirect labor code
    question: How do I create an indirect labor code?
  - id: ERPIndirectLaborCodes_GetIndirectLaborCodeAsync
    intent: Get an indirect labor code
    question: How do I look up one indirect labor code by its unique ID?
  - id: ERPIndirectLaborCodes_DeleteIndirectLaborCodeAsync
    intent: Delete an indirect labor code
    question: How do I delete an indirect labor code?
  phrasing_ops: 17
  slug: eci-solutions-erp-datacollection-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/DOCUMENTS API from ECI Solutions — 8 operation(s) for erp/documents.
  name: ECI Solutions ERP/DOCUMENTS API
  phrasing_intents:
  - id: ERPAttachmentMemos_GetAllAttachmentMemoAsync
    intent: List attachment memos
    question: Which attachments have a memo attached to them?
  - id: ERPAttachmentMemos_PutAttachmentMemoAsync
    intent: Create or update an attachment memo
    question: How do I add a memo to an attachment?
  - id: ERPAttachmentMemos_GetAttachmentMemoAsync
    intent: Get an attachment memo
    question: What does a specific attachment memo say?
  - id: ERPAttachmentMemos_DeleteAttachmentMemoAsync
    intent: Delete an attachment memo
    question: Can I remove a memo from an attachment?
  - id: ERPAttachments_GetAllAttachmentAsync
    intent: List attachments
    question: Which attachments are stored in M1?
  - id: ERPAttachments_PutAttachmentAsync
    intent: Create or update an attachment
    question: How do I upload a file to an attachment?
  - id: ERPAttachments_GetAttachmentAsync
    intent: Get an attachment
    question: What file is stored on a given attachment?
  - id: ERPAttachments_DeleteAttachmentAsync
    intent: Delete an attachment
    question: Can I delete an attachment?
  phrasing_ops: 16
  slug: eci-solutions-erp-documents-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/EMPLOYEE API from ECI Solutions — 34 operation(s) for erp/employee.
  name: ECI Solutions ERP/EMPLOYEE API
  phrasing_intents:
  - id: ERPEmployeeAttachments_GetAllEmployeeAttachmentAsync
    intent: List employee attachments
    question: Which documents are attached to an employee's record?
  - id: ERPEmployeeAttachments_PutEmployeeAttachmentAsync
    intent: Create or update an employee attachment
    question: How do I attach a document to an employee's record?
  - id: ERPEmployeeAttachments_GetEmployeeAttachmentAsync
    intent: Get an employee attachment
    question: What file and date are on a specific employee attachment?
  - id: ERPEmployeeAttachments_DeleteEmployeeAttachmentAsync
    intent: Delete an employee attachment
    question: How do I remove a document attached to an employee?
  - id: ERPEmployeeMemos_GetAllEmployeeMemoAsync
    intent: List employee memos
    question: What notes have been recorded against employees?
  - id: ERPEmployeeMemos_PutEmployeeMemoAsync
    intent: Create or update an employee memo
    question: How do I record a note about an employee?
  - id: ERPEmployeeMemos_GetEmployeeMemoAsync
    intent: Get an employee memo
    question: What does a specific employee memo say?
  - id: ERPEmployeeMemos_DeleteEmployeeMemoAsync
    intent: Delete an employee memo
    question: How do I remove a note recorded about an employee?
  phrasing_ops: 48
  slug: eci-solutions-erp-employee-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/FINANCIAL API from ECI Solutions — 92 operation(s) for erp/financial.
  name: ECI Solutions ERP/FINANCIAL API
  slug: eci-solutions-erp-financial-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/GENERAL API from ECI Solutions — 32 operation(s) for erp/general.
  name: ECI Solutions ERP/GENERAL API
  phrasing_intents:
  - id: ERPChangeLog_GetAllChangeLogAsync
    intent: List change log entries
    question: Which changes have been made to M1 records recently?
  - id: ERPChangeLog_GetChangeLogAsync
    intent: Get a change log entry
    question: What did a specific change log entry record?
  - id: ERPCurrencyRateLines_GetAllCurrencyRateLineAsync
    intent: List currency rate lines
    question: What exchange rates are set up for each currency?
  - id: ERPCurrencyRateLines_PutCurrencyRateLineAsync
    intent: Create or update a currency rate line
    question: How do I add a new exchange rate for a currency?
  - id: ERPCurrencyRateLines_GetCurrencyRateLineAsync
    intent: Get a currency rate line
    question: What exchange rate does a specific currency rate line hold?
  - id: ERPCurrencyRateLines_DeleteCurrencyRateLineAsync
    intent: Delete a currency rate line
    question: How do I remove an outdated exchange rate line?
  - id: ERPCurrencyRates_GetAllCurrencyRateAsync
    intent: List currency rates
    question: Which currencies have exchange rates set up?
  - id: ERPCurrencyRates_PutCurrencyRateAsync
    intent: Create or update a currency rate
    question: How do I set up a new currency with its exchange rate?
  phrasing_ops: 46
  slug: eci-solutions-erp-general-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/HEALTH API from ECI Solutions — 1 operation(s) for erp/health.
  name: ECI Solutions ERP/HEALTH API
  phrasing_intents:
  - id: ERPHealth_GetHealthCheck
    intent: Check the ERP connection health
    question: Is my connection to the ERP established?
  phrasing_ops: 1
  slug: eci-solutions-erp-health-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/INVENTORY API from ECI Solutions — 110 operation(s) for erp/inventory.
  name: ECI Solutions ERP/INVENTORY API
  slug: eci-solutions-erp-inventory-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/PRODUCTION API from ECI Solutions — 66 operation(s) for erp/production.
  name: ECI Solutions ERP/PRODUCTION API
  slug: eci-solutions-erp-production-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/PROJECTS API from ECI Solutions — 8 operation(s) for erp/projects.
  name: ECI Solutions ERP/PROJECTS API
  phrasing_intents:
  - id: ERPProjectAreas_GetAllProjectAreaAsync
    intent: List project areas
    question: What project areas exist in our M1 ERP?
  - id: ERPProjectAreas_PutProjectAreaAsync
    intent: Create or update a project area
    question: How do I create a project area for a project?
  - id: ERPProjectAreas_GetProjectAreaAsync
    intent: Get a project area
    question: How do I look up one project area by its unique ID?
  - id: ERPProjectAreas_DeleteProjectAreaAsync
    intent: Delete a project area
    question: How do I delete a project area we no longer use?
  - id: ERPProjectContacts_GetAllProjectContactAsync
    intent: List project contacts
    question: Who are the contacts assigned to our projects?
  - id: ERPProjectContacts_PutProjectContactAsync
    intent: Create or update a project contact
    question: How do I add a contact to a project?
  - id: ERPProjectContacts_GetProjectContactAsync
    intent: Get a project contact
    question: How do I look up one project contact by its unique ID?
  - id: ERPProjectContacts_DeleteProjectContactAsync
    intent: Delete a project contact
    question: How do I delete a project contact we no longer need?
  phrasing_ops: 16
  slug: eci-solutions-erp-projects-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/PURCHASEORDERS API from ECI Solutions — 32 operation(s) for erp/purchaseorders.
  name: ECI Solutions ERP/PURCHASEORDERS API
  phrasing_intents:
  - id: ERPPurchaseOrderAccounts_GetAllPurchaseOrderAccountAsync
    intent: List purchase order accounts
    question: Which purchase order accounts exist in M1?
  - id: ERPPurchaseOrderAccounts_PutPurchaseOrderAccountAsync
    intent: Create or update a purchase order account
    question: How do I link an expense account to a purchase order line?
  - id: ERPPurchaseOrderAccounts_GetPurchaseOrderAccountAsync
    intent: Get a purchase order account
    question: What is the expense account on a purchase order account?
  - id: ERPPurchaseOrderAccounts_DeletePurchaseOrderAccountAsync
    intent: Delete a purchase order account
    question: How do I delete a purchase order account?
  - id: ERPPurchaseOrderApprovals_GetAllPurchaseOrderApprovalAsync
    intent: List purchase order approval records
    question: Which purchase order approvals exist?
  - id: ERPPurchaseOrderApprovals_PutPurchaseOrderApprovalAsync
    intent: Approve or update a purchase order approval
    question: How do I approve a purchase order at a given employee's level?
  - id: ERPPurchaseOrderApprovals_GetPurchaseOrderApprovalAsync
    intent: Get a purchase order approval
    question: What is the status of a purchase order approval?
  - id: ERPPurchaseOrderApprovals_DeletePurchaseOrderApprovalAsync
    intent: Delete a purchase order approval
    question: How do I delete a purchase order approval?
  phrasing_ops: 64
  slug: eci-solutions-erp-purchaseorders-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/PURCHASERECEIPTS API from ECI Solutions — 6 operation(s) for erp/purchasereceipts.
  name: ECI Solutions ERP/PURCHASERECEIPTS API
  phrasing_intents:
  - id: ERPReceiptComponents_GetAllReceiptComponentAsync
    intent: List receipt components
    question: Which components were received on a purchase receipt?
  - id: ERPReceiptComponents_PutReceiptComponentAsync
    intent: Create or update a receipt component
    question: How do I record a component received on a purchase receipt?
  - id: ERPReceiptComponents_GetReceiptComponentAsync
    intent: Get a receipt component
    question: What quantity and cost were recorded for one receipt component?
  - id: ERPReceiptComponents_DeleteReceiptComponentAsync
    intent: Delete a receipt component
    question: How do I remove one component from a purchase receipt?
  - id: ERPReceiptLines_GetAllReceiptLineAsync
    intent: List receipt lines
    question: Which lines make up a purchase receipt?
  - id: ERPReceiptLines_PutReceiptLineAsync
    intent: Create or update a receipt line
    question: How do I record a line on a purchase receipt?
  - id: ERPReceiptLines_GetReceiptLineAsync
    intent: Get a receipt line
    question: What is recorded on a single receipt line?
  - id: ERPReceiptLines_DeleteReceiptLineAsync
    intent: Delete a line from a purchase receipt
    question: Can I delete a single line from a purchase receipt?
  phrasing_ops: 12
  slug: eci-solutions-erp-purchasereceipts-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/QUALITY API from ECI Solutions — 46 operation(s) for erp/quality.
  name: ECI Solutions ERP/QUALITY API
  phrasing_intents:
  - id: ERPCorrectiveActionCategories_GetAllCorrectiveActionCategoryAsync
    intent: List corrective action categories
    question: What corrective action categories are set up for quality issues?
  - id: ERPCorrectiveActionCategories_PutCorrectiveActionCategoryAsync
    intent: Create or update a corrective action category
    question: How do I add a new corrective action category?
  - id: ERPCorrectiveActionCategories_GetCorrectiveActionCategoryAsync
    intent: Get a corrective action category
    question: What description is on a corrective action category?
  - id: ERPCorrectiveActionCategories_DeleteCorrectiveActionCategoryAsync
    intent: Delete a corrective action category
    question: Can I delete a corrective action category?
  - id: ERPCorrectiveActionCodes_GetAllCorrectiveActionCodeAsync
    intent: List corrective action codes
    question: Which corrective action codes exist for quality issues?
  - id: ERPCorrectiveActionCodes_PutCorrectiveActionCodeAsync
    intent: Create or update a corrective action code
    question: How do I add a corrective action code?
  - id: ERPCorrectiveActionCodes_GetCorrectiveActionCodeAsync
    intent: Get a corrective action code
    question: What category and description does a corrective action code have?
  - id: ERPCorrectiveActionCodes_DeleteCorrectiveActionCodeAsync
    intent: Delete a corrective action code
    question: Can I delete a corrective action code?
  phrasing_ops: 90
  slug: eci-solutions-erp-quality-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/QUOTATIONS API from ECI Solutions — 16 operation(s) for erp/quotations.
  name: ECI Solutions ERP/QUOTATIONS API
  phrasing_intents:
  - id: ERPQuoteAssemblies_GetAllQuoteAssemblyAsync
    intent: List quote assemblies
    question: Which parts make up a quote assembly?
  - id: ERPQuoteAssemblies_PutQuoteAssemblyAsync
    intent: Create or update a quote assembly
    question: How do I add a part to a quote assembly?
  - id: ERPQuoteAssemblies_GetQuoteAssemblyAsync
    intent: Get a quote assembly
    question: What part and quantity does a quote assembly contain?
  - id: ERPQuoteAssemblies_DeleteQuoteAssemblyAsync
    intent: Delete a quote assembly
    question: How do I remove a part from a quote assembly?
  - id: ERPQuoteLines_GetAllQuoteLineAsync
    intent: List quote lines
    question: What lines are on a quote?
  - id: ERPQuoteLines_PutQuoteLineAsync
    intent: Create or update a quote line
    question: How do I add a line to a quote?
  - id: ERPQuoteLines_GetQuoteLineAsync
    intent: Get a quote line
    question: What part and quantity is on a quote line?
  - id: ERPQuoteLines_DeleteQuoteLineAsync
    intent: Delete a quote line
    question: How do I remove a line from a quote?
  phrasing_ops: 32
  slug: eci-solutions-erp-quotations-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/SALESORDERS API from ECI Solutions — 20 operation(s) for erp/salesorders.
  name: ECI Solutions ERP/SALESORDERS API
  phrasing_intents:
  - id: ERPSalesOrderApprovals_GetAllSalesOrderApprovalAsync
    intent: List sales order approval records
    question: Which sales order approvals are waiting for my sign-off?
  - id: ERPSalesOrderApprovals_PutSalesOrderApprovalAsync
    intent: Approve or reject a sales order approval
    question: How do I approve a sales order that needs my approval?
  - id: ERPSalesOrderApprovals_GetSalesOrderApprovalAsync
    intent: Get a sales order approval record
    question: What is the status of a specific sales order approval?
  - id: ERPSalesOrderApprovals_DeleteSalesOrderApprovalAsync
    intent: Delete a sales order approval record
    question: Can I delete a sales order approval I no longer need?
  - id: ERPSalesOrderComponents_GetAllSalesOrderComponentAsync
    intent: List sales order component records
    question: Which components make up a sales order line?
  - id: ERPSalesOrderComponents_PutSalesOrderComponentAsync
    intent: Create or update a sales order component
    question: How do I add a component to a sales order line?
  - id: ERPSalesOrderComponents_GetSalesOrderComponentAsync
    intent: Get a sales order component record
    question: What quantity and status does one sales order component have?
  - id: ERPSalesOrderComponents_DeleteSalesOrderComponentAsync
    intent: Delete a sales order component record
    question: Can I delete a component from a sales order line?
  phrasing_ops: 40
  slug: eci-solutions-erp-salesorders-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/SCHEDULING API from ECI Solutions — 12 operation(s) for erp/scheduling.
  name: ECI Solutions ERP/SCHEDULING API
  phrasing_intents:
  - id: ERPScheduleAllocations_GetAllScheduleAllocationAsync
    intent: List schedule allocations
    question: Which schedule allocations are assigned to a given resource?
  - id: ERPScheduleAllocations_GetScheduleAllocationAsync
    intent: Get a schedule allocation
    question: How do I look up one schedule allocation by its id?
  - id: ERPScheduleBranches_GetAllScheduleBranchAsync
    intent: List schedule branches
    question: What schedule branches exist in the planning system?
  - id: ERPScheduleBranches_GetScheduleBranchAsync
    intent: Get a schedule branch
    question: How do I fetch one schedule branch by id?
  - id: ERPScheduleResourceLanes_GetAllScheduleResourceLaneAsync
    intent: List schedule resource lanes
    question: Which resource lanes are set up for scheduling?
  - id: ERPScheduleResourceLanes_GetScheduleResourceLaneAsync
    intent: Get a schedule resource lane
    question: How do I retrieve one schedule resource lane by id?
  - id: ERPScheduleTaskBuckets_GetAllScheduleTaskBucketAsync
    intent: List schedule task buckets
    question: What task buckets are defined for scheduling?
  - id: ERPScheduleTaskBuckets_GetScheduleTaskBucketAsync
    intent: Get a schedule task bucket
    question: How do I fetch one schedule task bucket by id?
  phrasing_ops: 12
  slug: eci-solutions-erp-scheduling-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/SCHEMA API from ECI Solutions — 4 operation(s) for erp/schema.
  name: ECI Solutions ERP/SCHEMA API
  phrasing_intents:
  - id: ERPDDFields_GetAllDDFieldAsync
    intent: List data dictionary fields
    question: Which fields are defined in the data dictionary?
  - id: ERPDDFields_GetDDFieldAsync
    intent: Get a data dictionary field
    question: How do I look up one data dictionary field by its key?
  - id: ERPDDTables_GetAllDDTableAsync
    intent: List data dictionary tables
    question: Which tables are defined in the data dictionary?
  - id: ERPDDTables_GetDDTableAsync
    intent: Get a data dictionary table
    question: How do I look up one data dictionary table by its key?
  phrasing_ops: 4
  slug: eci-solutions-erp-schema-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/SHARED API from ECI Solutions — 2 operation(s) for erp/shared.
  name: ECI Solutions ERP/SHARED API
  phrasing_intents:
  - id: MesIntegrationTransactionQueue_GetAllIntegrationTransactionQueueAsync
    intent: List integration transaction queue entries
    question: Which integration transactions are waiting to be processed in M1?
  - id: MesIntegrationTransactionQueue_GetIntegrationTransactionQueueAsync
    intent: Get one integration transaction queue entry
    question: How do I look up a single integration transaction by its key?
  phrasing_ops: 2
  slug: eci-solutions-erp-shared-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ERP/SHIPPING API from ECI Solutions — 30 operation(s) for erp/shipping.
  name: ECI Solutions ERP/SHIPPING API
  phrasing_intents:
  - id: ERPCustomerPackages_GetAllCustomerPackageAsync
    intent: List customer packages
    question: Which customer packages have a given description?
  - id: ERPCustomerPackages_PutCustomerPackageAsync
    intent: Create or update a customer package
    question: How do I create a customer package for a freight shipment?
  - id: ERPCustomerPackages_GetCustomerPackageAsync
    intent: Get a customer package
    question: What dimensions and description does a customer package have?
  - id: ERPCustomerPackages_DeleteCustomerPackageAsync
    intent: Delete a customer package
    question: Can I delete a customer package that is still linked to a shipment?
  - id: ERPFreightPackageLinks_GetAllFreightPackageLinkAsync
    intent: List freight package links
    question: Which freight package links exist for a shipment?
  - id: ERPFreightPackageLinks_PutFreightPackageLinkAsync
    intent: Create or update a freight package link
    question: How do I link a freight package to a shipment?
  - id: ERPFreightPackageLinks_GetFreightPackageLinkAsync
    intent: Get a freight package link
    question: What freight package is linked to a given freight shipment?
  - id: ERPFreightPackageLinks_DeleteFreightPackageLinkAsync
    intent: Delete a freight package link
    question: Can I delete a freight package link that is still in use?
  phrasing_ops: 60
  slug: eci-solutions-erp-shipping-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Estimates API from ECI Solutions — 2 operation(s) for estimates.
  name: ECI Solutions Estimates API
  phrasing_intents:
  - id: getApiV1Estimates
    intent: List cost estimates for parts
    question: What is the lead time and stocking cost for a part in an estimate?
  - id: postApiV1Estimates
    intent: Create a cost estimate for a part
    question: How do I estimate the cost of a part for a customer?
  - id: getApiV1EstimatesByPartNumber
    intent: Get one estimate by part number
    question: What lead time and stocking cost does a specific estimate show?
  - id: patchApiV1EstimatesByPartNumber
    intent: Update an existing estimate
    question: How do I revise an estimate I already created?
  phrasing_ops: 4
  slug: eci-solutions-estimates-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The EvoX API from ECI Solutions — 14 operation(s) for evox.
  name: ECI Solutions Evo X API
  phrasing_intents:
  - id: RequestCustomerBalanceLookup
    intent: Look up a customer's live A/R balance
    question: How do I check a customer's accounts receivable balance from the ERP?
  - id: ErpCustomerLookup
    intent: Look up a customer record from the ERP
    question: How do I find a customer's record in the ERP by customer code?
  - id: RequestErpInventoryLookup
    intent: Look up inventory levels for products
    question: How many units of each product are in stock in the ERP?
  - id: ErpInvoiceDocument
    intent: Get an invoice document from the ERP
    question: How do I retrieve an invoice document from the ERP by its document ID?
  - id: ErpInvoiceLookupById
    intent: Get an invoice by its ID
    question: How do I fetch a single invoice by its ID from the ERP?
  - id: LookupErpInvoiceHistory
    intent: Search a customer's invoice history
    question: How do I search a customer's invoice history in the ERP?
  - id: LookupErpOrderHistoryById
    intent: Get a customer order by its ID
    question: How do I fetch one order by its ID from the ERP?
  - id: LookupErpOrderHistory
    intent: Search a customer's order history
    question: How do I search a customer's order history in the ERP?
  phrasing_ops: 14
  slug: eci-solutions-evox-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Features API from ECI Solutions — 1 operation(s) for features.
  name: ECI Solutions Features API
  phrasing_intents:
  - id: getApiV2Features
    intent: List the features of the Financial Package
    question: Which features does the Financial Package offer?
  phrasing_ops: 1
  slug: eci-solutions-features-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Feedback API from ECI Solutions — 1 operation(s) for feedback.
  name: ECI Solutions Feedback API
  phrasing_intents:
  - id: getApiV1Feedback
    intent: List feedback items
    question: How do I list all feedback items entered in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-feedback-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The FinancialIntegration API from ECI Solutions — 8 operation(s) for financialintegration.
  name: ECI Solutions Financial Integration API
  phrasing_intents:
  - id: RegisterFinancialIntegration
    intent: Register a financial company API credential
    question: How do I register a new API credential for a financial company?
  - id: UserStatusFinancialIntegration
    intent: Activate or deactivate a financial API user
    question: Can I deactivate an API user for a financial integration?
  - id: AuthFinancialIntegration
    intent: Generate tokens to validate a financial product
    question: How do I generate tokens to validate a financial product connection?
  - id: GetECIFinancialsSystemBaseUrlFinancialIntegration
    intent: List base URLs for financial integrations
    question: What base URLs are available for financial integrations?
  - id: MyobCompanyListFinancialIntegration
    intent: List MYOB companies for a financial product
    question: Which MYOB companies are connected to a financial product?
  - id: UpdateFinancialCompanyDetailFinancialIntegration
    intent: Update a MYOB financial company
    question: How do I change the MYOB company name for a financial integration?
  - id: UsersFinancialIntegration
    intent: List API credentials for a financial integration
    question: Who has API credentials for a financial integration?
  - id: ValidateFinancialIntegration
    intent: Get the authorization URL for a financial product
    question: How do I get the authorization URL to connect a financial product?
  phrasing_ops: 8
  slug: eci-solutions-financialintegration-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The General API from ECI Solutions — 2 operation(s) for general.
  name: ECI Solutions General API
  phrasing_intents:
  - id: postApiV2GeneralJournalEntries
    intent: Create or update a general journal entry
    question: How do I post a journal entry to the general ledger?
  - id: getApiV2TaxCodes
    intent: List tax codes
    question: What tax codes are available for invoicing?
  phrasing_ops: 2
  slug: eci-solutions-general-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The GL Codes API from ECI Solutions — 2 operation(s) for gl codes.
  name: ECI Solutions GL Codes API
  phrasing_intents:
  - id: getApiV1GlCodes
    intent: List general ledger codes
    question: What general ledger codes exist in JobBOSS²?
  - id: getApiV1GlCodesByGLAccountNumber
    intent: Get a general ledger code
    question: How do I look up one GL code by its account number?
  phrasing_ops: 2
  slug: eci-solutions-gl-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The GLCode API from ECI Solutions — 1 operation(s) for glcode.
  name: ECI Solutions GL Code API
  phrasing_intents:
  - id: getApiV21GlCodes
    intent: List general ledger codes
    question: Which general ledger codes exist in our ERP?
  phrasing_ops: 1
  slug: eci-solutions-glcode-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The InputField API from ECI Solutions — 1 operation(s) for inputfield.
  name: ECI Solutions Input Field API
  phrasing_intents:
  - id: ListInputFields
    intent: List input fields for a mandate
    question: Which input fields are configured for a mandate?
  phrasing_ops: 1
  slug: eci-solutions-inputfield-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Integration API from ECI Solutions — 9 operation(s) for integration.
  name: ECI Solutions Integration API
  phrasing_intents:
  - id: IntegrationList
    intent: List integrations
    question: Which integrations are available for a product?
  - id: Integration
    intent: Create an integration
    question: How do I create a new integration for a product?
  - id: IntegrationById
    intent: Get an integration
    question: What are the details of a specific integration?
  - id: EditIntegration
    intent: Update an integration
    question: Can I rename an existing integration?
  - id: DeleteIntegration
    intent: Delete an integration
    question: How do I delete an integration?
  - id: CompanyIntegrationCount
    intent: Count companies using an integration
    question: How many companies are using a given integration?
  - id: SystemByIntegrationId
    intent: List systems of an integration
    question: Which systems are part of an integration?
  - id: AddSystemIntegration
    intent: Add a system to an integration
    question: How do I add a new system to an integration?
  phrasing_ops: 15
  slug: eci-solutions-integration-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The IntegrationSetting API from ECI Solutions — 4 operation(s) for integrationsetting.
  name: ECI Solutions Integration Setting API
  phrasing_intents:
  - id: AddIntegrationSetting
    intent: Create an integration setting
    question: How do I add a new setting for an integration?
  - id: GetIntegrationSettingsById
    intent: Get an integration setting
    question: What data type and mask type does a given integration setting use?
  - id: EditIntegrationSetting
    intent: Update an integration setting
    question: How do I change the display name of an existing integration setting?
  - id: RemoveIntegrationSettingById
    intent: Delete an integration setting
    question: How do I remove an integration setting I no longer use?
  - id: IntegrationSettingCompaniesCount
    intent: Count companies using a setting
    question: How many companies are using a particular integration setting?
  - id: IntegrationSettingProductsCount
    intent: Count products using a setting
    question: How many products use a given integration setting?
  phrasing_ops: 6
  slug: eci-solutions-integrationsetting-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory API from ECI Solutions — 5 operation(s) for inventory.
  name: ECI Solutions Inventory API
  phrasing_intents:
  - id: get_inventory_search
    intent: Search inventories by strata lot or number
    question: Can I search inventory by strata lot?
  - id: get_inventory
    intent: List all inventories
    question: What inventory is available in Lasso?
  - id: post_inventory_search
    intent: Create an inventory
    question: How do I add a new unit to inventory?
  - id: get_inventory_by_id
    intent: Get one inventory
    question: Can I look up a single inventory by ID?
  - id: put_inventory
    intent: Replace an inventory's details
    question: How do I overwrite all the details of an inventory?
  - id: delete_inventory
    intent: Delete an inventory
    question: Can I delete an inventory?
  - id: put_inventory_sync
    intent: Sync an inventory with Lasso
    question: How do I sync an inventory with Lasso?
  - id: post_inventory_reset
    intent: Reset an inventory
    question: How do I reset an inventory?
  phrasing_ops: 8
  slug: eci-solutions-inventory-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory Dates API from ECI Solutions — 1 operation(s) for inventory dates.
  name: ECI Solutions Inventory Dates API
  phrasing_intents:
  - id: get_inventory_dates
    intent: Get dates for an inventory item
    question: What dates are set for a particular inventory item?
  - id: put_inventory_dates
    intent: Set dates for an inventory item
    question: How do I record the date an inventory item was accepted?
  phrasing_ops: 2
  slug: eci-solutions-inventory-dates-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory Plan Types API from ECI Solutions — 3 operation(s) for inventory plan types.
  name: ECI Solutions Inventory Plan Types API
  phrasing_intents:
  - id: get_inventory_plans
    intent: List inventory plan types
    question: What inventory plan types are available for my project?
  - id: post_inventory_plans
    intent: Create an inventory plan type
    question: How do I add a new plan type to inventory?
  - id: get_inventory_plans_by_plan_id
    intent: Get an inventory plan type
    question: What is the name and price of a specific inventory plan type?
  - id: put_inventory_plans_by_plan_id
    intent: Update an inventory plan type
    question: How do I change the name or price of an existing inventory plan type?
  - id: get_inventory_plans_by_id
    intent: Get the plan type of an inventory
    question: Which plan type is an inventory item on?
  - id: put_inventory_plans_by_id
    intent: Associate an inventory with a plan type
    question: How do I put an inventory item on a plan type?
  phrasing_ops: 6
  slug: eci-solutions-inventory-plan-types-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory Pricing API from ECI Solutions — 1 operation(s) for inventory pricing.
  name: ECI Solutions Inventory Pricing API
  phrasing_intents:
  - id: get_inventory_pricing
    intent: Get pricing for an inventory item
    question: What is the base price of a piece of inventory?
  - id: put_inventory_pricing
    intent: Set or adjust inventory pricing
    question: How do I set the base price of an inventory item?
  phrasing_ops: 2
  slug: eci-solutions-inventory-pricing-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory Pricing Revisions API from ECI Solutions — 1 operation(s) for inventory pricing revisions.
  name: ECI Solutions Inventory Pricing Revisions API
  phrasing_intents:
  - id: get_inventory_pricing_revisions
    intent: List pricing revisions for inventory
    question: What pricing revisions have been made to a piece of inventory?
  - id: post_inventory_pricing_revisions
    intent: Record a pricing revision for inventory
    question: How do I record a new price revision for an inventory item?
  phrasing_ops: 2
  slug: eci-solutions-inventory-pricing-revisions-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Inventory Purchasers API from ECI Solutions — 1 operation(s) for inventory purchasers.
  name: ECI Solutions Inventory Purchasers API
  phrasing_intents:
  - id: put_inventory_purchasers
    intent: Set who purchased an inventory item
    question: How do I record who bought an inventory item?
  - id: get_inventory_purchasers
    intent: List who bought an inventory item
    question: Who has purchased a particular inventory item?
  phrasing_ops: 2
  slug: eci-solutions-inventory-purchasers-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Issuing Materials API from ECI Solutions — 4 operation(s) for issuing materials.
  name: ECI Solutions Issuing Materials API
  phrasing_intents:
  - id: getApiV1IssuingMaterialsBinLocations
    intent: List bin locations and on-hand quantities for parts
    question: Which bins hold a given part and how much is on hand?
  - id: getApiV1IssuingMaterialsJobNumbers
    intent: List jobs with materials issued to them
    question: Which jobs have materials issued to them?
  - id: getApiV1IssuingMaterialsRoutingSteps
    intent: List routing steps for jobs
    question: What operations and work centers make up a job's routing?
  - id: postApiV1IssuingMaterialsStockToJobTransfer
    intent: Transfer stock materials to a job
    question: How do I move materials from stock bins to a job?
  phrasing_ops: 4
  slug: eci-solutions-issuing-materials-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Job API from ECI Solutions — 3 operation(s) for job.
  name: ECI Solutions Job API
  phrasing_intents:
  - id: getApiV21Jobs
    intent: List production jobs
    question: Which production jobs are in the ERP right now?
  - id: getApiV21JobsById
    intent: Get one job from the ERP
    question: What does a single job record contain, like the scheduled start date and part?
  - id: patchApiV21JobsById
    intent: Update a production job
    question: Can I reschedule a job's start and end dates?
  - id: postApiV21JobsByUniqueIDPartProduction
    intent: Record parts produced on a job
    question: How do I record that parts were produced on a job?
  phrasing_ops: 4
  slug: eci-solutions-job-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Job Materials API from ECI Solutions — 2 operation(s) for job materials.
  name: ECI Solutions Job Materials API
  phrasing_intents:
  - id: getApiV1JobMaterials
    intent: List job materials
    question: Which materials were posted on a manufacturing job?
  - id: getApiV1JobMaterialsByUniqueID
    intent: Get a job material by ID
    question: How do I look up one job material by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-job-materials-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Job Requirements API from ECI Solutions — 2 operation(s) for job requirements.
  name: ECI Solutions Job Requirements API
  phrasing_intents:
  - id: getApiV1JobRequirements
    intent: List job requirements
    question: Which parts are on order for a given job?
  - id: getApiV1JobRequirementsByUniqueID
    intent: Get a job requirement
    question: What are the details of one job requirement?
  phrasing_ops: 2
  slug: eci-solutions-job-requirements-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The JobAssembly API from ECI Solutions — 2 operation(s) for jobassembly.
  name: ECI Solutions Job Assembly API
  phrasing_intents:
  - id: getApiV21JobAssemblies
    intent: List job assemblies
    question: Which job assemblies are in my ERP?
  - id: getApiV21JobAssembliesById
    intent: Get a job assembly by ID
    question: How do I look up one job assembly by its ID?
  phrasing_ops: 2
  slug: eci-solutions-jobassembly-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The JobMaterial API from ECI Solutions — 2 operation(s) for jobmaterial.
  name: ECI Solutions Job Material API
  phrasing_intents:
  - id: getApiV21JobMaterials
    intent: List job materials
    question: Which materials are planned for a given job?
  - id: getApiV21JobMaterialsById
    intent: Get a job material
    question: What materials are planned for one job assembly?
  phrasing_ops: 2
  slug: eci-solutions-jobmaterial-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Location API from ECI Solutions — 2 operation(s) for location.
  name: ECI Solutions Location API
  phrasing_intents:
  - id: postApiV21Locations
    intent: Create a location
    question: How do I add a new warehouse location to the ERP?
  - id: getApiV21Locations
    intent: List locations in the ERP
    question: Which warehouse and store locations exist in our ERP?
  - id: getApiV21LocationsById
    intent: Get a location by unique ID
    question: How do I look up one location by its unique ID?
  phrasing_ops: 3
  slug: eci-solutions-location-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Mandate API from ECI Solutions — 1 operation(s) for mandate.
  name: ECI Solutions Mandate API
  phrasing_intents:
  - id: ListMandates
    intent: List country mandates
    question: Which country mandates does EInvoice support?
  phrasing_ops: 1
  slug: eci-solutions-mandate-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Materials API from ECI Solutions — 2 operation(s) for materials.
  name: ECI Solutions Materials API
  phrasing_intents:
  - id: getApiV1EstimatesByPartNumberMaterialsBySubPartNumber
    intent: Get a material on an estimate
    question: How do I get the material cost and vendor for one sub-part of an estimate?
  - id: getApiV1Materials
    intent: List materials
    question: Which materials are on my estimates?
  phrasing_ops: 2
  slug: eci-solutions-materials-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Me API from ECI Solutions — 13 operation(s) for me.
  name: ECI Solutions Me API
  phrasing_intents:
  - id: GetCalendarEvents
    intent: List my personal calendar events
    question: What meetings are on my calendar this week?
  - id: CreateCalendarEvent
    intent: Add an event to my personal calendar
    question: How do I schedule a meeting on my personal calendar?
  - id: GetCalendarEventById
    intent: Get one event from my personal calendar
    question: What are the details of a specific event on my personal calendar?
  - id: UpdateCalendarEvent
    intent: Update an event on my personal calendar
    question: Can I change the time or attendees of an existing calendar event?
  - id: DeleteCalendarEvent
    intent: Delete an event from my personal calendar
    question: How do I remove a meeting from my personal calendar?
  - id: GetCurrentUserDrive
    intent: Get my personal drive
    question: What is the ID of my personal drive?
  - id: GetCurrentUserDriveItems
    intent: List items in my personal drive
    question: What files and folders are in my personal drive?
  - id: GetCurrentUserRecentFiles
    intent: List files I recently accessed
    question: Which files have I opened most recently?
  phrasing_ops: 16
  slug: eci-solutions-me-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Nexus API from ECI Solutions — 3 operation(s) for nexus.
  name: ECI Solutions Nexus API
  phrasing_intents:
  - id: ListNexusCompany
    intent: List Nexus companies
    question: Which Nexus companies are configured in the integration engine?
  - id: AddNexusCompany
    intent: Create a Nexus company
    question: How do I add a new company to the Nexus integration engine?
  - id: FindNexusCompany
    intent: Get a Nexus company by ID
    question: What are the details of one Nexus company?
  - id: ListNexusAliasCompany
    intent: Find Nexus companies by alias
    question: Which Nexus companies match a given customer alias?
  phrasing_ops: 4
  slug: eci-solutions-nexus-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Non Conformances API from ECI Solutions — 2 operation(s) for non conformances.
  name: ECI Solutions Non Conformances API
  phrasing_intents:
  - id: getApiV1NonConformances
    intent: List non-conformances
    question: Which non-conformances have been logged in JobBOSS²?
  - id: getApiV1NonConformancesByNcNumber
    intent: Get a non-conformance
    question: What details are recorded for one non-conformance?
  phrasing_ops: 2
  slug: eci-solutions-non-conformances-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Notification API from ECI Solutions — 3 operation(s) for notification.
  name: ECI Solutions Notification API
  phrasing_intents:
  - id: postApiV1Notifications
    intent: Send a notification to users
    question: How do I email a user a notification from my integration?
  - id: getApiV1NotificationsMeMessages
    intent: List my notifications
    question: What notifications have I received, in-app and by email?
  - id: patchApiV1NotificationsMeMessagesById
    intent: Mark my in-app notification read or unread
    question: How do I mark an in-app notification as read?
  - id: deleteApiV1NotificationsMeMessagesById
    intent: Delete one of my in-app messages
    question: How do I delete an in-app notification I no longer care about?
  phrasing_ops: 4
  slug: eci-solutions-notification-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The null API from ECI Solutions — 13 operation(s) for null.
  name: ECI Solutions Null API
  phrasing_intents:
  - id: postApiV1EciApsAuthenticateUser
    intent: Authenticate a user for ECI APS
    question: How do I authenticate a user against the ECI APS API?
  - id: getApiV1EciApsGetSchedule
    intent: Get the ECI APS schedule
    question: What is the current schedule in ECI APS?
  - id: postApiV1ShopviewAuthenticateUser
    intent: Authenticate a user for ShopView
    question: How do I authenticate a user in ShopView?
  - id: getApiV1ShopviewFilters
    intent: List ShopView filters
    question: What filters are available in ShopView?
  - id: getApiV1ShopviewGetJobs
    intent: List jobs in ShopView
    question: What jobs are showing in ShopView?
  - id: postApiV1ShopviewGridOption
    intent: Set a ShopView grid column option
    question: How do I hide or show a column in the ShopView grid?
  - id: getApiV1ShopviewGridOptions
    intent: Get ShopView grid column options
    question: What column settings are saved in the ShopView grid?
  - id: getApiV1ShopviewKpiDefinitions
    intent: List ShopView KPI definitions
    question: What KPIs are defined in ShopView?
  phrasing_ops: 13
  slug: eci-solutions-null-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Operation Codes API from ECI Solutions — 2 operation(s) for operation codes.
  name: ECI Solutions Operation Codes API
  phrasing_intents:
  - id: getApiV1OperationCodes
    intent: List operation codes
    question: What default cycle and setup times are set for each operation code?
  - id: getApiV1OperationCodesByOperationCode
    intent: Get an operation code
    question: How do I look up one operation code by its code?
  phrasing_ops: 2
  slug: eci-solutions-operation-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Order Line Items API from ECI Solutions — 3 operation(s) for order line items.
  name: ECI Solutions Order Line Items API
  phrasing_intents:
  - id: getApiV1OrderLineItems
    intent: List order line items
    question: Which line items are on a given order?
  - id: postApiV1OrdersByOrderNumberOrderLineItems
    intent: Add a line item to an order
    question: How do I add a new line item to an order?
  - id: getApiV1OrdersByOrderNumberOrderLineItemsByItemNumber
    intent: Get an order line item
    question: What are the details of one line item on an order?
  - id: patchApiV1OrdersByOrderNumberOrderLineItemsByItemNumber
    intent: Update an order line item
    question: How do I change the quantity or notes on an order line item?
  phrasing_ops: 4
  slug: eci-solutions-order-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Order Routings API from ECI Solutions — 3 operation(s) for order routings.
  name: ECI Solutions Order Routings API
  phrasing_intents:
  - id: getApiV1OrderRoutings
    intent: List order routings
    question: Which routings are set up for a job order?
  - id: postApiV1OrdersByOrderNumberOrderLineItemsByItemNumberOrderRoutings
    intent: Add a routing step to an order line item
    question: How do I add a setup time and work center to an order routing step?
  - id: getApiV1OrdersByOrderNumberOrderLineItemsByItemNumberOrderRoutingsByStepNumber
    intent: Get an order routing step
    question: What setup time and labor rate are set on a routing step?
  - id: patchApiV1OrdersByOrderNumberOrderLineItemsByItemNumberOrderRoutingsByStepNumber
    intent: Update an order routing step
    question: How do I change the work center on an existing routing step?
  phrasing_ops: 4
  slug: eci-solutions-order-routings-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Orders API from ECI Solutions — 2 operation(s) for orders.
  name: ECI Solutions Orders API
  phrasing_intents:
  - id: getApiV1Orders
    intent: List orders
    question: Which orders have been entered in JobBOSS²?
  - id: postApiV1Orders
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: getApiV1OrdersByOrderNumber
    intent: Get an order by number
    question: What are the details of a specific order?
  - id: patchApiV1OrdersByOrderNumber
    intent: Update a JobBOSS² order
    question: Can I change the customer number on an order?
  phrasing_ops: 4
  slug: eci-solutions-orders-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Organization API from ECI Solutions — 2 operation(s) for organization.
  name: ECI Solutions Organization API
  phrasing_intents:
  - id: postApiV21Organizations
    intent: Create an organization in the ERP
    question: How do I add a new customer or supplier organization to the ERP?
  - id: getApiV21Organizations
    intent: List organizations in the ERP
    question: Which organizations exist in our ERP system?
  - id: getApiV21OrganizationsById
    intent: Get an organization by unique ID
    question: What details are stored for one organization?
  phrasing_ops: 3
  slug: eci-solutions-organization-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The OrganizationPart API from ECI Solutions — 2 operation(s) for organizationpart.
  name: ECI Solutions Organization Part API
  phrasing_intents:
  - id: getApiV21OrganizationParts
    intent: List organization parts
    question: Which organization parts exist in our ERP?
  - id: getApiV21OrganizationPartsById
    intent: Get an organization part
    question: How do I look up one organization part by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-organizationpart-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The OtelLogs API from ECI Solutions — 1 operation(s) for otellogs.
  name: ECI Solutions Otel Logs API
  phrasing_intents:
  - id: IngestLogsOtelLogs
    intent: Ingest OpenTelemetry logs
    question: How do I send OpenTelemetry logs to the logging database?
  phrasing_ops: 1
  slug: eci-solutions-otellogs-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Packing List Line Items API from ECI Solutions — 1 operation(s) for packing list line items.
  name: ECI Solutions Packing List Line Items API
  phrasing_intents:
  - id: getApiV1PackingListLineItems
    intent: List packing list line items
    question: Which line items are on a packing list for a job?
  phrasing_ops: 1
  slug: eci-solutions-packing-list-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Packing Lists API from ECI Solutions — 1 operation(s) for packing lists.
  name: ECI Solutions Packing Lists API
  phrasing_intents:
  - id: getApiV1PackingLists
    intent: List packing lists
    question: Which packing lists have been created for sales orders?
  phrasing_ops: 1
  slug: eci-solutions-packing-lists-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Part API from ECI Solutions — 2 operation(s) for part.
  name: ECI Solutions Part API
  phrasing_intents:
  - id: postApiV21Parts
    intent: Create a part in the ERP
    question: How do I add a new part to the ERP?
  - id: getApiV21Parts
    intent: List parts in the ERP
    question: Which parts are set up in our ERP system?
  - id: getApiV21PartsById
    intent: Get a part by ID
    question: What are the details of one part?
  phrasing_ops: 3
  slug: eci-solutions-part-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartBins API from ECI Solutions — 1 operation(s) for partbins.
  name: ECI Solutions Part Bins API
  phrasing_intents:
  - id: getApiV21PartBins
    intent: List part bins in the ERP
    question: Which bins hold a given part in our warehouse?
  phrasing_ops: 1
  slug: eci-solutions-partbins-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartCost API from ECI Solutions — 1 operation(s) for partcost.
  name: ECI Solutions Part Cost API
  phrasing_intents:
  - id: getApiV21PartCosts
    intent: List part costs from the ERP
    question: What did a part cost in the ERP over a date range?
  phrasing_ops: 1
  slug: eci-solutions-partcost-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartCostBreak API from ECI Solutions — 1 operation(s) for partcostbreak.
  name: ECI Solutions Part Cost Break API
  phrasing_intents:
  - id: getApiV21PartCostBreaks
    intent: List part cost breaks
    question: What is the cost breakdown for each quantity of a part?
  phrasing_ops: 1
  slug: eci-solutions-partcostbreak-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartGroup API from ECI Solutions — 1 operation(s) for partgroup.
  name: ECI Solutions Part Group API
  phrasing_intents:
  - id: getApiV21PartGroups
    intent: List part groups in the ERP
    question: Which part groups exist in our ERP?
  phrasing_ops: 1
  slug: eci-solutions-partgroup-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartMaterial API from ECI Solutions — 2 operation(s) for partmaterial.
  name: ECI Solutions Part Material API
  phrasing_intents:
  - id: getApiV21PartMaterials
    intent: List part materials
    question: How do I list the materials used in a part's operations?
  - id: getApiV21PartMaterialsById
    intent: Get a part material
    question: How do I look up one part material by its ID?
  phrasing_ops: 2
  slug: eci-solutions-partmaterial-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartOperation API from ECI Solutions — 2 operation(s) for partoperation.
  name: ECI Solutions Part Operation API
  phrasing_intents:
  - id: getApiV21PartOperations
    intent: List routing operations for a part
    question: How do I list the operations and work centers used to make a part?
  - id: getApiV21PartOperationsById
    intent: Get one routing operation
    question: What setup hours and work center does a specific routing operation use?
  phrasing_ops: 2
  slug: eci-solutions-partoperation-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartPrice API from ECI Solutions — 1 operation(s) for partprice.
  name: ECI Solutions Part Price API
  phrasing_intents:
  - id: getApiV21PartPrices
    intent: List part price records
    question: How do I get the price of a part across all customers?
  phrasing_ops: 1
  slug: eci-solutions-partprice-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartPriceBreak API from ECI Solutions — 1 operation(s) for partpricebreak.
  name: ECI Solutions Part Price Break API
  phrasing_intents:
  - id: getApiV21PartPriceBreaks
    intent: List part price breaks
    question: What unit prices are set for a part at different quantities?
  phrasing_ops: 1
  slug: eci-solutions-partpricebreak-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PartRevision API from ECI Solutions — 2 operation(s) for partrevision.
  name: ECI Solutions Part Revision API
  phrasing_intents:
  - id: postApiV21PartRevisions
    intent: Create a part revision
    question: How do I add a new revision for a part in JobBOSS²?
  - id: getApiV21PartRevisions
    intent: List part revisions
    question: Which revisions exist for a given part across my ERPs?
  - id: getApiV21PartRevisionsById
    intent: Get a part revision
    question: What are the details of one part revision?
  phrasing_ops: 3
  slug: eci-solutions-partrevision-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Payment API from ECI Solutions — 6 operation(s) for payment.
  name: ECI Solutions Payment API
  phrasing_intents:
  - id: postApiPaymentAccountVaultTransaction
    intent: Charge a customer's vaulted card
    question: How do I charge a customer's saved card through the account vault?
  - id: putApiPaymentAccountVaultTransaction
    intent: Update a transaction description
    question: Can I change the description on a transaction after it's posted?
  - id: putApiPaymentUpdateauthonlytransaction
    intent: Complete several auth-only transactions
    question: Can I settle several pending authorizations in one call?
  - id: putApiPaymentUpdateauthonlytransactionbyid
    intent: Complete one auth-only transaction
    question: How do I settle a single pending authorization?
  - id: getApiPaymentGetalltransactions
    intent: List all transactions
    question: What transactions have been processed for my developer account?
  - id: getApiPaymentGettransactionsbystatus
    intent: List transactions by status
    question: Which transactions were declined or charged back?
  - id: postApiPaymentUpdatetransaction
    intent: Update a payment transaction by action
    question: How do I void or refund a credit card charge using the payment integration?
  phrasing_ops: 7
  slug: eci-solutions-payment-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Product API from ECI Solutions — 5 operation(s) for product.
  name: ECI Solutions Product API
  phrasing_intents:
  - id: GetProducts
    intent: List products in the ECI catalog
    question: How do I list all products in the ECI product catalog?
  - id: CreateProduct
    intent: Create a product in the ECI catalog
    question: How do I add a new product to the ECI catalog?
  - id: GetProduct
    intent: Get one product by ID
    question: How do I look up a single product by its ID?
  - id: UpdateProduct
    intent: Update a product by ID
    question: How do I change the price or description of an existing product?
  - id: DeleteProduct
    intent: Delete a product by ID
    question: How do I delete a product from the ECI catalog?
  - id: Products
    intent: List products from the legacy /api/products endpoint
    question: What does the legacy /api/products endpoint return for product listings?
  - id: Product
    intent: Get integrations and master keys for a product
    question: How do I get the integrations and master keys for a product?
  - id: SyncProducts
    intent: Sync products from Nexus into the ECI catalog
    question: How do I pull active products from Nexus into the ECI catalog?
  phrasing_ops: 8
  slug: eci-solutions-product-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Product Codes API from ECI Solutions — 2 operation(s) for product codes.
  name: ECI Solutions Product Codes API
  phrasing_intents:
  - id: getApiV1ProductCodes
    intent: List product codes
    question: What product codes are set up in JobBOSS²?
  - id: getApiV1ProductCodesByProductCode
    intent: Get a product code
    question: How do I look up one product code by its code?
  phrasing_ops: 2
  slug: eci-solutions-product-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ProductLocationQuantity API from ECI Solutions — 1 operation(s) for productlocationquantity.
  name: ECI Solutions Product Location Quantity API
  phrasing_intents:
  - id: AddUpdateProductInventory
    intent: Create or update product inventory
    question: How do I set the stock quantity for a product at a location?
  phrasing_ops: 1
  slug: eci-solutions-productlocationquantity-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Project API from ECI Solutions — 1 operation(s) for project.
  name: ECI Solutions Project API
  phrasing_intents:
  - id: get_project_settings
    intent: Get a project's settings
    question: How do I see the settings of a project?
  phrasing_ops: 1
  slug: eci-solutions-project-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Project Appointments API from ECI Solutions — 1 operation(s) for project appointments.
  name: ECI Solutions Project Appointments API
  phrasing_intents:
  - id: get_project_appointments
    intent: List appointments for a project
    question: What appointments are scheduled for a project?
  phrasing_ops: 1
  slug: eci-solutions-project-appointments-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Purchase API from ECI Solutions — 7 operation(s) for purchase.
  name: ECI Solutions Purchase API
  phrasing_intents:
  - id: postApiV2Bills
    intent: Create or update a bill
    question: How do I create a bill for a supplier?
  - id: postApiV2BillsByBillIdAttachments
    intent: Attach a file to a bill
    question: How do I upload an invoice file and attach it to a bill?
  - id: postApiV2Paymentblockstatus
    intent: Block or unblock a bill from payment
    question: How do I stop a supplier bill from being paid?
  - id: postApiV2PurchaseJournalEntries
    intent: Create a purchase journal entry
    question: How do I post a purchase journal entry?
  - id: getApiV2PurchaseOutstandingItems
    intent: List outstanding purchase items
    question: Which purchase invoices are still outstanding?
  - id: getApiV2PurchasePaymentinfoByDocNumber
    intent: Get payment info for a purchase invoice
    question: When is a purchase invoice due and what is its payment status?
  - id: postApiV2Suppliers
    intent: Create a supplier
    question: How do I add a new supplier?
  phrasing_ops: 7
  slug: eci-solutions-purchase-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Purchase Order Line Items API from ECI Solutions — 2 operation(s) for purchase order line items.
  name: ECI Solutions Purchase Order Line Items API
  phrasing_intents:
  - id: getApiV1PurchaseOrderLineItems
    intent: List purchase order line items
    question: Which line items on a purchase order have been received or rejected?
  - id: patchApiV1PurchaseOrderLineItemsByPurchaseOrderNumberByPartNumberByItemNumber
    intent: Update a purchase order line item
    question: How do I update the user fields on a purchase order line item?
  phrasing_ops: 2
  slug: eci-solutions-purchase-order-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Purchase Order Releases API from ECI Solutions — 1 operation(s) for purchase order releases.
  name: ECI Solutions Purchase Order Releases API
  phrasing_intents:
  - id: getApiV1PurchaseOrderReleases
    intent: List purchase order releases
    question: Which purchase order releases have been received on a job?
  phrasing_ops: 1
  slug: eci-solutions-purchase-order-releases-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Purchase Orders API from ECI Solutions — 2 operation(s) for purchase orders.
  name: ECI Solutions Purchase Orders API
  phrasing_intents:
  - id: getApiV1PurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have I placed?
  - id: getApiV1PurchaseOrdersByPONumber
    intent: Get a purchase order by number
    question: What is the status of a specific purchase order?
  - id: patchApiV1PurchaseOrdersByPONumber
    intent: Update a purchase order
    question: Can I change a purchase order's user fields?
  phrasing_ops: 3
  slug: eci-solutions-purchase-orders-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The PurchaseOrderLine API from ECI Solutions — 2 operation(s) for purchaseorderline.
  name: ECI Solutions Purchase Order Line API
  phrasing_intents:
  - id: getApiV21PurchaseOrderLines
    intent: List purchase order lines
    question: Which lines are on a purchase order in the ERP?
  - id: getApiV21PurchaseOrderLinesById
    intent: Get a purchase order line
    question: How do I look up one purchase order line by ID?
  phrasing_ops: 2
  slug: eci-solutions-purchaseorderline-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Quote API from ECI Solutions — 2 operation(s) for quote.
  name: ECI Solutions Quote API
  phrasing_intents:
  - id: getApiV21Quotes
    intent: List quotes from the ERP
    question: Which quotes have I created in the ERP?
  - id: getApiV21QuotesById
    intent: Get a quote by ID
    question: How do I pull a single quote up by its ERP ID?
  phrasing_ops: 2
  slug: eci-solutions-quote-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Quote Line Items API from ECI Solutions — 4 operation(s) for quote line items.
  name: ECI Solutions Quote Line Items API
  phrasing_intents:
  - id: getApiV1QuoteLineItems
    intent: List line items on quotes
    question: What line items are on a quote?
  - id: getApiV1QuotesByQuoteNumberQuoteLineItemByItemNumber
    intent: Get one line item on a quote
    question: How do I see a single line item on a quote?
  - id: postApiV1QuotesByQuoteNumberQuoteLineItems
    intent: Add a line item to a quote
    question: How do I add a line item to an existing quote?
  - id: patchApiV1QuotesByQuoteNumberQuoteLineItemsByItemNumber
    intent: Update a line item on a quote
    question: How do I change the price on a line item of an existing quote?
  phrasing_ops: 4
  slug: eci-solutions-quote-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The QuoteLine API from ECI Solutions — 2 operation(s) for quoteline.
  name: ECI Solutions Quote Line API
  phrasing_intents:
  - id: getApiV21QuoteLines
    intent: List quote lines
    question: Which lines are on a customer quote in the ERP?
  - id: getApiV21QuoteLinesById
    intent: Get a quote line
    question: How do I read one line from a quote?
  phrasing_ops: 2
  slug: eci-solutions-quoteline-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The QuoteQuantity API from ECI Solutions — 1 operation(s) for quotequantity.
  name: ECI Solutions Quote Quantity API
  phrasing_intents:
  - id: getApiV21QuoteQuantities
    intent: List quote quantities
    question: How do I pull the quantities quoted for each line of a sales quote?
  phrasing_ops: 1
  slug: eci-solutions-quotequantity-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Quotes API from ECI Solutions — 2 operation(s) for quotes.
  name: ECI Solutions Quotes API
  phrasing_intents:
  - id: getApiV1Quotes
    intent: List quotes
    question: Which quotes have been entered into JobBOSS²?
  - id: postApiV1Quotes
    intent: Create a quote
    question: How do I create a new quote for a customer?
  - id: getApiV1QuotesByQuoteNumber
    intent: Get a quote by number
    question: What are the details of a specific quote?
  - id: patchApiV1QuotesByQuoteNumber
    intent: Update a quote
    question: How do I change the expiration date of an existing quote?
  phrasing_ops: 4
  slug: eci-solutions-quotes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Reason API from ECI Solutions — 2 operation(s) for reason.
  name: ECI Solutions Reason API
  phrasing_intents:
  - id: getApiV21Reasons
    intent: List reasons used in the ERP
    question: What reasons can I use when posting a journal entry?
  - id: getApiV21ReasonsById
    intent: Get a reason by unique ID
    question: How do I look up a reason's description by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-reason-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Reason Codes API from ECI Solutions — 2 operation(s) for reason codes.
  name: ECI Solutions Reason Codes API
  phrasing_intents:
  - id: getApiV1ReasonCodes
    intent: List reason codes
    question: What reason codes are available for RMA creation?
  - id: getApiV1ReasonCodesByUniqueID
    intent: Get a reason code by unique ID
    question: How do I look up one reason code by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-reason-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant API from ECI Solutions — 3 operation(s) for registrant.
  name: ECI Solutions Registrant API
  phrasing_intents:
  - id: get_registrants
    intent: List all registrants on a project
    question: Which registrants on my project have a given rating?
  - id: post_registrants
    intent: Create a registrant
    question: How do I add a new registrant and auto-merge duplicates?
  - id: get_registrants_search
    intent: Search registrants by name, email or phone
    question: Can I find a registrant by email address for a live search?
  - id: put_registrants_by_id
    intent: Update a registrant's personal data
    question: How do I change a registrant's company or contact preference?
  - id: get_registrants_by_id
    intent: Get extended data for one registrant
    question: What extended data is available for a single registrant?
  phrasing_ops: 5
  slug: eci-solutions-registrant-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Appointments API from ECI Solutions — 3 operation(s) for registrant appointments.
  name: ECI Solutions Registrant Appointments API
  phrasing_intents:
  - id: get_registrants_appointments
    intent: List a registrant's appointments
    question: What appointments are scheduled for a registrant?
  - id: post_registrants_appointments
    intent: Create an appointment for a registrant
    question: How do I schedule a new appointment for a registrant?
  - id: get_registrants_appointments_by_id
    intent: Get one appointment for a registrant
    question: What are the details of a specific appointment for a registrant?
  - id: put_registrants_appointments_by_id
    intent: Update an appointment for a registrant
    question: How do I reschedule an existing appointment for a registrant?
  - id: delete_registrants_appointments_by_id
    intent: Delete an appointment for a registrant
    question: How do I cancel an appointment booked for a registrant?
  - id: post_registrants_appointments_email_confirmation
    intent: Send email confirmations for an appointment
    question: How do I send a confirmation email for an appointment I already created?
  phrasing_ops: 6
  slug: eci-solutions-registrant-appointments-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Assigned Sales Reps API from ECI Solutions — 1 operation(s) for registrant assigned sales reps.
  name: ECI Solutions Registrant Assigned Sales Reps API
  phrasing_intents:
  - id: get_registrants_assigned_sales_reps
    intent: List sales reps assigned to a registrant
    question: Which sales reps is a given registrant assigned to?
  - id: put_registrants_assigned_sales_reps
    intent: Replace a registrant's assigned sales reps
    question: How do I reassign the sales reps on a registrant?
  phrasing_ops: 2
  slug: eci-solutions-registrant-assigned-sales-reps-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Contact Information API from ECI Solutions — 7 operation(s) for registrant contact information.
  name: ECI Solutions Registrant Contact Information API
  phrasing_intents:
  - id: get_registrants_contact_information
    intent: Replace a registrant's contact information
    question: How do I overwrite all of a registrant's contact details at once?
  - id: put_registrants_contact_information
    intent: Get a registrant's contact information
    question: How do I see all the contact details stored for a registrant?
  - id: post_registrants_emails
    intent: Add an email to a registrant
    question: How do I add a new email address to a registrant?
  - id: put_registrants_emails_by_id
    intent: Update a registrant email
    question: How do I change an existing email on a registrant?
  - id: delete_registrants_emails_by_id
    intent: Remove an email from a registrant
    question: How do I remove an email address from a registrant?
  - id: post_registrants_phones
    intent: Add a phone to a registrant
    question: How do I add a phone number to a registrant?
  - id: put_registrants_phones_by_id
    intent: Update a registrant phone
    question: How do I change an existing phone number on a registrant?
  - id: delete_registrants_phones_by_id
    intent: Remove a phone from a registrant
    question: How do I remove a phone number from a registrant?
  phrasing_ops: 11
  slug: eci-solutions-registrant-contact-information-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant History API from ECI Solutions — 2 operation(s) for registrant history.
  name: ECI Solutions Registrant History API
  phrasing_intents:
  - id: post_registrants_histories
    intent: Log a history item against a registrant
    question: How do I record a phone call or email with a registrant?
  - id: get_registrants_histories_by_id
    intent: Get one history item for a registrant
    question: What does a specific history item on a registrant record say?
  - id: put_registrants_histories_by_id
    intent: Update a history item for a registrant
    question: How do I edit an existing history item on a registrant?
  phrasing_ops: 3
  slug: eci-solutions-registrant-history-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Integrations API from ECI Solutions — 2 operation(s) for registrant integrations.
  name: ECI Solutions Registrant Integrations API
  phrasing_intents:
  - id: post_registrants_integrations
    intent: Link an external customer to a registrant
    question: How do I connect a customer from my CRM to a Lasso registrant?
  - id: delete_registrants_integrations
    intent: Disconnect a registrant from all integrations
    question: How do I stop all external integrations from firing for a registrant?
  - id: delete_registrants_external
    intent: Disconnect a registrant from one external customer
    question: How do I unlink a single external customer from a registrant?
  phrasing_ops: 3
  slug: eci-solutions-registrant-integrations-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Notes API from ECI Solutions — 2 operation(s) for registrant notes.
  name: ECI Solutions Registrant Notes API
  phrasing_intents:
  - id: post_registrants_notes
    intent: Add a note to a registrant
    question: How do I leave a note on a registrant's profile?
  - id: delete_registrants_notes_by_id
    intent: Delete a note from a registrant
    question: How do I remove a note from a registrant?
  phrasing_ops: 2
  slug: eci-solutions-registrant-notes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Opted-Status API from ECI Solutions — 1 operation(s) for registrant opted-status.
  name: ECI Solutions Registrant Opted-Status API
  phrasing_intents:
  - id: get_registrants_opted_status_by_email
    intent: Check a registrant's email opted status
    question: Has a particular registrant opted in or out of email?
  - id: put_registrants_opted_status_by_email
    intent: Set a registrant's email opted status
    question: How do I opt a registrant in or out of email?
  phrasing_ops: 2
  slug: eci-solutions-registrant-opted-status-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Question Answers API from ECI Solutions — 2 operation(s) for registrant question answers.
  name: ECI Solutions Registrant Question Answers API
  phrasing_intents:
  - id: post_registrants_questions
    intent: Ask a registrant a question
    question: How do I ask a registrant a question about their project?
  - id: put_registrants_questions_by_id
    intent: Answer a registrant's question
    question: How do I record a registrant's answer to a question?
  phrasing_ops: 2
  slug: eci-solutions-registrant-question-answers-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Relationships API from ECI Solutions — 2 operation(s) for registrant relationships.
  name: ECI Solutions Registrant Relationships API
  phrasing_intents:
  - id: postt_registrants_relationships
    intent: Add a relationship to a registrant
    question: How do I link another registrant to a registrant as a relationship?
  - id: put_registrants_relationships_by_id
    intent: Change a registrant relationship type
    question: Can I change the type of an existing relationship between registrants?
  - id: delete_registrants_relationships_by_id
    intent: Remove a registrant relationship
    question: How do I unlink two registrants from a relationship?
  phrasing_ops: 3
  slug: eci-solutions-registrant-relationships-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Sales Details API from ECI Solutions — 4 operation(s) for registrant sales details.
  name: ECI Solutions Registrant Sales Details API
  phrasing_intents:
  - id: put_registrants_rating
    intent: Set a registrant's rating
    question: How do I rate a registrant?
  - id: put_registrants_follow_up_process
    intent: Set a registrant's follow-up process
    question: How do I assign a follow-up process to a registrant?
  - id: put_registrants_source_type
    intent: Set a registrant's source type
    question: How do I record where a registrant came from?
  - id: put_registrants_secondarysource_type
    intent: Set a registrant's secondary source type
    question: How do I set a secondary source type on a registrant?
  phrasing_ops: 4
  slug: eci-solutions-registrant-sales-details-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Registrant Website Tracking API from ECI Solutions — 1 operation(s) for registrant website tracking.
  name: ECI Solutions Registrant Website Tracking API
  phrasing_intents:
  - id: post_registrants_website_tracking
    intent: Track a registrant's website
    question: How do I record that a registrant's website is live?
  phrasing_ops: 1
  slug: eci-solutions-registrant-website-tracking-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Releases API from ECI Solutions — 3 operation(s) for releases.
  name: ECI Solutions Releases API
  phrasing_intents:
  - id: postApiV1OrdersByOrderNumberOrderLineItemsByItemNumberReleases
    intent: Release an order line item
    question: How do I release a quantity of an item from a purchase order?
  - id: getApiV1OrdersByOrderNumberOrderLineItemsByItemNumberReleasesByUniqueID
    intent: Get an order release
    question: What is the due date and quantity of a specific release on an order?
  - id: getApiV1Releases
    intent: List order releases
    question: Which purchase order items have been released?
  phrasing_ops: 3
  slug: eci-solutions-releases-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Report API from ECI Solutions — 4 operation(s) for report.
  name: ECI Solutions Report API
  phrasing_intents:
  - id: GetReportByOptionalFilters
    intent: List report definitions
    question: Which report definitions are configured in the MFG Integration Engine?
  - id: SaveReport
    intent: Add a report definition
    question: How do I add a new report definition to the MFG Integration Engine?
  - id: GetReportById
    intent: Get a report definition
    question: What are the details of a specific report definition?
  - id: UpdateReportActiveStatus
    intent: Activate or deactivate a report
    question: How do I deactivate a report definition without deleting it?
  - id: DeleteReportById
    intent: Delete a report definition
    question: How do I remove a report definition I no longer use?
  - id: GetParameterListByReportId
    intent: List parameters of a report
    question: What parameters does a report definition accept?
  - id: SaveReportParameter
    intent: Add a parameter to a report
    question: How do I add a parameter to a report definition?
  - id: GetReportParameterById
    intent: Get a report parameter
    question: What are the details of one parameter on a report?
  phrasing_ops: 9
  slug: eci-solutions-report-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Reports API from ECI Solutions — 2 operation(s) for reports.
  name: ECI Solutions Reports API
  phrasing_intents:
  - id: postApiV1Reports
    intent: Request a report
    question: How do I request a report from JobBOSS²?
  - id: getApiV1ReportsByRequestId
    intent: Get a report by request ID
    question: Has my report finished?
  phrasing_ops: 2
  slug: eci-solutions-reports-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Roles API from ECI Solutions — 1 operation(s) for roles.
  name: ECI Solutions Roles API
  phrasing_intents:
  - id: Roles
    intent: List user roles
    question: What roles are available for users in the MFG Integration Engine?
  phrasing_ops: 1
  slug: eci-solutions-roles-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Routings API from ECI Solutions — 2 operation(s) for routings.
  name: ECI Solutions Routings API
  phrasing_intents:
  - id: getApiV1EstimatesByPartNumberRoutingsByStepNumber
    intent: Get one step of a routing for a part
    question: What setup and cycle time does a routing step have for a given part number?
  - id: getApiV1Routings
    intent: List routings for a part
    question: Which routings exist for a particular part number?
  phrasing_ops: 2
  slug: eci-solutions-routings-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Sales API from ECI Solutions — 7 operation(s) for sales.
  name: ECI Solutions Sales API
  phrasing_intents:
  - id: postApiV2Customers
    intent: Create or update a customer
    question: How do I create a customer in the financial system?
  - id: postApiV2Invoices
    intent: Create or update a sales invoice
    question: How do I create a sales invoice for a customer?
  - id: postApiV2InvoicesByInvoiceIdAttachments
    intent: Attach a file to an invoice
    question: How do I upload an invoice attachment?
  - id: postApiV2Orders
    intent: Create or update an order
    question: How do I create a project order?
  - id: postApiV2SalesJournalEntries
    intent: Create or update a sales journal entry
    question: How do I post a sales journal entry?
  - id: getApiV2SalesOutstandingItems
    intent: List outstanding sales items
    question: Which sales items are still outstanding?
  - id: getApiV2SalesPaymentinfoByDocNumber
    intent: Get payment info for a sales invoice
    question: What payments have been made against a sales invoice?
  phrasing_ops: 7
  slug: eci-solutions-sales-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The SalesAccount API from ECI Solutions — 1 operation(s) for salesaccount.
  name: ECI Solutions Sales Account API
  phrasing_intents:
  - id: getApiV21SalesAccounts
    intent: List sales accounts
    question: Which sales accounts exist in the ERP?
  phrasing_ops: 1
  slug: eci-solutions-salesaccount-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The SalesOrderJob API from ECI Solutions — 2 operation(s) for salesorderjob.
  name: ECI Solutions Sales Order Job API
  phrasing_intents:
  - id: getApiV21SalesOrderJobs
    intent: List sales order jobs
    question: Which sales order jobs are still open in the ERP?
  - id: getApiV21SalesOrderJobsById
    intent: Get a sales order job
    question: What are the details of one sales order job?
  phrasing_ops: 2
  slug: eci-solutions-salesorderjob-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The SalesOrderLine API from ECI Solutions — 2 operation(s) for salesorderline.
  name: ECI Solutions Sales Order Line API
  phrasing_intents:
  - id: postApiV21SalesOrderLines
    intent: Add a line to a sales order
    question: How do I add a line to a sales order in JobBOSS²?
  - id: getApiV21SalesOrderLines
    intent: List sales order lines
    question: Which lines are on a particular sales order?
  - id: getApiV21SalesOrderLinesById
    intent: Get a sales order line
    question: What is on one line of a sales order?
  phrasing_ops: 3
  slug: eci-solutions-salesorderline-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Salespersons API from ECI Solutions — 2 operation(s) for salespersons.
  name: ECI Solutions Salespersons API
  phrasing_intents:
  - id: getApiV1Salespersons
    intent: List salespersons
    question: Who are the salespeople in our ERP?
  - id: patchApiV1SalespersonsBySalesID
    intent: Update a salesperson
    question: How do I change a salesperson's commission rate?
  phrasing_ops: 2
  slug: eci-solutions-salespersons-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Setting API from ECI Solutions — 23 operation(s) for setting.
  name: ECI Solutions Setting API
  phrasing_intents:
  - id: deleteApiSettingAccountById
    intent: Delete an account
    question: How do I delete a bank or expense account from QuickBooks Online?
  - id: getApiSettingGetAccountById
    intent: Get an account
    question: What is the name and type of a specific account?
  - id: getApiSettingGetAccounts
    intent: List accounts
    question: Which accounts are in my chart of accounts?
  - id: getApiSettingGetCompanyPreferences
    intent: Get company preferences
    question: What company preferences are set for the connected financial system?
  - id: getApiSettingGetCurrencies
    intent: List supported currencies
    question: Which currencies can I use with the accounting integration?
  - id: getApiSettingGetCustomerTypes
    intent: List customer types
    question: What customer types are defined in the financial system?
  - id: getApiSettingGetEmployeePayRates
    intent: List employee pay rates
    question: What hourly pay rates are set for employees?
  - id: getApiSettingGetExchangeRates
    intent: List currency exchange rates
    question: What is the current exchange rate between two currencies?
  phrasing_ops: 23
  slug: eci-solutions-setting-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Shift API from ECI Solutions — 2 operation(s) for shift.
  name: ECI Solutions Shift API
  phrasing_intents:
  - id: getApiV21Shifts
    intent: List shifts from the ERP
    question: Which shifts are recorded in the ERP for a given period?
  - id: getApiV21ShiftsById
    intent: Get one shift by ID
    question: How do I look up a single shift by its unique ID?
  phrasing_ops: 2
  slug: eci-solutions-shift-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Shipment API from ECI Solutions — 3 operation(s) for shipment.
  name: ECI Solutions Shipment API
  phrasing_intents:
  - id: CreateShipment
    intent: Create a shipment and get rate options
    question: How do I get shipping rates for a package I'm about to ship?
  - id: BuyShipmentLabel
    intent: Buy a shipping label for a created shipment
    question: How do I purchase a shipping label for a shipment I already created?
  - id: RefundShipment
    intent: Refund a purchased shipment
    question: Can I refund a shipment I bought within 30 days?
  phrasing_ops: 3
  slug: eci-solutions-shipment-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Shipping Addresses API from ECI Solutions — 2 operation(s) for shipping addresses.
  name: ECI Solutions Shipping Addresses API
  phrasing_intents:
  - id: getApiV1ShippingAddresses
    intent: List shipping addresses
    question: Which shipping addresses are set up for my customers?
  - id: postApiV1ShippingAddresses
    intent: Create a shipping address
    question: How do I add a new shipping address for a customer?
  - id: getApiV1ShippingAddressesByCustomerCodeByLocation
    intent: Get a shipping address
    question: What address is set up for a customer at a specific location?
  - id: patchApiV1ShippingAddressesByCustomerCodeByLocation
    intent: Update a shipping address
    question: How do I change the phone number on an existing shipping address?
  phrasing_ops: 4
  slug: eci-solutions-shipping-addresses-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The System API from ECI Solutions — 4 operation(s) for system.
  name: ECI Solutions System API
  phrasing_intents:
  - id: GetExceptionSystem
    intent: Trigger a 500 error for the Dev banner
    question: How do I trigger the error banner on the Dev environment?
  - id: MeSystem
    intent: Get my own profile
    question: What role and company does the current user have?
  - id: SystemInfo
    intent: Get system information
    question: What system information is available without a bearer token?
  - id: UserInfoSystem
    intent: Get the logged-in user's details
    question: What name, email and role does the authenticated user have?
  phrasing_ops: 4
  slug: eci-solutions-system-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Tax Codes API from ECI Solutions — 2 operation(s) for tax codes.
  name: ECI Solutions Tax Codes API
  phrasing_intents:
  - id: getApiV1TaxCodes
    intent: List tax codes
    question: What tax codes are set up in JobBOSS²?
  - id: getApiV1TaxCodesByTaxCode
    intent: Get a tax code
    question: What tax factor and GL code does a particular tax code use?
  phrasing_ops: 2
  slug: eci-solutions-tax-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The TaxCode API from ECI Solutions — 1 operation(s) for taxcode.
  name: ECI Solutions Tax Code API
  phrasing_intents:
  - id: getApiV21TaxCodes
    intent: List tax codes from the ERP
    question: What tax codes are set up in our ERP?
  phrasing_ops: 1
  slug: eci-solutions-taxcode-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Telemetry API from ECI Solutions — 4 operation(s) for telemetry.
  name: ECI Solutions Telemetry API
  phrasing_intents:
  - id: GetAuditLogTelemetry
    intent: List changes made to a company
    question: Who changed what in my company and when?
  - id: GetApiRequestsTelemetry
    intent: List API requests indexed from integrations
    question: Which API requests from a given integration failed or took a long time?
  - id: GetCustomLogReportTelemetry
    intent: Run a custom log query and return results
    question: Can I run a DSL or SQL query against the log telemetry and page through the results?
  - id: ApiLogsTelemetry
    intent: Get API logs for admin troubleshooting
    question: Can I pull API logs for a specific trace ID or integration?
  phrasing_ops: 4
  slug: eci-solutions-telemetry-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Terms API from ECI Solutions — 2 operation(s) for terms.
  name: ECI Solutions Terms API
  phrasing_intents:
  - id: getApiV1Terms
    intent: List payment terms codes
    question: What payment terms codes are set up in JobBOSS²?
  - id: getApiV1TermsByTermsCode
    intent: Get a payment terms code
    question: How do I look up one payment terms code by its code?
  phrasing_ops: 2
  slug: eci-solutions-terms-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Time Ticket Details API from ECI Solutions — 2 operation(s) for time ticket details.
  name: ECI Solutions Time Ticket Details API
  phrasing_intents:
  - id: getApiV1TimeTicketDetails
    intent: List time ticket details
    question: How do I pull time ticket details for a job?
  - id: postApiV1TimeTicketDetails
    intent: Record a time ticket detail
    question: How do I record hours worked on a job for an employee?
  - id: getApiV1TimeTicketDetailsByTimeTicketGUID
    intent: Get one time ticket detail
    question: How do I look up a single time ticket detail by its GUID?
  - id: patchApiV1TimeTicketDetailsByTimeTicketGUID
    intent: Update a time ticket detail
    question: How do I change the start or end time on a time ticket detail?
  phrasing_ops: 4
  slug: eci-solutions-time-ticket-details-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Time Tickets API from ECI Solutions — 2 operation(s) for time tickets.
  name: ECI Solutions Time Tickets API
  phrasing_intents:
  - id: getApiV1TimeTickets
    intent: List time tickets
    question: How do I pull time tickets for a date range?
  - id: postApiV1TimeTickets
    intent: Create a time ticket
    question: How do I record a technician's hours on a job?
  - id: getApiV1TimeTicketsByTicketDateEmployeesByEmployeeCode
    intent: Get a time ticket
    question: How do I look up one time ticket by date and employee?
  - id: patchApiV1TimeTicketsByTicketDateEmployeesByEmployeeCode
    intent: Update a time ticket
    question: How do I correct hours on a time ticket?
  phrasing_ops: 4
  slug: eci-solutions-time-tickets-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The TimecardLine API from ECI Solutions — 2 operation(s) for timecardline.
  name: ECI Solutions Timecard Line API
  phrasing_intents:
  - id: postApiV21TimecardLines
    intent: Record a timecard line
    question: How do I record labor hours worked on a job operation?
  - id: getApiV21TimecardLines
    intent: List timecard lines
    question: How do I pull timecard lines from the ERP for a job?
  - id: getApiV21TimecardLinesById
    intent: Get a timecard line
    question: What hours and scrap quantity are on a specific timecard line?
  - id: patchApiV21TimecardLinesById
    intent: Update a timecard line
    question: How do I correct the scrap quantity on a timecard line?
  phrasing_ops: 4
  slug: eci-solutions-timecardline-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The TimeZone API from ECI Solutions — 1 operation(s) for timezone.
  name: ECI Solutions Time Zone API
  phrasing_intents:
  - id: getApiV21Timezones
    intent: List time zones from the ERP
    question: Which time zones are available in the ERP?
  phrasing_ops: 1
  slug: eci-solutions-timezone-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Tooling Maintenance API from ECI Solutions — 1 operation(s) for tooling maintenance.
  name: ECI Solutions Tooling Maintenance API
  phrasing_intents:
  - id: getApiV1ToolingMaintenance
    intent: List tooling maintenance records
    question: Which tools have been maintained and by whom?
  phrasing_ops: 1
  slug: eci-solutions-tooling-maintenance-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Uom API from ECI Solutions — 2 operation(s) for uom.
  name: ECI Solutions Uom API
  phrasing_intents:
  - id: GetUnitsOfMeasure
    intent: List units of measure
    question: What units of measure does the shipping service support?
  - id: ConvertValue
    intent: Convert a value between units
    question: How do I convert a weight from pounds to kilograms?
  phrasing_ops: 2
  slug: eci-solutions-uom-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The User API from ECI Solutions — 8 operation(s) for user.
  name: ECI Solutions User API
  phrasing_intents:
  - id: RegisterUser
    intent: Create a user from the UI
    question: How do I create a new user through the user management UI?
  - id: GetLoginProviderUser
    intent: Look up a user's login provider
    question: Which login provider is a given user signed in with?
  - id: GetUserById
    intent: Get a user's details by ID
    question: What role and company does a user with a given ID have?
  - id: AdminUpdateUser
    intent: Activate, deactivate or change a user's products
    question: How do I deactivate a user or change which products they have access to?
  - id: DeleteUser
    intent: Delete a user
    question: How do I remove a user from the database and identity store?
  - id: MeUser
    intent: Get the logged-in user's details
    question: Who am I logged in as, and what role do I have?
  - id: patchApiUserMe
    intent: Update my own name
    question: How do I change my first or last name?
  - id: GetSsoProvidersUser
    intent: List SSO providers available to admins
    question: Which single sign-on providers can admin users choose from?
  phrasing_ops: 11
  slug: eci-solutions-user-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The User Labels API from ECI Solutions — 1 operation(s) for user labels.
  name: ECI Solutions User Labels API
  phrasing_intents:
  - id: getApiV1UserLabels
    intent: List user-defined labels
    question: What user labels are defined in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-user-labels-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The User Transactions API from ECI Solutions — 1 operation(s) for user transactions.
  name: ECI Solutions User Transactions API
  phrasing_intents:
  - id: getApiV1UserTransactions
    intent: List user transaction records
    question: What transactions has a user made in JobBOSS²?
  phrasing_ops: 1
  slug: eci-solutions-user-transactions-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The ValidValues API from ECI Solutions — 10 operation(s) for validvalues.
  name: ECI Solutions Valid Values API
  phrasing_intents:
  - id: getApiV21ValidValuesOrganizationTypes
    intent: List organization type codes
    question: Which organization types can I use for a new customer?
  - id: getApiV21ValidValuesLocationTypes
    intent: List location type codes
    question: What location types can I assign to a warehouse?
  - id: getApiV21ValidValuesOperationTypes
    intent: List operation type codes
    question: Which operation types can I use for a new operation?
  - id: getApiV2ValidValuesApInvoiceTypes
    intent: List AP invoice type codes
    question: What AP invoice types can I set on a purchase invoice?
  - id: getApiV2ValidValuesArInvoiceTypes
    intent: List AR invoice type codes
    question: Which AR invoice types can I use for a customer invoice?
  - id: getApiV2ValidValuesDeliveryTypes
    intent: List delivery type codes
    question: What delivery types can I assign to a shipment?
  - id: getApiV2ValidValuesProjectStatuses
    intent: List project status codes
    question: Which statuses can a project have?
  - id: getApiV2ValidValuesQuoteStatuses
    intent: List quote status codes
    question: What statuses can a quote be in?
  phrasing_ops: 10
  slug: eci-solutions-validvalues-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Vendor API from ECI Solutions — 5 operation(s) for vendor.
  name: ECI Solutions Vendor API
  phrasing_intents:
  - id: GetVendors
    intent: List vendors
    question: Which vendors have I added to APAR Commerce?
  - id: CreateVendor
    intent: Add a vendor
    question: How do I add a new vendor with a contact email and address?
  - id: GetVendorById
    intent: Get a vendor
    question: What details are stored for one vendor?
  - id: UpdateVendor
    intent: Update a vendor
    question: Can I change a vendor's address or email?
  - id: DeleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor I no longer work with?
  - id: CreateVendorInvoice
    intent: Create a vendor invoice
    question: How do I invoice a vendor for goods or services?
  - id: GetVendorInvoiceById
    intent: Get a vendor invoice
    question: What is the balance on a vendor invoice?
  - id: UpdateVendorInvoice
    intent: Update a vendor invoice
    question: Can I change the amount or due date of an existing vendor invoice?
  phrasing_ops: 10
  slug: eci-solutions-vendor-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Vendor Return API from ECI Solutions — 1 operation(s) for vendor return.
  name: ECI Solutions Vendor Return API
  phrasing_intents:
  - id: getApiV1VendorReturns
    intent: List vendor returns
    question: Which vendor returns have been received and inspected?
  phrasing_ops: 1
  slug: eci-solutions-vendor-return-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Vendor Return Line Items API from ECI Solutions — 1 operation(s) for vendor return line items.
  name: ECI Solutions Vendor Return Line Items API
  phrasing_intents:
  - id: getApiV1VendorReturnsLineItems
    intent: List vendor return line items
    question: Which parts did a vendor return on a purchase order?
  phrasing_ops: 1
  slug: eci-solutions-vendor-return-line-items-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Vendor Return Release API from ECI Solutions — 1 operation(s) for vendor return release.
  name: ECI Solutions Vendor Return Release API
  phrasing_intents:
  - id: getApiV1VendorReturnsReleases
    intent: List vendor return release records
    question: Which vendor return releases have been processed for a purchase order?
  phrasing_ops: 1
  slug: eci-solutions-vendor-return-release-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The VendorPayment API from ECI Solutions — 3 operation(s) for vendorpayment.
  name: ECI Solutions Vendor Payment API
  phrasing_intents:
  - id: GetPaymentMethods
    intent: List payment methods and lead times
    question: Which payment methods are available and how long do they take?
  - id: GetPayments
    intent: List vendor payments
    question: Which vendor payments have been made?
  - id: GetPaymentById
    intent: Get a vendor payment
    question: How do I look up one vendor payment by its id?
  - id: DeleteVendorPayment
    intent: Delete a vendor payment
    question: How do I delete a vendor payment?
  phrasing_ops: 4
  slug: eci-solutions-vendorpayment-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Vendors API from ECI Solutions — 2 operation(s) for vendors.
  name: ECI Solutions Vendors API
  phrasing_intents:
  - id: getApiV1Vendors
    intent: List vendors
    question: Which vendors are set up in JobBOSS²?
  - id: postApiV1Vendors
    intent: Create a vendor
    question: How do I add a new vendor to JobBOSS²?
  - id: getApiV1VendorsByVendorCode
    intent: Get a vendor by code
    question: What are the details of one vendor?
  - id: patchApiV1VendorsByVendorCode
    intent: Update a vendor
    question: How do I change a vendor's shipping address?
  phrasing_ops: 4
  slug: eci-solutions-vendors-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The View API from ECI Solutions — 139 operation(s) for view.
  name: ECI Solutions View API
  slug: eci-solutions-view-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Work Center Maintenance API from ECI Solutions — 1 operation(s) for work center maintenance.
  name: ECI Solutions Work Center Maintenance API
  phrasing_intents:
  - id: getApiV1WorkCenterMaintenance
    intent: List work center maintenance records
    question: How do I see the maintenance records for work centers?
  phrasing_ops: 1
  slug: eci-solutions-work-center-maintenance-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Work Centers API from ECI Solutions — 2 operation(s) for work centers.
  name: ECI Solutions Work Centers API
  phrasing_intents:
  - id: getApiV1WorkCenters
    intent: List work centers
    question: Which work centers exist in JobBOSS²?
  - id: postApiV1WorkCenters
    intent: Create a work center
    question: How do I add a new work center for a department?
  - id: getApiV1WorkCentersByWorkCenter
    intent: Get a work center by code
    question: What are the details of one work center?
  - id: patchApiV1WorkCentersByWorkCenter
    intent: Update a work center
    question: How do I change the labor rate of an existing work center?
  phrasing_ops: 4
  slug: eci-solutions-work-centers-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The WorkCenter API from ECI Solutions — 2 operation(s) for workcenter.
  name: ECI Solutions Work Center API
  phrasing_intents:
  - id: postApiV21WorkCenters
    intent: Create a work center
    question: How do I add a new work center to the ERP?
  - id: getApiV21WorkCenters
    intent: List work centers
    question: Which work centers exist in our ERP system?
  - id: getApiV21WorkCentersById
    intent: Get a work center
    question: What overhead and quote rates does a specific work center have?
  phrasing_ops: 3
  slug: eci-solutions-workcenter-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The WorkCenterRateBreak API from ECI Solutions — 1 operation(s) for workcenterratebreak.
  name: ECI Solutions Work Center Rate Break API
  phrasing_intents:
  - id: getApiV21WorkCenterRateBreaks
    intent: List work center rate breaks
    question: What setup and production rates apply to a work center?
  phrasing_ops: 1
  slug: eci-solutions-workcenterratebreak-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The API User API from ECI Solutions — 15 operation(s) for api user.
  name: ECI Solutions API User API
  phrasing_intents:
  - id: RegisterApiUser
    intent: Register an API user via Global Admin
    question: How does a company manager add API users for integrations?
  - id: UpdateConnectionProperties
    intent: Update an API user's connection settings
    question: How do I change the master key values on an API user's connection?
  - id: GetApiUserDetailsById
    intent: Get an API user's details
    question: What are the details of a specific API user?
  - id: UpdateApiUser
    intent: Update an API user's name or settings
    question: How do I change an API user's first or last name?
  - id: UserStatusApiUser
    intent: Activate or deactivate an API user
    question: How do I deactivate an API user?
  - id: DeleteApiUser
    intent: Delete an API user
    question: How do I delete an API user?
  - id: UpdateApiUserLastActivity
    intent: Record an API user's last activity
    question: How do I record that an API user last used the system?
  - id: ConfirmApiUser
    intent: Confirm a pending API user
    question: How do I confirm a pending API user who never got the verification email?
  phrasing_ops: 21
  slug: eci-solutions-api-user-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Auth API API from ECI Solutions — 3 operation(s) for auth api.
  name: ECI Solutions Auth API
  phrasing_intents:
  - id: CreateDevice
    intent: Register and activate a device
    question: How does a device register and get activated?
  - id: TryActivateDevice
    intent: Activate an authorized device
    question: How does a device poll for activation?
  - id: GetApiUserToken
    intent: Get an API user token
    question: How do I get an access token for an API user?
  phrasing_ops: 3
  slug: eci-solutions-auth-api-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Currency Codes API from ECI Solutions — 1 operation(s) for currency codes.
  name: ECI Solutions Currency Codes API
  phrasing_intents:
  - id: getApiV1CurrencyCodes
    intent: List currency codes
    question: What exchange rates and symbols are set up for each currency code?
  phrasing_ops: 1
  slug: eci-solutions-currency-codes-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Job Operation API from ECI Solutions — 2 operation(s) for job operation.
  name: ECI Solutions Job Operation API
  phrasing_intents:
  - id: getApiV21JobOperations
    intent: List job operations across ERPs
    question: Which operations are set up on a work center across M1, JobBOSS², Macola and Deacom?
  - id: getApiV21JobOperationsById
    intent: Get one job operation by ID
    question: How do I look up a single job operation by its unique ID?
  - id: patchApiV21JobOperationsById
    intent: Update a job operation
    question: How do I reschedule a job operation to a new start and end date?
  phrasing_ops: 3
  slug: eci-solutions-job-operation-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Payment Term API from ECI Solutions — 1 operation(s) for payment term.
  name: ECI Solutions Payment Term API
  phrasing_intents:
  - id: getApiV21PaymentTerms
    intent: List payment terms
    question: What payment terms are set up in the ERP?
  phrasing_ops: 1
  slug: eci-solutions-payment-term-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Purchase Order API from ECI Solutions — 2 operation(s) for purchase order.
  name: ECI Solutions Purchase Order API
  phrasing_intents:
  - id: getApiV21PurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been placed in the ERP?
  - id: getApiV21PurchaseOrdersById
    intent: Get a purchase order
    question: How do I look up one purchase order by its ID?
  phrasing_ops: 2
  slug: eci-solutions-purchase-order-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Sales Order API from ECI Solutions — 2 operation(s) for sales order.
  name: ECI Solutions Sales Order API
  phrasing_intents:
  - id: postApiV21SalesOrders
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  - id: getApiV21SalesOrders
    intent: List sales orders
    question: Which sales orders were shipped last month?
  - id: getApiV21SalesOrdersById
    intent: Get a sales order
    question: What are the details of one sales order?
  phrasing_ops: 3
  slug: eci-solutions-sales-order-api
- baseURL: https://api-erp.integrations.ecimanufacturing.com
  baseurl_source: declared
  description: The Time Card API from ECI Solutions — 4 operation(s) for time card.
  name: ECI Solutions Time Card API
  phrasing_intents:
  - id: postApiV21Timecards
    intent: Create a timecard
    question: How do I record a new timecard for an employee?
  - id: getApiV21Timecards
    intent: List timecards across all ERPs
    question: How do I pull timecards from every supported ERP in one call?
  - id: getApiV21TimecardsById
    intent: Get a timecard by unique ID
    question: How do I fetch one timecard when I know its unique ID?
  - id: postApiV21TimecardsClockIn
    intent: Clock an employee in
    question: How do I clock an employee into their shift?
  - id: postApiV21TimecardsClockOut
    intent: Clock an employee out of a shift
    question: How do I clock an employee out of their shift?
  phrasing_ops: 5
  slug: eci-solutions-time-card-api
artifact_total: 208
asyncapis:
- description: ''
  name: Eci Solutions Lasso Registrant Webhooks
  slug: eci-solutions-lasso-registrant-webhooks
common:
- group: other
  href: https://artifacts.apis.io/eci-solutions/capabilities/eci-solutions-capability-edges.yml
  title: ECI Solutions Business Capability Map
  type: CapabilityMap
  url: capabilities/eci-solutions-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/eci-solutions/overlays/eci-solutions-erp-v2-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eci-solutions-erp-v2-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eci-solutions/overlays/eci-solutions-jobboss2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eci-solutions-jobboss2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eci-solutions/overlays/eci-solutions-m1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eci-solutions-m1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/eci-solutions/overlays/eci-solutions-lasso-crm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eci-solutions-lasso-crm-overlay.yaml
- group: build
  href: https://artifacts.apis.io/eci-solutions/packages/eci-solutions-packages.yml
  title: ''
  type: Packages
  url: packages/eci-solutions-packages.yml
- group: agent
  href: https://artifacts.apis.io/eci-solutions/well-known/eci-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eci-solutions-well-known.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/well-known/eci-solutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eci-solutions-security.txt
- group: agent
  href: https://artifacts.apis.io/eci-solutions/llms/eci-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eci-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/eci-solutions/mcp/eci-solutions-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eci-solutions-mcp.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/conformance/eci-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eci-solutions-conformance.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/security/eci-solutions-trust-center.yml
  title: ''
  type: Compliance
  url: security/eci-solutions-trust-center.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/errors/eci-solutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eci-solutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/lifecycle/eci-solutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eci-solutions-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/authentication/eci-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eci-solutions-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/scopes/eci-solutions-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eci-solutions-scopes.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/conventions/eci-solutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eci-solutions-conventions.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/conventions/eci-solutions-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eci-solutions-conventions.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/data-model/eci-solutions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eci-solutions-data-model.yml
- group: operate
  href: https://artifacts.apis.io/eci-solutions/changelog/eci-solutions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eci-solutions-changelog.yml
- group: design
  href: https://artifacts.apis.io/eci-solutions/asyncapi/eci-solutions-lasso-registrant-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eci-solutions-lasso-registrant-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/eci-solutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eci-solutions/plans/eci-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eci-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eci-solutions/rate-limits/eci-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eci-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eci-solutions/finops/eci-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/eci-solutions-finops.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/security/eci-solutions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eci-solutions-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/security/eci-solutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eci-solutions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/security/eci-solutions-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eci-solutions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eci-solutions/security/eci-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eci-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecisolutions.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://integrations.ecimanufacturing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://integrations.ecimanufacturing.com/
- group: docs
  title: ''
  type: APIReference
  url: https://integrations.ecimanufacturing.com/api.html?family=erp
- group: start
  title: ''
  type: GettingStarted
  url: https://integrations.ecimanufacturing.com/authenticate.html
- group: other
  title: ''
  type: Products
  url: https://www.ecisolutions.com/products/
- group: other
  title: ''
  type: Industries
  url: https://www.ecisolutions.com/industries/
- group: operate
  title: ''
  type: Support
  url: https://www.ecisolutions.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://www.ecisolutions.com/lets-talk/
- group: company
  title: ''
  type: Blog
  url: https://www.ecisolutions.com/company/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecisolutions.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecisolutions.com/legal/privacy-policy/
- group: auth
  title: ''
  type: Trust
  url: https://trust.ecisolutions.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eci-software--solutions
- group: other
  href: https://artifacts.apis.io/eci-solutions/compliance/eci-solutions-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eci-solutions-compliance.yml
created: '2025-03-01'
description: 'ECI Software Solutions (ECI Solutions) is a global provider of industry-specific cloud business management software for small and medium-sized manufacturers, building-supply and industrial distributors, residential construction and trade contractors, field service organizations, and office technology / managed print dealers. Its portfolio spans ERP (JobBOSS², M1, Deacom, Macola, ProfitKey, Ridder iQ, Bemet, Spruce, DDMSPLUS, RockSolid MAX, e-automate, Khameleon), e-commerce (EvolutionX, Spruce eCommerce), CRM (Lasso, Sales Simplicity), payments (NET1), analytics (Cognytics, Lojic, Acsellerate) and MES/APS. ECI publishes a real, anonymously readable API program: the ECI Manufacturing Integration Engine at integrations.ecimanufacturing.com serves seventeen OpenAPI 3.0.1 contracts covering a product-agnostic ERP API plus JobBOSS², M1, authentication, integration management, payments, financial, e-commerce, e-invoicing, shipping, currency, AP/AR commerce, Office 365 and notification
  services, and Lasso CRM publishes its own OpenAPI 3.0.2 contract at platform.lassocrm.com. API activation itself is gated behind an ECI account manager.'
finops:
- has_sources: true
  method: derived
  name: ECI Solutions Finops
  primary_unit: ''
  service_category: ''
  slug: eci-solutions-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eci-solutions.png
layout: provider
modified: '2026-09-06'
name: ECI Solutions
nav: Providers
network: true
overview: 'ECI Solutions publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 194 APIs, including Account API, Account Vault API, Activation Code API, and 191 more. Tagged areas include Accounting, Building Supply, Business Management, CRM, and Construction.


  The ECI Solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ECI Solutions'' developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 37 more developer resources.'
plans:
- name: ECI Solutions Plans Pricing
  plan_count: 0
  slug: eci-solutions-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: ECI Solutions Rate Limits
  slug: eci-solutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ECI Solutions API Rules
  rule_count: 62
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 19
  slug: eci-solutions-rules
scopes:
- name: ECI Solutions Scopes
  scope_count: 1
  slug: eci-solutions-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 19.5
      score: 36.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 45.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.32
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 56.8
    developer_ergonomics: 39.0
    discoverability: 78.6
    operational_transparency: 59.5
  previous_composite: 53.3
  provenance:
    conformance: derived
    contracts:
      callable: 87.6
      derived: 0
      marker_coverage: 8.2
      total: 194
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/eci-solutions/eci-solutions-2026-06-20T180423.png
security:
- kind: authentication
  name: ECI Solutions Authentication
  slug: eci-solutions-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: ECI Solutions Domain Security
  slug: eci-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ECI Solutions Vulnerability Disclosure
  slug: eci-solutions-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: ECI Solutions Trust Center
  slug: eci-solutions-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 4
skills:
- name: eci-solutions-erp-incremental-sync
  slug: eci-solutions-erp-incremental-sync
  url: https://artifacts.apis.io/eci-solutions/skills/eci-solutions-erp-incremental-sync.md
- name: eci-solutions-erp-shopfloor-time
  slug: eci-solutions-erp-shopfloor-time
  url: https://artifacts.apis.io/eci-solutions/skills/eci-solutions-erp-shopfloor-time.md
- name: eci-solutions-jobboss2-quote-to-order
  slug: eci-solutions-jobboss2-quote-to-order
  url: https://artifacts.apis.io/eci-solutions/skills/eci-solutions-jobboss2-quote-to-order.md
- name: eci-solutions-lasso-lead-intake
  slug: eci-solutions-lasso-lead-intake
  url: https://artifacts.apis.io/eci-solutions/skills/eci-solutions-lasso-lead-intake.md
slug: eci-solutions
tags:
- Accounting
- Building Supply
- Business Management
- CRM
- Construction
- Distribution
- E-Commerce
- ERP
- Field Service Management
- Inventory
- Manufacturing
- Payments
- Retail
- Shipping
website: https://www.ecisolutions.com/
---
