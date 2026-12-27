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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 509
  human_in_the_loop: 13
  name: Employment Hero Agentic Access
  operation_count: 1054
  slug: employment-hero-agentic-access
  summary_line: 1054 operations · 509 acting · 13 human-in-the-loop
api_count: 6
apis:
- description: Versioned REST API (v1) for accessing Employment Hero HR, payroll, and employee data including organisations, employees, teams, leave, pay runs, and onboarding. Apps register through the Developer Por
  name: Employment Hero REST API
  slug: rest-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Bank Accounts API from Employment Hero — 1 operation(s) for bank accounts.
  name: Employment Hero Bank Accounts API
  phrasing_intents:
  - id: getEmployeeBankAccounts
    intent: Get an employee's bank accounts
    question: What bank accounts are on file for an employee?
  phrasing_ops: 1
  slug: employment-hero-bank-accounts-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Certifications API from Employment Hero — 5 operation(s) for certifications.
  name: Employment Hero Certifications API
  phrasing_intents:
  - id: listCertifications
    intent: List an organisation's certifications
    question: Which employee certifications are on file for our organisation?
  - id: createCertification
    intent: Add a certification to an employee
    question: How do I record a new qualification for an employee?
  - id: getCertification
    intent: Get one certification
    question: What details are stored on a specific employee certification?
  - id: updateCertification
    intent: Update a certification
    question: Can I change the details of an existing employee certification?
  - id: deleteCertification
    intent: Delete a certification
    question: How do I remove a certification from an employee's record?
  - id: certificationPollingStatus
    intent: Check async certification polling status
    question: Is the background job checking our certifications still running?
  - id: certificationArchiveStatus
    intent: Archive or unarchive a certification
    question: Can I archive an old employee certification?
  - id: uploadCertificationFile
    intent: Upload a file for a certification
    question: How do I attach a certificate document to a certification?
  phrasing_ops: 8
  slug: employment-hero-certifications-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Cost Centres API from Employment Hero — 1 operation(s) for cost centres.
  name: Employment Hero Cost Centres API
  phrasing_intents:
  - id: listCostCentres
    intent: List cost centres
    question: What cost centres exist in my organisation?
  phrasing_ops: 1
  slug: employment-hero-cost-centres-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Employment Hero — 1 operation(s) for custom fields.
  name: Employment Hero Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields are set up for my organisation?
  phrasing_ops: 1
  slug: employment-hero-custom-fields-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Departments API from Employment Hero — 2 operation(s) for departments.
  name: Employment Hero Departments API
  phrasing_intents:
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to my organisation?
  - id: updateDepartment
    intent: Update a department
    question: How do I rename or change an existing department?
  phrasing_ops: 2
  slug: employment-hero-departments-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Documents API from Employment Hero — 1 operation(s) for documents.
  name: Employment Hero Documents API
  phrasing_intents:
  - id: listEmployeeDocuments
    intent: List an employee's documents
    question: What documents are on file for an employee?
  - id: uploadEmployeeDocument
    intent: Upload a document for an employee
    question: How do I upload a signed contract to an employee's file?
  phrasing_ops: 2
  slug: employment-hero-documents-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Emergency Contacts API from Employment Hero — 1 operation(s) for emergency contacts.
  name: Employment Hero Emergency Contacts API
  phrasing_intents:
  - id: listEmergencyContacts
    intent: List an employee's emergency contacts
    question: Who are the emergency contacts on file for an employee?
  phrasing_ops: 1
  slug: employment-hero-emergency-contacts-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Employees API from Employment Hero — 3 operation(s) for employees.
  name: Employment Hero Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees in an organisation
    question: Which employees are on my organisation's payroll?
  - id: getEmployee
    intent: Get an employee
    question: What are the details of one employee?
  - id: quickAddEmployee
    intent: Add an employee quickly
    question: Can I add a new employee without filling out the full form?
  phrasing_ops: 3
  slug: employment-hero-employees-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Forms API from Employment Hero — 4 operation(s) for forms.
  name: Employment Hero Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms in an organisation
    question: Which forms are available for my organisation?
  - id: getForm
    intent: Get a form
    question: What questions does a specific form ask?
  - id: listFormResponses
    intent: List responses to a form
    question: Who has filled in a particular form?
  - id: getFormResponse
    intent: Get one form response
    question: How did a specific person answer a form?
  phrasing_ops: 4
  slug: employment-hero-forms-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Job Histories API from Employment Hero — 1 operation(s) for job histories.
  name: Employment Hero Job Histories API
  phrasing_intents:
  - id: getJobHistories
    intent: Get a contractor's job history
    question: What job history does a contractor have?
  phrasing_ops: 1
  slug: employment-hero-job-histories-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: ABA Settings
  name: Employment Hero Aba Settings API
  phrasing_intents:
  - id: AuAba_GetAbaDetails
    intent: List a business's ABA bank settings
    question: What BSB and account number is a business set up for direct debit payments?
  - id: AuAba_Post
    intent: Set up a business's ABA bank settings
    question: How do I add a BSB and account number so a business can pay contractors by direct debit?
  - id: AuAba_Get_2
    intent: Get one ABA settings record
    question: What account name and BSB are stored on a specific ABA settings record?
  - id: AuAba_Put_3
    intent: Update a business's ABA bank settings
    question: How do I change the lodgement reference on a business's ABA settings?
  - id: AuAba_Delete_4
    intent: Delete an ABA settings record
    question: How do I remove a business's ABA settings record?
  phrasing_ops: 5
  slug: employment-hero-abasettings-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Authentication
  name: Employment Hero Authentication API
  phrasing_intents:
  - id: SingleSignOn_RequestSsoUrl
    intent: Get a KeyPay SSO link for an employee
    question: How do I send an employee a link to sign in to KeyPay?
  - id: SingleSignOn_RequestSsoUrl_2
    intent: Get a KeyPay SSO link for a business
    question: Can I get a KeyPay SSO link for a whole business rather than one employee?
  - id: SingleSignOn_RequestSsoUrl_3
    intent: Get a KeyPay SSO link without a business
    question: Is there a business-agnostic way to get a KeyPay SSO link?
  - id: Token_Post
    intent: Get an OAuth2 access token
    question: How do I exchange a code for an access token?
  - id: Token_Revoke
    intent: Revoke an OAuth2 access token
    question: How do I invalidate a user's OAuth2 token?
  phrasing_ops: 5
  slug: employment-hero-authentication-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Award
  name: Employment Hero Award API
  phrasing_intents:
  - id: AuAward_GetAwards
    intent: List awards available to a business
    question: Which awards are available to my business?
  - id: AuAward_GetInstalledAwards
    intent: List awards installed on a business
    question: Which awards are currently installed on my business?
  - id: AuAward_InstallAward
    intent: Install an award on a business
    question: How do I install an award package on a business?
  phrasing_ops: 3
  slug: employment-hero-award-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Benefit Categories
  name: Employment Hero Benefit Category API
  phrasing_intents:
  - id: UkBenefitCategory_List
    intent: List benefit categories
    question: What benefit categories are set up for a business?
  - id: UkBenefitCategory_Create
    intent: Create a benefit category
    question: How do I add a new benefit category for a tax year?
  - id: UkBenefitCategory_Update
    intent: Update a benefit category
    question: Can I change the amount foregone on an existing benefit category?
  - id: UkBenefitCategory_CreateMultiple
    intent: Create several benefit categories at once
    question: Can I bulk-create benefit categories for a tax year?
  - id: UkBenefitCategory_ProcessingOptions
    intent: List P11D and payrolling benefit settings
    question: Are P11D or payrolling benefits active for my business in the current tax year?
  - id: UkBenefitCategory_ProcessingOptions_2
    intent: Set P11D and payrolling benefit settings
    question: How do I turn on payrolling benefits for a business?
  - id: UkBenefitCategory_GetRegisteredFromTaxYearOptions
    intent: List tax years a business could register from
    question: Which tax years can a business choose as its registration year?
  - id: UkBenefitCategory_Get
    intent: Get a benefit category
    question: What are the details of one benefit category?
  phrasing_ops: 10
  slug: employment-hero-benefitcategory-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Brand
  name: Employment Hero Brand API
  phrasing_intents:
  - id: Brand_GetWhiteLabels
    intent: List brand labels I can access
    question: Which white-label brands do I have access to?
  - id: BusinessTemplates_GetBusinessTemplates
    intent: List business templates for a brand
    question: What business templates are available for a brand?
  - id: CancelBusiness_Cancel
    intent: Cancel a business and delete its pay runs
    question: How do I delete a business and all its pay runs?
  - id: AuBrandActiveEmployeeReport_Get
    intent: Report active employees across a brand
    question: How many active employees does a brand have?
  - id: BrandReport_Get
    intent: Report signups across a brand
    question: How many new signups has a brand had?
  - id: Brand_Get
    intent: Get a brand label by ID
    question: What are the details of a brand label?
  phrasing_ops: 6
  slug: employment-hero-brand-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Business
  name: Employment Hero Business API
  phrasing_intents:
  - id: AuBusiness_GetBusinesses
    intent: List the businesses I own
    question: Which businesses are linked to my user account?
  - id: AuBusiness_Post
    intent: Create a new business
    question: How do I create a new business for payroll?
  - id: MyBusiness_Put_2
    intent: Update my business's details
    question: How do I change my business's contact email or phone number?
  - id: AuBusiness_GetBusinessByExternalId
    intent: Look up a business by its external ID
    question: How do I find a business using the external ID I was given?
  - id: AuBusiness_GetBusiness
    intent: Get a business's details
    question: What are the details of a specific business?
  - id: AuBusiness_Put_2
    intent: Update a business's details
    question: How do I change the address or suburb of an existing business?
  - id: BusinessAccess_GetAll
    intent: List users with access to a business
    question: Who has access to a particular business?
  - id: BusinessAccess_Post
    intent: Assign business access to a user
    question: How do I give a new user access to a business?
  phrasing_ops: 74
  slug: employment-hero-business-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Contractor
  name: Employment Hero Contractor API
  phrasing_intents:
  - id: AuContractor_List
    intent: List active contractors
    question: Which contractors are active for my business?
  - id: AuContractor_Post
    intent: Create or update a contractor
    question: How do I add a new contractor to a business?
  - id: AuContractor_GetById
    intent: Get a contractor
    question: What are the details of one contractor?
  - id: AuContractor_PutEmployee
    intent: Update a contractor
    question: How do I change a contractor's pay rate?
  - id: AuContractor_Deactivate
    intent: Deactivate a contractor
    question: How do I stop paying a contractor?
  phrasing_ops: 5
  slug: employment-hero-contractor-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Deduction Categories
  name: Employment Hero Deduction Categories API
  phrasing_intents:
  - id: AuDeductionCategory_GetDeductionCategories
    intent: List deduction categories for a business
    question: What deduction categories are set up for a business?
  - id: AuDeductionCategory_Post
    intent: Create a deduction category
    question: How do I add a new deduction category to a business?
  - id: AuDeductionCategory_Get_2
    intent: Get a deduction category
    question: What are the details of one deduction category?
  - id: AuDeductionCategory_Put_3
    intent: Update a deduction category
    question: How do I rename an existing deduction category?
  - id: AuDeductionCategory_Delete_4
    intent: Delete a deduction category
    question: How do I remove a deduction category?
  - id: UkDeductionCategory_GetPagedDeductionCategories
    intent: List UK deduction categories page by page
    question: What deduction categories does a UK business have, one page at a time?
  - id: ImportDeductionCategory_Post
    intent: Import deduction categories from external data
    question: How do I import deduction categories from an external payroll system?
  phrasing_ops: 7
  slug: employment-hero-deductioncategories-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee
  name: Employment Hero Employee API
  slug: employment-hero-employee-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Access
  name: Employment Hero Employee Access API
  phrasing_intents:
  - id: EmployeeAccess_GetAll
    intent: List users with access to an employee
    question: Who has access to a particular employee record?
  - id: EmployeeAccess_AddEmployeeAccess
    intent: Grant a user access to an employee
    question: How do I give a new user access to an employee?
  - id: EmployeeAccess_UpdateUserAccess
    intent: Update a user's access to an employee
    question: How do I change the name on an existing employee access record?
  - id: EmployeeAccess_DeleteEmployeeAccess
    intent: Revoke a user's access to an employee
    question: How do I take away someone's access to an employee?
  - id: EmployeeAccess_ListEmployeeAccess
    intent: List employees a user can access
    question: Which employees can a given user email see access to?
  phrasing_ops: 5
  slug: employment-hero-employeeaccess-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Bank Accounts
  name: Employment Hero Employee Bank Account API
  phrasing_intents:
  - id: AuBankAccount_List
    intent: List an employee's bank accounts
    question: Which bank accounts are set up for an employee?
  - id: AuBankAccount_Post
    intent: Add a bank account for an employee
    question: How do I add a bank account for an employee?
  - id: AuBankAccount_Get_2
    intent: Get one employee bank account
    question: What are the details of a specific bank account for an employee?
  - id: AuBankAccount_Put_3
    intent: Update an employee bank account
    question: Can I change the BSB or account number on an employee's bank account?
  - id: AuBankAccount_Delete_4
    intent: Delete an employee bank account
    question: How do I remove a bank account from an employee?
  phrasing_ops: 5
  slug: employment-hero-employeebankaccount-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Benefit Categories
  name: Employment Hero Employee Benefit Category API
  phrasing_intents:
  - id: UkEmployeeBenefitCategory_Get
    intent: List an employee's benefits
    question: Which benefits are assigned to an employee?
  - id: UkEmployeeBenefitCategory_Post_2
    intent: Record an employee's benefit category allocation
    question: How do I record a company car or van benefit for an employee?
  - id: UkEmployeeBenefitCategory_Put_3
    intent: Update an employee benefit
    question: How do I change the amount made good on an employee benefit?
  - id: UkEmployeeBenefitCategory_Get_4
    intent: Get an employee's benefit for one category
    question: What car, van or loan benefit has been assigned to an employee?
  phrasing_ops: 4
  slug: employment-hero-employeebenefitcategory-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Benefits In Kind
  name: Employment Hero Employee Benefits In Kind API
  phrasing_intents:
  - id: SgEmployeeBenefitsInKind_GetAll
    intent: List an employee's benefits in kind
    question: What benefits in kind has an employee received?
  - id: SgEmployeeBenefitsInKind_Post
    intent: Record a benefit in kind
    question: How do I record a company-provided benefit like a car or accommodation?
  - id: SgEmployeeBenefitsInKind_Get_2
    intent: Get an employee's benefits-in-kind entry
    question: What is a specific benefit-in-kind entry for an employee?
  - id: SgEmployeeBenefitsInKind_Put_3
    intent: Update a benefit in kind
    question: Can I change the amount or dates on an existing benefit in kind?
  - id: SgEmployeeBenefitsInKind_Delete_4
    intent: Delete an employee's benefits-in-kind entry
    question: Can I remove a benefit-in-kind entry from an employee?
  phrasing_ops: 5
  slug: employment-hero-employeebenefitsinkind-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Documents
  name: Employment Hero Employee Document API
  phrasing_intents:
  - id: EmployeeDocument_List
    intent: List an employee's documents
    question: What documents are on file for an employee?
  - id: EmployeeDocument_Upload
    intent: Upload a document for an employee
    question: How do I upload a payslip or contract for an employee?
  - id: EmployeeDocument_UpdatePermissions
    intent: Change who can see an employee document
    question: Can I stop an employee from seeing a document they uploaded?
  - id: EmployeeDocument_Get
    intent: Get an employee document
    question: What are the details of a specific employee document?
  - id: EmployeeDocument_Delete_2
    intent: Delete an employee document
    question: How do I delete a document an employee uploaded?
  - id: EmployeeDocument_Content
    intent: Download an employee document
    question: Can I download the file behind an employee document?
  - id: EmployeeDocumentEmployeeExpenseLink_CreateLink
    intent: Attach a document to an expense request
    question: Can I attach an employee document to an expense request?
  - id: EmployeeDocumentEmployeeExpenseLink_Delete
    intent: Detach a document from an expense request
    question: Can I remove a document from an expense request?
  phrasing_ops: 12
  slug: employment-hero-employeedocument-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Earnings Line Split
  name: Employment Hero Employee Earnings Line Split API
  phrasing_intents:
  - id: GenericEarningsLineSplit_Get
    intent: List an employee's earnings line splits
    question: How do I see how much of an employee's earnings goes to each location?
  - id: GenericEarningsLineSplit_Post_2
    intent: Split an employee's earnings by location
    question: How do I allocate an employee's earnings to a specific location?
  - id: GenericEarningsLineSplit_Get_3
    intent: Get one employee earnings line split
    question: What percentage of earnings is allocated to one location for an employee?
  - id: GenericEarningsLineSplit_Put_4
    intent: Update an employee earnings line split
    question: How do I change the percentage an employee's earnings are split to a location?
  - id: GenericEarningsLineSplit_Delete_5
    intent: Delete an employee earnings line split
    question: How do I remove an earnings split for a location?
  phrasing_ops: 5
  slug: employment-hero-employeeearningslinesplit-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Expense Categories
  name: Employment Hero Employee Expense Categories API
  phrasing_intents:
  - id: GenericEmployeeExpenseCategory_GetEmployeeExpenseCategories
    intent: List employee expense categories
    question: What expense categories are set up for employees?
  - id: GenericEmployeeExpenseCategory_Post
    intent: Create an employee expense category
    question: How do I add a new expense category for employees?
  - id: GenericEmployeeExpenseCategory_GetPagedEmployeeExpenseCategories
    intent: List employee expense categories with pagination
    question: Can I page through employee expense categories?
  - id: GenericEmployeeExpenseCategory_TaxCodes
    intent: List tax codes for employee expense categories
    question: Which tax codes can I assign to employee expense categories?
  - id: GenericEmployeeExpenseCategory_Get_2
    intent: Get an employee expense category
    question: How do I look up one employee expense category?
  - id: GenericEmployeeExpenseCategory_Put_3
    intent: Update an employee expense category
    question: How do I change an existing employee expense category?
  - id: GenericEmployeeExpenseCategory_Delete_4
    intent: Delete an employee expense category
    question: How do I remove an employee expense category?
  phrasing_ops: 7
  slug: employment-hero-employeeexpensecategories-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Expense Requests
  name: Employment Hero Employee Expense Request API
  phrasing_intents:
  - id: ExpenseRequest_GetExpenseRequests
    intent: List an employee's expense requests
    question: Which expense requests has an employee submitted?
  - id: ExpenseRequest_Post
    intent: Submit an expense request
    question: How do I submit an employee's expenses for reimbursement?
  - id: ExpenseRequest_Get_2
    intent: Get an expense request
    question: What are the details of one expense request?
  - id: ExpenseRequest_Put_3
    intent: Update an expense request
    question: Can I edit an expense request after it's submitted?
  - id: ExpenseRequest_Delete_4
    intent: Delete an expense request
    question: Can I delete an expense request I submitted by mistake?
  - id: ExpenseRequest_Approve
    intent: Approve an expense request
    question: How do I approve an employee's expense request?
  - id: ExpenseRequest_UploadAttachment
    intent: Upload an attachment to an expense request
    question: How do I attach a receipt to an expense request?
  - id: ExpenseRequest_Decline
    intent: Decline an expense request
    question: How do I turn down an employee's expense request?
  phrasing_ops: 8
  slug: employment-hero-employeeexpenserequest-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Gains Or Profits Employee Share Plan
  name: Employment Hero Employee Gains Or Profits Employee Share Plan API
  phrasing_intents:
  - id: SgGainsOrProfitsEmployeeSharePlan_GetAll
    intent: List an employee's gains or profits share plans
    question: Which gains or profits share plans does an employee have?
  - id: SgGainsOrProfitsEmployeeSharePlan_Post
    intent: Create a gains or profits share plan
    question: How do I set up a gains or profits share plan for an employee?
  - id: SgGainsOrProfitsEmployeeSharePlan_Get_2
    intent: Get one gains or profits share plan
    question: What are the details of a specific gains or profits share plan?
  - id: SgGainsOrProfitsEmployeeSharePlan_Put_3
    intent: Update a gains or profits share plan
    question: Can I change the exercise price on an existing gains or profits share plan?
  - id: SgGainsOrProfitsEmployeeSharePlan_Delete_4
    intent: Delete a gains or profits share plan
    question: How do I remove a gains or profits share plan?
  phrasing_ops: 5
  slug: employment-hero-employeegainsorprofitsemployeeshareplan-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Groups
  name: Employment Hero Employee Groups API
  phrasing_intents:
  - id: AuEmployeeGroup_GetGroups
    intent: List employee groups
    question: What employee groups exist in my Australian payroll?
  - id: AuEmployeeGroup_Post
    intent: Create an employee group
    question: How do I group employees by a filter, like department?
  - id: AuEmployeeGroup_Get_2
    intent: Get an employee group
    question: What filters make up a particular employee group?
  - id: AuEmployeeGroup_Put_3
    intent: Update an employee group
    question: Can I change the filters on an existing employee group?
  - id: AuEmployeeGroup_Delete_4
    intent: Delete an employee group
    question: How do I remove an employee group I no longer use?
  phrasing_ops: 5
  slug: employment-hero-employeegroups-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Income From Overseas Subject To Tax Remission
  name: Employment Hero Employee Income From Overseas Subject To Tax Remission API
  phrasing_intents:
  - id: SgIncomeFromOverseasSubjectToTaxRemission_GetAll
    intent: List overseas income remissions for an employee
    question: Which overseas income remissions have been claimed for a Singapore employee on a foreign posting?
  - id: SgIncomeFromOverseasSubjectToTaxRemission_Post
    intent: Create an overseas income remission
    question: How do I claim remission on income earned by an employee on a foreign posting?
  - id: SgIncomeFromOverseasSubjectToTaxRemission_Get_2
    intent: Get one overseas income remission
    question: What are the details of a specific overseas income remission?
  - id: SgIncomeFromOverseasSubjectToTaxRemission_Put_3
    intent: Update an overseas income remission
    question: Can I change the exempt income on an existing overseas remission?
  - id: SgIncomeFromOverseasSubjectToTaxRemission_Delete_4
    intent: Delete an overseas income remission
    question: How do I remove an overseas income remission I claimed by mistake?
  phrasing_ops: 5
  slug: employment-hero-employeeincomefromoverseassubjecttotaxremission-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Income Tax Borne By Employer
  name: Employment Hero Employee Income Tax Borne By Employer API
  phrasing_intents:
  - id: SgIncomeTaxBorneByEmployer_GetAll
    intent: Get the employer's income tax borne by employer
    question: How much of an employee's income tax did my company pay?
  - id: SgIncomeTaxBorneByEmployer_Post
    intent: Record income tax borne by employer
    question: How do I record the employer's share of an employee's income tax?
  - id: SgIncomeTaxBorneByEmployer_Get_2
    intent: Get an employee's income tax borne by the employer
    question: How much income tax has my company paid on an employee's behalf?
  - id: SgIncomeTaxBorneByEmployer_Put_3
    intent: Update an income tax borne by employer record
    question: Can I change the amount on an existing employer-paid tax record?
  - id: SgIncomeTaxBorneByEmployer_Delete_4
    intent: Delete an employee's income tax borne by the employer
    question: Can I remove an employer-paid income tax deduction for an employee?
  phrasing_ops: 5
  slug: employment-hero-employeeincometaxbornebyemployer-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Iras Lump Sum
  name: Employment Hero Employee Iras Lump Sum API
  phrasing_intents:
  - id: SgEmployeeIrasLumpSum_GetAll
    intent: List an employee's IRAS lump sum
    question: What lump sum has been approved for an employee?
  - id: SgEmployeeIrasLumpSum_Post
    intent: Record an employee's IRAS lump sum
    question: How do I record the lump sum payment an employee received?
  - id: SgEmployeeIrasLumpSum_Get_2
    intent: Get an IRAS lump sum for an employee
    question: What are the details of one lump sum payment made for an employee?
  - id: SgEmployeeIrasLumpSum_Put_3
    intent: Update an employee's lump sum
    question: Can I change the approved date on an existing lump sum?
  - id: SgEmployeeIrasLumpSum_Delete_4
    intent: Delete an employee's lump sum
    question: Can I delete a lump sum I recorded by mistake?
  phrasing_ops: 5
  slug: employment-hero-employeeiraslumpsum-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Leave Allowances
  name: Employment Hero Employee Leave Allowances API
  phrasing_intents:
  - id: AuEmployeeLeaveAllowance_Get
    intent: Get an employee's leave allowances
    question: How much leave does an employee have left?
  - id: AuEmployeeLeaveAllowance_Put_2
    intent: Set an employee's leave allowances
    question: Can I set an employee's leave entitlements?
  phrasing_ops: 2
  slug: employment-hero-employeeleaveallowances-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Onboarding
  name: Employment Hero Employee Onboarding API
  phrasing_intents:
  - id: AuBusinessEmployeeOnboarding_InitiateSelfService
    intent: Start an employee's self-setup onboarding
    question: How do I let a new employee fill in their own onboarding details?
  phrasing_ops: 1
  slug: employment-hero-employeeonboarding-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Pay Rate Schedule
  name: Employment Hero Employee Pay Rate Schedule API
  phrasing_intents:
  - id: EmployeePayRateSchedule_List
    intent: List an employee's pay rate adjustments
    question: What pay rate changes have been scheduled for an employee?
  - id: EmployeePayRateSchedule_Post
    intent: Schedule a new pay rate change
    question: How do I schedule a pay rate increase for an employee?
  - id: EmployeePayRateSchedule_Get_2
    intent: Get a pay rate adjustment schedule
    question: What rate and date does a specific pay rate schedule record hold?
  - id: EmployeePayRateSchedule_Put_3
    intent: Update a pay rate adjustment schedule
    question: Can I change the rate or commencement date of a scheduled pay rate change?
  - id: EmployeePayRateSchedule_Delete_4
    intent: Delete a pay rate adjustment schedule
    question: How do I remove a scheduled pay rate change?
  phrasing_ops: 5
  slug: employment-hero-employeepayrateschedule-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Qualifications
  name: Employment Hero Employee Qualifications API
  phrasing_intents:
  - id: EmployeeQualification_GetQualifications
    intent: Get an employee's qualifications
    question: What qualifications does a particular employee hold?
  - id: EmployeeQualification_Post
    intent: Add or update an employee qualification
    question: How do I record a new qualification for an employee?
  - id: EmployeeQualification_Delete_2
    intent: Remove an employee qualification
    question: How do I remove a qualification from an employee?
  - id: EmployeeQualification_Get_3
    intent: Get one employee qualification
    question: What are the details of a specific employee qualification?
  - id: EmployeeQualificationDocument_Get
    intent: List documents for an employee qualification
    question: Which documents are attached to an employee's qualification?
  - id: EmployeeQualificationDocument_Post_2
    intent: Upload a document to an employee qualification
    question: How do I upload a certificate to an employee's qualification?
  - id: EmployeeQualificationDocument_Get_3
    intent: Get an employee's qualification document
    question: Can I download the supporting document for an employee's qualification?
  - id: EmployeeQualificationDocument_Delete_4
    intent: Delete an employee qualification document
    question: How do I remove a document from an employee's qualification?
  phrasing_ops: 9
  slug: employment-hero-employeequalifications-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Run Inclusions
  name: Employment Hero Employee Recurring Transactions API
  phrasing_intents:
  - id: AuEmployeeRecurringDeductionList_List
    intent: List deductions by external reference ID
    question: How do I find all recurring deductions that share an external reference ID?
  - id: EmployeeRecurringAdditionalEarnings_List
    intent: List an employee's additional earnings
    question: What extra earnings are set up for an employee?
  - id: EmployeeRecurringAdditionalEarnings_Post
    intent: Add an additional earning for an employee
    question: How do I add a one-off extra payment to an employee's pay?
  - id: EmployeeRecurringAdditionalEarnings_Get_2
    intent: Get an additional earning by ID
    question: What are the details of one additional earning?
  - id: EmployeeRecurringAdditionalEarnings_Put_3
    intent: Update an additional earning
    question: Can I change the amount of an existing additional earning?
  - id: EmployeeRecurringAdditionalEarnings_Delete_4
    intent: Delete an additional earning
    question: How do I remove an extra earning from an employee?
  - id: AuEmployeeRecurringDeduction_List
    intent: List an employee's recurring deductions
    question: What recurring deductions, like union fees, are taken from a specific employee?
  - id: AuEmployeeRecurringDeduction_Post
    intent: Add an Australian employee deduction
    question: How do I set up a recurring deduction for an Australian employee?
  phrasing_ops: 52
  slug: employment-hero-employeerecurringtransactions-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Reporting Dimension Earnings Line Split
  name: Employment Hero Employee Reporting Dimension Earnings Line Split API
  phrasing_intents:
  - id: GenericDimensionEarningsLineSplit_Get
    intent: List an employee's earnings line splits
    question: How do I see how an employee's earnings are split across reporting dimensions?
  - id: GenericDimensionEarningsLineSplit_Post_2
    intent: Create an employee's earnings line split
    question: How do I allocate a percentage of an employee's earnings to a reporting dimension?
  - id: GenericDimensionEarningsLineSplit_Put_3
    intent: Update an employee's earnings line split
    question: How do I change the percentage of an employee's earnings allocated to a reporting dimension?
  - id: GenericDimensionEarningsLineSplit_GetById
    intent: Get one employee earnings line split
    question: How do I look up a single earnings line split for an employee?
  - id: GenericDimensionEarningsLineSplit_Delete_4
    intent: Delete an employee earnings line split
    question: How do I remove an earnings line split from an employee?
  phrasing_ops: 5
  slug: employment-hero-employeereportingdimensionearningslinesplit-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Self Managed Super Funds
  name: Employment Hero Employee Self Managed Super Fund API
  phrasing_intents:
  - id: AuEmployeeSelfManagedSuperFund_GetFunds
    intent: List an employee's self managed super funds
    question: Which self managed super funds does an employee have on file?
  - id: AuEmployeeSelfManagedSuperFund_Post
    intent: Add a self managed super fund for an employee
    question: How do I record a self managed super fund for an employee?
  - id: AuEmployeeSelfManagedSuperFund_Get_2
    intent: Get one employee self managed super fund
    question: What are the details of a specific self managed super fund?
  - id: AuEmployeeSelfManagedSuperFund_Put_3
    intent: Update an employee self managed super fund
    question: How do I correct the account details on an existing self managed super fund?
  phrasing_ops: 4
  slug: employment-hero-employeeselfmanagedsuperfund-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Super Funds
  name: Employment Hero Employee Super Fund API
  phrasing_intents:
  - id: AuEmployeeSuperFund_List
    intent: List an employee's super funds
    question: Which super funds are set up for an employee?
  - id: AuEmployeeSuperFund_Post
    intent: Add a super fund for an employee
    question: How do I add a super fund to an employee's record?
  - id: AuEmployeeSuperFund_Put_2
    intent: Update an employee's super fund
    question: Can I change the member number on an existing super fund?
  - id: AuEmployeeSuperFund_Delete_3
    intent: Delete an employee's super fund
    question: How do I remove a super fund from an employee?
  - id: AuEmployeeSuperFund_Get_4
    intent: Get an employee's super fund
    question: Which super fund is an employee assigned to?
  phrasing_ops: 5
  slug: employment-hero-employeesuperfund-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employer Liability Categories
  name: Employment Hero Employer Liability Categories API
  phrasing_intents:
  - id: EmployerLiabilityCategory_GetEmployerLiabilityCategories
    intent: List employer liability categories
    question: What employer liability categories exist for my business?
  - id: EmployerLiabilityCategory_Post
    intent: Create an employer liability category
    question: How do I add a new employer liability category?
  - id: EmployerLiabilityCategory_Get_2
    intent: Get an employer liability category
    question: What are the settings of one employer liability category?
  - id: EmployerLiabilityCategory_Put_3
    intent: Update an employer liability category
    question: How do I rename an employer liability category?
  - id: EmployerLiabilityCategory_Delete_4
    intent: Delete an employer liability category
    question: How do I remove an employer liability category?
  phrasing_ops: 5
  slug: employment-hero-employerliabilitycategories-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employing Entities
  name: Employment Hero Employing Entities API
  phrasing_intents:
  - id: AuEmployingEntity_GetEmployingEntities
    intent: List a business's employing entities
    question: Which ABNs does my business have as employing entities?
  - id: AuEmployingEntity_Post
    intent: Create an employing entity
    question: How do I add a new employing entity to a business?
  - id: AuEmployingEntity_Get_2
    intent: Get an employing entity
    question: What ABN and contact details are on a specific employing entity?
  - id: AuEmployingEntity_Put_3
    intent: Update an employing entity
    question: How do I change the contact email on an existing employing entity?
  - id: AuEmployingEntity_Delete_4
    intent: Delete an employing entity
    question: How do I remove an employing entity from a business?
  phrasing_ops: 5
  slug: employment-hero-employingentities-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employment Agreement
  name: Employment Hero Employment Agreement API
  phrasing_intents:
  - id: EmploymentAgreement_EvaluateEmployee
    intent: Evaluate shift costings for an employee
    question: How much will an employee cost for a set of shifts?
  - id: EmploymentAgreement_EmployeeShiftPeriods
    intent: List shift periods for an employee
    question: What shift periods has an employee worked?
  - id: AuEmploymentAgreement_GetAll
    intent: List employment agreements
    question: Which employment agreements exist for a business?
  - id: AuEmploymentAgreement_Get
    intent: Get an employment agreement
    question: What are the terms of a specific employment agreement?
  - id: AuEmploymentAgreement_Evaluate
    intent: Evaluate shift costings for an agreement
    question: How much would a given employment agreement cost for a set of shifts?
  - id: AuEmploymentAgreement_BulkEvaluate
    intent: Bulk evaluate shift costings for an agreement
    question: How do I estimate shift costs for an employment agreement at once?
  - id: AuEmploymentAgreement_ShiftPeriods
    intent: List shift periods for an agreement
    question: What shift periods apply to an employment agreement?
  phrasing_ops: 7
  slug: employment-hero-employmentagreement-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Employee Self Setup
  name: Employment Hero Ess API
  phrasing_intents:
  - id: EssDeviceToken_Register
    intent: Register an employee's device token
    question: How do I register a mobile device so an employee can receive ESS notifications?
  - id: EssDeviceToken_Unregister
    intent: Unregister an employee's device token
    question: How do I stop an employee's device from receiving ESS push notifications?
  - id: EssSecurity_Employees
    intent: List employees an ESS user can access
    question: Which employees can an ESS user see in the employee self-service portal?
  - id: EssSecurity_ForgottenPassword
    intent: Send an ESS password reset email
    question: How does an employee reset their forgotten ESS password?
  - id: AuEssBankAccount_List
    intent: List an Australian employee's bank accounts
    question: What bank accounts does an Australian employee have on file?
  - id: AuEssBankAccount_Post
    intent: Add a bank account for an Australian employee
    question: How do I add a new bank account for an Australian employee?
  - id: AuEssBankAccount_Get_2
    intent: Get one Australian bank account
    question: How do I look up a single Australian bank account by ID?
  - id: AuEssBankAccount_Delete_3
    intent: Delete an Australian bank account
    question: How do I remove a bank account from an Australian employee?
  phrasing_ops: 127
  slug: employment-hero-ess-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Invoices
  name: Employment Hero Invoices API
  phrasing_intents:
  - id: BrandInvoice_GetBrandInvoices
    intent: List a brand's invoices
    question: Which invoices has a particular brand issued?
  - id: BrandInvoice_GetBrandInvoiceById
    intent: Get one brand invoice
    question: How do I look up a single invoice for a brand?
  - id: BrandInvoice_GetBrandInvoiceExcelById
    intent: Download a brand invoice as Excel
    question: Can I download a brand's invoice as an Excel file?
  - id: BrandInvoice_GetBrandInvoicePdfById
    intent: Download a brand invoice as PDF
    question: Can I download a brand's invoice as a PDF?
  - id: Invoice_GetBusinessInvoices
    intent: List a business's invoices
    question: Which invoices has a particular business received?
  - id: Invoice_GetBusinessInvoiceById
    intent: Get one business invoice
    question: How do I look up a single invoice for a business?
  - id: Invoice_GetBusinessInvoicePdfById
    intent: Download a business invoice as PDF
    question: Can I download a business's invoice as a PDF?
  - id: ResellerInvoice_GetResellerInvoices
    intent: List a reseller's invoices
    question: Which invoices has a particular reseller issued?
  phrasing_ops: 11
  slug: employment-hero-invoices-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Leave Allowances
  name: Employment Hero Leave Allowance API
  phrasing_intents:
  - id: AuEmployeeLeaveAllowanceTemplate_Get
    intent: Get an employee's leave allowance template
    question: Which leave allowance template is assigned to a specific employee?
  - id: AuEmployeeLeaveAllowanceTemplate_AssignLeaveAllowanceTemplate
    intent: Assign an employee to a leave allowance template
    question: How do I assign an employee to a leave allowance template?
  - id: AuLeaveAllowances_Get
    intent: Get leave allowances for all employees
    question: What leave allowances do all employees in my business have?
  - id: AuLeaveAllowances_Put_2
    intent: Set leave allowances for employees
    question: How do I set leave allowances for several employees at once?
  - id: AuLeaveAllowances_Get_3
    intent: Get one employee's leave allowances
    question: What leave entitlements does a single employee have?
  - id: AuLeaveAllowanceTemplate_GetLeaveAllowanceTemplates
    intent: List leave allowance templates
    question: What leave allowance templates exist for my business?
  - id: AuLeaveAllowanceTemplate_Post
    intent: Create a leave allowance template
    question: How do I create a new leave allowance template?
  - id: AuLeaveAllowanceTemplate_ReapplyLeaveAllowanceTemplate
    intent: Reapply a leave allowance template
    question: How do I reapply a leave template to employees?
  phrasing_ops: 11
  slug: employment-hero-leaveallowance-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Leave Categories
  name: Employment Hero Leave Categories API
  phrasing_intents:
  - id: AuLeaveCategory_GetLeaveCategories
    intent: List leave categories
    question: What leave categories exist for my Australian business?
  - id: AuLeaveCategory_Post
    intent: Create a leave category
    question: How do I add a new leave category to an Australian business?
  - id: AuLeaveCategory_Get_2
    intent: Get a leave category
    question: How do I look up one leave category by ID in Australia?
  - id: AuLeaveCategory_Put_3
    intent: Update a leave category
    question: How do I change the accrual rule on an existing Australian leave category?
  - id: AuLeaveCategory_Delete_4
    intent: Delete a leave category
    question: How do I delete a leave category from an Australian business?
  - id: NzBusinessHolidayLeaveSettings_Get
    intent: Get holiday leave settings
    question: What holiday leave settings does my New Zealand business have?
  - id: NzBusinessHolidayLeaveSettings_Put_2
    intent: Set holiday leave settings
    question: How do I set the annual holiday leave category for a New Zealand business?
  - id: UkLeaveCategory_GetOccupationalAbsenceBusinessSettings
    intent: Get occupational absence settings
    question: What occupational absence settings does my UK business have?
  phrasing_ops: 10
  slug: employment-hero-leavecategories-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Leave Requests
  name: Employment Hero Leave Requests API
  phrasing_intents:
  - id: AuHoursLeaveRequest_GetLeaveRequests
    intent: Get an employee's leave requests
    question: How do I see all leave requests for one employee?
  - id: AuHoursLeaveRequest_Post
    intent: Create an employee's leave request
    question: How do I submit a leave request for an employee?
  - id: AuHoursLeaveRequest_Put_2
    intent: Update an employee's leave request
    question: Can I change the dates or hours on an employee's leave request?
  - id: AuHoursLeaveRequest_Estimate
    intent: Estimate leave hours for a date range
    question: How many leave hours would a request for a given period take?
  - id: AuHoursLeaveRequest_Get_3
    intent: Get one employee leave request
    question: What are the details of a specific leave request?
  - id: AuHoursLeaveRequest_Put_4
    intent: Approve or update a leave request
    question: Can I approve a leave request and change its hours?
  - id: AuHoursLeaveRequest_Delete_5
    intent: Delete an employee leave request
    question: Can I delete a leave request an employee submitted?
  - id: AuHoursLeaveRequest_Approve
    intent: Approve an employee leave request
    question: How do I approve a leave request?
  phrasing_ops: 10
  slug: employment-hero-leaverequests-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Location
  name: Employment Hero Location API
  phrasing_intents:
  - id: AuLocation_GetEmployeeLocations
    intent: List an employee's locations
    question: Which locations has a particular employee worked at?
  - id: AuLocation_GetLocations
    intent: List a business's locations
    question: What locations does my business have?
  - id: AuLocation_Post
    intent: Create a business location
    question: How do I add a new location to my business?
  - id: AuLocation_Get_2
    intent: Get a location by ID
    question: What are the details of one location?
  - id: AuLocation_Put_3
    intent: Update a location
    question: How do I rename an existing location?
  - id: AuLocation_Delete_4
    intent: Delete a location
    question: How do I remove a location I no longer use?
  phrasing_ops: 6
  slug: employment-hero-location-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Lookup Data
  name: Employment Hero Lookup Data API
  phrasing_intents:
  - id: LookupData_TimeZones
    intent: List time zone types for a business
    question: Which time zone types can I set for a business?
  - id: LookupData_Countries
    intent: List countries
    question: Which countries are available for payroll?
  - id: LookupData_EmployeeGroupPermissions
    intent: List employee group permission types
    question: What permission types can I assign to employee groups?
  - id: LookupData_Genders
    intent: List gender options
    question: What gender options are available?
  - id: LookupData_Industries
    intent: List industry options
    question: Which industry options exist for a business?
  - id: LookupData_Reports
    intent: List report types
    question: Which report types can I generate?
  - id: LookupData_TimeZones_2
    intent: List time zone types (legacy endpoint)
    question: Is there an older endpoint that lists time zone types?
  phrasing_ops: 7
  slug: employment-hero-lookupdata-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Manager
  name: Employment Hero Manager API
  phrasing_intents:
  - id: Manager_GetDashboard
    intent: Get the manager dashboard
    question: What summary information does the manager dashboard show?
  - id: ManagerEmployeeProfileImage_Get
    intent: Get an employee's profile image
    question: How do I download an employee's profile photo?
  - id: ManagerEmployeeProfileImage_Post_2
    intent: Upload an employee's profile image
    question: How do I upload a new photo for an employee?
  - id: ManagerEmployeeProfileImage_Delete_3
    intent: Delete an employee's profile image
    question: How do I remove an employee's profile photo?
  - id: ManagerLocation_GetLocations
    intent: List an employee's locations
    question: Which locations are set up for an employee?
  - id: AuManagerEmployeeOnboarding_ManagerInitiateSelfService
    intent: Start an employee's self setup
    question: How do I kick off the self-service onboarding for a new hire?
  - id: Manager_GetEmployees
    intent: List the manager's employees
    question: Who are the employees a manager can access?
  - id: ManagerExpense_Get
    intent: Get expense requests for a manager
    question: Which expense requests can a manager approve?
  phrasing_ops: 94
  slug: employment-hero-manager-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: The Other API from Employment Hero — 8 operation(s) for other.
  name: Employment Hero Other API
  phrasing_intents:
  - id: PaymentFileReport_Get
    intent: Get payment files for a finalised pay run
    question: Where can I download the payment files for a pay run that was finalised?
  - id: PublicUser_CreateDirectAccount
    intent: Create a direct billing user
    question: How do I create a new user who pays for payroll services directly?
  - id: MyBank_List
    intent: List banks
    question: Which banks can I choose from when setting up a bank account?
  - id: MyEssStatutoryDetails_Get
    intent: Get an employee's statutory details
    question: What statutory details are on file for an employee?
  - id: NzBusinessAdvancedSettings_Get
    intent: Get New Zealand business advanced settings
    question: What advanced settings are configured for my New Zealand business?
  - id: NzBusinessAdvancedSettings_Put_2
    intent: Update New Zealand business advanced settings
    question: How do I turn on contractor management for my NZ business?
  - id: SgBank_BranchDetails
    intent: Look up a Singapore bank branch by Swift, branch and account
    question: How do I find the branch details for a Singapore bank account?
  - id: SgBank_Branches
    intent: List Singapore bank branches matching a Swift and account
    question: Which Singapore bank branches match a given Swift and account number?
  phrasing_ops: 9
  slug: employment-hero-other-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Category
  name: Employment Hero Pay Category API
  phrasing_intents:
  - id: AuPayCategory_Post
    intent: Create a pay category
    question: How do I add a new pay category like superannuation?
  - id: AuPayCategory_GetPayCategories
    intent: List pay categories
    question: What pay categories exist for my business?
  - id: AuPayCategory_Get_2
    intent: Get a pay category
    question: What are the settings of one pay category?
  - id: AuPayCategory_Put_3
    intent: Update a pay category
    question: How do I change the rate unit of an existing pay category?
  - id: AuPayCategory_Delete_4
    intent: Delete a pay category
    question: How do I remove a pay category?
  phrasing_ops: 5
  slug: employment-hero-paycategory-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Condition
  name: Employment Hero Pay Condition API
  phrasing_intents:
  - id: AuPayConditionRuleSet_GetPayConditionRuleSets
    intent: List pay condition rule sets
    question: What pay condition rule sets exist for my business?
  - id: AuPayConditionRuleSet_Post
    intent: Create a pay condition rule set
    question: How do I create a new pay condition rule set for a pay period?
  - id: AuPayConditionRuleSet_Clone
    intent: Clone a pay condition rule set
    question: How do I copy an existing pay condition rule set?
  - id: AuPayConditionRuleSet_Get_2
    intent: Get a pay condition rule set
    question: What periods and rules does a specific pay condition rule set contain?
  - id: AuPayConditionRuleSet_Put_3
    intent: Update a pay condition rule set
    question: How do I change the name or periods of an existing pay condition rule set?
  phrasing_ops: 5
  slug: employment-hero-paycondition-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Conditions Comparison
  name: Employment Hero Pay Condition Comparison API
  phrasing_intents:
  - id: AuPayConditionComparison_Get
    intent: Compare an employee's pay conditions
    question: How does an employee's award pay compare with their employment agreement pay?
  - id: AuPayConditionComparison_Post_2
    intent: Create a pay condition comparison
    question: How do I compare an employee's award pay with their agreement pay?
  - id: AuPayConditionComparison_GetServiceDate
    intent: Get an employee's initial service date
    question: When did an employee start under their pay condition comparison?
  - id: AuPayConditionComparison_PostServiceDate
    intent: Set an employee's initial service date
    question: How do I set the start date for an employee's pay condition comparison?
  - id: AuPayConditionComparison_Delete_3
    intent: Delete a pay condition comparison
    question: How do I delete a pay condition comparison?
  - id: AuPayConditionComparison_EndDate
    intent: Set an employee's pay comparison end date
    question: How do I end a pay condition comparison?
  phrasing_ops: 6
  slug: employment-hero-payconditioncomparison-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: PayeScheme
  name: Employment Hero Paye Scheme API
  phrasing_intents:
  - id: UkPayeSchemes_List
    intent: List PAYE schemes for a business
    question: Which PAYE schemes does a UK employer have set up?
  phrasing_ops: 1
  slug: employment-hero-payescheme-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Payment Summaries
  name: Employment Hero Payment Summary API
  phrasing_intents:
  - id: AuPaymentSummary_Get
    intent: List a business's payment summaries
    question: What payment summaries exist for a business's financial year?
  - id: AuPaymentSummary_Put_2
    intent: Generate a business's payment summaries
    question: How do I generate payment summaries for a financial year?
  - id: AuPaymentSummary_Post_3
    intent: Publish a business's payment summaries
    question: How do I publish payment summaries for a financial year?
  - id: AuPaymentSummary_Delete_4
    intent: Unpublish a business's payment summaries
    question: How do I unpublish payment summaries for a financial year?
  phrasing_ops: 4
  slug: employment-hero-paymentsummary-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Rate Templates
  name: Employment Hero Pay Rate Template API
  phrasing_intents:
  - id: AuPayRateTemplate_GetPayRateTemplates
    intent: List pay rate templates
    question: What pay rate templates exist for my business?
  - id: AuPayRateTemplate_Post
    intent: Create a pay rate template
    question: How do I create a pay rate template for a pay category?
  - id: AuPayRateTemplate_Get_2
    intent: Get a pay rate template
    question: What pay categories and rates does a pay rate template contain?
  - id: AuPayRateTemplate_Put_3
    intent: Update a pay rate template
    question: How do I change the super threshold on a pay rate template?
  - id: AuPayRateTemplate_Delete_4
    intent: Delete a pay rate template
    question: How do I delete a pay rate template?
  phrasing_ops: 5
  slug: employment-hero-payratetemplate-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Run
  name: Employment Hero Pay Run API
  phrasing_intents:
  - id: EmployeePayRunTotal_Get
    intent: List an employee's pay run totals
    question: How much has a particular employee been paid across all their pay runs?
  - id: AuJournal_Get
    intent: Get the journal for a pay run
    question: Where can I see the general ledger journal entries for a pay run?
  - id: AuPayRun_GetPayRuns
    intent: List pay runs for a business
    question: What pay runs have been processed for my business?
  - id: AuPayRun_Post
    intent: Create a pay run synchronously
    question: How do I create a new pay run for a pay schedule?
  - id: AuPayRun_
    intent: Create a pay run asynchronously
    question: Can I create a pay run and get the result later?
  - id: AuPayRun_CreationStatus
    intent: Check a pay run creation job
    question: Has my asynchronous pay run creation finished?
  - id: AuPayRun_GetPayRunSummaries
    intent: List summaries of a business's pay runs
    question: Can I get a summary of every pay run for my business?
  - id: AuPayRun_Get_2
    intent: Get a pay run
    question: What are the details of one specific pay run?
  phrasing_ops: 100
  slug: employment-hero-payrun-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pay Schedules
  name: Employment Hero Pay Schedule API
  phrasing_intents:
  - id: AuPaySchedule_GetPaySchedules
    intent: List pay schedules
    question: Which pay schedules does my business have set up?
  - id: AuPaySchedule_Post
    intent: Create a pay schedule
    question: How do I set up a new pay schedule for my business?
  - id: AuPaySchedule_GetMetaData
    intent: Get pay schedule reference data
    question: What pay frequencies and employee selection strategies can a pay schedule use?
  - id: PaySchedule_ListNextPayDates
    intent: List next pay dates for all schedules
    question: When is the next pay date for each of my pay schedules?
  - id: AuPaySchedule_Get_2
    intent: Get a pay schedule
    question: How do I view one pay schedule's details?
  - id: AuPaySchedule_Put_3
    intent: Update a pay schedule
    question: Can I change the frequency of an existing pay schedule?
  - id: AuPaySchedule_Delete_4
    intent: Delete a pay schedule
    question: How do I remove a pay schedule I no longer use?
  - id: PaySchedule_GetNextPayDate
    intent: Get the next pay date for a schedule
    question: When is the next pay date for one pay schedule?
  phrasing_ops: 9
  slug: employment-hero-payschedule-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Pension Settings
  name: Employment Hero Pension Settings API
  phrasing_intents:
  - id: UKBusinessPensionSettings_ListPensionSchemes
    intent: List a business's pension schemes
    question: Which pension schemes are set up for my business?
  - id: UKBusinessPensionSettings_SavePensionScheme
    intent: Create a pension scheme
    question: How do I set up a new pension scheme for my business?
  - id: UKBusinessPensionSettings_SaveStagingDate
    intent: Set auto enrolment staging and re-enrolment dates
    question: When does auto enrolment start for my business?
  - id: UKBusinessPensionSettings_Get
    intent: Get a pension scheme
    question: What provider and employer number does a pension scheme have?
  - id: UKBusinessPensionSettings_UpdatePensionScheme
    intent: Update a pension scheme
    question: How do I change the provider or employer number on an existing pension scheme?
  - id: UKBusinessPensionSettings_DeletePensionScheme
    intent: Delete a pension scheme
    question: How do I remove a pension scheme from my business?
  - id: UKBusinessPensionSettings_SavePensionSchemeContributionPlan
    intent: Create a contribution plan for a pension scheme
    question: How do I add a contribution plan to a pension scheme?
  - id: UKBusinessPensionSettings_GetPensionSchemeContributionPlan
    intent: List contribution plans for a pension scheme
    question: What contribution plans exist for a pension scheme?
  phrasing_ops: 10
  slug: employment-hero-pensionsettings-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Public Holiday
  name: Employment Hero Public Holiday API
  phrasing_intents:
  - id: AuPublicHoliday_GetPublicHolidaysByYear
    intent: List a business's public holidays for a year
    question: Which public holidays fall in a given year for my business?
  - id: AuPublicHoliday_PostPublicHoliday
    intent: Add a public holiday
    question: How do I add a public holiday for a business?
  - id: AuPublicHoliday_DeleteByDate
    intent: Delete public holidays on a date
    question: How do I remove all public holidays on a specific date?
  - id: AuPublicHoliday_GetById
    intent: Get a public holiday
    question: What are the details of a specific public holiday?
  - id: AuPublicHoliday_PutPublicHoliday
    intent: Update a public holiday
    question: How do I change the date or note on an existing public holiday?
  - id: AuPublicHoliday_DeleteById
    intent: Delete a public holiday
    question: How do I remove one public holiday by its ID?
  phrasing_ops: 6
  slug: employment-hero-publicholiday-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Qualifications
  name: Employment Hero Qualifications API
  phrasing_intents:
  - id: Qualification_GetQualifications
    intent: List a business's qualifications
    question: What qualifications are set up for my business?
  - id: Qualification_Post
    intent: Create an employee qualification
    question: How do I add a new qualification type for employees?
  - id: Qualification_GetQualification
    intent: Get a qualification
    question: What is the name of a specific qualification?
  - id: Qualification_Put_2
    intent: Update a qualification
    question: How do I rename an existing qualification?
  - id: Qualification_Delete_3
    intent: Delete a qualification
    question: How do I remove a qualification we no longer use?
  phrasing_ops: 5
  slug: employment-hero-qualifications-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Reporting
  name: Employment Hero Reporting API
  phrasing_intents:
  - id: ReportsBirthday_Get
    intent: List birthdays of employees
    question: Who has a birthday this month?
  - id: AuReportsCosting_Get
    intent: Generate a costing report
    question: What are my total payroll costs for a period?
  - id: ReportsDeductions_Get
    intent: List employee deductions
    question: Which employees have a particular deduction?
  - id: AuReportsDetailedActivity_Get
    intent: Generate a detailed activity report
    question: What did each employee earn and deduct in a pay run?
  - id: AuReportsDetailedActivity_GetExcelFile
    intent: Download the detailed activity report as Excel
    question: Can I export the detailed activity report to Excel?
  - id: ReportsDocumentAcknowledgements_Get
    intent: List document acknowledgements
    question: Which employees have acknowledged a specific document?
  - id: ReportsEmployeeAudit_Get
    intent: Generate an employee audit report
    question: What does the employee audit report show for one employee?
  - id: ReportsEmployeeAudit_Excel
    intent: Download the employee audit report as Excel
    question: Can I export the employee audit report to Excel?
  phrasing_ops: 89
  slug: employment-hero-reporting-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Dimensions
  name: Employment Hero Reporting Dimensions API
  phrasing_intents:
  - id: ReportingDimension_GetDimensions
    intent: List a business's reporting dimensions
    question: Which reporting dimensions are defined for my business?
  - id: ReportingDimension_Post
    intent: Create a reporting dimension
    question: How do I add a new reporting dimension to a business?
  - id: ReportingDimensionValue_GetDimensionValues
    intent: List values of a reporting dimension
    question: What values are defined for a reporting dimension?
  - id: ReportingDimensionValue_Post
    intent: Create a value for a reporting dimension
    question: How do I add a value to a reporting dimension?
  - id: ReportingDimensionValue_Get_2
    intent: Get one dimension value
    question: What filters and employees does a specific dimension value use?
  - id: ReportingDimensionValue_Put_3
    intent: Update a dimension value
    question: How do I change the filters on an existing dimension value?
  - id: ReportingDimensionValue_Delete_4
    intent: Delete a dimension value
    question: How do I remove a value from a reporting dimension?
  - id: ReportingDimension_Get_2
    intent: Get a reporting dimension
    question: What filters and employees does a dimension apply to?
  phrasing_ops: 10
  slug: employment-hero-reportingdimensions-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Reseller
  name: Employment Hero Reseller API
  phrasing_intents:
  - id: Reseller_GetResellers
    intent: List resellers I can access
    question: Which resellers can I see in the reseller API?
  - id: Reseller_Get
    intent: Get a reseller by ID
    question: How do I look up a reseller by its ID?
  phrasing_ops: 2
  slug: employment-hero-reseller-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Roster Shifts
  name: Employment Hero Roster Shift API
  phrasing_intents:
  - id: AuRosterShift_Get
    intent: List roster shifts
    question: Which shifts are rostered for a given employee at a location?
  - id: AuRosterShift_Post_2
    intent: Create or update a roster shift
    question: How do I create a new roster shift for an employee, including breaks?
  - id: AuRosterShift_MatchingClockOffRosterShift
    intent: Find a shift to clock an employee off
    question: Which roster shift matches when an employee clocks off at a kiosk?
  - id: AuRosterShift_MatchingClockOnRosterShift
    intent: Find a shift to clock an employee on
    question: Can I find the rostered shift an employee is clocking on to?
  - id: AuRosterShift_NearbyRosterShifts
    intent: Find shifts near a time
    question: What shifts are close to a given local time for an employee?
  - id: AuRosterShift_Put_3
    intent: Update a roster shift
    question: How do I change the time or employee on an existing roster shift?
  - id: AuRosterShift_StubShiftTimesheets
    intent: Generate timesheets for a shift
    question: How do I generate timesheets for a roster shift?
  phrasing_ops: 7
  slug: employment-hero-rostershift-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Subcontractor
  name: Employment Hero Subcontractor API
  phrasing_intents:
  - id: UkSubcontractor_Create
    intent: Add a subcontractor
    question: How do I add a new subcontractor to a business?
  - id: UkSubcontractor_SavePaymentDetails
    intent: Save subcontractor payment details
    question: How do I store a subcontractor's bank details so they can be paid?
  phrasing_ops: 2
  slug: employment-hero-subcontractor-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Super Funds
  name: Employment Hero Super Fund API
  phrasing_intents:
  - id: AuSelfManagedSuperFund_GetFunds
    intent: List self-managed super funds
    question: Which self-managed super funds does my business have?
  - id: AuSelfManagedSuperFund_Post
    intent: Create a self-managed super fund
    question: How do I add a self-managed super fund for a business?
  - id: AuSelfManagedSuperFund_Get_2
    intent: Get a self-managed super fund
    question: What are the details of one self-managed super fund?
  - id: AuSelfManagedSuperFund_Put_3
    intent: Update a self-managed super fund
    question: How do I change the account number on an existing self-managed super fund?
  - id: AuSuperFund_ElectronicServiceAddressIndex
    intent: List electronic service addresses for super funds
    question: Where can I find the electronic service addresses for self-managed super funds?
  - id: AuSuperFund_ProductSearch
    intent: Search super funds
    question: Which super funds match a search term?
  phrasing_ops: 6
  slug: employment-hero-superfund-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Tiered Leave Allowances
  name: Employment Hero Tiered Leave Allowance API
  phrasing_intents:
  - id: MyTieredTieredLeaveAllowanceTemplate_GetTieredLeaveAllowanceTemplates
    intent: List tiered leave allowance templates
    question: What tiered leave allowance templates are set up for my business?
  - id: MyTieredTieredLeaveAllowanceTemplate_Post
    intent: Create a tiered leave allowance template
    question: How do I set up a tiered leave allowance for my employees?
  - id: MyTieredTieredLeaveAllowanceTemplate_Get_2
    intent: Get a tiered leave allowance template
    question: What tiers are in a particular tiered leave template?
  - id: MyTieredTieredLeaveAllowanceTemplate_Put_3
    intent: Update a tiered leave allowance template
    question: How do I change the tiers in an existing tiered leave template?
  - id: MyTieredTieredLeaveAllowanceTemplate_Delete_4
    intent: Delete a tiered leave allowance template
    question: How do I remove a tiered leave template we no longer use?
  phrasing_ops: 5
  slug: employment-hero-tieredleaveallowance-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Time and Attendance
  name: Employment Hero Time And Attendance API
  phrasing_intents:
  - id: Kiosk_GetAll
    intent: List kiosks at a business
    question: Which kiosks are set up for clocking in employees at my business?
  - id: Kiosk_Post
    intent: Create a kiosk
    question: How do I set up a new kiosk for employees to clock in at?
  - id: GenericTimeAndAttendance_GetHasAccess
    intent: Check if an employee has kiosk access
    question: Does a particular employee have access to the kiosk?
  - id: AuTimeAndAttendance_GetShifts
    intent: Get shifts for a kiosk
    question: What shifts are scheduled for a kiosk?
  - id: Kiosk_Get_2
    intent: Get a kiosk
    question: What timezone and settings does a specific kiosk have?
  - id: Kiosk_Put_3
    intent: Update a kiosk
    question: How do I change the timezone on an existing kiosk?
  - id: Kiosk_Delete_4
    intent: Delete a kiosk
    question: How do I remove a kiosk that is no longer used?
  - id: GenericTimeAndAttendance_AddShift
    intent: Clock an employee in and out for a shift
    question: How do I record a full shift for an employee at a kiosk?
  phrasing_ops: 25
  slug: employment-hero-timeandattendance-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Timesheets
  name: Employment Hero Timesheets API
  phrasing_intents:
  - id: AuTimesheet_Get
    intent: List timesheets for a business
    question: How do I pull all timesheets for a business?
  - id: AuTimesheet_PostIndividual
    intent: Create a single timesheet line for an employee
    question: How do I record one new timesheet line for an employee in a business?
  - id: AuTimesheet_Post_2
    intent: Bulk insert timesheets
    question: How do I add many timesheets for different employees at once?
  - id: AuTimesheet_Put_3
    intent: Replace timesheets for a period
    question: How do I overwrite existing timesheets for a date range?
  - id: AuTimesheet_PutIndividual
    intent: Update one timesheet line
    question: How do I edit a single timesheet line?
  - id: AuTimesheet_DeleteIndividual
    intent: Delete a timesheet line
    question: How do I remove a single timesheet line?
  - id: AuTimesheet_GetIndividual
    intent: Get one timesheet line
    question: How do I look up a single timesheet line?
  phrasing_ops: 7
  slug: employment-hero-timesheets-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Unavailability
  name: Employment Hero Unavailability API
  phrasing_intents:
  - id: Unavailability_Get
    intent: List a business's unavailabilities
    question: Which employees are on leave across my business?
  - id: Unavailability_Post_2
    intent: Record an employee's absence
    question: How do I record a staff member's leave?
  - id: Unavailability_Get_3
    intent: Get one unavailability
    question: What are the dates of a specific absence?
  - id: Unavailability_Put_4
    intent: Update an absence
    question: Can I extend or change an existing absence?
  - id: Unavailability_Delete_5
    intent: Delete an absence
    question: How do I remove a leave record?
  phrasing_ops: 5
  slug: employment-hero-unavailability-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: User
  name: Employment Hero User API
  phrasing_intents:
  - id: User_Get
    intent: Get the signed-in user's details
    question: Who am I logged in as?
  - id: User_Post_2
    intent: Create a new user
    question: How do I add a new user to the payroll system?
  - id: User_Put_3
    intent: Confirm a user's email
    question: How do I mark a user's email as confirmed?
  phrasing_ops: 3
  slug: employment-hero-user-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Webhook
  name: Employment Hero Webhook API
  phrasing_intents:
  - id: WebHookRegistrations_GetWebhook
    intent: List webhooks registered for a business
    question: Which webhooks are registered for my business?
  - id: WebHookRegistrations_Post
    intent: Register a new webhook
    question: How do I get payroll events sent to my own endpoint?
  - id: WebHookRegistrations_DeleteAll
    intent: Delete all webhooks for a business
    question: Can I remove every webhook registration at once?
  - id: WebHookRegistrations_Lookup
    intent: Get one webhook registration
    question: What URI and filters does a specific webhook use?
  - id: WebHookRegistrations_Put_2
    intent: Update a webhook registration
    question: How do I change the URI of an existing webhook?
  - id: WebHookRegistrations_Delete_3
    intent: Delete one webhook registration
    question: Can I remove a single webhook registration?
  - id: WebHookRegistrations_Test
    intent: Test a webhook with a filter
    question: Can I send a test event to a webhook for a specific filter?
  phrasing_ops: 7
  slug: employment-hero-webhook-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: White Label
  name: Employment Hero White Label API
  phrasing_intents:
  - id: WhiteLabel_GetWhiteLabels
    intent: List white labels
    question: Which white labels can I access?
  - id: WhiteLabel_Get
    intent: Get a white label
    question: How do I look up one white label by ID?
  - id: AuWhiteLabelActiveEmployeeReport_Get
    intent: Report active employees for a white label
    question: How many active employees does a white label have?
  - id: WhiteLabelReport_Get
    intent: Report signups for a white label
    question: How many new signups has a white label had?
  phrasing_ops: 4
  slug: employment-hero-whitelabel-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Work Types
  name: Employment Hero Work Type API
  phrasing_intents:
  - id: AuBusinessWorkType_GetWorkTypes
    intent: List work types for a business
    question: What work types are set up for a business?
  - id: AuBusinessWorkType_Post
    intent: Create a work type
    question: How do I add a new work type to a business?
  - id: AuBusinessWorkType_Get_2
    intent: Get a work type by ID
    question: What are the details of one work type?
  - id: AuBusinessWorkType_Put_3
    intent: Update a work type
    question: How do I change an existing work type?
  - id: AuBusinessWorkType_Delete_4
    intent: Delete a work type
    question: How do I remove a work type from a business?
  phrasing_ops: 5
  slug: employment-hero-worktype-api
- baseURL: https://api.employmenthero.com/api/v1
  baseurl_source: declared
  description: Chart of Accounts
  name: Employment Hero Chart Of Accounts API
  phrasing_intents:
  - id: Accounts_Get
    intent: List a business's journal accounts
    question: Which journal accounts are set up for my business?
  - id: Accounts_Post_2
    intent: Create a journal account
    question: How do I add a new ledger account to a business?
  - id: Accounts_PostBulk
    intent: Bulk insert journal accounts
    question: Can I import many ledger accounts in one request?
  - id: Accounts_GetJournalService
    intent: Get the journal service provider
    question: Which journal service provider is my business using?
  - id: Accounts_PutJournalService
    intent: Update the journal service provider
    question: Can I switch the journal service provider my business uses?
  - id: Accounts_GetJournalServices
    intent: List journal service providers
    question: Which journal service providers can I choose from for my business?
  - id: Accounts_GetAccountTypes
    intent: List journal account types
    question: What account types can I use for journal accounts?
  - id: Accounts_Get_3
    intent: Get a journal account
    question: How do I look up one journal account by ID?
  phrasing_ops: 18
  slug: employment-hero-chart-of-accounts-api
artifact_total: 103
collections:
- collection_type: open
  name: Employment Hero REST Bank Accounts API
  slug: open-employment-hero-bank-accounts-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Certifications API
  slug: open-employment-hero-certifications-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Cost Centres API
  slug: open-employment-hero-cost-centres-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Custom Fields API
  slug: open-employment-hero-custom-fields-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Departments API
  slug: open-employment-hero-departments-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Documents API
  slug: open-employment-hero-documents-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Emergency Contacts API
  slug: open-employment-hero-emergency-contacts-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Employees API
  slug: open-employment-hero-employees-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Forms API
  slug: open-employment-hero-forms-api
- collection_type: open
  name: Employment Hero REST Bank Accounts Job Histories API
  slug: open-employment-hero-job-histories-api
- collection_type: open
  name: Employment Hero REST API
  slug: open-employment-hero
common:
- group: operate
  href: https://artifacts.apis.io/employment-hero/rate-limits/employment-hero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/employment-hero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/employment-hero/plans/employment-hero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/employment-hero-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/employment-hero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/employment-hero/data-model/employment-hero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/employment-hero-data-model.yml
- group: design
  href: https://artifacts.apis.io/employment-hero/conventions/employment-hero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/employment-hero-conventions.yml
- group: start
  href: https://artifacts.apis.io/employment-hero/sandbox/employment-hero-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/employment-hero-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.google.com/document/d/10JdrewYyHzmB5C9qxqFDr-2Ya5g0cShWwz8ZeEukXnk
- group: operate
  href: https://artifacts.apis.io/employment-hero/lifecycle/employment-hero-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/employment-hero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/employment-hero/lifecycle/employment-hero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/employment-hero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/employment-hero/errors/employment-hero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/employment-hero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/employment-hero/conformance/employment-hero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/employment-hero-conformance.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/overlays/employment-hero-bank-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/employment-hero-bank-accounts-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/employment-hero/llms/employment-hero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/employment-hero-llms.txt
- group: auth
  href: https://artifacts.apis.io/employment-hero/well-known/employment-hero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/employment-hero-security.txt
- group: agent
  href: https://artifacts.apis.io/employment-hero/well-known/employment-hero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/employment-hero-well-known.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/hosts/employment-hero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/employment-hero-hosts.yml
- group: build
  href: https://artifacts.apis.io/employment-hero/integrations/employment-hero-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/employment-hero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/vendors/employment-hero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/employment-hero-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://employmenthero.com/work/management/
- group: start
  title: ''
  type: GettingStarted
  url: https://employmenthero.com/solutions/onboarding-software/
- group: other
  href: https://artifacts.apis.io/employment-hero/capabilities/employment-hero-capability-edges.yml
  title: Employment Hero Business Capability Map
  type: CapabilityMap
  url: capabilities/employment-hero-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/employment-hero/agentic-access/employment-hero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/employment-hero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/employment-hero/security/employment-hero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/employment-hero-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/employment-hero/security/employment-hero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/employment-hero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/employment-hero/authentication/employment-hero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/employment-hero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/employment-hero/scopes/employment-hero-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/employment-hero-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thinkei
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/employment-hero
- group: company
  title: ''
  type: Website
  url: https://employmenthero.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.employmenthero.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.employmenthero.com/api-references
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.employmenthero.com
- group: commercial
  title: ''
  type: Pricing
  url: https://employmenthero.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://secure.employmenthero.com/users/sign_in
- group: company
  title: ''
  type: Blog
  url: https://employmenthero.com/blog/
- group: company
  title: ''
  type: BlogFeed
  url: https://employmenthero.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://help.employmenthero.com/hc/en-au
- group: operate
  title: ''
  type: Contact
  url: https://employmenthero.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.employmenthero.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.employmenthero.com/
- group: company
  title: ''
  type: Newsroom
  url: https://employmenthero.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://employmenthero.com/legals/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://employmenthero.com/legals/privacy-policy
- group: docs
  title: ''
  type: PartnerGuides
  url: https://developer.employmenthero.com/partner-guides
- group: commercial
  href: https://artifacts.apis.io/employment-hero/terms/employment-hero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/employment-hero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/privacy/employment-hero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/employment-hero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/compliance/employment-hero-compliance.yml
  title: ''
  type: Attestations
  url: compliance/employment-hero-compliance.yml
- group: other
  href: https://artifacts.apis.io/employment-hero/eligibility/employment-hero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/employment-hero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/employment-hero/ai-preferences/employment-hero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/employment-hero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/employment-hero/data-license/employment-hero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/employment-hero-data-license.yml
created: '2026-05-11'
description: Employment Hero is an AI-powered Employment Operating System for Australian and international businesses combining HR, payroll, recruitment, onboarding, learning, and employee benefits into a single platform. The product covers policy management, automated workflows, AI-assisted hiring, an employee mobile app, and the HeroForce managed employment service. The Employment Hero API is a versioned REST API authenticated via OAuth 2.0 with short- lived (15-minute) access tokens and refresh tokens.
finops:
- has_sources: true
  method: derived
  name: Employment Hero Finops
  primary_unit: subscription
  service_category: ''
  slug: employment-hero-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/employment-hero.png
layout: provider
modified: '2026-10-20'
name: Employment Hero
nav: Providers
network: true
overview: 'Employment Hero publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Bank Accounts API, Certifications API, Cost Centres API, and 76 more. Tagged areas include Human Resources, HRIS, Payroll, Recruiting, and Employee Benefits.


  The Employment Hero catalog on APIs.io includes 1 Spectral governance ruleset.


  Employment Hero''s developer surface includes sandbox, getting-started guide, authentication, documentation, API reference, pricing, engineering blog, and 43 more developer resources.'
plans:
- name: Employment Hero Plans Pricing
  plan_count: 5
  slug: employment-hero-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Employment Hero Rate Limits
  slug: employment-hero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Employment Hero API Rules
  rule_count: 62
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 11
  slug: employment-hero-rules
scopes:
- name: Employment Hero Scopes
  scope_count: 2
  slug: employment-hero-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.92
      facet: regulatory
      mean: 18.8
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.77
  coverage:
    artifact_dirs: 43
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 43.5
    developer_ergonomics: 58.7
    discoverability: 92.9
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 67.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 13.0
      derived: 0
      marker_coverage: 0.0
      total: 78
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/employment-hero/employment-hero-2026-06-20T180642.png
security:
- kind: authentication
  name: Employment Hero Authentication
  slug: employment-hero-authentication
  summary_line: oauth2/http-basic/apiKey · 3 schemes
- kind: domain-security
  name: Employment Hero Domain Security
  slug: employment-hero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Employment Hero Vulnerability Disclosure
  slug: employment-hero-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: employment-hero-collect-form-responses
  slug: employment-hero-collect-form-responses
  url: https://artifacts.apis.io/employment-hero/skills/employment-hero-collect-form-responses.md
- name: employment-hero-employee-profile-lookup
  slug: employment-hero-employee-profile-lookup
  url: https://artifacts.apis.io/employment-hero/skills/employment-hero-employee-profile-lookup.md
- name: employment-hero-manage-certifications
  slug: employment-hero-manage-certifications
  url: https://artifacts.apis.io/employment-hero/skills/employment-hero-manage-certifications.md
- name: employment-hero-onboard-employee
  slug: employment-hero-onboard-employee
  url: https://artifacts.apis.io/employment-hero/skills/employment-hero-onboard-employee.md
slug: employment-hero
tags:
- Human Resources
- HRIS
- Payroll
- Recruiting
- Employee Benefits
- Workforce Management
- Australia
website: https://employmenthero.com
---
