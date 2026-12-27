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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 1
  name: Remote Agentic Access
  operation_count: 122
  slug: remote-com-agentic-access
  summary_line: 122 operations · 51 acting · 1 human-in-the-loop
api_count: 8
apis:
- baseURL: https://gateway.remote.com
  baseurl_source: declared
  description: Remote emits webhook events for every meaningful state change across companies, employments, contractors, payroll, billing, time off, timesheets, benefits, identity verification, and SSO. Webhooks are
  name: Remote Webhooks
  slug: remote-webhooks
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Country and employment benefit offers
  name: Remote Benefit Offers API
  phrasing_intents:
  - id: listBenefitOffers
    intent: Browse benefit offers by country
    question: What benefit packages can I offer employees in each country?
  - id: listBenefitOffersByEmployment
    intent: List benefit offers eligible for an employee
    question: Which benefit offers can a particular employee choose from?
  - id: getEmploymentBenefitOffers
    intent: Get an employee's selected benefits
    question: What benefits has an employee currently been enrolled in?
  - id: upsertEmploymentBenefitOffers
    intent: Set an employee's benefit selections
    question: How do I enroll an employee in benefits or change their existing selection?
  - id: getEmploymentBenefitOffersSchema
    intent: Get the benefits form schema for an employee
    question: What fields do I need to fill in when enrolling an employee in benefits?
  phrasing_ops: 5
  slug: remote-com-benefit-offers-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Annual benefit-renewal requests
  name: Remote Benefit Renewals API
  phrasing_intents:
  - id: listBenefitRenewalRequests
    intent: List benefit renewal requests
    question: Which benefit plans are up for renewal and waiting on my decision?
  - id: showBenefitRenewalRequest
    intent: View a benefit renewal request
    question: What does a specific benefit renewal request propose for next year?
  - id: showBenefitRenewalRequestSchema
    intent: Get the response form for a benefit renewal
    question: What fields are required when answering a benefit renewal request?
  - id: updateBenefitRenewalRequestResponse
    intent: Respond to a benefit renewal request
    question: How do I accept or respond to a benefit renewal that Remote sent me?
  phrasing_ops: 4
  slug: remote-com-benefit-renewals-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Customer-facing invoices and statements
  name: Remote Billing Documents API
  phrasing_intents:
  - id: listBillingDocuments
    intent: List billing documents
    question: What invoices and billing documents has Remote issued to my company?
  - id: showBillingDocument
    intent: View a billing document
    question: How do I see the totals and details of one billing document?
  - id: getBillingDocumentBreakdown
    intent: Break down a billing document by line item
    question: What exactly am I being charged for on a billing document, line by line?
  - id: downloadBillingDocumentPdf
    intent: Download a billing document as PDF
    question: How do I get a PDF copy of a Remote invoice for my accounting team?
  phrasing_ops: 4
  slug: remote-com-billing-documents-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Create, retrieve, and update company records
  name: Remote Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies my token can access
    question: Which companies can my partner integration manage?
  - id: createCompany
    intent: Create a new company on Remote
    question: How do I sign up a new customer company on Remote through the API?
  - id: showCompany
    intent: Get a company's details
    question: How do I look up a company's profile by its id?
  - id: updateCompany
    intent: Update a company's name, address or tax number
    question: Can I change a company's registered address or tax number?
  - id: listCompanyLegalEntities
    intent: List a company's hiring legal entities
    question: Which legal entities does my company hire people under?
  - id: showSchemaForm
    intent: Get the localized data form for a resource
    question: What country-specific fields does Remote require for a resource like an employment?
  phrasing_ops: 6
  slug: remote-com-companies-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: List currencies a company can be billed in
  name: Remote Company Currencies API
  phrasing_intents:
  - id: listCompanyCurrencies
    intent: List currencies a company can be billed in
    question: Which currencies can my company choose for billing?
  phrasing_ops: 1
  slug: remote-com-company-currencies-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Manage administrators and managers within a company
  name: Remote Company Managers API
  phrasing_intents:
  - id: listCompanyManagers
    intent: List a company's managers
    question: Who has manager or admin access to my company on Remote?
  - id: createCompanyManager
    intent: Add a manager to a company
    question: How do I give a colleague admin access to our Remote account?
  - id: showCompanyManager
    intent: View one company manager
    question: What role does a particular manager have at my company?
  - id: deleteCompanyManager
    intent: Remove a manager from a company
    question: How do I revoke a manager's access to our company?
  phrasing_ops: 4
  slug: remote-com-company-managers-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Reporting hierarchy and structure nodes for employees
  name: Remote Company Structure API
  phrasing_intents:
  - id: listCompanyStructureNodes
    intent: List org chart nodes
    question: How is my company's org structure laid out in Remote?
  phrasing_ops: 1
  slug: remote-com-company-structure-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Read compliance profiles and supported jurisdictions
  name: Remote Compliance API
  phrasing_intents:
  - id: showCompanyComplianceProfile
    intent: Check a company's compliance profile
    question: Is my company eligible to hire right now, based on compliance signals?
  - id: showOnboardingReservesStatus
    intent: Check EOR onboarding reserve status
    question: Has my reserve payment cleared so I can onboard new EOR hires?
  phrasing_ops: 2
  slug: remote-com-compliance-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Submit and track contract amendments
  name: Remote Contract Amendments API
  phrasing_intents:
  - id: listContractAmendments
    intent: List contract amendments
    question: Which contract changes have been requested for my employees?
  - id: createContractAmendment
    intent: Request a contract amendment
    question: How do I request a change to an employee's contract starting on a certain date?
  - id: createAutomatableContractAmendment
    intent: Submit an auto-approvable contract amendment
    question: Can contract changes be approved automatically without Remote reviewing them by hand?
  - id: showContractAmendment
    intent: View a contract amendment
    question: What is the status of a contract amendment I submitted?
  - id: showContractAmendmentSchema
    intent: Get the amendment form for an employment
    question: Which contract fields can be amended for an employee in their country?
  phrasing_ops: 5
  slug: remote-com-contract-amendments-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Sign, retrieve, and manage employment contract documents
  name: Remote Contract Documents API
  phrasing_intents:
  - id: createContractDocument
    intent: Create a contract document
    question: How do I generate a new contract document to be signed?
  - id: showContractDocument
    intent: View a contract document
    question: Has a contract document been signed yet?
  - id: signContractDocument
    intent: Sign a contract document
    question: Can I sign a contract document on behalf of my company through the API?
  phrasing_ops: 3
  slug: remote-com-contract-documents-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Verify contractor-vs-employee classification
  name: Remote Contract Eligibility API
  phrasing_intents:
  - id: createContractEligibility
    intent: Check contractor misclassification risk
    question: Is it risky to engage someone as a contractor rather than an employee in a given country?
  - id: listContractorEligibilityLegalEntities
    intent: List entities for contractor eligibility checks
    question: Which legal entities can I run contractor eligibility checks against?
  phrasing_ops: 2
  slug: remote-com-contract-eligibility-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: List currencies available for contractor payments
  name: Remote Contractor Currencies API
  phrasing_intents:
  - id: listContractorCurrencies
    intent: List currencies contractors can be paid in
    question: Which currencies can my contractors invoice or be paid in?
  phrasing_ops: 1
  slug: remote-com-contractor-currencies-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: List and inspect contractor invoices
  name: Remote Contractor Invoices API
  phrasing_intents:
  - id: listContractorInvoices
    intent: List contractor invoices
    question: Which invoices have my contractors submitted?
  - id: showContractorInvoice
    intent: View a contractor invoice
    question: How do I see the amount and status of one contractor invoice?
  phrasing_ops: 2
  slug: remote-com-contractor-invoices-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Manage contractor plan subscriptions (Standard, Plus, COR)
  name: Remote Contractor Subscriptions API
  phrasing_intents:
  - id: listContractorSubscriptions
    intent: List contractor subscriptions
    question: Which of my contractors are on Plus or Contractor of Record plans?
  - id: manageContractorPlusSubscription
    intent: Subscribe, change or cancel Contractor Plus
    question: How do I add the Plus indemnity plan to a contractor?
  - id: manageCorSubscription
    intent: Subscribe, change or cancel Contractor of Record
    question: How do I move a contractor onto a Contractor of Record subscription?
  - id: deleteCorSubscription
    intent: Delete a Contractor of Record subscription
    question: How do I remove the COR subscription from a contractor entirely?
  phrasing_ops: 4
  slug: remote-com-contractor-subscriptions-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Terminate Contractor-of-Record engagements
  name: Remote COR Termination API
  phrasing_intents:
  - id: showCorTerminationRequest
    intent: View a COR termination request
    question: What is the status of the request to end a Contractor of Record engagement?
  - id: createCorTerminationRequest
    intent: Request to end a COR engagement
    question: How do I ask Remote to end a Contractor of Record engagement on a specific last day?
  - id: terminateContractorOfRecordEmployment
    intent: Terminate a Contractor of Record employment
    question: How do I immediately terminate a Contractor of Record employment?
  phrasing_ops: 3
  slug: remote-com-cor-termination-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Estimate the loaded cost of hiring in a given country
  name: Remote Cost Calculator API
  phrasing_intents:
  - id: estimateEmploymentCost
    intent: Estimate the total cost of a hire
    question: How much would it really cost to hire someone in Spain at a given salary?
  phrasing_ops: 1
  slug: remote-com-cost-calculator-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: List of countries Remote supports
  name: Remote Countries API
  phrasing_intents:
  - id: listCountries
    intent: List countries Remote supports
    question: Which countries can I hire in through Remote?
  - id: showCountry
    intent: Get details for one country
    question: What does Remote support for hiring in a particular country?
  phrasing_ops: 2
  slug: remote-com-countries-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Customer-defined fields on companies and employments
  name: Remote Custom Fields API
  phrasing_intents:
  - id: listCustomFieldDefinitions
    intent: List custom field definitions
    question: What custom fields have we defined for employees?
  - id: createCustomFieldDefinition
    intent: Define a new custom field
    question: How do I add a custom field like cost center to employee records?
  - id: listCustomFieldValues
    intent: List values stored in a custom field
    question: What values have been filled in for a custom field across employees?
  - id: upsertCustomFieldValue
    intent: Set a custom field value for a record
    question: How do I set or overwrite a custom field value for an employee?
  phrasing_ops: 4
  slug: remote-com-custom-fields-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Manage company-defined departments and org structure
  name: Remote Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List a company's departments
    question: What departments exist in my company on Remote?
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to my company?
  phrasing_ops: 2
  slug: remote-com-departments-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: View active and pending employment contracts
  name: Remote Employment Contracts API
  phrasing_intents:
  - id: listEmploymentContracts
    intent: List an employee's contracts
    question: What contracts has an employee had with us over time?
  - id: getPendingContractChanges
    intent: See pending contract changes for an employee
    question: Are there contract changes waiting to take effect for an employee?
  phrasing_ops: 2
  slug: remote-com-employment-contracts-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Create, read, update, and invite employment records
  name: Remote Employments API
  phrasing_intents:
  - id: listEmployments
    intent: List employments
    question: Who is currently employed or contracted through my company on Remote?
  - id: createEmployment
    intent: Create a new employment
    question: How do I start hiring someone in another country through Remote?
  - id: showEmployment
    intent: Get an employment's details
    question: What's the current status and job info for one employee?
  - id: updateEmployment
    intent: Update an employee's job, manager or department
    question: Can I change an employee's manager or department?
  - id: inviteEmployment
    intent: Invite a hire to self-serve onboarding
    question: How do I send a new hire the invitation to complete their own onboarding?
  - id: showAdministrativeDetails
    intent: View an employee's administrative details
    question: Where do I see an employee's administrative details on file?
  - id: updateAdministrativeDetails
    intent: Update an employee's administrative details
    question: Can I correct or replace an employee's administrative details?
  phrasing_ops: 7
  slug: remote-com-employments-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Employee expense reimbursements
  name: Remote Expenses API
  phrasing_intents:
  - id: listExpenses
    intent: List expenses
    question: Which expense claims are waiting for approval?
  - id: createExpense
    intent: Submit an expense for an employee
    question: How do I record a reimbursable expense on behalf of an employee?
  - id: showExpense
    intent: View an expense
    question: What is the status of a specific expense claim?
  - id: updateExpense
    intent: Edit an existing expense
    question: Can I fix the amount or category on an expense already submitted?
  - id: deleteExpense
    intent: Delete an expense
    question: How do I remove an expense that was submitted by mistake?
  - id: approveExpense
    intent: Approve an expense
    question: How do I approve an employee's expense so it gets reimbursed?
  - id: declineExpense
    intent: Decline an expense with a reason
    question: How do I reject an expense claim and explain why?
  phrasing_ops: 7
  slug: remote-com-expenses-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Document upload and retrieval
  name: Remote Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to a record
    question: How do I attach a document to an employment or other record?
  - id: downloadFile
    intent: Download a file
    question: How do I download a document that was uploaded to Remote?
  phrasing_ops: 2
  slug: remote-com-files-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Inspect the identity of the current access token
  name: Remote Identity API
  phrasing_intents:
  - id: getTokenIdentity
    intent: See what the current token can control
    question: Which companies and users can my current access token act on?
  phrasing_ops: 1
  slug: remote-com-identity-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: One-time bonuses and recurring incentives
  name: Remote Incentives API
  phrasing_intents:
  - id: listIncentives
    intent: List incentives
    question: What bonuses or commissions have been scheduled for employees?
  - id: createIncentive
    intent: Add a bonus or incentive payment
    question: How do I pay an employee a one-time bonus through payroll?
  - id: showIncentive
    intent: View an incentive
    question: What are the details of a bonus I scheduled?
  - id: updateIncentive
    intent: Change an existing incentive
    question: Can I change the amount or effective date of a bonus I already created?
  - id: deleteIncentive
    intent: Delete an incentive
    question: How do I cancel a bonus that hasn't been paid yet?
  phrasing_ops: 5
  slug: remote-com-incentives-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Per-employee leave balances
  name: Remote Leave Balances API
  phrasing_intents:
  - id: listLeaveBalances
    intent: Check an employee's leave balances
    question: How many vacation days does an employee have left?
  phrasing_ops: 1
  slug: remote-com-leave-balances-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Per-country leave policy definitions
  name: Remote Leave Policies API
  phrasing_intents:
  - id: listLeavePolicies
    intent: List leave policies
    question: What leave policies apply to employees in a given country?
  - id: showLeavePolicy
    intent: View a leave policy
    question: What are the rules of a specific leave policy?
  phrasing_ops: 2
  slug: remote-com-leave-policies-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Generate passwordless magic links for users and employees
  name: Remote Magic Links API
  phrasing_intents:
  - id: generateMagicLink
    intent: Generate a passwordless login link
    question: How can I log a user or employee into Remote without a password?
  phrasing_ops: 1
  slug: remote-com-magic-links-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Drive employee offboarding flows
  name: Remote Offboarding API
  phrasing_intents:
  - id: submitOffboarding
    intent: Start offboarding an employee
    question: How do I begin offboarding an employee who is leaving?
  - id: showOffboarding
    intent: Check an offboarding's progress
    question: Where does an employee's offboarding stand?
  phrasing_ops: 2
  slug: remote-com-offboarding-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Drive employee onboarding flows
  name: Remote Onboarding API
  phrasing_intents:
  - id: inviteEmployment
    intent: Invite a new hire to self-serve onboarding
    question: How do I invite a new hire to fill out their own onboarding details?
  - id: createEligibilityQuestionnaire
    intent: Start an eligibility questionnaire for a hire
    question: How do I check whether a new hire is eligible to be employed?
  - id: showEligibilityQuestionnaire
    intent: View an eligibility questionnaire
    question: What answers were given on a hire's eligibility questionnaire?
  - id: submitRiskReserveProofOfPayment
    intent: Submit proof of an EOR risk reserve payment
    question: How do I prove we paid the risk reserve required for EOR hiring?
  phrasing_ops: 4
  slug: remote-com-onboarding-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Inspect payroll calendars for company, EOR, and Global Payroll
  name: Remote Payroll Calendars API
  phrasing_intents:
  - id: listPayrollCalendar
    intent: List payroll calendar dates
    question: When are the upcoming payroll cutoffs and pay dates?
  - id: listCompanyPayrollCalendar
    intent: List my company's payroll calendar
    question: What is my own company's payroll schedule?
  - id: listEorPayrollCalendar
    intent: List the EOR payroll calendar
    question: When does Remote run payroll for employer-of-record employees?
  phrasing_ops: 3
  slug: remote-com-payroll-calendars-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Released payslips for employees
  name: Remote Payslips API
  phrasing_intents:
  - id: listPayslips
    intent: List payslips
    question: Where can I find an employee's payslips?
  - id: showPayslip
    intent: View a payslip
    question: How do I open one payslip to see gross and net pay?
  phrasing_ops: 2
  slug: remote-com-payslips-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Schedule recurring contractor invoices
  name: Remote Scheduled Invoices API
  phrasing_intents:
  - id: listScheduledContractorInvoices
    intent: List scheduled contractor invoices
    question: Which recurring contractor invoices are scheduled?
  - id: bulkCreateScheduledContractorInvoices
    intent: Schedule contractor invoices in bulk
    question: How do I set up recurring invoices for many contractors at once?
  - id: showScheduledContractorInvoice
    intent: View a scheduled contractor invoice
    question: What amount and recurrence is set on a scheduled contractor invoice?
  - id: updateScheduledContractorInvoice
    intent: Change a scheduled contractor invoice
    question: Can I change the amount or end date of a recurring contractor invoice?
  phrasing_ops: 4
  slug: remote-com-scheduled-invoices-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Configure SAML/OIDC single sign-on for a company
  name: Remote SSO API
  phrasing_intents:
  - id: showSsoConfiguration
    intent: View the current SSO configuration
    question: Is single sign-on set up for our Remote account?
  - id: createSsoConfiguration
    intent: Set up single sign-on
    question: How do I configure SSO so employees log in with our identity provider?
  - id: showSsoConfigurationDetails
    intent: View detailed SSO settings
    question: Where do I find the full details of our SSO setup, beyond whether it is on?
  phrasing_ops: 3
  slug: remote-com-sso-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Time-off requests and approvals
  name: Remote Time Off API
  phrasing_intents:
  - id: listTimeOffRequests
    intent: List time off requests
    question: Who has time off booked next month?
  - id: createTimeOffRequest
    intent: Book time off for an employee
    question: How do I record vacation for an employee?
  - id: showTimeOffRequest
    intent: View a time off request
    question: What dates and status does a particular time off request have?
  - id: updateTimeOffRequest
    intent: Change the dates of a time off request
    question: Can I change the dates of time off that's already booked?
  - id: approveTimeOffRequest
    intent: Approve a time off request
    question: How do I approve an employee's vacation request?
  - id: declineTimeOffRequest
    intent: Decline a time off request
    question: How do I turn down a leave request and give a reason?
  - id: cancelTimeOffRequest
    intent: Cancel a time off request
    question: How do I cancel time off an employee no longer needs?
  phrasing_ops: 7
  slug: remote-com-time-off-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Hourly and salaried timesheets
  name: Remote Timesheets API
  phrasing_intents:
  - id: listTimesheets
    intent: List timesheets
    question: Which timesheets are waiting for my approval?
  - id: showTimesheet
    intent: View a timesheet
    question: How many hours were logged on a specific timesheet?
  - id: approveTimesheet
    intent: Approve a timesheet
    question: How do I approve submitted hours so they go to payroll?
  - id: sendTimesheetBack
    intent: Send a timesheet back for revision
    question: How do I return a timesheet to the employee to fix their hours?
  phrasing_ops: 4
  slug: remote-com-timesheets-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Travel letter requests for employees moving across borders
  name: Remote Travel Letters API
  phrasing_intents:
  - id: listTravelLetterRequests
    intent: List travel letter requests
    question: Which employees have asked for a travel letter?
  - id: createTravelLetterRequest
    intent: Request a travel letter
    question: How do I request an employment travel letter for a trip abroad?
  - id: showTravelLetterRequest
    intent: View a travel letter request
    question: What is the status of a travel letter I requested?
  - id: updateTravelLetterRequest
    intent: Update a travel letter request
    question: Can I change the details of a travel letter request already submitted?
  phrasing_ops: 4
  slug: remote-com-travel-letters-api
- baseURL: https://gateway.remote.com/v1
  baseurl_source: declared
  description: Work authorization (visa / right to work) requests
  name: Remote Work Authorization API
  phrasing_intents:
  - id: listWorkAuthorizationRequests
    intent: List work authorization requests
    question: Which employees have requested work authorization or visa support?
  - id: showWorkAuthorizationRequest
    intent: View a work authorization request
    question: What is the status of an employee's work permit request?
  - id: updateWorkAuthorizationRequest
    intent: Update a work authorization request
    question: Can I change or respond to a work authorization request?
  phrasing_ops: 3
  slug: remote-com-work-authorization-api
- baseURL: https://gateway.remote.com
  baseurl_source: declared
  description: OAuth 2.0 authorization endpoints
  name: Remote O Auth API
  phrasing_intents:
  - id: authorize
    intent: Send a company admin to grant access
    question: How does a company admin authorize my partner app to access their Remote account?
  - id: exchangeOAuthToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into a company-scoped access token?
  phrasing_ops: 2
  slug: remote-com-oauth-api
arazzos:
- description: Submit a contract amendment for an employment and track it to a resolved state.
  name: Remote Amend An Employment Contract
  slug: remote-com-amend-contract-workflow
- description: Find an employment's approved time off request and cancel it.
  name: Remote Cancel A Time Off Request
  slug: remote-com-cancel-time-off-workflow
- description: Confirm a country is supported, list its leave policies, and fetch one policy's detail.
  name: Remote Look Up A Country Leave Policy
  slug: remote-com-country-leave-policy-workflow
- description: Create a bonus or commission incentive for an employment and confirm it.
  name: Remote Create An Incentive
  slug: remote-com-create-incentive-workflow
- description: Find an active employee by email, list their payslips, and fetch the latest payslip detail.
  name: Remote Retrieve An Employee Payslip
  slug: remote-com-employee-payslip-workflow
- description: Read the benefit offers schema for an employment, select offers, and upsert the elections.
  name: Remote Enroll An Employee In Benefits
  slug: remote-com-enroll-employee-benefits-workflow
- description: Estimate the loaded cost of a hire, then create the employment once the budget is confirmed.
  name: Remote Estimate Cost Then Hire
  slug: remote-com-estimate-and-hire-workflow
- description: Create an EOR employment, confirm it, and invite the worker to self-serve onboarding.
  name: Remote Hire An EOR Employee
  slug: remote-com-hire-eor-employee-workflow
- description: Submit an offboarding for an employment and confirm it entered review.
  name: Remote Offboard An Employee
  slug: remote-com-offboard-employee-workflow
- description: Create a company, then add an initial department and an admin manager under it.
  name: Remote Onboard A New Company
  slug: remote-com-onboard-company-workflow
- description: Create a time off request, confirm it, and approve or decline it.
  name: Remote Request And Resolve Time Off
  slug: remote-com-request-time-off-workflow
- description: Find the latest issued billing document, confirm it, and pull its line-item breakdown.
  name: Remote Review A Billing Document
  slug: remote-com-review-billing-document-workflow
- description: Find a submitted timesheet for an employment and approve it or send it back.
  name: Remote Review A Timesheet
  slug: remote-com-review-timesheet-workflow
- description: Bulk-create scheduled contractor invoices, then confirm the first schedule.
  name: Remote Schedule Recurring Contractor Invoices
  slug: remote-com-schedule-contractor-invoices-workflow
- description: Run a contractor misclassification check, then act on the recommendation.
  name: Remote Screen A Contractor For Misclassification
  slug: remote-com-screen-contractor-workflow
- description: Create an expense, confirm it, and approve or decline it.
  name: Remote Submit And Resolve An Expense
  slug: remote-com-submit-expense-workflow
- description: Create a COR termination request, confirm it, and submit the termination.
  name: Remote Terminate A Contractor Of Record Engagement
  slug: remote-com-terminate-contractor-workflow
artifact_total: 199
asyncapis:
- description: Remote emits webhook events for nearly every state change across its Companies, Employments, Contractors, Payroll, Billing, Time Off, Timesheets, Benefits, Identity Verification, and SSO surfaces. All
  name: Remote Webhooks
  slug: remote-webhooks-asyncapi
collections:
- collection_type: postman
  name: Remote Benefits API
  slug: postman-remote-benefits-api
- collection_type: postman
  name: Remote Companies API
  slug: postman-remote-companies-api
- collection_type: postman
  name: Remote Contractors API
  slug: postman-remote-contractors-api
- collection_type: postman
  name: Remote Employments API
  slug: postman-remote-employments-api
- collection_type: postman
  name: Remote Files And Custom Fields API
  slug: postman-remote-files-api
- collection_type: postman
  name: Remote OAuth 2.0 API
  slug: postman-remote-oauth-api
- collection_type: postman
  name: Remote Payroll and Billing API
  slug: postman-remote-payroll-billing-api
- collection_type: postman
  name: Remote Time and Attendance API
  slug: postman-remote-time-attendance-api
- collection_type: open
  name: Remote Benefits API
  slug: open-remote-benefits-api
- collection_type: open
  name: Remote Benefits Benefit Offers API
  slug: open-remote-com-benefit-offers-api
- collection_type: open
  name: Remote Benefits Benefit Offers Benefit Renewals API
  slug: open-remote-com-benefit-renewals-api
- collection_type: open
  name: Remote Benefits Benefit Offers Billing Documents API
  slug: open-remote-com-billing-documents-api
- collection_type: open
  name: Remote Benefits Benefit Offers Companies API
  slug: open-remote-com-companies-api
- collection_type: open
  name: Remote Benefits Benefit Offers Company Currencies API
  slug: open-remote-com-company-currencies-api
- collection_type: open
  name: Remote Benefits Benefit Offers Company Managers API
  slug: open-remote-com-company-managers-api
- collection_type: open
  name: Remote Benefits Benefit Offers Company Structure API
  slug: open-remote-com-company-structure-api
- collection_type: open
  name: Remote Benefits Benefit Offers Compliance API
  slug: open-remote-com-compliance-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contract Amendments API
  slug: open-remote-com-contract-amendments-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contract Documents API
  slug: open-remote-com-contract-documents-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contract Eligibility API
  slug: open-remote-com-contract-eligibility-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contractor Currencies API
  slug: open-remote-com-contractor-currencies-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contractor Invoices API
  slug: open-remote-com-contractor-invoices-api
- collection_type: open
  name: Remote Benefits Benefit Offers Contractor Subscriptions API
  slug: open-remote-com-contractor-subscriptions-api
- collection_type: open
  name: Remote Benefits Benefit Offers COR Termination API
  slug: open-remote-com-cor-termination-api
- collection_type: open
  name: Remote Benefits Benefit Offers Cost Calculator API
  slug: open-remote-com-cost-calculator-api
- collection_type: open
  name: Remote Benefits Benefit Offers Countries API
  slug: open-remote-com-countries-api
- collection_type: open
  name: Remote Benefits Benefit Offers Custom Fields API
  slug: open-remote-com-custom-fields-api
- collection_type: open
  name: Remote Benefits Benefit Offers Departments API
  slug: open-remote-com-departments-api
- collection_type: open
  name: Remote Benefits Benefit Offers Employment Contracts API
  slug: open-remote-com-employment-contracts-api
- collection_type: open
  name: Remote Benefits Benefit Offers Employments API
  slug: open-remote-com-employments-api
- collection_type: open
  name: Remote Benefits Benefit Offers Expenses API
  slug: open-remote-com-expenses-api
- collection_type: open
  name: Remote Benefits Benefit Offers Files API
  slug: open-remote-com-files-api
- collection_type: open
  name: Remote Benefits Benefit Offers Identity API
  slug: open-remote-com-identity-api
- collection_type: open
  name: Remote Benefits Benefit Offers Incentives API
  slug: open-remote-com-incentives-api
- collection_type: open
  name: Remote Benefits Benefit Offers Leave Balances API
  slug: open-remote-com-leave-balances-api
- collection_type: open
  name: Remote Benefits Benefit Offers Leave Policies API
  slug: open-remote-com-leave-policies-api
- collection_type: open
  name: Remote Benefits Benefit Offers Magic Links API
  slug: open-remote-com-magic-links-api
- collection_type: open
  name: Remote Benefits Benefit Offers OAuth API
  slug: open-remote-com-oauth-api
- collection_type: open
  name: Remote Benefits Benefit Offers Offboarding API
  slug: open-remote-com-offboarding-api
- collection_type: open
  name: Remote Benefits Benefit Offers Onboarding API
  slug: open-remote-com-onboarding-api
- collection_type: open
  name: Remote Benefits Benefit Offers Payroll Calendars API
  slug: open-remote-com-payroll-calendars-api
- collection_type: open
  name: Remote Benefits Benefit Offers Payslips API
  slug: open-remote-com-payslips-api
- collection_type: open
  name: Remote Benefits Benefit Offers Scheduled Invoices API
  slug: open-remote-com-scheduled-invoices-api
- collection_type: open
  name: Remote Benefits Benefit Offers SSO API
  slug: open-remote-com-sso-api
- collection_type: open
  name: Remote Benefits Benefit Offers Time Off API
  slug: open-remote-com-time-off-api
- collection_type: open
  name: Remote Benefits Benefit Offers Timesheets API
  slug: open-remote-com-timesheets-api
- collection_type: open
  name: Remote Benefits Benefit Offers Travel Letters API
  slug: open-remote-com-travel-letters-api
- collection_type: open
  name: Remote Benefits Benefit Offers Work Authorization API
  slug: open-remote-com-work-authorization-api
- collection_type: open
  name: Remote Companies API
  slug: open-remote-companies-api
- collection_type: open
  name: Remote Contractors API
  slug: open-remote-contractors-api
- collection_type: open
  name: Remote Employments API
  slug: open-remote-employments-api
- collection_type: open
  name: Remote Files And Custom Fields API
  slug: open-remote-files-api
- collection_type: open
  name: Remote OAuth 2.0 API
  slug: open-remote-oauth-api
- collection_type: open
  name: Remote Payroll and Billing API
  slug: open-remote-payroll-billing-api
- collection_type: open
  name: Remote Time and Attendance API
  slug: open-remote-time-attendance-api
common:
- group: design
  href: https://artifacts.apis.io/remote-com/rules/remote-com-rules.yml
  title: ''
  type: Spectral
  url: rules/remote-com-rules.yml
- group: design
  href: https://artifacts.apis.io/remote-com/rules/remote-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/remote-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/remote-com/rules/remote-com-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/remote-com-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/remote-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/remote-com/asyncapi/remote-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/remote-webhooks-asyncapi.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.remote.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.remote.com/docs/changelogs
- group: other
  href: https://artifacts.apis.io/remote-com/hosts/remote-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remote-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/remote-com/integrations/remote-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/remote-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/remote-com/vendors/remote-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remote-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://employ.remote.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://developer.remote.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.remote.com/docs/getting-started-with-remote
- group: other
  href: https://artifacts.apis.io/remote-com/capabilities/remote-com-capability-edges.yml
  title: Remote Business Capability Map
  type: CapabilityMap
  url: capabilities/remote-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/remote-com/overlays/remote-com-benefits-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/remote-com-benefits-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/remote-com/agentic-access/remote-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/remote-com-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/remote-com/packages/remote-com-packages.yml
  title: ''
  type: Packages
  url: packages/remote-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/remote-com/well-known/remote-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remote-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/remote-com/mcp/remote-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remote-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/remote-com/llms/remote-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remote-com-llms.txt
- group: design
  href: https://artifacts.apis.io/remote-com/conformance/remote-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remote-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/remote-com/errors/remote-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/remote-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/remote-com/lifecycle/remote-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remote-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/remote-com/scopes/remote-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/remote-com-scopes.yml
- group: start
  href: https://artifacts.apis.io/remote-com/sandbox/remote-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/remote-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/remote-com/conventions/remote-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/remote-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/remote-com/cli/remote-com-cli.yml
  title: ''
  type: CLI
  url: cli/remote-com-cli.yml
- group: design
  href: https://artifacts.apis.io/remote-com/components/remote-com-components.yml
  title: ''
  type: Components
  url: components/remote-com-components.yml
- group: design
  href: https://artifacts.apis.io/remote-com/data-model/remote-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remote-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/remote-com/security/remote-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remote-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/remote-com/security/remote-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remote-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remote-com/security/remote-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remote-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/remote-com/authentication/remote-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remote-com-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/remote/overview
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-amend-contract-workflow.yml
  title: Remote Amend An Employment Contract
  type: Arazzo
  url: arazzo/remote-com-amend-contract-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-cancel-time-off-workflow.yml
  title: Remote Cancel A Time Off Request
  type: Arazzo
  url: arazzo/remote-com-cancel-time-off-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-country-leave-policy-workflow.yml
  title: Remote Look Up A Country Leave Policy
  type: Arazzo
  url: arazzo/remote-com-country-leave-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-create-incentive-workflow.yml
  title: Remote Create An Incentive
  type: Arazzo
  url: arazzo/remote-com-create-incentive-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-employee-payslip-workflow.yml
  title: Remote Retrieve An Employee Payslip
  type: Arazzo
  url: arazzo/remote-com-employee-payslip-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-enroll-employee-benefits-workflow.yml
  title: Remote Enroll An Employee In Benefits
  type: Arazzo
  url: arazzo/remote-com-enroll-employee-benefits-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-estimate-and-hire-workflow.yml
  title: Remote Estimate Cost Then Hire
  type: Arazzo
  url: arazzo/remote-com-estimate-and-hire-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-hire-eor-employee-workflow.yml
  title: Remote Hire An EOR Employee
  type: Arazzo
  url: arazzo/remote-com-hire-eor-employee-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-offboard-employee-workflow.yml
  title: Remote Offboard An Employee
  type: Arazzo
  url: arazzo/remote-com-offboard-employee-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-onboard-company-workflow.yml
  title: Remote Onboard A New Company
  type: Arazzo
  url: arazzo/remote-com-onboard-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-request-time-off-workflow.yml
  title: Remote Request And Resolve Time Off
  type: Arazzo
  url: arazzo/remote-com-request-time-off-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-review-billing-document-workflow.yml
  title: Remote Review A Billing Document
  type: Arazzo
  url: arazzo/remote-com-review-billing-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-review-timesheet-workflow.yml
  title: Remote Review A Timesheet
  type: Arazzo
  url: arazzo/remote-com-review-timesheet-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-schedule-contractor-invoices-workflow.yml
  title: Remote Schedule Recurring Contractor Invoices
  type: Arazzo
  url: arazzo/remote-com-schedule-contractor-invoices-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-screen-contractor-workflow.yml
  title: Remote Screen A Contractor For Misclassification
  type: Arazzo
  url: arazzo/remote-com-screen-contractor-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-submit-expense-workflow.yml
  title: Remote Submit And Resolve An Expense
  type: Arazzo
  url: arazzo/remote-com-submit-expense-workflow.yml
- group: design
  href: https://artifacts.apis.io/remote-com/arazzo/remote-com-terminate-contractor-workflow.yml
  title: Remote Terminate A Contractor Of Record Engagement
  type: Arazzo
  url: arazzo/remote-com-terminate-contractor-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://remote.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.remote.com
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.remote.com/llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.remote.com/docs/changelogs
- group: operate
  title: ''
  type: StatusPage
  url: https://remote.com/status
- group: auth
  title: ''
  type: Security
  url: https://trust.remote.com
- group: commercial
  title: ''
  type: Pricing
  url: https://remote.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://remote.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.remote.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://remote.com/legal/terms
- group: commercial
  title: ''
  type: Privacy
  url: https://remote.com/legal/privacy
- group: company
  title: ''
  type: Careers
  url: https://remote.com/careers
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/remote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remote-com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/remoteoss
- group: commercial
  href: https://artifacts.apis.io/remote-com/plans/remote-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remote-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/remote-com/rate-limits/remote-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remote-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/remote-com/finops/remote-com-finops.yml
  title: ''
  type: FinOps
  url: finops/remote-com-finops.yml
- group: design
  href: https://artifacts.apis.io/remote-com/rules/remote-com-rules.yml
  title: ''
  type: SpectralRules
  url: rules/remote-com-rules.yml
- group: design
  href: https://artifacts.apis.io/remote-com/vocabulary/remote-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remote-com-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/remote-com/review.yml
  title: ''
  type: Review
  url: review.yml
- group: build
  title: ''
  type: CLI
  url: https://github.com/remoteoss/remote-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/remoteoss/ai-agent-toolkit
- group: build
  title: ''
  type: SDKs
  url: https://github.com/remoteoss/remote-flows
- group: build
  title: ''
  type: SDKs
  url: https://github.com/remoteoss/json-schema-form
- group: build
  title: ''
  type: SDKs
  url: https://github.com/remoteoss/react-url-modal
- group: build
  title: ''
  type: Integrations
  url: https://github.com/remoteoss/remote-for-ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.remote.com/docs/introduction-to-remote-mcp
- group: other
  href: https://artifacts.apis.io/remote-com/compliance/remote-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/remote-com-compliance.yml
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec endpoints like /openapi.json returned 404 on all known hosts.
  evidence:
  - status: 404
    url: https://api.remote.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Remote.com is a global employment platform that lets companies hire, pay, and manage employees and contractors in 90+ countries without setting up local entities. Remote owns in-country legal entities across its EOR footprint and runs its own global payroll and benefits infrastructure rather than reselling third-party providers. The platform layers a developer API, partner OAuth flows, webhooks, a CLI, language SDKs, an AI agent toolkit, and an official MCP server on top of these services so customers and partners can fully automate hiring, onboarding, payroll, benefits, time off, expenses, and offboarding.
examples:
- key_count: 2
  name: Remote Cost Estimate Example
  slug: remote-cost-estimate-example
- key_count: 2
  name: Remote Create Employment Example
  slug: remote-create-employment-example
- key_count: 2
  name: Remote Create Timeoff Example
  slug: remote-create-timeoff-example
- key_count: 4
  name: Remote Employment Onboarding Completed Webhook Example
  slug: remote-employment-onboarding-completed-webhook-example
- key_count: 2
  name: Remote Oauth Token Exchange Example
  slug: remote-oauth-token-exchange-example
finops:
- has_sources: true
  method: derived
  name: Remote Finops
  primary_unit: employee
  service_category: ''
  slug: remote-com-finops
  template: false
image: https://remote.com/favicon.ico
json_schemas:
- name: BillingDocument
  property_count: 10
  slug: remote-billing-document
- name: BenefitOfferCountrySummary
  property_count: 1
  slug: remote-com-benefit-offer-country-summary
- name: BenefitOfferList
  property_count: 1
  slug: remote-com-benefit-offer-list
- name: BenefitRenewalEnvelope
  property_count: 1
  slug: remote-com-benefit-renewal-envelope
- name: BenefitRenewalList
  property_count: 1
  slug: remote-com-benefit-renewal-list
- name: ComplianceProfile
  property_count: 1
  slug: remote-com-compliance-profile
- name: ContractAmendmentCreateRequest
  property_count: 3
  slug: remote-com-contract-amendment-create-request
- name: ContractAmendmentEnvelope
  property_count: 1
  slug: remote-com-contract-amendment-envelope
- name: ContractAmendmentList
  property_count: 1
  slug: remote-com-contract-amendment-list
- name: ContractDocumentEnvelope
  property_count: 1
  slug: remote-com-contract-document-envelope
- name: CorTerminationRequestCreate
  property_count: 4
  slug: remote-com-cor-termination-request-create
- name: CorTerminationRequestEnvelope
  property_count: 1
  slug: remote-com-cor-termination-request-envelope
- name: Country
  property_count: 5
  slug: remote-com-country
- name: CurrencyList
  property_count: 1
  slug: remote-com-currency-list
- name: CustomFieldDefinition
  property_count: 7
  slug: remote-com-custom-field-definition
- name: CustomFieldValue
  property_count: 4
  slug: remote-com-custom-field-value
- name: DepartmentCreateRequest
  property_count: 2
  slug: remote-com-department-create-request
- name: DepartmentEnvelope
  property_count: 1
  slug: remote-com-department-envelope
- name: DepartmentList
  property_count: 1
  slug: remote-com-department-list
- name: EligibilityCheckRequest
  property_count: 2
  slug: remote-com-eligibility-check-request
- name: EligibilityCheckResult
  property_count: 1
  slug: remote-com-eligibility-check-result
- name: EmploymentContractList
  property_count: 1
  slug: remote-com-employment-contract-list
- name: ExpenseCreateRequest
  property_count: 7
  slug: remote-com-expense-create-request
- name: ExpenseEnvelope
  property_count: 1
  slug: remote-com-expense-envelope
- name: ExpenseList
  property_count: 1
  slug: remote-com-expense-list
- name: FileEnvelope
  property_count: 1
  slug: remote-com-file-envelope
- name: Identity
  property_count: 1
  slug: remote-com-identity
- name: IncentiveCreateRequest
  property_count: 7
  slug: remote-com-incentive-create-request
- name: IncentiveEnvelope
  property_count: 1
  slug: remote-com-incentive-envelope
- name: IncentiveList
  property_count: 1
  slug: remote-com-incentive-list
- name: InvoiceEnvelope
  property_count: 1
  slug: remote-com-invoice-envelope
- name: InvoiceList
  property_count: 1
  slug: remote-com-invoice-list
- name: LeavePolicyEnvelope
  property_count: 1
  slug: remote-com-leave-policy-envelope
- name: LeavePolicyList
  property_count: 1
  slug: remote-com-leave-policy-list
- name: MagicLinkRequest
  property_count: 4
  slug: remote-com-magic-link-request
- name: MagicLinkResponse
  property_count: 1
  slug: remote-com-magic-link-response
- name: ManagerCreateRequest
  property_count: 3
  slug: remote-com-manager-create-request
- name: ManagerEnvelope
  property_count: 1
  slug: remote-com-manager-envelope
- name: ManagerList
  property_count: 1
  slug: remote-com-manager-list
- name: OffboardingCreateRequest
  property_count: 5
  slug: remote-com-offboarding-create-request
- name: OffboardingEnvelope
  property_count: 1
  slug: remote-com-offboarding-envelope
- name: PayrollCalendarList
  property_count: 1
  slug: remote-com-payroll-calendar-list
- name: PayslipEnvelope
  property_count: 1
  slug: remote-com-payslip-envelope
- name: PayslipList
  property_count: 1
  slug: remote-com-payslip-list
- name: ReservesStatus
  property_count: 1
  slug: remote-com-reserves-status
- name: ScheduledInvoiceCreate
  property_count: 7
  slug: remote-com-scheduled-invoice-create
- name: ScheduledInvoiceEnvelope
  property_count: 1
  slug: remote-com-scheduled-invoice-envelope
- name: ScheduledInvoiceList
  property_count: 1
  slug: remote-com-scheduled-invoice-list
- name: SsoConfiguration
  property_count: 1
  slug: remote-com-sso-configuration
- name: SubscriptionEnvelope
  property_count: 1
  slug: remote-com-subscription-envelope
- name: SubscriptionList
  property_count: 1
  slug: remote-com-subscription-list
- name: SubscriptionManageRequest
  property_count: 3
  slug: remote-com-subscription-manage-request
- name: TimesheetEnvelope
  property_count: 1
  slug: remote-com-timesheet-envelope
- name: TimesheetList
  property_count: 1
  slug: remote-com-timesheet-list
- name: TravelLetterRequestEnvelope
  property_count: 1
  slug: remote-com-travel-letter-request-envelope
- name: TravelLetterRequestList
  property_count: 1
  slug: remote-com-travel-letter-request-list
- name: WorkAuthorizationRequestEnvelope
  property_count: 1
  slug: remote-com-work-authorization-request-envelope
- name: WorkAuthorizationRequestList
  property_count: 1
  slug: remote-com-work-authorization-request-list
- name: Company
  property_count: 12
  slug: remote-company
- name: Employment
  property_count: 18
  slug: remote-employment
- name: TimeOff
  property_count: 10
  slug: remote-time-off
jsonld:
- class_count: 0
  name: Remote Com Context
  property_count: 10
  slug: remote-com-context
layout: provider
mcp_servers:
- description: 'Remote.com''s official MCP server lets MCP-standard AI agents act on Remote data. Authentication is OAuth 2.0 Authorization Code with PKCE through the normal Remote browser sign-in with Dynamic Client '
  name: Remote MCP Server
  slug: remote
modified: '2026-06-20'
name: Remote
nav: Providers
network: true
overview: 'Remote publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Webhooks, Benefit Offers API, Benefit Renewals API, and 37 more. Tagged areas include Global Payroll, Employer of Record, Contractor Management, Contractor of Record, and PEO.


  The Remote catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Remote''s developer surface includes API reference, getting-started guide, sandbox, CLI, authentication, changelog, pricing, and 73 more developer resources.'
plans:
- name: Remote Plans Pricing
  plan_count: 6
  slug: remote-com-plans-pricing
- name: Remote Price Estimates
  plan_count: 0
  slug: remote-com-price-estimates
random_paper: 16
rate_limits:
- limit_count: 2
  name: Remote Rate Limits
  slug: remote-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Remote — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: remote-com-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Remote — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: remote-com-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Remote API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: remote-com-rules
scopes:
- name: Remote Scopes
  scope_count: 74
  slug: remote-com-scopes
  summary_line: 74 scopes · authorizationCode/clientCredentials/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.06
      facet: regulatory
      mean: 18.8
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 72.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.59
  coverage:
    artifact_dirs: 48
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 68.3
    developer_ergonomics: 91.3
    discoverability: 71.7
    operational_transparency: 66.7
  previous_composite: 77.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/remote-com/remote-com-2026-06-20T192847.png
security:
- kind: authentication
  name: Remote Authentication
  slug: remote-com-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Remote Domain Security
  slug: remote-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Remote Vulnerability Disclosure
  slug: remote-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Remote Trust Center
  slug: remote-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
skill_count: 5
skills:
- name: remote-com-bulk-create-scheduled-invoices
  slug: remote-com-bulk-create-scheduled-invoices
  url: https://artifacts.apis.io/remote-com/skills/remote-com-bulk-create-scheduled-invoices.md
- name: remote-com-create-and-approve-expense
  slug: remote-com-create-and-approve-expense
  url: https://artifacts.apis.io/remote-com/skills/remote-com-create-and-approve-expense.md
- name: remote-com-create-and-show-company
  slug: remote-com-create-and-show-company
  url: https://artifacts.apis.io/remote-com/skills/remote-com-create-and-show-company.md
- name: remote-com-manage-contractor-subscription
  slug: remote-com-manage-contractor-subscription
  url: https://artifacts.apis.io/remote-com/skills/remote-com-manage-contractor-subscription.md
- name: remote-com-onboarding
  slug: remote-com-onboarding
  url: https://artifacts.apis.io/remote-com/skills/remote-com-onboarding.md
slug: remote-com
tags:
- Global Payroll
- Employer of Record
- Contractor Management
- Contractor of Record
- PEO
- HRIS
- Recruiting
- Benefits
- Employment
- Human Resources
- Compliance
- Workforce
- MCP
- AI Agents
- Payroll
- Employee Benefits
- Applicative Saas
- Equity Compensation
- Stock Options
- Legal Operations
- Global Compliance
- Cap Table
website: https://remote.com
---
