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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: HR Partner Agentic Access
  operation_count: 47
  slug: hr-partner-agentic-access
  summary_line: 47 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee absence records.
  name: HR Partner Absences API
  phrasing_intents:
  - id: listAbsences
    intent: List employee absence records
    question: Which employees took leave on a given date?
  phrasing_ops: 1
  slug: hr-partner-absences-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: List employee address records.
  name: HR Partner Addresses API
  phrasing_intents:
  - id: listAddresses
    intent: List employee addresses
    question: What home and work addresses do my employees have on file?
  phrasing_ops: 1
  slug: hr-partner-addresses-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read, create, and update job applicants.
  name: HR Partner Applicants API
  phrasing_intents:
  - id: listApplicants
    intent: List recruitment applicants
    question: Who has applied to our open roles?
  - id: createApplicant
    intent: Add a new applicant
    question: How do I add a new job applicant?
  - id: getApplicant
    intent: Get one applicant
    question: What details are on file for a specific applicant?
  - id: updateApplicant
    intent: Update an applicant
    question: Can I change an applicant's email or notes?
  phrasing_ops: 4
  slug: hr-partner-applicants-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read application stage history and tracking data.
  name: HR Partner Application Stage Tracking API
  phrasing_intents:
  - id: listApplicationStageTracking
    intent: List application stage tracking
    question: What stage has each application been tracked through?
  phrasing_ops: 1
  slug: hr-partner-application-stage-tracking-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read, create, and update job applications and stage data.
  name: HR Partner Applications API
  phrasing_intents:
  - id: listApplications
    intent: List job applications
    question: Which applications have been submitted for a job listing?
  - id: createApplication
    intent: Submit a job application
    question: How do I apply for a job listing through the API?
  - id: getApplication
    intent: Get one job application
    question: What stage is a particular application in?
  - id: updateApplication
    intent: Update a job application
    question: Can I move an existing application to a new stage?
  phrasing_ops: 4
  slug: hr-partner-applications-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read company assets issued to employees.
  name: HR Partner Assets API
  phrasing_intents:
  - id: listAssets
    intent: List issued company assets
    question: Which company assets have been issued to employees?
  phrasing_ops: 1
  slug: hr-partner-assets-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read attachments stored against any HR Partner module.
  name: HR Partner Attachments API
  phrasing_intents:
  - id: listAttachments
    intent: List stored attachments
    question: Which attachments have been uploaded across HR Partner?
  phrasing_ops: 1
  slug: hr-partner-attachments-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee benefit assignments.
  name: HR Partner Benefits API
  phrasing_intents:
  - id: listBenefits
    intent: List employee benefit assignments
    question: Which benefits have been assigned to employees?
  phrasing_ops: 1
  slug: hr-partner-benefits-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read onboarding and offboarding checklists.
  name: HR Partner Checklists API
  phrasing_intents:
  - id: listChecklists
    intent: List onboarding and offboarding checklists
    question: What onboarding and offboarding checklists exist?
  phrasing_ops: 1
  slug: hr-partner-checklists-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Retrieve company-level information for the HR Partner account.
  name: HR Partner Company API
  phrasing_intents:
  - id: getCompany
    intent: Get company information
    question: What company information is stored on my HR Partner account?
  phrasing_ops: 1
  slug: hr-partner-company-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: List employee contact details (phone, email, emergency).
  name: HR Partner Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List employee contact details
    question: How do I get the email and phone numbers of all employees?
  phrasing_ops: 1
  slug: hr-partner-contacts-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee dependent records.
  name: HR Partner Dependents API
  phrasing_intents:
  - id: listDependents
    intent: List employee dependents
    question: Which dependents are on file for my employees?
  phrasing_ops: 1
  slug: hr-partner-dependents-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee education and qualification records.
  name: HR Partner Education API
  phrasing_intents:
  - id: listEducation
    intent: List employee education records
    question: What degrees and qualifications do my employees hold?
  phrasing_ops: 1
  slug: hr-partner-education-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read, create, and update employee records.
  name: HR Partner Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Which employees work in a given department?
  - id: getEmployee
    intent: Get an employee
    question: What are the details of a single employee?
  - id: upsertEmployee
    intent: Create or update an employee
    question: How do I add a new employee to the account?
  phrasing_ops: 3
  slug: hr-partner-employees-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee expense claims.
  name: HR Partner Expenses API
  phrasing_intents:
  - id: listExpenses
    intent: List employee expense claims
    question: Which employee expense claims have been submitted?
  phrasing_ops: 1
  slug: hr-partner-expenses-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read performance and development goals.
  name: HR Partner Goals API
  phrasing_intents:
  - id: listGoals
    intent: List performance and development goals
    question: What performance and development goals do employees have?
  phrasing_ops: 1
  slug: hr-partner-goals-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee grievance records.
  name: HR Partner Grievances API
  phrasing_intents:
  - id: listGrievances
    intent: List employee grievances
    question: Which employee grievances have been filed in our company?
  phrasing_ops: 1
  slug: hr-partner-grievances-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read open job listings published by the organization.
  name: HR Partner Job Listings API
  phrasing_intents:
  - id: listJobListings
    intent: List open job listings
    question: Which jobs are currently open and published?
  - id: getJobListing
    intent: Get one job listing
    question: How do I view the details of a single job posting?
  phrasing_ops: 2
  slug: hr-partner-job-listings-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read leave entitlement balances and accruals.
  name: HR Partner Leave Balances API
  phrasing_intents:
  - id: listLeaveBalances
    intent: List leave balances and accruals
    question: How much leave does each employee have accrued?
  phrasing_ops: 1
  slug: hr-partner-leave-balances-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read leave and PTO requests submitted by employees.
  name: HR Partner Leave Requests API
  phrasing_intents:
  - id: listLeaveRequests
    intent: List leave and PTO requests
    question: Which employees have taken leave this month?
  - id: getLeaveRequest
    intent: Get one leave request
    question: What are the details of a specific leave request?
  phrasing_ops: 2
  slug: hr-partner-leave-requests-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read document library files and categories.
  name: HR Partner Library API
  phrasing_intents:
  - id: listLibraryDocuments
    intent: List documents in the company library
    question: Which policy documents are in our company document library?
  - id: listLibraryCategories
    intent: List document categories in the library
    question: What categories are our library documents grouped into?
  phrasing_ops: 2
  slug: hr-partner-library-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read system lookup definitions for configurable fields.
  name: HR Partner Lookups API
  phrasing_intents:
  - id: listLookups
    intent: List configurable field lookups
    question: What lookup values exist for configurable fields like leave types or job titles?
  phrasing_ops: 1
  slug: hr-partner-lookups-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Retrieve internal HR notes attached to employees.
  name: HR Partner Notes API
  phrasing_intents:
  - id: listNotes
    intent: List HR notes on employees
    question: Can I pull all internal notes on one employee?
  phrasing_ops: 1
  slug: hr-partner-notes-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee position history and remuneration.
  name: HR Partner Positions API
  phrasing_intents:
  - id: listPositions
    intent: List employee positions and pay history
    question: What positions exist in our organization and what do they pay?
  phrasing_ops: 1
  slug: hr-partner-positions-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read projects and activities used by timesheets.
  name: HR Partner Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects and activities used in timesheets
    question: Which projects and activities can employees record time against?
  phrasing_ops: 1
  slug: hr-partner-projects-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read, update, and delete user reminders.
  name: HR Partner Reminders API
  phrasing_intents:
  - id: listReminders
    intent: List my reminders
    question: What reminders have I set up?
  - id: getReminder
    intent: Get a reminder
    question: How do I read one reminder by its id?
  - id: updateReminder
    intent: Update a reminder
    question: How do I change the due date of a reminder?
  - id: deleteReminder
    intent: Delete a reminder
    question: How do I delete a reminder?
  phrasing_ops: 4
  slug: hr-partner-reminders-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read renewable items such as certifications and licenses.
  name: HR Partner Renewables API
  phrasing_intents:
  - id: listRenewables
    intent: List renewable items
    question: Which certifications and licenses are set to expire soon?
  phrasing_ops: 1
  slug: hr-partner-renewables-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read performance reviews and scoring.
  name: HR Partner Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List performance reviews
    question: Which performance reviews have been submitted for an employee?
  phrasing_ops: 1
  slug: hr-partner-reviews-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee skills and competency ratings.
  name: HR Partner Skills API
  phrasing_intents:
  - id: listSkills
    intent: List employee skill ratings
    question: What skill ratings do employees have?
  phrasing_ops: 1
  slug: hr-partner-skills-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read and create timesheets and timeclock entries.
  name: HR Partner Timesheets API
  phrasing_intents:
  - id: listTimesheets
    intent: List employee timesheets
    question: How do I pull timesheets for one employee?
  - id: getTimesheet
    intent: Get a timesheet
    question: How do I open one employee timesheet?
  - id: createTimesheetEntry
    intent: Add a timesheet entry
    question: How do I record hours worked on a project?
  phrasing_ops: 3
  slug: hr-partner-timesheets-api
- baseURL: https://api.hrpartner.io
  baseurl_source: declared
  description: Read employee training and course completion records.
  name: HR Partner Training API
  phrasing_intents:
  - id: listTraining
    intent: List employee training records
    question: Which courses has a particular employee completed?
  phrasing_ops: 1
  slug: hr-partner-training-api
artifact_total: 151
collections:
- collection_type: postman
  name: HR Partner REST Absences API
  slug: postman-hr-partner-absences-api
- collection_type: postman
  name: HR Partner REST Absences Addresses API
  slug: postman-hr-partner-addresses-api
- collection_type: postman
  name: HR Partner REST Absences Applicants API
  slug: postman-hr-partner-applicants-api
- collection_type: postman
  name: HR Partner REST Absences Application Stage Tracking API
  slug: postman-hr-partner-application-stage-tracking-api
- collection_type: postman
  name: HR Partner REST Absences Applications API
  slug: postman-hr-partner-applications-api
- collection_type: postman
  name: HR Partner REST Absences Assets API
  slug: postman-hr-partner-assets-api
- collection_type: postman
  name: HR Partner REST Absences Attachments API
  slug: postman-hr-partner-attachments-api
- collection_type: postman
  name: HR Partner REST Absences Benefits API
  slug: postman-hr-partner-benefits-api
- collection_type: postman
  name: HR Partner REST Absences Checklists API
  slug: postman-hr-partner-checklists-api
- collection_type: postman
  name: HR Partner REST Absences Company API
  slug: postman-hr-partner-company-api
- collection_type: postman
  name: HR Partner REST Absences Contacts API
  slug: postman-hr-partner-contacts-api
- collection_type: postman
  name: HR Partner REST Absences Dependents API
  slug: postman-hr-partner-dependents-api
- collection_type: postman
  name: HR Partner REST Absences Education API
  slug: postman-hr-partner-education-api
- collection_type: postman
  name: HR Partner REST Absences Employees API
  slug: postman-hr-partner-employees-api
- collection_type: postman
  name: HR Partner REST Absences Expenses API
  slug: postman-hr-partner-expenses-api
- collection_type: postman
  name: HR Partner REST Absences Goals API
  slug: postman-hr-partner-goals-api
- collection_type: postman
  name: HR Partner REST Absences Grievances API
  slug: postman-hr-partner-grievances-api
- collection_type: postman
  name: HR Partner REST Absences Job Listings API
  slug: postman-hr-partner-job-listings-api
- collection_type: postman
  name: HR Partner REST Absences Leave Balances API
  slug: postman-hr-partner-leave-balances-api
- collection_type: postman
  name: HR Partner REST Absences Leave Requests API
  slug: postman-hr-partner-leave-requests-api
- collection_type: postman
  name: HR Partner REST Absences Library API
  slug: postman-hr-partner-library-api
- collection_type: postman
  name: HR Partner REST Absences Lookups API
  slug: postman-hr-partner-lookups-api
- collection_type: postman
  name: HR Partner REST Absences Notes API
  slug: postman-hr-partner-notes-api
- collection_type: postman
  name: HR Partner REST Absences Positions API
  slug: postman-hr-partner-positions-api
- collection_type: postman
  name: HR Partner REST Absences Projects API
  slug: postman-hr-partner-projects-api
- collection_type: postman
  name: HR Partner REST Absences Reminders API
  slug: postman-hr-partner-reminders-api
- collection_type: postman
  name: HR Partner REST Absences Renewables API
  slug: postman-hr-partner-renewables-api
- collection_type: postman
  name: HR Partner REST Absences Reviews API
  slug: postman-hr-partner-reviews-api
- collection_type: postman
  name: HR Partner REST Absences Skills API
  slug: postman-hr-partner-skills-api
- collection_type: postman
  name: HR Partner REST Absences Timesheets API
  slug: postman-hr-partner-timesheets-api
- collection_type: postman
  name: HR Partner REST Absences Training API
  slug: postman-hr-partner-training-api
- collection_type: open
  name: HR Partner REST Absences API
  slug: open-hr-partner-absences-api
- collection_type: open
  name: HR Partner REST Absences Addresses API
  slug: open-hr-partner-addresses-api
- collection_type: open
  name: HR Partner REST Absences Applicants API
  slug: open-hr-partner-applicants-api
- collection_type: open
  name: HR Partner REST Absences Application Stage Tracking API
  slug: open-hr-partner-application-stage-tracking-api
- collection_type: open
  name: HR Partner REST Absences Applications API
  slug: open-hr-partner-applications-api
- collection_type: open
  name: HR Partner REST Absences Assets API
  slug: open-hr-partner-assets-api
- collection_type: open
  name: HR Partner REST Absences Attachments API
  slug: open-hr-partner-attachments-api
- collection_type: open
  name: HR Partner REST Absences Benefits API
  slug: open-hr-partner-benefits-api
- collection_type: open
  name: HR Partner REST Absences Checklists API
  slug: open-hr-partner-checklists-api
- collection_type: open
  name: HR Partner REST Absences Company API
  slug: open-hr-partner-company-api
- collection_type: open
  name: HR Partner REST Absences Contacts API
  slug: open-hr-partner-contacts-api
- collection_type: open
  name: HR Partner REST Absences Dependents API
  slug: open-hr-partner-dependents-api
- collection_type: open
  name: HR Partner REST Absences Education API
  slug: open-hr-partner-education-api
- collection_type: open
  name: HR Partner REST Absences Employees API
  slug: open-hr-partner-employees-api
- collection_type: open
  name: HR Partner REST Absences Expenses API
  slug: open-hr-partner-expenses-api
- collection_type: open
  name: HR Partner REST Absences Goals API
  slug: open-hr-partner-goals-api
- collection_type: open
  name: HR Partner REST Absences Grievances API
  slug: open-hr-partner-grievances-api
- collection_type: open
  name: HR Partner REST Absences Job Listings API
  slug: open-hr-partner-job-listings-api
- collection_type: open
  name: HR Partner REST Absences Leave Balances API
  slug: open-hr-partner-leave-balances-api
- collection_type: open
  name: HR Partner REST Absences Leave Requests API
  slug: open-hr-partner-leave-requests-api
- collection_type: open
  name: HR Partner REST Absences Library API
  slug: open-hr-partner-library-api
- collection_type: open
  name: HR Partner REST Absences Lookups API
  slug: open-hr-partner-lookups-api
- collection_type: open
  name: HR Partner REST Absences Notes API
  slug: open-hr-partner-notes-api
- collection_type: open
  name: HR Partner REST Absences Positions API
  slug: open-hr-partner-positions-api
- collection_type: open
  name: HR Partner REST Absences Projects API
  slug: open-hr-partner-projects-api
- collection_type: open
  name: HR Partner REST Absences Reminders API
  slug: open-hr-partner-reminders-api
- collection_type: open
  name: HR Partner REST Absences Renewables API
  slug: open-hr-partner-renewables-api
- collection_type: open
  name: HR Partner REST API
  slug: open-hr-partner-rest-api
- collection_type: open
  name: HR Partner REST Absences Skills API
  slug: open-hr-partner-skills-api
- collection_type: open
  name: HR Partner REST Absences Timesheets API
  slug: open-hr-partner-timesheets-api
- collection_type: open
  name: HR Partner REST Absences Training API
  slug: open-hr-partner-training-api
common:
- group: other
  href: https://artifacts.apis.io/hr-partner/capabilities/hr-partner-capability-edges.yml
  title: HR Partner Business Capability Map
  type: CapabilityMap
  url: capabilities/hr-partner-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hr-partner/overview
- group: agent
  href: https://artifacts.apis.io/hr-partner/agentic-access/hr-partner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hr-partner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hr-partner/security/hr-partner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hr-partner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hr-partner/authentication/hr-partner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hr-partner-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hrpartner.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hrpartner.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hrpartner.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hrpartner.io/
- group: start
  title: ''
  type: Signup
  url: https://hrpartner.io/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://hrpartner.io/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://help.hrpartner.io
- group: company
  title: ''
  type: Blog
  url: https://blog.hrpartner.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hrpartner.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HR-Partner
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hr-partner-software
- group: commercial
  href: https://artifacts.apis.io/hr-partner/plans/hr-partner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hr-partner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hr-partner/rate-limits/hr-partner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hr-partner-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hr-partner/finops/hr-partner-finops.yml
  title: ''
  type: FinOps
  url: finops/hr-partner-finops.yml
- group: design
  href: https://artifacts.apis.io/hr-partner/vocabulary/hr-partner-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hr-partner-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hr-partner/json-ld/hr-partner-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/hr-partner-context.jsonld
created: '2026-05-11'
description: HR Partner is a cloud-based human resources management SaaS platform from HR Partner Software Pty Ltd (Australia), aimed at organizations of roughly 20 to 500 employees. The platform covers employee records, recruitment and applicant tracking, onboarding and training checklists, leave requests and accruals, an employee self-service portal, performance reviews and goals, electronic signatures, expense claims, timesheets, document library, organizational chart, company calendar, and HR reports. HR Partner exposes a single public REST API at api.hrpartner.io, authenticated via per-account API key (x-api-key header), with rate limits of 60 requests/second and a 900 requests-per-minute burst ceiling. The API is read-mostly with selected write endpoints for employees, applicants, applications, timesheets, and reminders, and is described as being in an early release phase.
examples:
- key_count: 12
  name: HR Partner Absence Example
  slug: hr-partner-absence-example
- key_count: 7
  name: HR Partner Applicant Example
  slug: hr-partner-applicant-example
- key_count: 6
  name: HR Partner Application Example
  slug: hr-partner-application-example
- key_count: 7
  name: HR Partner Attachment Example
  slug: hr-partner-attachment-example
- key_count: 9
  name: HR Partner Checklist Example
  slug: hr-partner-checklist-example
- key_count: 5
  name: HR Partner Company Example
  slug: hr-partner-company-example
- key_count: 19
  name: HR Partner Employee Example
  slug: hr-partner-employee-example
- key_count: 7
  name: HR Partner Expense Example
  slug: hr-partner-expense-example
- key_count: 13
  name: HR Partner Goal Example
  slug: hr-partner-goal-example
- key_count: 7
  name: HR Partner Job Listing Example
  slug: hr-partner-job-listing-example
- key_count: 7
  name: HR Partner Leave Balance Example
  slug: hr-partner-leave-balance-example
- key_count: 9
  name: HR Partner Leave Request Example
  slug: hr-partner-leave-request-example
- key_count: 8
  name: HR Partner Project Example
  slug: hr-partner-project-example
- key_count: 5
  name: HR Partner Reminder Example
  slug: hr-partner-reminder-example
- key_count: 9
  name: HR Partner Review Example
  slug: hr-partner-review-example
- key_count: 5
  name: HR Partner Timesheet Example
  slug: hr-partner-timesheet-example
finops:
- has_sources: true
  method: derived
  name: HR Partner Finops
  primary_unit: ''
  service_category: ''
  slug: hr-partner-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hr-partner.png
json_schemas:
- name: Absence
  property_count: 12
  slug: hr-partner-absence
- name: Applicant
  property_count: 7
  slug: hr-partner-applicant
- name: Application
  property_count: 6
  slug: hr-partner-application
- name: Attachment
  property_count: 7
  slug: hr-partner-attachment
- name: Checklist
  property_count: 9
  slug: hr-partner-checklist
- name: Company
  property_count: 5
  slug: hr-partner-company
- name: EmployeeRef
  property_count: 5
  slug: hr-partner-employee-ref
- name: Employee
  property_count: 19
  slug: hr-partner-employee
- name: Expense
  property_count: 7
  slug: hr-partner-expense
- name: Goal
  property_count: 13
  slug: hr-partner-goal
- name: JobListing
  property_count: 7
  slug: hr-partner-job-listing
- name: LeaveBalance
  property_count: 7
  slug: hr-partner-leave-balance
- name: LeaveRequest
  property_count: 9
  slug: hr-partner-leave-request
- name: Project
  property_count: 8
  slug: hr-partner-project
- name: Reminder
  property_count: 5
  slug: hr-partner-reminder
- name: Review
  property_count: 9
  slug: hr-partner-review
- name: Timesheet
  property_count: 5
  slug: hr-partner-timesheet
json_structures:
- name: HR Partner Absence Structure
  property_count: 12
  slug: hr-partner-absence-structure
- name: HR Partner Applicant Structure
  property_count: 7
  slug: hr-partner-applicant-structure
- name: HR Partner Application Structure
  property_count: 6
  slug: hr-partner-application-structure
- name: HR Partner Attachment Structure
  property_count: 7
  slug: hr-partner-attachment-structure
- name: HR Partner Checklist Structure
  property_count: 9
  slug: hr-partner-checklist-structure
- name: HR Partner Company Structure
  property_count: 5
  slug: hr-partner-company-structure
- name: HR Partner Employee Structure
  property_count: 19
  slug: hr-partner-employee-structure
- name: HR Partner Expense Structure
  property_count: 7
  slug: hr-partner-expense-structure
- name: HR Partner Goal Structure
  property_count: 13
  slug: hr-partner-goal-structure
- name: HR Partner Job Listing Structure
  property_count: 7
  slug: hr-partner-job-listing-structure
- name: HR Partner Leave Balance Structure
  property_count: 7
  slug: hr-partner-leave-balance-structure
- name: HR Partner Leave Request Structure
  property_count: 9
  slug: hr-partner-leave-request-structure
- name: HR Partner Project Structure
  property_count: 8
  slug: hr-partner-project-structure
- name: HR Partner Reminder Structure
  property_count: 5
  slug: hr-partner-reminder-structure
- name: HR Partner Review Structure
  property_count: 9
  slug: hr-partner-review-structure
- name: HR Partner Timesheet Structure
  property_count: 5
  slug: hr-partner-timesheet-structure
jsonld:
- class_count: 22
  name: Hr Partner Context
  property_count: 3
  slug: hr-partner-context
layout: provider
modified: '2026-05-23'
name: HR Partner
nav: Providers
network: true
overview: 'HR Partner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Absences API, Addresses API, Applicants API, and 28 more. Tagged areas include Human Resources, HRIS, Employee Records, Leave Management, and Recruiting.


  The HR Partner catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  HR Partner''s developer surface includes authentication, documentation, API reference, signup flow, pricing, support, engineering blog, and 14 more developer resources.'
plans:
- name: HR Partner Plans Pricing
  plan_count: 3
  slug: hr-partner-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: HR Partner Rate Limits
  slug: hr-partner-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HR Partner — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hr-partner-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 18
  extends: []
  name: HR Partner — rest api rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 4
  slug: hr-partner-rest-api-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 18.8
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 23.5
    contract_quality: 61.3
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hr-partner/hr-partner-2026-06-20T182858.png
security:
- kind: authentication
  name: HR Partner Authentication
  slug: hr-partner-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HR Partner Domain Security
  slug: hr-partner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hr-partner
tags:
- Human Resources
- HRIS
- Employee Records
- Leave Management
- Recruiting
- Applicant Tracking
- Onboarding
- Performance Management
- Timesheets
- Expense Management
- Document Library
- E-Signature
- Software-as-a-Service
- Australia
website: https://hrpartner.io
---
