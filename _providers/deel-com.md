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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 261
  human_in_the_loop: 1
  name: Deel Agentic Access
  operation_count: 551
  slug: deel-com-agentic-access
  summary_line: 551 operations · 261 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Candidate records and resume attachments
  name: Deel Candidates API
  phrasing_intents:
  - id: candidates_addCandidate-v2026-01-01
    intent: Add a contractor candidate outside an ATS
    question: How do I add a contractor candidate to Deel without using an applicant tracking system?
  phrasing_ops: 1
  slug: deel-com-candidates-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: IC and EOR contract list and detail
  name: Deel Contracts API
  phrasing_intents:
  - id: contracts_updateICContract
    intent: Set an external ID on a contractor contract
    question: How do I link an employee number or ERP key to a contractor contract?
  - id: contracts_getContract
    intent: Get a contractor contract
    question: How do I see the full details of one contractor contract?
  - id: contracts_approveAnEquityExercise-v2026-01-01
    intent: Approve or reject an equity exercise
    question: How do I approve an equity exercise a contractor submitted?
  - id: contracts_createICContract
    intent: Create a contractor contract
    question: How do I create a new contractor contract and invite the worker to sign?
  - id: contracts_getContracts
    intent: List contractor contracts
    question: Which contractor contracts are still pending or have a specific status?
  - id: contracts_createARequestToExerciseEquity-v2026-01-01
    intent: Request to exercise equity
    question: How do I exercise stock options for a contractor?
  - id: contracts_createWorkStatementPaymentPolicy-v2026-09-07
    intent: Create a work statement payment policy
    question: How do I define a reusable payment cycle for work statements?
  - id: contracts_getWorkStatementPaymentPolicies-v2026-09-07
    intent: List work statement payment policies
    question: What payment cycles are configured for work statements in my organization?
  phrasing_ops: 16
  slug: deel-com-contracts-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: Device provisioning and equipment lifecycle
  name: Deel IT API
  phrasing_intents:
  - id: getDeelItAssets
    intent: List IT equipment assets
    question: Which laptops and phones has Deel IT issued to my team?
  - id: createAssetOrder
    intent: Order IT equipment for a worker
    question: How do I order a laptop and phone for a new hire?
  phrasing_ops: 2
  slug: deel-com-deel-it-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: Payroll cycles and events for Global Payroll legal entities
  name: Deel Global Payroll API
  phrasing_intents:
  - id: getPayrollEvents
    intent: List payroll events
    question: What payroll cycles have been run for my legal entity?
  - id: getPayrollEvent
    intent: Get a payroll event
    question: How do I view the details of one payroll event?
  phrasing_ops: 2
  slug: deel-com-global-payroll-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: Global Payroll employee hiring
  name: Deel GP Hiring API
  phrasing_intents:
  - id: createGpContract
    intent: Hire a direct employee on Global Payroll
    question: How do I hire a contractor as a direct employee on a legal entity?
  phrasing_ops: 1
  slug: deel-com-gp-hiring-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Countries, currencies, job titles, seniority levels, time-off types
  name: Deel Lookups API
  phrasing_intents:
  - id: lookups_getJobTitles
    intent: List job titles
    question: What job titles can I assign to contractors?
  - id: lookups_getCountries
    intent: List supported countries
    question: Which countries does the platform support for contractors?
  - id: lookups_getLookups-v2026-01-01
    intent: Get reference lookup data
    question: What currencies, countries and entity types can I use in DEEL?
  - id: lookups_getSeniorityLevels
    intent: List seniority levels
    question: What seniority levels are available for contractors?
  - id: lookups_getCurrencies
    intent: List supported currencies
    question: Which currencies can I pay contractors in?
  - id: lookups_getTimeOffTypes
    intent: List time-off types
    question: What time-off types can contractors register?
  phrasing_ops: 6
  slug: deel-com-lookups-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Manager directory for the organization
  name: Deel Managers API
  phrasing_intents:
  - id: managers_createManager
    intent: Add a manager to the organization
    question: How do I add a new manager to my organization?
  - id: managers_getManagers
    intent: List managers in the organization
    question: Who are the managers in my organization?
  - id: managers_generateMagicLinkForManagerLogin-v2026-01-01
    intent: Generate a magic login link for a manager
    question: Can I send a manager a magic link to log in without credentials?
  phrasing_ops: 3
  slug: deel-com-managers-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Milestone-based contract deliverables
  name: Deel Milestones API
  phrasing_intents:
  - id: milestones_createContractMilestone
    intent: Add a payment milestone to a contract
    question: How do I add a new payment milestone to a milestone-based contract?
  - id: milestones_getContractMilestones
    intent: List a contract's payment milestones
    question: What payment milestones are set up on a milestone-based contract?
  - id: milestones_deleteContractMilestone
    intent: Delete a milestone from a contract
    question: Can I permanently delete a milestone from a contract?
  - id: milestones_getContractMilestoneById
    intent: Get one milestone on a contract
    question: What amount and status does one milestone on a contract have?
  phrasing_ops: 4
  slug: deel-com-milestones-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Organization profile, child organizations, structure, departments, groups
  name: Deel Organizations API
  phrasing_intents:
  - id: organizations_addChildOrganizationAdmins-v2026-10-12
    intent: Add admins to child organizations
    question: How do I make several new team members admins of the child companies I manage?
  - id: organizations_createDealRegistration-v2026-09-30
    intent: Register a prospective end client
    question: How do I claim a prospective end client as my partner account?
  - id: organizations_createChildOrgSessionToken-v2026-07-14
    intent: Get a session token for a child org
    question: How do I get a short-lived session token for a child organization?
  - id: organizations_createOrganizationChild
    intent: Create a child organization
    question: Can I create a child organization for a new team from my own software?
  - id: organizations_CreateOrganizationRole-v2026-01-01
    intent: Create a custom role
    question: How do I create a custom role for my organization?
  - id: organizations_getTheRolesOfTheCurrentOrganization-v2026-01-01
    intent: List roles in the current organization
    question: What roles are defined in my organization?
  - id: organizations_getOrganizations
    intent: Get my organization's details
    question: What are the details of the organization my token belongs to?
  - id: organizations_getTeams-v2026-01-01
    intent: List teams in my organization
    question: Which teams exist in my organization?
  phrasing_ops: 11
  slug: deel-com-organizations-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: US paystubs
  name: Deel Paystubs API
  phrasing_intents:
  - id: getPaystubs
    intent: List a worker's paystubs
    question: Can I get a US worker's paystubs with state and federal tax breakdowns?
  phrasing_ops: 1
  slug: deel-com-paystubs-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Unified directory across IC, EOR, and direct employees
  name: Deel People API
  phrasing_intents:
  - id: people_createADirectEmployee-v2026-01-01
    intent: Create a direct employee
    question: How do I add a new employee hired under my own legal entity?
  - id: people_getPeople
    intent: List people in the organization
    question: How do I list everyone in my organization's people directory?
  - id: people_createPersonWithoutContract
    intent: Add a person without a contract
    question: Can I add someone to the people directory before they have a contract?
  - id: people_getMyCurrentPersonalProfile-v2026-01-01
    intent: Get my own profile
    question: What personal details are stored for the user who made the request?
  - id: people_getPersonById
    intent: Get a person by ID
    question: How do I look up one person's full profile by their public ID?
  - id: people_updatePersonWorkingLocation
    intent: Set a worker's working location
    question: How do I record where an employee works?
  phrasing_ops: 6
  slug: deel-com-people-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: Time tracking shifts for Global Payroll employees
  name: Deel Time Tracking API
  phrasing_intents:
  - id: getShifts
    intent: List a worker's time tracking shifts
    question: How many hours has a worker logged in time tracking?
  - id: createShift
    intent: Record a worker's time tracking shift
    question: How do I log a worker's hours in time tracking?
  - id: timeTracking_createTimeTrackingShiftRate
    intent: Create a time tracking shift rate
    question: How do I set a new hourly rate for time tracking?
  - id: timeTracking_getTimeTrackingShiftRates
    intent: List time tracking shift rates
    question: What shift rates are configured for time tracking?
  - id: timeTracking_deleteTimeTrackingShiftRateByExternalId
    intent: Delete a time tracking shift rate
    question: How do I remove a shift rate from time tracking?
  - id: timeTracking_getTimeTrackingShiftRateByExternalId
    intent: Get a time tracking shift rate by external ID
    question: What is the rate and type of a shift rate?
  - id: timeTracking_updateTimeTrackingShiftRateByExternalId
    intent: Update a time tracking shift rate
    question: Can I change the value of an existing shift rate?
  - id: timeTracking_getTimeTrackingTimesheetsUploadUrl
    intent: Get a URL to upload a timesheet
    question: How do I upload a timesheet file for payroll?
  phrasing_ops: 10
  slug: deel-com-time-tracking-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Submit, approve, and manage contractor timesheets
  name: Deel Timesheets API
  phrasing_intents:
  - id: timesheets_createTimesheet
    intent: Record hours worked on a timesheet
    question: How do I record hours an hourly contractor worked?
  - id: timesheets_getTimesheets
    intent: List timesheets
    question: Which timesheets have been submitted in my account?
  - id: timesheets_createTimesheetReview
    intent: Review a timesheet (legacy)
    question: Can I approve a timesheet through the older review endpoint?
  - id: timesheets_deleteTimesheetById-v2026-01-01
    intent: Delete a timesheet entry
    question: Can I permanently delete a timesheet entry?
  - id: timesheets_getTimesheetById-v2026-01-01
    intent: Get a timesheet entry
    question: What hours and status does a specific timesheet entry show?
  - id: timesheets_updateATimesheetEntry-v2026-01-01
    intent: Edit a timesheet entry
    question: Can I fix a typo in a timesheet entry?
  - id: timesheets_getTimesheetById
    intent: Get a timesheet entry (legacy)
    question: Can I fetch a timesheet entry with the older endpoint?
  - id: timesheets_updateTimesheet
    intent: Update a timesheet
    question: How do I edit hours recorded on a timesheet?
  phrasing_ops: 11
  slug: deel-com-timesheets-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: Create, list, update, and delete webhook subscriptions
  name: Deel Webhooks API
  phrasing_intents:
  - id: webhooks_createWebhook
    intent: Create a webhook subscription
    question: How do I start receiving webhook events for new hires?
  - id: webhooks_getWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are configured for my organization?
  - id: webhooks_deleteWebhook
    intent: Delete a webhook subscription
    question: How do I permanently remove a webhook I no longer need?
  - id: webhooks_getWebhook
    intent: Retrieve a webhook subscription
    question: What events and status does a specific webhook have?
  - id: webhooks_updateWebhook
    intent: Update a webhook subscription
    question: How do I stop a webhook from delivering events without deleting it?
  - id: webhooks_getWebhookEvents
    intent: List webhook event types
    question: Which event types can I subscribe a webhook to?
  phrasing_ops: 6
  slug: deel-com-webhooks-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_employees API from Deel — 1 operation(s) for subpackage_employees.
  name: Deel Subpackage Employees API
  phrasing_intents:
  - id: get-employee-from-organization-integrated-with-external-benefits-vendor-v-2026-01-01
    intent: Get a benefits-eligible employee
    question: Can I pull an employee's profile and contract from a legal entity with an external benefits vendor?
  phrasing_ops: 1
  slug: deel-com-subpackage-employees-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_enrollments API from Deel — 1 operation(s) for subpackage_enrollments.
  name: Deel Subpackage Enrollments API
  phrasing_intents:
  - id: enroll-an-employee-in-a-401-k-plan-v-2026-01-01
    intent: Enroll an employee in a 401(k) plan
    question: How do I enroll a contractor in a 401(k) plan?
  - id: get-enrollment-settings-from-an-employee-in-a-401-k-plan-v-2026-01-01
    intent: Get an employee's 401(k) enrollment settings
    question: What are the 401(k) enrollment settings for a contractor on a given plan?
  phrasing_ops: 2
  slug: deel-com-subpackage-enrollments-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_payroll API from Deel — 2 operation(s) for subpackage_payroll.
  name: Deel Subpackage Payroll API
  phrasing_intents:
  - id: get-pay-stub-from-employees-from-organization-integrated-with-external-benefits-vendor-v-2026-01-01
    intent: Get pay stubs from a benefits-integrated legal entity
    question: How do I pull pay stubs for employees of a legal entity that uses an external benefits vendor?
  - id: get-year-to-date-pay
    intent: Get year-to-date pay for benefits-integrated entity
    question: How much have employees of a benefits-integrated legal entity earned year to date?
  phrasing_ops: 2
  slug: deel-com-subpackage-payroll-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_paystubs API from Deel — 1 operation(s) for subpackage_paystubs.
  name: Deel Subpackage Paystubs API
  phrasing_intents:
  - id: get-paystubs-from-legal-entity-integrated-with-external-benefits-vendor-v-2026-01-01
    intent: List paystubs for a benefits-integrated legal entity
    question: Can I pull paystubs for a legal entity that uses an external benefits vendor?
  phrasing_ops: 1
  slug: deel-com-subpackage-paystubs-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_plans401K API from Deel — 5 operation(s) for subpackage_plans401k.
  name: Deel Subpackage Plans401 K API
  phrasing_intents:
  - id: activate-the-401-k-integration-for-the-legal-entity-v-2026-01-01
    intent: Activate 401(k) for a legal entity
    question: How do I turn on the 401(k) plan for a legal entity?
  - id: clean-up-plan-for-a-given-legal-entity-v-2026-01-01
    intent: Clean up a legal entity's 401(k) plan
    question: How do I clean up the 401(k) plan for a legal entity?
  - id: create-401-k-plan-for-legal-entity-v-2026-01-01
    intent: Create a 401(k) plan for a legal entity
    question: How do I set up a new 401(k) plan for a legal entity?
  - id: get-401-k-plans-for-legal-entity-v-2026-01-01
    intent: List 401(k) plans for a legal entity
    question: What 401(k) plans exist for a legal entity?
  - id: update-401-k-plan-v-2026-01-01
    intent: Update a 401(k) plan
    question: How do I change an existing 401(k) plan?
  phrasing_ops: 5
  slug: deel-com-subpackage-plans401k-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The subpackage_serviceProviderConfig API from Deel — 1 operation(s) for subpackage_serviceproviderconfig.
  name: Deel Subpackage Service Provider Config API
  phrasing_intents:
  - id: get-service-provider-config
    intent: Get the service provider configuration
    question: What service provider configuration does my account use?
  phrasing_ops: 1
  slug: deel-com-subpackage-serviceproviderconfig-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The accounting API from Deel — 7 operation(s) for accounting.
  name: Deel Accounting API
  phrasing_intents:
  - id: accounting_getBillingInvoiceDownloadLink-v2026-01-01
    intent: Download an invoice as a PDF
    question: How do I get a PDF of an invoice for my books?
  - id: accounting_getInvoiceById-v2026-01-01
    intent: Get one invoice's details
    question: What are the details of a specific invoice?
  - id: accounting_retrieveAPaymentBreakdown-v2026-01-01
    intent: Break down a payment into invoices
    question: Which invoices made up a payment to Deel?
  - id: accounting_retrieveDeelInvoices-v2026-01-01
    intent: List Deel platform fee invoices
    question: What invoices does Deel send for platform fees?
  - id: accounting_retrieveInvoices-v2026-01-01
    intent: List my invoices
    question: Which invoices have I received?
  - id: accounting_retrievePaymentReceipts-v2027-01-01
    intent: List payments made to Deel
    question: What payments have I made to Deel?
  - id: accounting_retrieveRefundStatements-v2026-04-30
    intent: List refund statements
    question: What refunds has Deel issued?
  phrasing_ops: 7
  slug: deel-com-accounting-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to ATS.
  name: Deel Ats API
  phrasing_intents:
  - id: ats_addNoteToACandidate-v2026-01-01
    intent: Add a note to a candidate
    question: How do I leave feedback on a candidate that applies to all their applications?
  - id: ats_getInterviewTranscript-v2026-10-16
    intent: Get an interview transcript
    question: Can I read the transcript of an interview that was recorded?
  - id: ats_listApplicationFeedbacks-v2026-07-02
    intent: List feedback for one application
    question: What feedback has the hiring panel given on a single application?
  - id: ats_listFeedbacks-v2026-09-18
    intent: List interview and evaluation feedback
    question: Which reviewers still owe interview feedback across the whole organization?
  - id: ats_listJobInterviewPlanStages-v2026-09-18
    intent: List a job's interview plan stages
    question: How many applications are in each stage of a job's interview plan?
  - id: ats_listInterviews-v2026-06-03
    intent: List interviews
    question: Which interviews did a given interviewer conduct?
  - id: ats_listOpenings-v2026-06-15
    intent: List job openings
    question: Which headcount openings are still unfilled?
  - id: ats_retrieveAListOfAtsHires-v2026-10-01
    intent: List hires from the ATS
    question: Which ATS applications were hired into HRIS profiles?
  phrasing_ops: 17
  slug: deel-com-ats-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsApplications API from Deel — 4 operation(s) for atsapplications.
  name: Deel Ats Applications API
  phrasing_intents:
  - id: atsApplications_retrieveAtsApplication-v2026-01-01
    intent: Get one application's stage history
    question: How did a candidate move through each interview stage?
  - id: atsApplications_addNoteToAnApplication-v2026-01-01
    intent: Add a note to an application
    question: How do I annotate a candidate's application?
  - id: atsApplications_associateApplicationWithAnInterviewPlanStage-v2026-01-01
    intent: Move an application to an interview stage
    question: How do I advance a candidate to the next interview stage?
  - id: atsApplications_createAtsApplication-v2026-01-01
    intent: Create an application for a candidate
    question: How do I create an application for a candidate who already exists?
  - id: atsApplications_retrieveAListOfAtsApplications-v2026-01-01
    intent: List applications in the hiring pipeline
    question: Which candidates are stuck in a particular stage?
  phrasing_ops: 5
  slug: deel-com-atsapplications-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsApplicationSources API from Deel — 1 operation(s) for atsapplicationsources.
  name: Deel Ats Application Sources API
  phrasing_intents:
  - id: atsApplicationSources_retrieveAListOfAtsApplicationSources
    intent: List applicant source slugs from the ATS
    question: Which applicant source slugs are configured in the applicant tracking system?
  phrasing_ops: 1
  slug: deel-com-atsapplicationsources-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsAttachments API from Deel — 1 operation(s) for atsattachments.
  name: Deel Ats Attachments API
  phrasing_intents:
  - id: atsAttachments_retrievePaginatedListOfAtsAttachmentFiles-v2026-01-01
    intent: List files attached to an ATS record
    question: How do I get the documents attached to a job requisition?
  phrasing_ops: 1
  slug: deel-com-atsattachments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsCandidates API from Deel — 2 operation(s) for atscandidates.
  name: Deel Ats Candidates API
  phrasing_intents:
  - id: atsCandidates_createAtsCandidate-v2026-01-01
    intent: Add a candidate to the ATS
    question: How do I add a person to the applicant tracking system before they apply to a job?
  - id: atsCandidates_retrievePaginatedListOfAtsCandidates-v2026-01-01
    intent: List ATS candidates
    question: Which candidates are in the applicant tracking system?
  - id: atsCandidates_createCandidateTags-v2026-02-27
    intent: Replace a candidate's tags
    question: How do I replace all the tags on a candidate?
  phrasing_ops: 3
  slug: deel-com-atscandidates-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsDepartments API from Deel — 1 operation(s) for atsdepartments.
  name: Deel Ats Departments API
  phrasing_intents:
  - id: atsDepartments_retrieveAListOfAtsDepartments
    intent: List ATS departments
    question: What departments are configured in our ATS?
  phrasing_ops: 1
  slug: deel-com-atsdepartments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsEmailTemplates API from Deel — 1 operation(s) for atsemailtemplates.
  name: Deel Ats Email Templates API
  phrasing_intents:
  - id: atsEmailTemplates_retrieveAListOfPublishedAtsEmailTemplates-v2026-02-11
    intent: List published ATS email templates
    question: Which email templates are published for our applicant tracking system?
  phrasing_ops: 1
  slug: deel-com-atsemailtemplates-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsEmploymentTypes API from Deel — 1 operation(s) for atsemploymenttypes.
  name: Deel Ats Employment Types API
  phrasing_intents:
  - id: atsEmploymentTypes_retrieveAListOfAtsEmploymentTypes
    intent: List employment types for the ATS
    question: What employment type IDs can I use when creating a job?
  phrasing_ops: 1
  slug: deel-com-atsemploymenttypes-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsHiringMembers API from Deel — 1 operation(s) for atshiringmembers.
  name: Deel Ats Hiring Members API
  phrasing_intents:
  - id: atsHiringMembers_retrieveAtsHiringMembers
    intent: List hiring members in the ATS
    question: Which recruiters, hiring managers and interviewers are set up in our ATS?
  phrasing_ops: 1
  slug: deel-com-atshiringmembers-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsJobPostings API from Deel — 3 operation(s) for atsjobpostings.
  name: Deel Ats Job Postings API
  phrasing_intents:
  - id: atsJobPostings_retrieveAListOfAtsJobPostings
    intent: List job postings on a job board
    question: Which job postings are published on a particular job board?
  - id: atsJobPostings_retrieveAtsJobPosting
    intent: Get one job posting
    question: How do I look up a single job posting by its ID?
  - id: atsJobPostings_retrieveAtsJobPostings-v2026-04-10
    intent: List all job postings
    question: Can I list every job posting across my organization?
  phrasing_ops: 3
  slug: deel-com-atsjobpostings-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsJobs API from Deel — 1 operation(s) for atsjobs.
  name: Deel Ats Jobs API
  phrasing_intents:
  - id: atsJobs_createAtsJob
    intent: Create an ATS job
    question: How do I create a new job in the applicant tracking system?
  - id: atsJobs_retrieveAListOfAtsJobs
    intent: List jobs in the ATS
    question: Which jobs are in my applicant tracking system?
  phrasing_ops: 2
  slug: deel-com-atsjobs-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsLocations API from Deel — 1 operation(s) for atslocations.
  name: Deel Ats Locations API
  phrasing_intents:
  - id: atsLocations_retrieveAListOfAtsLocations-v2026-01-01
    intent: List ATS work locations
    question: Which work locations are set up in our applicant tracking system?
  phrasing_ops: 1
  slug: deel-com-atslocations-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsOffers API from Deel — 1 operation(s) for atsoffers.
  name: Deel Ats Offers API
  phrasing_intents:
  - id: atsOffers_retrieveAListOfAtsOffers-v2026-01-01
    intent: List offers made to applicants
    question: Which job offers have been made to applicants in my organization?
  phrasing_ops: 1
  slug: deel-com-atsoffers-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsReasons API from Deel — 1 operation(s) for atsreasons.
  name: Deel Ats Reasons API
  phrasing_intents:
  - id: atsReasons_retrievePaginatedListOfAtsRejectionArchivationReasons-v2026-01-01
    intent: List applicant tracking rejection reasons
    question: What rejection reasons can I use when archiving a candidate?
  phrasing_ops: 1
  slug: deel-com-atsreasons-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The atsTags API from Deel — 1 operation(s) for atstags.
  name: Deel Ats Tags API
  phrasing_intents:
  - id: atsTags_listTags-v2026-02-27
    intent: List candidate tags
    question: What tags are used to categorize candidates in my ATS?
  phrasing_ops: 1
  slug: deel-com-atstags-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Clearance requests.
  name: Deel Clearance Requests API
  phrasing_intents:
  - id: clearanceRequests_decideAClearanceRequest-v2026-09-17
    intent: Approve or reject items on a clearance request
    question: How do I accept or reject the quotes on a clearance request?
  - id: clearanceRequests_cancelAClearanceRequest-v2026-09-15
    intent: Cancel a clearance request
    question: How do I cancel a clearance request that hasn't been quoted yet?
  - id: clearanceRequests_clearItAsset-v2026-09-17
    intent: Retire an asset for resale or erasure
    question: How do I retire an old device for resale or certified data erasure?
  - id: clearanceRequests_listClearanceRequests-v2026-09-16
    intent: List clearance requests
    question: Which devices have we cleared for resale?
  - id: clearanceRequests_retrieveAClearanceRequest-v2026-09-15
    intent: Review a clearance request's items
    question: What is each asset worth on a clearance request?
  phrasing_ops: 5
  slug: deel-com-clearancerequests-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Consent.
  name: Deel Consent API
  phrasing_intents:
  - id: consent_createConsentToken-v2026-01-01
    intent: Create a consent token for third-party connections
    question: How do I generate a consent token so a third-party service can connect on behalf of my organization?
  phrasing_ops: 1
  slug: deel-com-consent-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The contractorAmendments API from Deel — 1 operation(s) for contractoramendments.
  name: Deel Contractor Amendments API
  phrasing_intents:
  - id: contractorAmendments_getContractAmendments
    intent: List amendments to a contractor contract
    question: What amendments have been made to a contractor's contract?
  - id: contractorAmendments_createContractAmendment
    intent: Amend a contractor contract
    question: How do I change the details of a signed contractor contract?
  phrasing_ops: 2
  slug: deel-com-contractoramendments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The contractorHiring API from Deel — 6 operation(s) for contractorhiring.
  name: Deel Contractor Hiring API
  phrasing_intents:
  - id: contractorHiring_createContractDocument
    intent: Attach a file to a contract
    question: How do I attach a signed contract document to a contractor's agreement?
  - id: contractorHiring_getContractInvite
    intent: Get a contractor's signing link
    question: Where can I get the link a contractor uses to sign their contract?
  - id: contractorHiring_getContractPreview
    intent: Preview a contractor contract
    question: Can I see what a contractor's contract will look like before sending it?
  - id: contractorHiring_getContractInvitations
    intent: Remove a contractor's signing invite
    question: How do I cancel a contractor's pending signing invitation?
  - id: contractorHiring_createContractInvitation
    intent: Send a contractor contract to sign
    question: How do I send a contractor's contract to them for signature?
  - id: contractorHiring_getContractPaymentCycles
    intent: Get a contractor's payment dates
    question: When are the payments scheduled for a contractor's contract?
  - id: contractorHiring_createContractSignature
    intent: Sign a contractor contract
    question: How do I sign a contractor's contract on behalf of the employer?
  phrasing_ops: 7
  slug: deel-com-contractorhiring-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The costCalculator API from Deel — 1 operation(s) for costcalculator.
  name: Deel Cost Calculator API
  phrasing_intents:
  - id: costCalculator_getEmploymentCost
    intent: Calculate global EOR employment costs
    question: How much will it cost to hire an employee through an Employer of Record in a given country?
  phrasing_ops: 1
  slug: deel-com-costcalculator-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Cost Centers.
  name: Deel Cost Centers API
  phrasing_intents:
  - id: costCenters_assignCostCentersToAnEmploymentContract-v2026-01-01
    intent: Assign cost centers to an employment contract
    question: How do I assign cost centers to a contractor's employment contract?
  - id: costCenters_getLegalEntityCostCenters
    intent: List cost centers for a legal entity
    question: Which cost centers are set up for a given legal entity?
  - id: costCenters_syncCostCentersForLegalEntity-v2026-01-01
    intent: Sync a legal entity's cost centers
    question: How do I update a legal entity's cost centers to match our accounting system?
  phrasing_ops: 3
  slug: deel-com-costcenters-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The customFieldsContracts API from Deel — 4 operation(s) for customfieldscontracts.
  name: Deel Custom Fields Contracts API
  phrasing_intents:
  - id: customFieldsContracts_deleteContractCustomField
    intent: Clear a custom field value on a contract
    question: How do I remove a custom field value from a contract?
  - id: customFieldsContracts_getCustomField
    intent: Get a contract custom field definition
    question: What type and settings does a contract custom field have?
  - id: customFieldsContracts_listContractCustomFields
    intent: List all contract custom field definitions
    question: Which custom field types are configured for contracts in my organization?
  - id: customFieldsContracts_getContractCustomFields
    intent: Get custom field values on a contract
    question: What values are filled in on a contract's custom fields?
  - id: customFieldsContracts_putContractCustomField
    intent: Set custom field values on a contract
    question: How do I set custom field values on a contract?
  phrasing_ops: 5
  slug: deel-com-customfieldscontracts-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The customFieldsPeople API from Deel — 4 operation(s) for customfieldspeople.
  name: Deel Custom Fields People API
  phrasing_intents:
  - id: customFieldsPeople_deletePersonCustomField
    intent: Delete a worker's custom field value
    question: How do I remove a custom field value from a worker's record?
  - id: customFieldsPeople_getPersonCustomField
    intent: Get a worker custom field definition
    question: What are the settings of a specific custom field on people?
  - id: customFieldsPeople_getCustomFields
    intent: List custom fields for people
    question: Which custom fields are configured for people in my organization?
  - id: customFieldsPeople_getPersonCustomFields
    intent: Get a worker's custom field values
    question: What custom field values are set on a worker?
  - id: customFieldsPeople_putPersonCustomField
    intent: Set or update a worker's custom field value
    question: How do I set a custom field value on a worker?
  phrasing_ops: 5
  slug: deel-com-customfieldspeople-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The deelAsAService API from Deel — 2 operation(s) for deelasaservice.
  name: Deel Deel As A Service API
  phrasing_intents:
  - id: deelAsAService_getEorEmployeePayslips-v2026-01-01
    intent: List payslips for an EOR employee
    question: What payslips have been issued to an EOR employee?
  - id: deelAsAService_patchEORBankAccount-v2026-01-01
    intent: Update an EOR employee's bank account
    question: How do I change the bank account details for an EOR employee?
  phrasing_ops: 2
  slug: deel-com-deelasaservice-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Documents.
  name: Deel Documents API
  phrasing_intents:
  - id: documents_addLegalEntityRegistrationDocumentFiles-v2026-08-17
    intent: Add files to an incomplete registration document
    question: How do I attach a missing page to a registration document still under review?
  - id: documents_deleteLegalEntityRegistrationDocument-v2026-08-17
    intent: Withdraw a registration document submission
    question: Can I withdraw a registration document I submitted by mistake?
  - id: documents_getLegalEntityRegistrationDocument-v2026-08-17
    intent: Get a legal entity's registration document submission
    question: What files and review status does a legal entity have on a registration document?
  - id: documents_resubmitLegalEntityRegistrationDocument-v2026-08-17
    intent: Replace files on a rejected registration document
    question: How do I fix a registration document that was rejected and upload new files?
  - id: documents_createOrganizationSecureVaultFolder-v2026-08-05
    intent: Create a folder in the organization secure vault
    question: How do I create a new folder inside the organization secure vault?
  - id: documents_deleteLegalEntityRegistrationDocumentFiles-v2026-08-17
    intent: Remove specific files from a registration document
    question: How do I remove a single page from a registration document without withdrawing it?
  - id: documents_deleteOrganizationSecureVaultFile-v2026-08-05
    intent: Delete a file from the organization secure vault
    question: How do I delete an obsolete draft file from the organization secure vault?
  - id: documents_deleteOrganizationSecureVaultFolder-v2026-08-05
    intent: Delete an organization secure vault folder
    question: How do I delete a temporary folder from the organization secure vault?
  phrasing_ops: 18
  slug: deel-com-documents-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Employee Information.
  name: Deel Employee Information API
  phrasing_intents:
  - id: employeeInformation_employeeAdditionalInfoTemplate-v2026-01-01
    intent: Get the onboarding fields for a contract type and country
    question: Which additional information fields must I collect for an Employer of Record worker in Spain?
  phrasing_ops: 1
  slug: deel-com-employeeinformation-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eor API from Deel — 6 operation(s) for eor.
  name: Deel Eor API
  phrasing_intents:
  - id: eor_acknowledgeAssignmentAgreement-v2026-01-01
    intent: Acknowledge a project assignment agreement
    question: How does an employee accept their project assignment agreement?
  - id: eor_getAdditionalInformation-v2026-09-18
    intent: Read additional information on an EOR agreement
    question: What additional information was saved on my EOR employee agreement?
  - id: eor_getAmendmentDataPointsConfigurationByCountry-v2026-05-06
    intent: Get amendment data point settings per country
    question: Which amendment data points are enabled in a given country?
  - id: eor_getEmployeeAgreementDraftPreview-v2026-01-01
    intent: Preview an employee agreement draft
    question: How do I generate a draft PDF of the employee agreement?
  - id: eor_modifyBankAccountForAnEorEmployee-v2026-08-19
    intent: Change an EOR employee's bank account
    question: How do I update an employee's bank account details?
  - id: eor_rejectEorQuote-v2026-09-10
    intent: Reject an EOR quote
    question: Can I turn down an EOR contract quote?
  phrasing_ops: 6
  slug: deel-com-eor-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorAmendments API from Deel — 9 operation(s) for eoramendments.
  name: Deel Eor Amendments API
  phrasing_intents:
  - id: eorAmendments_acceptContractAmendment
    intent: Accept a pending amendment on an EOR contract
    question: How do I approve an amendment a client proposed on an EOR worker contract?
  - id: eorAmendments_deleteContractAmendment
    intent: Cancel a pending EOR contract amendment
    question: How do I cancel an amendment on an EOR contract before it is reviewed?
  - id: eorAmendments_getContractAmendmentById
    intent: Get one amendment on an EOR contract
    question: What changes does a specific amendment on an EOR contract request?
  - id: eorAmendments_updateContractAmendment
    intent: Edit a draft EOR contract amendment
    question: Can I change the effective date on a draft amendment before confirming it?
  - id: eorAmendments_confirmContractAmendment
    intent: Confirm a draft EOR contract amendment
    question: How do I submit a draft amendment on an EOR contract for review?
  - id: eorAmendments_getContractAmendmentPdf
    intent: Download an EOR contract amendment as PDF
    question: Can I download a signed amendment on an EOR contract as a PDF?
  - id: eorAmendments_createContractAmendment
    intent: Create an amendment on an EOR contract
    question: How do I change the salary on an EOR worker contract?
  - id: eorAmendments_getContractAmendments
    intent: List amendments on an EOR contract
    question: What amendments have been made to an EOR worker contract?
  phrasing_ops: 12
  slug: deel-com-eoramendments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorBenefits API from Deel — 1 operation(s) for eorbenefits.
  name: Deel Eor Benefits API
  phrasing_intents:
  - id: eorBenefits_getEORBenefitsByContractId
    intent: List benefits for an EOR contract
    question: What benefits are set up for an employer of record contract?
  phrasing_ops: 1
  slug: deel-com-eorbenefits-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorContract API from Deel — 3 operation(s) for eorcontract.
  name: Deel Eor Contract API
  phrasing_intents:
  - id: eorContract_createEORContract
    intent: Get a quote for an EOR contract
    question: How do I get a quote for hiring someone as an Employee of Record?
  - id: eorContract_getEORContractDetails
    intent: Get EOR contract details and costs
    question: What salary and benefits does an EOR contract include?
  - id: eorContract_updateEORContract
    intent: Update an EOR contract
    question: Can I change an employee's salary or job title on an EOR contract?
  phrasing_ops: 3
  slug: deel-com-eorcontract-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorContractDocuments API from Deel — 2 operation(s) for eorcontractdocuments.
  name: Deel Eor Contract Documents API
  phrasing_intents:
  - id: eorContractDocuments_getEORContractDocumentByType
    intent: Download one EOR contract document
    question: How do I download a framework agreement for an employer contract?
  - id: eorContractDocuments_getEORContractDocuments
    intent: List all EOR contract documents
    question: Which documents are attached to an employer contract?
  phrasing_ops: 2
  slug: deel-com-eorcontractdocuments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorHiring API from Deel — 9 operation(s) for eorhiring.
  name: Deel Eor Hiring API
  phrasing_intents:
  - id: eorHiring_cancelContract
    intent: Cancel an EOR contract
    question: How do I cancel an EOR contract that is still active or pending?
  - id: eorHiring_delayOnboarding
    intent: Delay an EOR employee's onboarding
    question: Can I push back the start date of an EOR employee's onboarding?
  - id: eorHiring_getCreateContractForm
    intent: Get the EOR contract creation form for a country
    question: What fields does a new EOR contract need in a given country?
  - id: eorHiring_getStartDate
    intent: Find the earliest EOR contract start date
    question: When can a new EOR contract start in a given country?
  - id: eorHiring_getAdditionalCosts
    intent: List additional costs for an EOR contract
    question: What allowances and extra costs can I include in an EOR contract?
  - id: eorHiring_getBenefits
    intent: List benefits available in a country
    question: Which benefits are available for EOR employees in a country?
  - id: eorHiring_getEORHiringGuideByCountry
    intent: Get a country's EOR hiring guide
    question: What are the salary, holidays and probation terms for hiring in a country?
  - id: eorHiring_signContractDocument
    intent: Sign an EOR contract document
    question: How do I sign the framework agreement on an EOR contract?
  phrasing_ops: 9
  slug: deel-com-eorhiring-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorJobScopes API from Deel — 2 operation(s) for eorjobscopes.
  name: Deel Eor Job Scopes API
  phrasing_intents:
  - id: eorJobScopes_getJobScopes
    intent: List job scope templates for EOR contracts
    question: What job scope templates are available for EOR contracts?
  - id: eorJobScopes_validateJobScope
    intent: Validate a job scope description
    question: How do I check a job scope description for errors before using it?
  phrasing_ops: 2
  slug: deel-com-eorjobscopes-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorOffboarding API from Deel — 8 operation(s) for eoroffboarding.
  name: Deel Eor Offboarding API
  phrasing_intents:
  - id: eorOffboarding_createEOROffboardingClientSignOff
    intent: Submit a client sign-off on offboarding documents
    question: How do I approve or request changes to the offboarding documents for a contract?
  - id: eorOffboarding_getEORContractOffboardingRequiredInformation
    intent: Get required information for offboarding a contract
    question: What documents and questions are required to offboard an employee on a contract?
  - id: eorOffboarding_getContractOffboardingTimeOffs
    intent: Get time off balances for offboarding
    question: How much paid time off does an employee have left before offboarding?
  - id: eorOffboarding_getContractOffboardingAttachmentById
    intent: Download an offboarding attachment
    question: How do I download a termination attachment for a contract?
  - id: eorOffboarding_getContractOffboarding
    intent: Get an employee's offboarding request
    question: What termination details and document status does an offboarding request have?
  - id: eorOffboarding_getContractOffboardingRestrictedDates
    intent: Get dates offboarding can't end
    question: Which dates are blocked for an employee's offboarding end date?
  - id: eorOffboarding_reviewEOROffboardingPTO
    intent: Review PTO for a resignation
    question: How do I finalize PTO details for an employee's resignation?
  - id: eorOffboarding_reviewEOROffboardingEmployeeSignOffs
    intent: Submit an employee's sign-off on offboarding documents
    question: How do I record an employee's approval or change request on offboarding documents?
  phrasing_ops: 8
  slug: deel-com-eoroffboarding-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorPayslips API from Deel — 1 operation(s) for eorpayslips.
  name: Deel Eor Payslips API
  phrasing_intents:
  - id: eorPayslips_getWorkerPayslips
    intent: List an EOR worker's payslips
    question: What payslips have been issued to a contractor on my EOR?
  phrasing_ops: 1
  slug: deel-com-eorpayslips-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorProjectAssignment API from Deel — 3 operation(s) for eorprojectassignment.
  name: Deel Eor Project Assignment API
  phrasing_intents:
  - id: eorProjectAssignment_acceptProjectAssignment
    intent: Accept a project assignment on an EOR contract
    question: How does a client approve a project assignment on an EOR contract?
  - id: eorProjectAssignment_getProjectAssignment
    intent: Download an EOR project assignment PDF
    question: Where do I get the project assignment PDF for an EOR contract?
  - id: eorProjectAssignment_getProjectAssignmentCheckin
    intent: Get the EOR project assignment check-in questionnaire
    question: What questions must a client answer before starting an EOR contract?
  - id: eorProjectAssignment_checkinProjectAssignment
    intent: Submit answers to an EOR project assignment check-in
    question: How do I submit my answers to the EOR project assignment check-in?
  phrasing_ops: 4
  slug: deel-com-eorprojectassignment-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorTerminations API from Deel — 4 operation(s) for eorterminations.
  name: Deel Eor Terminations API
  phrasing_intents:
  - id: eorTerminations_getTermination
    intent: Get an EOR contract termination
    question: What are the details of a specific EOR contract termination?
  - id: eorTerminations_createOffboardingTermination
    intent: End an EOR contract and offboard the employee
    question: How do I end an EOR contract and start offboarding the employee?
  - id: eorTerminations_createResignation
    intent: Request an employee resignation on an EOR contract
    question: Can I submit a resignation request for a team member on an EOR contract?
  - id: eorTerminations_createRegularTermination
    intent: Request a regular EOR contract termination
    question: How do I end an EOR contract through a regular termination request?
  phrasing_ops: 4
  slug: deel-com-eorterminations-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerAccounts API from Deel — 1 operation(s) for eorworkeraccounts.
  name: Deel Eor Worker Accounts API
  phrasing_intents:
  - id: eorWorkerAccounts_createWorker
    intent: Create an EOR worker
    question: How do I add a new employee under an employer of record?
  phrasing_ops: 1
  slug: deel-com-eorworkeraccounts-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerAgreements API from Deel — 3 operation(s) for eorworkeragreements.
  name: Deel Eor Worker Agreements API
  phrasing_intents:
  - id: eorWorkerAgreements_downloadWorkerEmployeeAgreement
    intent: Download the employee agreement PDF
    question: Where do I get the employee agreement for an EOR contract?
  - id: eorWorkerAgreements_downloadWorkerOfferLetter
    intent: Preview the job offer letter
    question: What does the job offer letter look like before I sign it?
  - id: eorWorkerAgreements_signEORContractAsWorker
    intent: Sign an EOR contract
    question: How do I sign an EOR contract on behalf of the contractor?
  phrasing_ops: 3
  slug: deel-com-eorworkeragreements-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerBanks API from Deel — 2 operation(s) for eorworkerbanks.
  name: Deel Eor Worker Banks API
  phrasing_intents:
  - id: eorWorkerBanks_getEORWorkerBankGuideByCountryAndCurrency
    intent: Get the bank account form for a country and currency
    question: What fields does an EOR employee need to enter for a bank account in a given country and currency?
  - id: eorWorkerBanks_getEORWorkerBankGuide
    intent: Get the bank account form for an EOR employee
    question: What bank account fields does an EOR employee need to add?
  phrasing_ops: 2
  slug: deel-com-eorworkerbanks-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerBenefits API from Deel — 1 operation(s) for eorworkerbenefits.
  name: Deel Eor Worker Benefits API
  phrasing_intents:
  - id: eorWorkerBenefits_getEORWorkerBenefits
    intent: Get my benefits
    question: What benefits am I enrolled in?
  phrasing_ops: 1
  slug: deel-com-eorworkerbenefits-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerCompliance API from Deel — 5 operation(s) for eorworkercompliance.
  name: Deel Eor Worker Compliance API
  phrasing_intents:
  - id: eorWorkerCompliance_createComplianceDocumentAcknowledgement
    intent: Acknowledge a compliance document
    question: How do I mark a compliance document as acknowledged?
  - id: eorWorkerCompliance_downloadComplianceDocumentTemplate
    intent: Download a compliance document template
    question: Where do I get the template for a compliance document?
  - id: eorWorkerCompliance_downloadComplianceDocument
    intent: Download a submitted compliance document
    question: How do I download a compliance document I already submitted?
  - id: eorWorkerCompliance_getEORWorkerComplianceDocuments
    intent: List an EOR worker's compliance documents
    question: Which compliance documents does an EOR worker need to complete?
  - id: eorWorkerCompliance_uploadEORWorkerComplianceDocument
    intent: Upload a compliance document
    question: How do I upload a completed compliance document?
  phrasing_ops: 5
  slug: deel-com-eorworkercompliance-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerDocuments API from Deel — 1 operation(s) for eorworkerdocuments.
  name: Deel Eor Worker Documents API
  phrasing_intents:
  - id: eorWorkerDocuments_getEORWorkerHRDocuments
    intent: List HR verification documents for a contract
    question: What HR verification letters and documents exist for an employee contract?
  phrasing_ops: 1
  slug: deel-com-eorworkerdocuments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerInformation API from Deel — 3 operation(s) for eorworkerinformation.
  name: Deel Eor Worker Information API
  phrasing_intents:
  - id: eorWorkerInformation_createGPWorkerAdditionalInformation
    intent: Add supplemental information to an EOR contract
    question: How do I add country-specific supplemental fields to an EOR employee's contract?
  - id: eorWorkerInformation_updateEORWorkerAdditionalInformation
    intent: Update supplemental information on an EOR contract
    question: Can I change the supplemental information on an EOR contract after it's created?
  - id: eorWorkerInformation_createEORWorkerBankAccount
    intent: Register a bank account for an EOR worker
    question: How do I add a bank account for an EOR employee?
  - id: eorWorkerInformation_getEORWorkerTaxDocuments
    intent: List tax documents for an EOR worker
    question: What tax documents does Deel hold for my EOR worker?
  phrasing_ops: 4
  slug: deel-com-eorworkerinformation-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerMailboxes API from Deel — 1 operation(s) for eorworkermailboxes.
  name: Deel Eor Worker Mailboxes API
  phrasing_intents:
  - id: eorWorkerMailboxes_changePassword
    intent: Change an EOR worker mailbox password
    question: How do I reset the password on an EOR worker's mailbox?
  phrasing_ops: 1
  slug: deel-com-eorworkermailboxes-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerOffboarding API from Deel — 5 operation(s) for eorworkeroffboarding.
  name: Deel Eor Worker Offboarding API
  phrasing_intents:
  - id: eorWorkerOffboarding_downloadEmployeeResignationLetter
    intent: Preview an employee's resignation letter
    question: Can I see what the resignation letter will say before the worker signs it?
  - id: eorWorkerOffboarding_createEmployeeResignation
    intent: Request a resignation for an EOR contract
    question: How do I start a resignation request for an employee on an EOR contract?
  - id: eorWorkerOffboarding_getEmployeeResignations
    intent: List EOR worker resignations
    question: Which EOR workers have submitted resignations?
  - id: eorWorkerOffboarding_signEmployeeResignationLetter
    intent: Sign an EOR resignation letter
    question: How does the worker sign the resignation letter for an EOR contract?
  - id: eorWorkerOffboarding_submitEORWorkerResignation
    intent: Submit an EOR worker's resignation
    question: How do I formally submit an EOR worker's resignation on their behalf?
  phrasing_ops: 5
  slug: deel-com-eorworkeroffboarding-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The eorWorkerPayslips API from Deel — 1 operation(s) for eorworkerpayslips.
  name: Deel Eor Worker Payslips API
  phrasing_intents:
  - id: eorWorkerPayslips_getWorkerPayslipsDownload
    intent: Get a payslip PDF download link
    question: How do I download a contractor's payslip as a PDF?
  phrasing_ops: 1
  slug: deel-com-eorworkerpayslips-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Equity Tokens.
  name: Deel Equity Tokens API
  phrasing_intents:
  - id: equityTokens_createEquityOrTokenTaxEvent-v2026-01-01
    intent: Record an equity or token tax event
    question: How do I submit a tax event for an equity or token grant?
  - id: equityTokens_listEquityAwards-v2026-09-09
    intent: List equity awards granted to employees
    question: Which employees were granted equity and at what price?
  - id: equityTokens_listEquityAmortizations-v2026-09-09
    intent: List share-based compensation amortization per grant
    question: How much share-based compensation expense has been amortized per grant?
  - id: equityTokens_listEquityExpenses-v2026-09-09
    intent: List total share-based compensation expense per grant
    question: What is the total share-based compensation expense recognized per grant?
  - id: equityTokens_listEquityValuations-v2026-09-09
    intent: List valuation inputs for equity grants
    question: What valuation model and assumptions were used to value each equity grant?
  - id: equityTokens_listEquityGrantsWithTaxEvents-v2026-08-10
    intent: List equity grants with vesting and tax events
    question: Which equity grants have vesting and tax events recorded?
  - id: equityTokens_listEquityOptionLedgerEntries-v2026-09-09
    intent: List the full option holder ledger
    question: What are the vested, exercised and outstanding shares for each equity grant?
  - id: equityTokens_listEquityParticipants-v2026-09-08
    intent: List people who hold equity in the organization
    question: Who holds equity in our organization?
  phrasing_ops: 9
  slug: deel-com-equitytokens-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Files.
  name: Deel Files API
  phrasing_intents:
  - id: files_getFileUploadStatus-v2026-08-05
    intent: Check a file upload's virus scan status
    question: Has my uploaded file passed virus scanning yet?
  - id: files_completeFileUpload-v2026-08-05
    intent: Finalize a multipart file upload
    question: How do I finish an S3 multipart upload after all parts are sent?
  - id: files_registerFileUpload-v2026-08-05
    intent: Register a file upload and get upload targets
    question: How do I upload a file directly to S3 before claiming it?
  phrasing_ops: 3
  slug: deel-com-files-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Forms.
  name: Deel Forms API
  phrasing_intents:
  - id: forms_fetchMultipleEorContractForms-v2026-01-01
    intent: Get EOR contract form definitions for several countries
    question: What form fields do I need to create an EOR contract in several countries at once?
  - id: forms_getWorkerAdditionalFieldsForEor-v2026-01-01
    intent: Get EOR worker additional fields for a country
    question: What extra fields do I need when onboarding an EOR worker in a given country?
  phrasing_ops: 2
  slug: deel-com-forms-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The globalPayroll API from Deel — 17 operation(s) for globalpayroll.
  name: Deel Global Payroll API
  phrasing_intents:
  - id: globalPayroll_addGpContractBankAccount-v2026-09-17
    intent: Add a bank account to a contract
    question: How do I add a bank account so a worker gets paid into it?
  - id: globalPayroll_getGpContractBankAccounts-v2026-09-17
    intent: List a contract's bank accounts
    question: How is a worker's salary split across the bank accounts on their contract?
  - id: globalPayroll_importPayrollMigrationFiles-v2026-09-14
    intent: Attach payroll files to a migration import
    question: How do I attach year-to-date payroll files to a payroll migration import?
  - id: globalPayroll_listPayrollMigrationImports-v2026-09-15
    intent: List payroll migration imports for a legal entity
    question: Has my payroll migration import been reviewed yet?
  - id: globalPayroll_createGpWorker-v2026-10-01
    intent: Onboard a Global Payroll worker
    question: Can I create a Global Payroll worker and their contract in one call?
  - id: globalPayroll_downloadAGpWorkerPayslip-v2026-01-01
    intent: Download a GP worker's payslip
    question: How do I download a Global Payroll worker's payslip?
  - id: globalPayroll_getPayrollMigrationImport-v2026-09-15
    intent: Get a payroll migration import
    question: What state is my payroll migration import in?
  - id: globalPayroll_getContractAdditionalInfo-v2026-09-14
    intent: Get a contract's additional info
    question: What local identifiers and emergency contacts did a worker submit on a contract?
  phrasing_ops: 19
  slug: deel-com-globalpayroll-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The gpHiring API from Deel — 2 operation(s) for gphiring.
  name: Deel Gp Hiring API
  phrasing_intents:
  - id: gpHiring_createGPContract
    intent: Create a Global Payroll contract
    question: How do I hire a contractor on Global Payroll?
  - id: gpHiring_createGPWorkerTermination
    intent: Request a Global Payroll worker's termination
    question: How do I end a contractor's Global Payroll contract?
  phrasing_ops: 2
  slug: deel-com-gphiring-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Groups.
  name: Deel Groups API
  phrasing_intents:
  - id: groups_cloneGroup
    intent: Copy a group's structure
    question: How do I create a new group that copies an existing one's settings?
  - id: groups_createGroup
    intent: Create a group
    question: How do I create a new group?
  - id: groups_getGroups
    intent: List groups in the organization
    question: Which groups exist in my organization?
  - id: groups_deleteGroup
    intent: Archive a group
    question: How do I archive a group instead of deleting it permanently?
  - id: groups_updateGroup
    intent: Edit a group's details
    question: How do I rename a group or change its details?
  phrasing_ops: 5
  slug: deel-com-groups-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to HRX Documents.
  name: Deel Hrx Documents API
  phrasing_intents:
  - id: hrxDocuments_downloadHrxDocuments-v2026-01-01
    intent: Download an EOR contract's HRX document
    question: Can I download an HRX document as a PDF for an EOR contract?
  - id: hrxDocuments_retrieveHrxDocuments-v2026-01-01
    intent: List HRX documents on an EOR contract
    question: Which HRX documents have been shared with an employee on an EOR contract?
  phrasing_ops: 2
  slug: deel-com-hrxdocuments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IC invoicing taxes.
  name: Deel Ic Invoicing Taxes API
  phrasing_intents:
  - id: icInvoicingTaxes_createIcInvoicingTax-v2026-01-01
    intent: Add an invoicing tax to a contractor contract
    question: How do I add a VAT or withholding tax to an independent contractor's invoicing settings?
  - id: icInvoicingTaxes_getIcInvoicingTaxes-v2026-01-01
    intent: Get a contractor's VAT and withholding tax settings
    question: What VAT and withholding tax settings are configured on an independent contractor contract?
  - id: icInvoicingTaxes_updateIcInvoicingTax-v2026-01-01
    intent: Change a contractor's invoicing tax settings
    question: Can I change the percentage of VAT or withholding tax on a contractor's invoices?
  - id: icInvoicingTaxes_deleteIcInvoicingTax-v2026-01-01
    intent: Remove a contractor's invoicing tax
    question: How do I remove VAT from a contractor's invoicing tax settings?
  phrasing_ops: 4
  slug: deel-com-icinvoicingtaxes-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Integrations.
  name: Deel Integrations API
  phrasing_intents:
  - id: integrations_getIntegrationConsent-v2026-01-01
    intent: Check my OAuth consent status
    question: Has my organization granted OAuth consent for an integration?
  phrasing_ops: 1
  slug: deel-com-integrations-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The invoiceAdjustments API from Deel — 4 operation(s) for invoiceadjustments.
  name: Deel Invoice Adjustments API
  phrasing_intents:
  - id: invoiceAdjustments_createInvoiceAdjustment
    intent: Create an invoice adjustment
    question: How do I add a bonus or deduction to a worker's invoice?
  - id: invoiceAdjustments_getInvoiceAdjustments
    intent: List invoice adjustments
    question: Which bonuses, commissions or deductions have been recorded on invoices?
  - id: invoiceAdjustments_deleteInvoiceAdjustment
    intent: Delete an invoice adjustment
    question: How do I permanently remove an invoice adjustment?
  - id: invoiceAdjustments_getInvoiceAdjustmentById
    intent: Get an invoice adjustment
    question: What are the details of one invoice adjustment?
  - id: invoiceAdjustments_updateInvoiceAdjustment
    intent: Edit an invoice adjustment
    question: Can I correct a mistake on an invoice adjustment without deleting it?
  - id: invoiceAdjustments_getContractInvoiceAdjustments
    intent: List invoice line item adjustments
    question: What invoice adjustments have been submitted for a contractor's invoice?
  - id: invoiceAdjustments_createInvoiceAdjustmentReview
    intent: Approve or decline an invoice adjustment
    question: How do I approve or decline a bonus adjustment on an invoice?
  phrasing_ops: 7
  slug: deel-com-invoiceadjustments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT agreements.
  name: Deel It Agreements API
  phrasing_intents:
  - id: itAgreements_reassignItAgreement-v2026-09-17
    intent: Reassign a rental agreement to a new worker
    question: How do I hand a rented device over to a new joiner instead of returning it?
  - id: itAgreements_listItAgreements-v2026-09-15
    intent: List IT rental agreements
    question: Which of our IT rental agreements are ready to be reassigned?
  - id: itAgreements_retrieveAnItAgreement-v2026-09-15
    intent: Get an IT agreement and its reuse variants
    question: What device variants can the next holder of an agreement receive?
  phrasing_ops: 3
  slug: deel-com-itagreements-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The itAssets API from Deel — 9 operation(s) for itassets.
  name: Deel It Assets API
  phrasing_intents:
  - id: itAssets_archiveAsset-v2026-09-17
    intent: Archive an IT asset
    question: How do I archive an IT asset that has left active use?
  - id: itAssets_enrolAssetIntoAddon-v2026-10-09
    intent: Enrol an IT asset into an addon
    question: How do I cover an existing IT asset with device lifecycle management?
  - id: itAssets_transferItAsset-v2026-09-17
    intent: Move an IT asset between workers
    question: How do I hand a device from one worker to another with Deel logistics?
  - id: itAssets_collectItAsset-v2026-09-15
    intent: Collect an IT asset from a worker
    question: How do I recover a device from an offboarding worker?
  - id: itAssets_deliverItAsset-v2026-09-15
    intent: Ship an IT asset to a worker
    question: How do I ship an asset from a warehouse to a worker?
  - id: itAssets_createAsset-v2026-09-15
    intent: Add an IT asset
    question: How do I record a laptop or mobile device as an IT asset?
  - id: itAssets_listItAssets-v2026-01-01
    intent: List IT assets
    question: Which IT assets does my organization own or rent?
  - id: itAssets_unarchiveAsset-v2026-09-17
    intent: Restore an archived IT asset
    question: How do I undo an IT asset archive?
  phrasing_ops: 11
  slug: deel-com-itassets-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT orders.
  name: Deel It Orders API
  phrasing_intents:
  - id: itOrders_approveItOrder-v2026-09-30
    intent: Approve an IT equipment order
    question: How do I approve an IT order that is waiting for manager approval?
  - id: itOrders_cancelItOrder-v2026-09-15
    intent: Cancel an IT order before shipment
    question: Can I cancel an IT order that has already been paid or shipped?
  - id: itOrders_createItOrder-v2026-09-17
    intent: Create a pre-approved IT order
    question: Can I create an IT equipment order that is approved before the worker gets it?
  - id: itOrders_listItOrders-v2026-01-01
    intent: List IT equipment orders
    question: Which IT equipment orders are still pending approval?
  - id: itOrders_declineItOrder-v2026-09-30
    intent: Decline an IT order
    question: Can a declined IT order be reversed?
  - id: itOrders_retrieveAnItOrder-v2026-01-01
    intent: Get an IT order's status and shipping details
    question: Where is a specific worker's IT equipment order?
  phrasing_ops: 6
  slug: deel-com-itorders-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT policies.
  name: Deel It Policies API
  phrasing_intents:
  - id: itPolicies_assignWorkersToItHardwarePolicy-v2026-09-17
    intent: Assign workers to an IT hardware policy
    question: How do I put new hires on the IT hardware policy so they can order equipment?
  - id: itPolicies_listItHardwarePolicies-v2026-01-01
    intent: List IT hardware policies
    question: Which IT hardware policies cap what equipment my workers can order?
  - id: itPolicies_listItPolicyUsers-v2026-09-17
    intent: List workers on an IT hardware policy (beta)
    question: Which workers are assigned to a given IT hardware policy?
  - id: itPolicies_listItPolicyUsers-v2026-09-25
    intent: List workers on an IT hardware policy (seats)
    question: Can I see the seat allocation for each worker on an IT hardware policy?
  phrasing_ops: 4
  slug: deel-com-itpolicies-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT products.
  name: Deel It Products API
  phrasing_intents:
  - id: itProducts_listItProducts-v2026-09-17
    intent: Browse the IT equipment catalog
    question: Which laptops and devices can my organization order?
  - id: itProducts_retrieveAnItProduct-v2026-09-17
    intent: Get catalog details for one IT product
    question: What variants and addons are available for a specific laptop?
  phrasing_ops: 2
  slug: deel-com-itproducts-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT seats.
  name: Deel It Seats API
  phrasing_intents:
  - id: itSeats_assignWorkersToItSeats-v2026-09-24
    intent: Give workers an IT seat
    question: How do I give an IT seat to a new employee on my per-seat plan?
  - id: itSeats_listItSeats-v2026-09-25
    intent: List IT seats
    question: Which worker holds each IT seat on my plan?
  - id: itSeats_retrieveTheItSeatContract-v2026-09-25
    intent: Get the IT seat subscription status
    question: How many IT seats has our organization paid for and how many are still free?
  - id: itSeats_unassignWorkersFromItSeats-v2026-09-25
    intent: Release IT seats from workers
    question: How do I release an IT seat when an employee leaves?
  phrasing_ops: 4
  slug: deel-com-itseats-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to IT warehouses.
  name: Deel It Warehouses API
  phrasing_intents:
  - id: itWarehouses_listItWarehouses-v2026-09-15
    intent: List IT warehouses
    question: Which offices and Deel-managed warehouses does my organization have?
  - id: itWarehouses_retrieveAnItWarehouse-v2026-09-15
    intent: Get an IT warehouse
    question: What address is set for a specific IT warehouse?
  phrasing_ops: 2
  slug: deel-com-itwarehouses-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Knowledge Hub.
  name: Deel Knowledge Hub API
  phrasing_intents:
  - id: knowledgeHub_getKnowledgeHubCountryGuidesByCountryCode-v2026-01-01
    intent: Get country guides from the Knowledge Hub
    question: What does the Knowledge Hub say about hiring in a given country?
  phrasing_ops: 1
  slug: deel-com-knowledgehub-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Learning.
  name: Deel Learning API
  phrasing_intents:
  - id: learning_retrieveWorkersActionableJourneys-v2026-01-01
    intent: List a worker's assigned courses
    question: Which learning courses have been assigned to me?
  phrasing_ops: 1
  slug: deel-com-learning-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to List Cycles.
  name: Deel List Cycles API
  phrasing_intents:
  - id: listCycles_listPayrollCycles-v2026-01-01
    intent: List payroll cycles for a legal entity
    question: What payroll cycles has a legal entity run?
  phrasing_ops: 1
  slug: deel-com-listcycles-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The offboarding API from Deel — 3 operation(s) for offboarding.
  name: Deel Offboarding API
  phrasing_intents:
  - id: offboarding_retrieveOffboardingList-v2026-01-01
    intent: List contracts in offboarding
    question: Which contractors are currently being offboarded?
  - id: offboarding_retrieveTerminationDetails-v2026-01-01
    intent: Get offboarding details for a tracker
    question: What are the details of a contract's offboarding?
  - id: offboarding_retrieveTerminationDetailsByHrisProfileIdentifier-v2026-01-01
    intent: Get offboarding details by HRIS profile
    question: Can I find a contractor's offboarding details from their HRIS profile?
  phrasing_ops: 3
  slug: deel-com-offboarding-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The offCycle API from Deel — 2 operation(s) for offcycle.
  name: Deel Off Cycle API
  phrasing_intents:
  - id: offCycle_createContractOffCyclePayment
    intent: Add an off-cycle payment to a contract
    question: How do I pay a contractor a bonus or reimbursement outside their regular schedule?
  - id: offCycle_getContractOffCyclePayments
    intent: List a contract's off-cycle payments
    question: What one-off payments have been made outside a contractor's regular schedule?
  - id: offCycle_getContractOffCyclePaymentById
    intent: Get one off-cycle payment
    question: What are the details of a specific off-cycle payment?
  phrasing_ops: 3
  slug: deel-com-offcycle-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Off-cycle Payments.
  name: Deel Off Cycle Payments API
  phrasing_intents:
  - id: offCyclePayments_getOffCyclePaymentByContractAndId-v2026-01-01
    intent: Get one off-cycle payment
    question: How do I look up a one-off payment on a contract?
  phrasing_ops: 1
  slug: deel-com-offcyclepayments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Onboarding.
  name: Deel Onboarding API
  phrasing_intents:
  - id: onboarding_getOnboardingDetailsByEmployeeHrisProfileId-v2026-01-01
    intent: See an employee's onboarding progress by HRIS profile
    question: Where is a worker in onboarding when I have their HRIS profile ID?
  - id: onboarding_getOnboardingDetailsByOnboardingTrackerId-v2026-01-01
    intent: See an employee's onboarding progress by tracker ID
    question: Where is a worker in onboarding when I have their onboarding tracker ID?
  - id: onboarding_listOnboardingEmployees-v2026-01-01
    intent: Monitor onboarding progress for new workers
    question: Which contractors have contracts waiting on them in onboarding?
  phrasing_ops: 3
  slug: deel-com-onboarding-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to On-Demand Payroll.
  name: Deel On Demand Payroll API
  phrasing_intents:
  - id: onDemandPayroll_attachOnDemandPayrollEntries-v2026-07-31
    intent: Attach entries to an on-demand payroll
    question: How do I add existing entries to an on-demand payroll that is still awaiting review?
  - id: onDemandPayroll_cancelOnDemandPayroll-v2026-07-31
    intent: Cancel an on-demand payroll
    question: How do I cancel an on-demand payroll that is still awaiting review?
  - id: onDemandPayroll_createOnDemandPayroll-v2026-07-28
    intent: Create an on-demand payroll
    question: How do I create an on-demand payroll for a contract from existing entries?
  - id: onDemandPayroll_detachOnDemandPayrollEntries-v2026-07-31
    intent: Detach entries from an on-demand payroll
    question: How do I remove entries from an on-demand payroll before it is submitted?
  - id: onDemandPayroll_listOnDemandPayrollEntries-v2026-07-16
    intent: List entries eligible for on-demand payroll
    question: Which adjustments are eligible for an on-demand payroll on a contract?
  - id: onDemandPayroll_retrieveCurrentOnDemandPayroll-v2026-07-16
    intent: Get the active on-demand payroll
    question: What is the status of the on-demand payroll currently open on a contract?
  - id: onDemandPayroll_submitOnDemandPayroll-v2026-07-17
    intent: Submit an on-demand payroll
    question: How do I submit an on-demand payroll after the client approves its entries?
  phrasing_ops: 7
  slug: deel-com-ondemandpayroll-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Organization structure.
  name: Deel Organization Structure API
  phrasing_intents:
  - id: organizationStructure_createOrganizationStructure
    intent: Create an organization structure
    question: How do I set up a new department hierarchy in the HRIS?
  - id: organizationStructure_getOrganizationStructures
    intent: List organization structures
    question: What departments and teams are in my organization structure?
  - id: organizationStructure_deleteOrganizationStructure
    intent: Delete an organization structure
    question: How do I remove an organization structure from the HRIS?
  - id: organizationStructure_getOrganizationStructure
    intent: Get an organization structure
    question: What teams and roles belong to a specific organization structure?
  - id: organizationStructure_updateOrganizationStructure
    intent: Update an organization structure
    question: Can I rename an existing organization structure or change its settings?
  - id: organizationStructure_deleteOrganizationStructureByExternalId
    intent: Delete an org structure by external ID
    question: How do I permanently remove an organization structure using its external ID?
  - id: organizationStructure_getOrganizationStructureByExternalId
    intent: Get an org structure by external ID
    question: Can I fetch an organization structure using its external ID?
  - id: organizationStructure_updateOrganizationStructureByExternalId
    intent: Update an existing organization structure
    question: How do I change an existing organization structure?
  phrasing_ops: 10
  slug: deel-com-organizationstructure-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Organization Tasks.
  name: Deel Organization Tasks API
  phrasing_intents:
  - id: organizationTasks_listOrganizationTasks-v2026-03-03
    intent: List organization tasks
    question: What tasks are outstanding across my whole organization?
  phrasing_ops: 1
  slug: deel-com-organizationtasks-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Payments.
  name: Deel Payments API
  phrasing_intents:
  - id: payments_createPaymentStatement-v2026-07-23
    intent: Pay pending invoices in one statement
    question: Can I pay several pending invoices in a single bank transfer?
  - id: payments_getPaymentStatement-v2026-07-23
    intent: Check a payment statement's status
    question: Has my payment statement been paid yet?
  phrasing_ops: 2
  slug: deel-com-payments-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The payouts API from Deel — 12 operation(s) for payouts.
  name: Deel Payouts API
  phrasing_intents:
  - id: payouts_addEditBankDetails-v2026-01-01
    intent: Add or edit an employee's bank payout method
    question: How do I set up a bank account for a worker to be paid into?
  - id: payouts_getBankDetails-v2026-01-01
    intent: Get an employee's bank payout method
    question: What bank account is an employee set up to be paid into?
  - id: payouts_changeTheAutoWithdrawalSetting-v2026-01-01
    intent: Turn a worker's auto-withdrawal on or off
    question: Can I disable auto-withdrawal for a worker?
  - id: payouts_getTheAutoWithdrawalSetting-v2026-01-01
    intent: Get a worker's auto-withdrawal setting
    question: Is auto-withdrawal turned on for this worker?
  - id: payouts_createABankTransferMethod-v2026-01-01
    intent: Register a bank transfer payout method
    question: What fields does a contractor need to add a bank transfer payout method?
  - id: payouts_fetchAllPayoutMethods-v2026-01-01
    intent: List all payout methods for a contractor
    question: Which payout methods are set up for a contractor?
  - id: payouts_deleteBankDetails-v2026-01-01
    intent: Delete an employee's bank payout method
    question: Can I remove a bank payout method from an employee?
  - id: payouts_getBankTransferRequirements-v2026-01-01
    intent: Get bank transfer fields for a country and currency
    question: What fields are required to add a bank transfer payout method in a given country?
  phrasing_ops: 15
  slug: deel-com-payouts-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The personalInformation API from Deel — 3 operation(s) for personalinformation.
  name: Deel Personal Information API
  phrasing_intents:
  - id: personalInformation_getPersonPersonalInfo
    intent: Get a worker's personal information by worker ID
    question: What personal details are stored for a worker when I know their worker ID?
  - id: personalInformation_updatePersonPersonalInfo
    intent: Update a worker's personal information by worker ID
    question: How do I correct a contractor's address on file using their worker ID?
  - id: personalInformation_getPersonPersonalInfoExternalID
    intent: Get a worker's personal information by external ID
    question: Can I look up a worker's personal profile using a system-wide external ID?
  - id: personalInformation_updatePersonPersonalInfoExternalID
    intent: Update a worker's personal information by external ID
    question: How do I update a contractor's personal details when I only have their external worker ID?
  - id: personalInformation_updateProfile
    intent: Update my own profile
    question: How do I change my own profile details like phone number or address?
  phrasing_ops: 5
  slug: deel-com-personalinformation-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Positions.
  name: Deel Positions API
  phrasing_intents:
  - id: positions_applyPositionChanges
    intent: Apply batch changes to positions
    question: How do I add, edit or delete several positions in one request?
  - id: positions_getPositionsByProfile
    intent: List positions assigned to an HRIS profile
    question: Which roles and teams are assigned to a given HRIS profile?
  phrasing_ops: 2
  slug: deel-com-positions-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The projects API from Deel — 5 operation(s) for projects.
  name: Deel Projects API
  phrasing_intents:
  - id: projects_createTimesheetsPreset
    intent: Create an hourly report preset
    question: How do I save a template of hours for my hourly report?
  - id: projects_createRootTimesheetsPreset
    intent: Create an hourly report root preset
    question: How do I create a root preset for hourly reports?
  - id: projects_getHourlyReportRootPresets-v2026-01-01
    intent: List hourly report root presets
    question: What hourly report root presets exist?
  - id: projects_deleteTimesheetsPreset
    intent: Delete an hourly report preset
    question: How do I permanently delete an hourly report preset?
  - id: projects_getTimesheetsPresetById
    intent: Get an hourly report preset
    question: How do I look up an hourly report preset by ID?
  - id: projects_updateTimesheetsPreset
    intent: Update an hourly report preset
    question: How do I change an existing hourly report preset?
  - id: projects_getContractTimesheetsPresets
    intent: List a contract's hourly report presets
    question: What hourly report presets are saved for a contract?
  - id: projects_getHourlyReportRootPresetById-v2026-01-01
    intent: Get an hourly report root preset
    question: How do I read an hourly report root preset by ID?
  phrasing_ops: 8
  slug: deel-com-projects-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Refund Statements.
  name: Deel Refund Statements API
  phrasing_intents:
  - id: refundStatements_retrieveRefundStatementCreditNoteBreakdown-v2026-05-11
    intent: Break down credit notes on a refund statement
    question: Which credit notes made up a particular refund statement?
  phrasing_ops: 1
  slug: deel-com-refundstatements-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Reports.
  name: Deel Reports API
  phrasing_intents:
  - id: reports_getGPReportGrossToNetCSV
    intent: Download a gross-to-net report as CSV
    question: Can I download the gross-to-net calculation for a payroll report as a CSV?
  - id: reports_getsG2NReportDataForAGivenPayrollCycleByItsId-v2026-01-01
    intent: Get gross-to-net data for a payroll cycle
    question: What gross-to-net categories and sub-categories make up a payroll cycle?
  - id: reports_getGPReportGrossToNet
    intent: List gross-to-net records for a payroll report
    question: Which gross-to-net calculations are recorded for a payroll report?
  - id: reports_getGPLegalEntityReports
    intent: List payroll events for a legal entity
    question: Which payroll events are tied to a particular legal entity?
  phrasing_ops: 4
  slug: deel-com-reports-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Talent.
  name: Deel Talent API
  phrasing_intents:
  - id: talent_listRequisitions-v2026-09-10
    intent: List job requests
    question: Which job requests are still pending approval?
  phrasing_ops: 1
  slug: deel-com-talent-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Tasks.
  name: Deel Tasks API
  phrasing_intents:
  - id: tasks_createContractTask
    intent: Create a task on a contract
    question: How do I set up a new task for a contractor on a contract?
  - id: tasks_getContractTasks
    intent: List a contract's tasks
    question: What tasks are set up on a contractor's contract?
  - id: tasks_deleteContractTask
    intent: Delete a task from a contract
    question: How do I remove a task from a contract?
  - id: tasks_createContractTaskReview
    intent: Review one task on a contract
    question: How do I approve or reject a single task on a contract?
  - id: tasks_reviewMultipleTasks-v2026-01-01
    intent: Review many tasks on a contract
    question: Can I approve or decline several submitted tasks on a contract at once?
  - id: tasks_updateTaskById-v2026-01-01
    intent: Update a task
    question: How do I edit an existing task's details?
  phrasing_ops: 6
  slug: deel-com-tasks-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Terminations.
  name: Deel Terminations API
  phrasing_intents:
  - id: terminations_deleteContractTermination
    intent: Cancel a pending contract termination
    question: Can I cancel a termination request before it takes effect?
  - id: terminations_createContractTermination
    intent: Terminate an active contractor contract
    question: How do I end a contractor's contract early?
  phrasing_ops: 2
  slug: deel-com-terminations-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Time Off.
  name: Deel Time Off API
  phrasing_intents:
  - id: timeOff_reviewTimeOffRequest
    intent: Approve or reject time-off requests
    question: How do I approve or reject several time-off requests in one call?
  - id: timeOff_deleteTimeOffRequest
    intent: Cancel a time-off request
    question: How do I withdraw a time-off request a worker already submitted?
  - id: timeOff_updateTimeOffRequest
    intent: Correct a time-off request
    question: How do I change the dates on a time-off request without resubmitting it?
  - id: timeOff_createTimeOffRequest
    intent: Submit a new time-off request
    question: How do I submit a vacation request for a contractor under a time-off policy?
  - id: timeOff_listTimeOffRequestsForOrganization-v2026-01-01
    intent: List time-off requests across the organization
    question: Which time-off requests have been submitted across my whole company?
  - id: timeOff_getPoliciesForOrganization-v2026-09-09
    intent: List an organization's time-off policies
    question: What time-off policies does my organization have?
  - id: timeOff_getTimeOffEntitlements
    intent: Check a worker's leave balance
    question: How many leave days does a worker have remaining?
  - id: timeOff_getProfilesAssignedToPolicy-v2026-09-09
    intent: List workers covered by a time-off policy
    question: Which workers are covered by a given time-off policy?
  phrasing_ops: 16
  slug: deel-com-timeoff-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Time Tracking Shifts.
  name: Deel Time Tracking Shifts API
  phrasing_intents:
  - id: timeTrackingShifts_createTimeTrackingShiftsRaw
    intent: Submit raw clock-in and clock-out times
    question: How do I submit uncategorized clock-in and clock-out times for a contractor?
  - id: timeTrackingShifts_createTimeTrackingShifts
    intent: Create shifts or corrections for a contract
    question: How do I create shifts for a Global Payroll contract?
  - id: timeTrackingShifts_getTimeTrackingShifts
    intent: List time tracking shifts
    question: What shifts have been recorded for a contract?
  - id: timeTrackingShifts_deleteTimeTrackingShiftByExternalId
    intent: Delete a time tracking shift
    question: Can I permanently remove a shift?
  - id: timeTrackingShifts_getTimeTrackingShiftByExternalId
    intent: Get a time tracking shift
    question: What start and end times were recorded for one shift?
  - id: timeTrackingShifts_updateTimeTrackingShiftByExternalId
    intent: Update a time tracking shift
    question: Can I change the hours on an existing shift?
  - id: timeTrackingShifts_deleteMultipleShiftsByExternalId-v2026-01-01
    intent: Bulk delete time tracking shifts
    question: Can I delete several shifts in one call?
  phrasing_ops: 7
  slug: deel-com-timetrackingshifts-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Treasury.
  name: Deel Treasury API
  phrasing_intents:
  - id: treasury_createVendorBill-v2026-01-01
    intent: Create a vendor bill
    question: How do I add a new vendor bill to accounts payable?
  - id: treasury_uploadVendorBillAttachment-v2026-01-01
    intent: Attach an invoice to a vendor bill
    question: How do I attach the PDF of an invoice to a vendor bill?
  phrasing_ops: 2
  slug: deel-com-treasury-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The users API from Deel — 2 operation(s) for users.
  name: Deel Users API
  phrasing_intents:
  - id: users_getUsers
    intent: List users in the HRIS
    question: Who are the employees in our HRIS?
  - id: users_getUserById
    intent: Get a single user
    question: How do I look up one employee by ID?
  phrasing_ops: 2
  slug: deel-com-users-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Worker HR.
  name: Deel Worker Hr API
  phrasing_intents:
  - id: workerHr_getHrxManagerForWorker-v2026-01-01
    intent: Get my HRX manager
    question: Who is my Human Resource Experience manager?
  phrasing_ops: 1
  slug: deel-com-workerhr-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The workerInformation API from Deel — 8 operation(s) for workerinformation.
  name: Deel Worker Information API
  phrasing_intents:
  - id: workerInformation_createGPWorkerBank
    intent: Add a bank account for a contractor
    question: How do I add a bank account for a Global Payroll worker?
  - id: workerInformation_getGPWorkerBanks
    intent: List a worker's bank accounts
    question: Which bank accounts are on file for a Global Payroll worker?
  - id: workerInformation_createGPWorkerAdditionalInformation
    intent: Add extra fields to a contractor's contract
    question: Can I add supplementary fields to a Global Payroll worker's contract?
  - id: workerInformation_getGPWorkerAdditionalInformation
    intent: Update a contractor's contract fields
    question: How do I correct a worker's marital status on their contract?
  - id: workerInformation_updateGPWorkerBank
    intent: Change a contractor's bank account details
    question: Can I update the IBAN on a contractor's bank account?
  - id: workerInformation_getGPWorkerBankGuide
    intent: Get a worker's bank account fields
    question: What fields must a contractor fill in for their bank account?
  - id: workerInformation_updateGPWorkerAddress
    intent: Update a contractor's address
    question: How do I update a contractor's address on file?
  - id: workerInformation_updateGPWorkerCompensation
    intent: Update a contractor's compensation
    question: How do I change a contractor's pay rate?
  phrasing_ops: 10
  slug: deel-com-workerinformation-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Worker Relations.
  name: Deel Worker Relations API
  phrasing_intents:
  - id: workerRelations_addWorkerRelationParent
    intent: Set a worker's parent
    question: How do I make a worker report to a manager in the hierarchy?
  - id: workerRelations_addWorkerRelationParentByExternalId
    intent: Set a parent to an HRIS profile
    question: How do I set a parent relationship for a contractor profile using its external ID?
  - id: workerRelations_createWorkerRelationProfile
    intent: Create a worker hierarchy relation
    question: How do I link a worker to their subordinate?
  - id: workerRelations_addWorkerRelationChild
    intent: Set a worker's subordinates
    question: How do I list the workers a manager directly supervises?
  - id: workerRelations_addWorkerRelationChildByExternalId
    intent: Create a child to an HRIS profile
    question: How do I add a subordinate contractor to a profile using its external ID?
  - id: workerRelations_createWorkerRelationType
    intent: Create a worker relation type
    question: How do I define a new parent–child relationship type?
  - id: workerRelations_getWorkerRelationTypes
    intent: List worker relation types
    question: What relationship types can I create between workers?
  - id: workerRelations_createWorkerRelationProfileByExternalId
    intent: Create a worker relation by external ID
    question: Can I link a worker and subordinate using their external IDs?
  phrasing_ops: 16
  slug: deel-com-workerrelations-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: The workers API from Deel — 10 operation(s) for workers.
  name: Deel Workers API
  phrasing_intents:
  - id: workers_completeIndividualContractorProfileSetup-v2026-01-01
    intent: Complete an IC profile setup in one call
    question: How do I finish an independent contractor's profile setup in one step during onboarding?
  - id: workers_createWorker-v2026-01-01
    intent: Provision a new worker in a white-label DaaS setup
    question: How do I provision a new worker in a white-label DaaS setup?
  - id: workers_createATaxFormForAWorker-v2026-01-01
    intent: Submit a US tax form for a worker
    question: How do I submit a W-9 for a US independent contractor?
  - id: workers_listTaxFormsForAWorker-v2026-01-01
    intent: List a worker's tax forms
    question: Which tax forms has the worker submitted?
  - id: workers_deleteWorkerContractComplianceDocumentSubmission-v2026-08-25
    intent: Delete a contract compliance document submission
    question: How do I remove everything a worker submitted against a contract requirement?
  - id: workers_getWorkerContractComplianceDocument-v2026-08-25
    intent: Get one compliance document of a worker contract
    question: What did the worker submit against one compliance document of a contract?
  - id: workers_submitWorkerContractComplianceDocumentFiles-v2026-08-25
    intent: Submit files for a contract compliance document
    question: How do I upload files against a compliance document of a worker contract?
  - id: workers_downloadWorkerContractComplianceDocument-v2026-08-25
    intent: Get a download link for a contract compliance file
    question: How do I download the file a worker submitted against a contract requirement?
  phrasing_ops: 13
  slug: deel-com-workers-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: contract
  description: API endpoints related to Worker Session.
  name: Deel Worker Session API
  phrasing_intents:
  - id: workerSession_createWorkerAccessToken-v2026-01-01
    intent: Issue a worker access token
    question: How do I give a worker a scoped token to call worker-side endpoints?
  - id: workerSession_deleteWorkerAccessToken-v2026-01-01
    intent: Revoke a worker's access token
    question: How do I immediately revoke a worker's API access token?
  phrasing_ops: 2
  slug: deel-com-workersession-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: API endpoints related to Adjustments.
  name: Deel Adjustments API
  phrasing_intents:
  - id: getAdjustments
    intent: List payroll adjustments
    question: Which payroll adjustments exist for a worker?
  - id: createAdjustment
    intent: Add a gross-to-net adjustment
    question: How do I add a gross-to-net adjustment to a worker's pay?
  - id: adjustments_createContractAdjustment
    intent: Add an adjustment to a contract
    question: How do I add a one-off adjustment to a contractor's upcoming payment?
  - id: adjustments_deleteContractAdjustment
    intent: Delete a contract adjustment
    question: Can I remove an adjustment from a contract?
  - id: adjustments_getContractAdjustment
    intent: Get a contract adjustment
    question: Has my contract adjustment been approved yet?
  - id: adjustments_updateContractAdjustment
    intent: Correct a contract adjustment
    question: Can I fix the amount on an adjustment that's already been created?
  - id: adjustments_getContractAdjustments
    intent: List a contract's adjustments
    question: What adjustments have been made to a contract?
  - id: adjustments_getAdjustmentCategories
    intent: List adjustment categories
    question: Which adjustment categories are available for a contract type?
  phrasing_ops: 8
  slug: deel-com-adjustments-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The immigration API from Deel — 20 operation(s) for immigration.
  name: Deel Immigration API
  phrasing_intents:
  - id: getVisaTypes
    intent: List visa types, optionally for one country
    question: Which visa types can Deel handle in a particular country?
  - id: getBusinessVisaRequirement
    intent: Get business visa eligibility for a country
    question: What documents does a business traveler need to enter a country?
  - id: getImmigrationCases
    intent: List immigration cases
    question: What immigration cases does my organization have?
  - id: getImmigrationCase
    intent: Get a single immigration case by case ID
    question: Where does one specific immigration case stand right now, given its case ID?
  - id: uploadRequiredDocument
    intent: Upload a required immigration document
    question: How do I upload a document the immigration case needs?
  - id: immigration_approveVisaApplicationQuote-v2026-10-14
    intent: Approve a visa application quote
    question: How do I open a visa application case after a quote is approved?
  - id: immigration_createClientCase
    intent: Create an immigration case for a worker
    question: How do I start an immigration case for a new worker?
  - id: immigration_getClientCases
    intent: List immigration cases
    question: Which of my organization's immigration cases are on hold?
  phrasing_ops: 21
  slug: deel-com-immigration-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: declared
  description: The Legal Entities API from Deel — 10 operation(s) for legal entities.
  name: Deel Legal Entities API
  phrasing_intents:
  - id: legalEntities_createLegalEntity
    intent: Create a legal entity
    question: How do I create a new legal entity for a worker?
  - id: legalEntities_getLegalEntities
    intent: List legal entities
    question: Which legal entities does my organization have?
  - id: legalEntities_deleteLegalEntity
    intent: Archive a legal entity
    question: How do I archive a legal entity?
  - id: legalEntities_updateLegalEntity
    intent: Edit a legal entity
    question: Can I change the address on an existing legal entity?
  - id: legalEntities_getCountryFieldsForALegalEntity-v2026-09-11
    intent: Get registration fields for a country
    question: What registration and tax fields does a legal entity need in a given country?
  - id: legalEntities_getIndustries
    intent: List industry subcategories
    question: What industry subcategories can I choose from when creating a legal entity?
  - id: legalEntities_getLegalEntity-v2026-09-09
    intent: Get a legal entity's full record
    question: What is the registration number and incorporation date of a legal entity?
  - id: legalEntities_getLegalEntityKybState-v2026-10-01
    intent: Get a legal entity's KYB verification state
    question: Is a legal entity's KYB verification complete?
  phrasing_ops: 13
  slug: deel-com-legal-entities-api
- baseURL: https://api.letsdeel.com/rest
  baseurl_source: declared
  description: The Magic Link API from Deel — 1 operation(s) for magic link.
  name: Deel Magic Link API
  phrasing_intents:
  - id: magicLink_createMagicLink
    intent: Generate a magic link for a worker
    question: How do I let a worker sign in without a password?
  phrasing_ops: 1
  slug: deel-com-magic-link-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: The payslips API from Deel — 2 operation(s) for payslips.
  name: Deel Payslips API
  phrasing_intents:
  - id: getPayslips
    intent: List payslips
    question: Which payslips have been issued to a worker?
  - id: payslips_getGPWorkerPayslips
    intent: List a contractor's payslips
    question: Can I see the payslip history for a contractor?
  phrasing_ops: 2
  slug: deel-com-payslips-api
- baseURL: https://api.letsdeel.com/rest/v2
  baseurl_source: declared
  description: API endpoints related to Screenings.
  name: Deel Screenings API
  phrasing_intents:
  - id: getScreenings
    intent: List background screenings
    question: Which background screenings exist for a person?
  - id: createScreening
    intent: Create a background screening
    question: How do I order a background screening for a person?
  - id: getScreening
    intent: Retrieve a background screening
    question: What are the details of a background screening?
  - id: screenings_createManualVerification
    intent: Submit a manual identity verification
    question: What do I do when automated identity verification keeps failing?
  - id: screenings_createVeriffSession
    intent: Start a Veriff identity verification session
    question: How do I send a worker to Veriff for identity verification?
  - id: screenings_getAMLDetails
    intent: Get an entity's AML screening result
    question: Has this worker passed their AML screening?
  - id: screenings_getVerificationMethod
    intent: Check the KYC method for a country and document
    question: Which KYC method does a given country and document type support?
  - id: screenings_getKYCDetails
    intent: Get a worker's KYC verification details
    question: Has this worker passed identity verification?
  phrasing_ops: 9
  slug: deel-com-screenings-api
artifact_total: 257
asyncapis:
- description: ''
  name: Deel Com Webhooks
  slug: deel-com-webhooks
- description: AsyncAPI definition for Deel's webhook surface. Deel webhooks are HTTP POST deliveries from Deel to a subscriber-controlled `url` registered via the Deel Webhooks API (`POST /rest/v2/webhooks`). A sub
  name: Deel Webhooks
  slug: deel-webhooks-asyncapi
collections:
- collection_type: open
  name: Deel ATS API
  slug: open-deel-ats-api
- collection_type: open
  name: Deel ATS Adjustments API
  slug: open-deel-com-adjustments-api
- collection_type: open
  name: Deel ATS Adjustments Applications API
  slug: open-deel-com-applications-api
- collection_type: open
  name: Deel ATS Adjustments Candidates API
  slug: open-deel-com-candidates-api
- collection_type: open
  name: Deel ATS Adjustments Contractor Amendments API
  slug: open-deel-com-contractor-amendments-api
- collection_type: open
  name: Deel ATS Adjustments Contractor Hiring API
  slug: open-deel-com-contractor-hiring-api
- collection_type: open
  name: Deel ATS Adjustments Contracts API
  slug: open-deel-com-contracts-api
- collection_type: open
  name: Deel ATS Adjustments Custom Fields API
  slug: open-deel-com-custom-fields-api
- collection_type: open
  name: Deel ATS Adjustments Deel IT API
  slug: open-deel-com-deel-it-api
- collection_type: open
  name: Deel ATS Adjustments EOR Amendments API
  slug: open-deel-com-eor-amendments-api
- collection_type: open
  name: Deel ATS Adjustments EOR Benefits API
  slug: open-deel-com-eor-benefits-api
- collection_type: open
  name: Deel ATS Adjustments EOR Cost Calculator API
  slug: open-deel-com-eor-cost-calculator-api
- collection_type: open
  name: Deel ATS Adjustments EOR Hiring API
  slug: open-deel-com-eor-hiring-api
- collection_type: open
  name: Deel ATS Adjustments EOR Terminations API
  slug: open-deel-com-eor-terminations-api
- collection_type: open
  name: Deel ATS Adjustments EOR Worker Information API
  slug: open-deel-com-eor-worker-information-api
- collection_type: open
  name: Deel ATS Adjustments Global Payroll API
  slug: open-deel-com-global-payroll-api
- collection_type: open
  name: Deel ATS Adjustments GP Hiring API
  slug: open-deel-com-gp-hiring-api
- collection_type: open
  name: Deel ATS Adjustments IC Invoicing Taxes API
  slug: open-deel-com-ic-invoicing-taxes-api
- collection_type: open
  name: Deel ATS Adjustments Immigration API
  slug: open-deel-com-immigration-api
- collection_type: open
  name: Deel ATS Adjustments Invoice Adjustments API
  slug: open-deel-com-invoice-adjustments-api
- collection_type: open
  name: Deel ATS Adjustments Jobs API
  slug: open-deel-com-jobs-api
- collection_type: open
  name: Deel ATS Adjustments Legal Entities API
  slug: open-deel-com-legal-entities-api
- collection_type: open
  name: Deel ATS Adjustments Lookups API
  slug: open-deel-com-lookups-api
- collection_type: open
  name: Deel ATS Adjustments Magic Link API
  slug: open-deel-com-magic-link-api
- collection_type: open
  name: Deel ATS Adjustments Managers API
  slug: open-deel-com-managers-api
- collection_type: open
  name: Deel ATS Adjustments Milestones API
  slug: open-deel-com-milestones-api
- collection_type: open
  name: Deel ATS Adjustments Off Cycle API
  slug: open-deel-com-off-cycle-api
- collection_type: open
  name: Deel ATS Adjustments Offers API
  slug: open-deel-com-offers-api
- collection_type: open
  name: Deel ATS Adjustments Organizations API
  slug: open-deel-com-organizations-api
- collection_type: open
  name: Deel ATS Adjustments Payslips API
  slug: open-deel-com-payslips-api
- collection_type: open
  name: Deel ATS Adjustments Paystubs API
  slug: open-deel-com-paystubs-api
- collection_type: open
  name: Deel ATS Adjustments People API
  slug: open-deel-com-people-api
- collection_type: open
  name: Deel ATS Adjustments Reference Data API
  slug: open-deel-com-reference-data-api
- collection_type: open
  name: Deel ATS Adjustments SCIM API
  slug: open-deel-com-scim-api
- collection_type: open
  name: Deel ATS Adjustments Screenings API
  slug: open-deel-com-screenings-api
- collection_type: open
  name: Deel ATS Adjustments Time Off API
  slug: open-deel-com-time-off-api
- collection_type: open
  name: Deel ATS Adjustments Time Tracking API
  slug: open-deel-com-time-tracking-api
- collection_type: open
  name: Deel ATS Adjustments Timesheets API
  slug: open-deel-com-timesheets-api
- collection_type: open
  name: Deel ATS Adjustments Webhook Events API
  slug: open-deel-com-webhook-events-api
- collection_type: open
  name: Deel ATS Adjustments Webhooks API
  slug: open-deel-com-webhooks-api
- collection_type: open
  name: Deel Contractors API
  slug: open-deel-contractors-api
- collection_type: open
  name: Deel Core API
  slug: open-deel-core-api
- collection_type: open
  name: Deel Employer of Record (EOR) API
  slug: open-deel-eor-api
- collection_type: open
  name: Deel Global Payroll API
  slug: open-deel-global-payroll-api
- collection_type: open
  name: Deel HRIS API
  slug: open-deel-hris-api
- collection_type: open
  name: Deel Platform Extensions API
  slug: open-deel-platform-extensions-api
- collection_type: open
  name: Deel Webhooks API
  slug: open-deel-webhooks-api
common:
- group: build
  href: https://artifacts.apis.io/deel-com/cli/deel-com-cli.yml
  title: ''
  type: CLI
  url: cli/deel-com-cli.yml
- group: design
  href: https://artifacts.apis.io/deel-com/rules/deel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/deel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/deel-com/rules/deel-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deel-com-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/deel-com/vocabulary/deel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deel-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deel-com/asyncapi/deel-webhooks-asyncapi.yaml
  title: ''
  type: Webhooks
  url: asyncapi/deel-webhooks-asyncapi.yaml
- group: design
  href: https://artifacts.apis.io/deel-com/asyncapi/deel-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deel-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deel-com/data-model/deel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deel-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deel-com/changelog/deel-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deel-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/deel-com/conventions/deel-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deel-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/deel-com/conventions/deel-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deel-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/deel-com/sandbox/deel-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/deel-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/deel-com/lifecycle/deel-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/deel-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deel-com/lifecycle/deel-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deel-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deel-com/errors/deel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deel-com/conformance/deel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deel-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/deel-com/overlays/deel-com-accounting-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deel-com-accounting-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deel-com/llms/deel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/deel-com/mcp/deel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deel-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deel-com/well-known/deel-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deel-com-security.txt
- group: auth
  href: https://artifacts.apis.io/deel-com/well-known/deel-com-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deel-com-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/deel-com/well-known/deel-com-deel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deel-com-deel-security.txt
- group: agent
  href: https://artifacts.apis.io/deel-com/well-known/deel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/deel-com/hosts/deel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deel-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/deel-com/integrations/deel-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deel-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deel-com/vendors/deel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deel-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/deel-com/packages/deel-com-packages.yml
  title: ''
  type: SDKs
  url: packages/deel-com-packages.yml
- group: build
  href: https://artifacts.apis.io/deel-com/packages/deel-com-packages.yml
  title: ''
  type: Packages
  url: packages/deel-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deel.com/legal/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://app.deel.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.deel.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deel.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.deel.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.deel.com/api/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.deel.com/api/reference
- group: auth
  href: https://artifacts.apis.io/deel-com/security/deel-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deel-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.deel.com/
- group: other
  href: https://artifacts.apis.io/deel-com/capabilities/deel-com-capability-edges.yml
  title: Deel Business Capability Map
  type: CapabilityMap
  url: capabilities/deel-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deel-com/agentic-access/deel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deel-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deel-com/security/deel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deel-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deel-com/authentication/deel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deel-com-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.deel.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.deel.com/
- group: docs
  title: API Reference
  type: Documentation
  url: https://developer.deel.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.deel.com/api/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://developer.deel.com/api/authentication
- group: auth
  title: OAuth2
  type: Authentication
  url: https://developer.deel.com/api/oauth
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.deel.com/api/rate-limits
- group: docs
  title: Idempotency
  type: Documentation
  url: https://developer.deel.com/api/idempotency
- group: other
  title: ''
  type: BestPractices
  url: https://developer.deel.com/api/best-practices
- group: design
  title: ''
  type: Versioning
  url: https://developer.deel.com/api/api-versioning
- group: start
  title: ''
  type: Sandbox
  url: https://developer.deel.com/api/sandbox
- group: design
  title: ''
  type: Webhooks
  url: https://developer.deel.com/api/webhooks/introduction
- group: design
  title: Webhook Events Catalog
  type: Webhooks
  url: https://developer.deel.com/api/webhooks/events
- group: company
  title: Deel App Store / Partners
  type: Partner
  url: https://developer.deel.com/api/partners/introduction
- group: other
  title: Deel as a Service (Embedded)
  type: Embedded
  url: https://developer.deel.com/api/embedded/introduction
- group: docs
  title: Deel MCP Server
  type: Documentation
  url: https://developer.deel.com/mcp/introduction
- group: docs
  title: MCP Connecting Clients
  type: Documentation
  url: https://developer.deel.com/mcp/connecting-clients
- group: docs
  title: MCP Tools Reference
  type: Documentation
  url: https://developer.deel.com/mcp/reference/tools-reference
- group: operate
  title: Stack by Deel
  type: Community
  url: https://stack.deel.com
- group: company
  title: ''
  type: Blog
  url: https://www.deel.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deel.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deel.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.letsdeel.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deel/
- group: other
  title: ''
  type: X
  url: https://x.com/deel
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deel
- group: commercial
  href: https://artifacts.apis.io/deel-com/plans/deel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deel-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deel-com/rate-limits/deel-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deel-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deel-com/finops/deel-com-finops.yml
  title: ''
  type: FinOps
  url: finops/deel-com-finops.yml
created: '2026-05-25'
description: Deel is a global workforce platform combining payroll, Employer of Record (EOR), independent contractor management, HRIS, ATS, IT/device management, immigration, and background screenings across 150+ countries. The Deel Public API and SCIM API expose the full worker lifecycle — hire, onboard, pay, manage time off, run payroll, terminate — through a REST surface at api.letsdeel.com/rest/v2 with bearer-token and OAuth2 authentication, a sandbox at api-sandbox.demo.deel.com, HMAC-signed webhooks, a Deel App Store for partner apps, an Embedded "Deel as a Service" model, and a public MCP server for AI agent integration. Deel has compliantly processed over $20B in global payroll for 40,000+ companies.
features:
- Global payroll in 120+ countries with local compliance and tax handling
- Employer of Record (EOR) in 100+ countries via Deel-owned local entities
- Contractor management with IC, Pay-As-You-Go, milestone, and COR contract types
- Pay workers in 150+ currencies including crypto (Bitcoin, Ethereum, USDC)
- Unified HRIS across all worker types (employee, contractor, EOR)
- Time off, time tracking, and work schedule management
- SCIM 2.0 user provisioning for Okta, Azure AD, and other identity providers
- ATS (Applicant Tracking System) with jobs, candidates, applications, offers, and pipeline tracking
- Deel IT — device provisioning, MDM, and equipment lifecycle for distributed teams
- Deel Mobility — in-house visa and immigration case management
- Deel Engage — performance, learning, and 1:1 management
- Background checks (KYC and AML screenings)
- Bearer-token authentication with Organization and Personal token types and granular scopes
- OAuth2 authentication for Deel App Store partner integrations
- Date-based API versioning with documented endpoint lifecycle states
- Rate limiting at 5 requests per second per organization (shared across tokens)
- Idempotency keys on POST/PATCH via UUID v4 with 24-hour response cache
- Webhooks with HMAC-SHA256 signatures and a no-code subscription manager
- Webhook simulation in sandbox without affecting production data
- Sandbox environment at api-sandbox.demo.deel.com with pre-populated test workers
- Deel as a Service (Embedded) — partners embed EOR/IC workflows directly into their own products
- Deel MCP Server for AI agent integration with Claude Code, Cursor, and other MCP clients
- LLM-ready docs via .md page suffix and llms-full.txt aggregated documentation
- Postman collection, Insomnia collection, and inline OpenAPI per endpoint
- 2,000+ in-country experts plus AI-driven compliance logic
finops:
- has_sources: true
  method: derived
  name: Deel Finops
  primary_unit: worker
  service_category: ''
  slug: deel-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deel-com.png
json_schemas:
- name: adjustments_getAdjustmentCategories_Response_200
  property_count: 1
  slug: deel-com-adjustments-get-adjustment-categories-response-200
- name: adjustments_getContractAdjustments_Response_200
  property_count: 1
  slug: deel-com-adjustments-get-contract-adjustments-response-200
- name: AdjustmentsIdPatchRequestBodyContentMultipartFormDataSchemaData
  property_count: 9
  slug: deel-com-adjustments-id-patch-request-body-content-multipart-form-data-schema-data
- name: AdjustmentsPostRequestBodyContentApplicationJsonSchemaData
  property_count: 12
  slug: deel-com-adjustments-post-request-body-content-application-json-schema-data
- name: BenefitsLegalEntitiesLegalEntityIdContractsContractIdPlansPlanIdPostRequestBodyContentApplicationJsonSchemaContributionType
  property_count: 0
  slug: deel-com-benefits-legal-entities-legal-entity-id-contracts-contract-id-plans-plan-id-post-request-body-content-application-json-schema-contribution-type
- name: BenefitsLegalEntitiesLegalEntityIdContractsContractIdPlansPlanIdPostRequestBodyContentApplicationJsonSchemaDetails
  property_count: 1
  slug: deel-com-benefits-legal-entities-legal-entity-id-contracts-contract-id-plans-plan-id-post-request-body-content-application-json-schema-details
- name: BenefitsLegalEntitiesLegalEntityIdContractsContractIdPlansPlanIdPostRequestBodyContentApplicationJsonSchemaType
  property_count: 0
  slug: deel-com-benefits-legal-entities-legal-entity-id-contracts-contract-id-plans-plan-id-post-request-body-content-application-json-schema-type
- name: BenefitsLegalEntitiesLegalEntityId401KPlansPlanIdPutRequestBodyContentApplicationJsonSchemaData
  property_count: 7
  slug: deel-com-benefits-legal-entities-legal-entity-id401-kplans-plan-id-put-request-body-content-application-json-schema-data
- name: BenefitsLegalEntitiesLegalEntityId401KPlansPostRequestBodyContentApplicationJsonSchemaContributionType
  property_count: 0
  slug: deel-com-benefits-legal-entities-legal-entity-id401-kplans-post-request-body-content-application-json-schema-contribution-type
- name: BenefitsLegalEntitiesLegalEntityId401KPlansPostRequestBodyContentApplicationJsonSchemaContributionValueForMatchRateItems
  property_count: 2
  slug: deel-com-benefits-legal-entities-legal-entity-id401-kplans-post-request-body-content-application-json-schema-contribution-value-for-match-rate-items
- name: BenefitsLegalEntitiesLegalEntityId401KPlansPostRequestBodyContentApplicationJsonSchemaDetails
  property_count: 1
  slug: deel-com-benefits-legal-entities-legal-entity-id401-kplans-post-request-body-content-application-json-schema-details
- name: Employees_getEmployeeFromOrganizationIntegratedWithExternalBenefitsVendor-v2026-01-01_Response_200
  property_count: 16
  slug: deel-com-employees-get-employee-from-organization-integrated-with-external-benefits-vendor-v2026-01-01-response-200
- name: Enrollments_enrollAnEmployeeInA401KPlan-v2026-01-01_Response_200
  property_count: 1
  slug: deel-com-enrollments-enroll-an-employee-in-a401-kplan-v2026-01-01-response-200
- name: Enrollments_getEnrollmentSettingsFromAnEmployeeInA401KPlan-v2026-01-01_Response_200
  property_count: 1
  slug: deel-com-enrollments-get-enrollment-settings-from-an-employee-in-a401-kplan-v2026-01-01-response-200
- name: ImmigrationCase
  property_count: 8
  slug: deel-com-immigration-case
- name: ImmigrationClientCasesPostRequestBodyContentApplicationJsonSchemaData
  property_count: 0
  slug: deel-com-immigration-client-cases-post-request-body-content-application-json-schema-data
- name: immigration_getClientCases_Response_200
  property_count: 4
  slug: deel-com-immigration-get-client-cases-response-200
- name: immigration_getWorkerCases_Response_200
  property_count: 4
  slug: deel-com-immigration-get-worker-cases-response-200
- name: Immigration_listCaseInvoices-v2026-10-14_Response_200
  property_count: 4
  slug: deel-com-immigration-list-case-invoices-v2026-10-14-response-200
- name: Immigration_listCaseNotes-v2026-08-10_Response_200
  property_count: 4
  slug: deel-com-immigration-list-case-notes-v2026-08-10-response-200
- name: legal-entities_getIndustries_Response_200
  property_count: 4
  slug: deel-com-legal-entities-get-industries-response-200
- name: LegalEntitiesIdPatchRequestBodyContentApplicationJsonSchemaData
  property_count: 8
  slug: deel-com-legal-entities-id-patch-request-body-content-application-json-schema-data
- name: LegalEntitiesLegalEntityIdKybDocumentsPostRequestBodyContentMultipartFormDataSchemaData
  property_count: 2
  slug: deel-com-legal-entities-legal-entity-id-kyb-documents-post-request-body-content-multipart-form-data-schema-data
- name: LegalEntitiesLegalEntityIdKybPostRequestBodyContentApplicationJsonSchemaData
  property_count: 8
  slug: deel-com-legal-entities-legal-entity-id-kyb-post-request-body-content-application-json-schema-data
- name: LegalEntitiesLegalEntityIdSettingsPostRequestBodyContentApplicationJsonSchemaData
  property_count: 2
  slug: deel-com-legal-entities-legal-entity-id-settings-post-request-body-content-application-json-schema-data
- name: LegalEntitiesPostRequestBodyContentApplicationJsonSchemaData
  property_count: 6
  slug: deel-com-legal-entities-post-request-body-content-application-json-schema-data
- name: magic-link_createMagicLink_Response_201
  property_count: 1
  slug: deel-com-magic-link-create-magic-link-response-201
- name: MagicLinkPostRequestBodyContentApplicationJsonSchemaData
  property_count: 1
  slug: deel-com-magic-link-post-request-body-content-application-json-schema-data
- name: PayrollAdjustmentCreate
  property_count: 7
  slug: deel-com-payroll-adjustment-create
- name: PayrollAdjustment
  property_count: 9
  slug: deel-com-payroll-adjustment
- name: Payroll_getPayStubFromEmployeesFromOrganizationIntegratedWithExternalBenefitsVendor-v2026-01-01_Response_200
  property_count: 2
  slug: deel-com-payroll-get-pay-stub-from-employees-from-organization-integrated-with-external-benefits-vendor-v2026-01-01-response-200
- name: Payroll_getYearToDatePay_Response_200
  property_count: 3
  slug: deel-com-payroll-get-year-to-date-pay-response-200
- name: Payslip
  property_count: 8
  slug: deel-com-payslip
- name: payslips_getGPWorkerPayslips_Response_200
  property_count: 1
  slug: deel-com-payslips-get-gpworker-payslips-response-200
- name: Paystubs_getPaystubsFromLegalEntityIntegratedWithExternalBenefitsVendor-v2026-01-01_Response_200
  property_count: 1
  slug: deel-com-paystubs-get-paystubs-from-legal-entity-integrated-with-external-benefits-vendor-v2026-01-01-response-200
- name: Plans 401K_get401KPlansForLegalEntity-v2026-01-01_Response_200
  property_count: 1
  slug: deel-com-plans-401-k-get401-kplans-for-legal-entity-v2026-01-01-response-200
- name: Plans 401K_update401KPlan-v2026-01-01_Response_200
  property_count: 1
  slug: deel-com-plans-401-k-update401-kplan-v2026-01-01-response-200
- name: ScreeningCreate
  property_count: 4
  slug: deel-com-screening-create
- name: Screening
  property_count: 9
  slug: deel-com-screening
- name: screenings_getAMLDetails_Response_200
  property_count: 4
  slug: deel-com-screenings-get-amldetails-response-200
- name: ScreeningsKycExternalPostRequestBodyContentMultipartFormDataSchemaData
  property_count: 10
  slug: deel-com-screenings-kyc-external-post-request-body-content-multipart-form-data-schema-data
- name: ScreeningsManualVerificationPostRequestBodyContentMultipartFormDataSchemaOperationType
  property_count: 0
  slug: deel-com-screenings-manual-verification-post-request-body-content-multipart-form-data-schema-operation-type
- name: ServiceProviderConfig
  property_count: 9
  slug: deel-com-service-provider-config
- name: VeriffSessionPostRequestBodyContentApplicationJsonSchemaData
  property_count: 2
  slug: deel-com-veriff-session-post-request-body-content-application-json-schema-data
- name: Deel Contract
  property_count: 15
  slug: deel-contract
- name: Deel EOR Contract
  property_count: 15
  slug: deel-eor-contract
- name: Deel Payroll Event
  property_count: 12
  slug: deel-payroll-event
- name: Deel Person
  property_count: 15
  slug: deel-person
- name: Deel Time Off Request
  property_count: 13
  slug: deel-time-off
jsonld:
- class_count: 1
  name: Deel Com Context
  property_count: 9
  slug: deel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.deel.com over HTTP.
  name: Deel MCP Server
  slug: deel-com
modified: '2026-09-16'
name: Deel
nav: Providers
network: true
overview: 'Deel publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 120 APIs, including Candidates API, Contracts API, IT API, and 117 more. Tagged areas include Human Resources, Payroll, Global Payroll, Employer of Record, and Contractors.


  The Deel catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Deel''s developer surface includes CLI, changelog, sandbox, signup flow, API reference, authentication, developer portal, and 63 more developer resources.'
plans:
- name: Deel Plans Pricing
  plan_count: 5
  slug: deel-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Deel Rate Limits
  slug: deel-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Deel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: deel-com-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Deel API Rules
  rule_count: 62
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 27
  slug: deel-com-rules
score:
  band: exemplar
  composite: 77.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.15
      facet: regulatory
      mean: 18.8
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 68.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.83
  coverage:
    artifact_dirs: 41
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 73.8
    discoverability: 91.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 77.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 120
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 77.8
screenshot: https://apis.io/screenshots/deel-com/deel-com-2026-06-20T175806.png
security:
- kind: authentication
  name: Deel Authentication
  slug: deel-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deel Domain Security
  slug: deel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Deel Vulnerability Disclosure
  slug: deel-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: deel-com-create-and-retrieve-contract
  slug: deel-com-create-and-retrieve-contract
  url: https://artifacts.apis.io/deel-com/skills/deel-com-create-and-retrieve-contract.md
- name: deel-com-manage-employee-bank-details
  slug: deel-com-manage-employee-bank-details
  url: https://artifacts.apis.io/deel-com/skills/deel-com-manage-employee-bank-details.md
- name: deel-com-manage-webhooks
  slug: deel-com-manage-webhooks
  url: https://artifacts.apis.io/deel-com/skills/deel-com-manage-webhooks.md
slug: deel-com
tags:
- Human Resources
- Payroll
- Global Payroll
- Employer of Record
- Contractors
- HRIS
- Applicant Tracking
- Workforce
- Compliance
- Immigration
- Background Checks
- Webhook
- IT
- Legal
- Work Visas
- Legal Services
- Employment
- Global Mobility
- Professional Services
website: https://www.deel.com/
---
