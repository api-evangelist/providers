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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: paginated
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
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Workday Agentic Access
  operation_count: 104
  slug: workday-agentic-access
  summary_line: 104 operations · 17 acting · 1 human-in-the-loop
api_count: 16
apis:
- description: Strategic Sourcing API for managing sourcing events, awards, contracts, suppliers, spend categories, and procurement workflows.
  name: Workday Strategic Sourcing API
  slug: strategic-sourcing-api
- description: Standards-based SOAP API providing programmatic access to Workday business management services with WSDL and XML Schema definitions. Covers 55 service areas including Human Resources, Payroll, Benefit
  name: Workday SOAP Web Services API
  slug: soap-web-services-api
- description: Workday Extend platform for building custom applications that integrate with Workday. Provides low-code and no-code developer tools for creating business solutions.
  name: Workday Extend API
  slug: extend-api
- description: Adaptive Planning REST and XML APIs for managing planning data, accounts, dimensions, and custom reports. Supports integration with enterprise planning and budgeting workflows.
  name: Workday Adaptive Planning API
  slug: adaptive-planning-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing absence types.
  name: Workday Absence Types API
  phrasing_intents:
  - id: getEligibleAbsenceTypes
    intent: List absence types a worker is eligible for
    question: Which absence types is a particular worker eligible to take?
  phrasing_ops: 1
  slug: workday-absence-types-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing accounting journals.
  name: Workday Accounting API
  phrasing_intents:
  - id: getAccountingJournals
    intent: List accounting journals
    question: What journal entries have been posted in Workday recently?
  - id: getAccountingJournalById
    intent: Get an accounting journal
    question: How do I see the details of one journal entry?
  phrasing_ops: 2
  slug: workday-accounting-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing benefit elections.
  name: Workday Benefit Elections API
  phrasing_intents:
  - id: getBenefitElections
    intent: Get a worker's benefit elections
    question: What benefits is a worker currently enrolled in?
  - id: changeBenefits
    intent: Start a benefit change event
    question: How do I change a worker's benefits after a life event?
  phrasing_ops: 2
  slug: workday-benefit-elections-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing benefit plans.
  name: Workday Benefit Plans API
  phrasing_intents:
  - id: getEligibleBenefitPlans
    intent: List benefit plans a worker is eligible for
    question: Which benefit plans is a particular worker eligible to enroll in?
  - id: getBenefitPlans
    intent: List benefit plans
    question: What benefit plans are available to employees?
  phrasing_ops: 2
  slug: workday-benefit-plans-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing candidates.
  name: Workday Candidates API
  phrasing_intents:
  - id: getCandidates
    intent: Search candidates
    question: How do I find candidates matching a name?
  - id: getCandidateById
    intent: Get a candidate
    question: How do I look up one candidate by ID?
  phrasing_ops: 2
  slug: workday-candidates-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing compensation plans and grades.
  name: Workday Compensation Plans API
  phrasing_intents:
  - id: getCompensationPlans
    intent: List a worker's compensation plans
    question: Which compensation plans are assigned to a worker?
  - id: requestCompensationChange
    intent: Request a pay change for a worker
    question: How do I request a pay change for an employee?
  - id: getCompensationGrades
    intent: List compensation grades
    question: What pay grades exist in the company?
  phrasing_ops: 3
  slug: workday-compensation-plans-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing contact information.
  name: Workday Contact Information API
  phrasing_intents:
  - id: getHomeContactInformation
    intent: Get a person's home contact details
    question: What home address and phone number does a worker have on file?
  - id: getWorkContactInformation
    intent: Get a person's work contact details
    question: What work email and phone number is listed for a worker?
  phrasing_ops: 2
  slug: workday-contact-information-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing data loading tasks.
  name: Workday Data Change Tasks API
  phrasing_intents:
  - id: getDataChangeTasks
    intent: List data change tasks
    question: Which data change tasks have been created to load data into Prism Analytics datasets?
  - id: createDataChangeTask
    intent: Create a data change task
    question: How do I load a file into a Prism Analytics dataset?
  - id: getDataChangeTaskById
    intent: Get a data change task
    question: What is the status of a specific data change task?
  - id: getDataChangeTaskActivities
    intent: List activities of a data change task
    question: What activities have been recorded for a data change task?
  phrasing_ops: 4
  slug: workday-data-change-tasks-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for discovering available data sources and fields.
  name: Workday Data Sources API
  phrasing_intents:
  - id: getDataSources
    intent: List WQL data sources
    question: Which Workday Query Language data sources can I query?
  - id: getDataSourceById
    intent: Get a WQL data source
    question: What fields does a particular WQL data source expose?
  - id: getDataSourceFields
    intent: List fields of a WQL data source
    question: Which fields can I select from a given WQL data source?
  phrasing_ops: 3
  slug: workday-data-sources-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing Prism Analytics datasets.
  name: Workday Datasets API
  phrasing_intents:
  - id: getDatasets
    intent: List Prism Analytics datasets
    question: Which Prism Analytics datasets exist in my tenant?
  - id: createDataset
    intent: Create a Prism Analytics dataset
    question: How do I create a new Prism Analytics dataset with its own fields?
  - id: getDatasetById
    intent: Get a Prism Analytics dataset
    question: What fields and metadata does a specific Prism dataset have?
  - id: updateDataset
    intent: Update a Prism Analytics dataset
    question: Can I change the fields of an existing Prism dataset?
  - id: deleteDataset
    intent: Delete a Prism Analytics dataset
    question: How do I delete a Prism Analytics dataset I no longer use?
  phrasing_ops: 5
  slug: workday-datasets-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing worker dependents.
  name: Workday Dependents API
  phrasing_intents:
  - id: getDependents
    intent: List a worker's dependents
    question: Who are the dependents on a worker's benefits account?
  phrasing_ops: 1
  slug: workday-dependents-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing expense reports.
  name: Workday Expenses API
  phrasing_intents:
  - id: getExpenseReports
    intent: List expense reports
    question: Which expense reports have been submitted in Workday?
  - id: getExpenseReportById
    intent: Get an expense report
    question: How do I view the details of one expense report?
  phrasing_ops: 2
  slug: workday-expenses-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing feedback and feedback badges.
  name: Workday Feedback API
  phrasing_intents:
  - id: getFeedbackBadges
    intent: List feedback badges a worker received
    question: Which feedback badges has a worker collected?
  - id: giveFeedbackBadge
    intent: Give a feedback badge to a worker
    question: How do I give a peer a feedback badge?
  - id: requestFeedback
    intent: Request feedback on a worker
    question: How do I start a 360 feedback request for a worker?
  phrasing_ops: 3
  slug: workday-feedback-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for file upload containers.
  name: Workday File Containers API
  phrasing_intents:
  - id: createFileContainer
    intent: Create a file container for a data change task
    question: How do I create a file container to upload data files for a Prism data change task?
  - id: getFileContainerById
    intent: Get a file container
    question: What files are in a Prism file container?
  phrasing_ops: 2
  slug: workday-file-containers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing worker goals.
  name: Workday Goals API
  phrasing_intents:
  - id: getWorkerGoals
    intent: Get a worker's goals
    question: What goals has a worker been given?
  phrasing_ops: 1
  slug: workday-goals-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing job applications.
  name: Workday Job Applications API
  phrasing_intents:
  - id: getJobApplications
    intent: List job applications
    question: What applications have been submitted to a job posting?
  - id: getJobApplicationById
    intent: Get a job application
    question: What details are on a specific job application?
  phrasing_ops: 2
  slug: workday-job-applications-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing job postings.
  name: Workday Job Postings API
  phrasing_intents:
  - id: getJobPostings
    intent: List job postings
    question: Which job postings are open in Workday?
  - id: getJobPostingById
    intent: Get a job posting
    question: What are the details of a specific job posting?
  phrasing_ops: 2
  slug: workday-job-postings-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing job profiles.
  name: Workday Job Profiles API
  phrasing_intents:
  - id: getJobProfiles
    intent: List job profiles
    question: Which job profiles exist in Workday?
  - id: getJobProfileById
    intent: Get a job profile
    question: What are the details of a specific job profile?
  phrasing_ops: 2
  slug: workday-job-profiles-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing job requisitions.
  name: Workday Job Requisitions API
  phrasing_intents:
  - id: getJobRequisitions
    intent: List job requisitions
    question: Which job requisitions are open for hiring?
  - id: getJobRequisitionById
    intent: Get a job requisition
    question: What are the details of a specific job requisition?
  phrasing_ops: 2
  slug: workday-job-requisitions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing leaves of absence.
  name: Workday Leave of Absence API
  phrasing_intents:
  - id: getLeavesOfAbsence
    intent: List a worker's leaves of absence
    question: What leaves of absence has a worker taken?
  - id: requestLeaveOfAbsence
    intent: Request a leave of absence
    question: How do I request a leave of absence for an employee?
  phrasing_ops: 2
  slug: workday-leave-of-absence-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing location data.
  name: Workday Locations API
  phrasing_intents:
  - id: getLocations
    intent: List work locations
    question: Which work locations are set up in Workday?
  - id: getLocationById
    intent: Get a work location
    question: What details are stored for one location?
  phrasing_ops: 2
  slug: workday-locations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing mentorship relationships.
  name: Workday Mentorships API
  phrasing_intents:
  - id: getMentorships
    intent: List a worker's mentorships
    question: Which mentors and mentees is a worker involved in?
  phrasing_ops: 1
  slug: workday-mentorships-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for one-time payment requests.
  name: Workday One-Time Payments API
  phrasing_intents:
  - id: requestOneTimePayment
    intent: Request a one-time payment for a worker
    question: How do I pay an employee a one-time bonus?
  phrasing_ops: 1
  slug: workday-one-time-payments-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing organizational data.
  name: Workday Organizations API
  phrasing_intents:
  - id: getSupervisoryOrganizations
    intent: List supervisory organizations
    question: Which supervisory organizations exist in Workday?
  - id: getSupervisoryOrganizationById
    intent: Get a supervisory organization
    question: What are the details of one supervisory organization?
  phrasing_ops: 2
  slug: workday-organizations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing pay groups and pay periods.
  name: Workday Pay Groups API
  phrasing_intents:
  - id: getPayGroups
    intent: List pay groups
    question: Which pay groups exist in Workday Payroll?
  - id: getPayGroupById
    intent: Get a pay group
    question: What are the details of one pay group?
  - id: getPayGroupDetails
    intent: Get a pay group's pay periods
    question: What pay periods are set up for a pay group?
  phrasing_ops: 3
  slug: workday-pay-groups-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing payroll inputs.
  name: Workday Payroll Inputs API
  phrasing_intents:
  - id: getPayrollInputs
    intent: Get a worker's payroll inputs
    question: What payroll inputs have been recorded for a worker?
  phrasing_ops: 1
  slug: workday-payroll-inputs-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing person data.
  name: Workday People API
  phrasing_intents:
  - id: getPeople
    intent: Search people
    question: How do I find a person by name?
  - id: getPersonById
    intent: Get a person's profile
    question: How do I get the full profile of one person?
  - id: getPersonalInformation
    intent: Get a person's personal details
    question: How do I get someone's name and date of birth?
  phrasing_ops: 3
  slug: workday-people-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing performance reviews.
  name: Workday Performance Reviews API
  phrasing_intents:
  - id: getPerformanceReviews
    intent: List a worker's performance reviews
    question: What performance reviews have been done for a worker?
  phrasing_ops: 1
  slug: workday-performance-reviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing positions.
  name: Workday Positions API
  phrasing_intents:
  - id: getPositions
    intent: List staffing positions
    question: Which positions are open in our organization?
  - id: getPositionById
    intent: Get a staffing position
    question: What are the details of one position?
  phrasing_ops: 2
  slug: workday-positions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing suppliers and purchase orders.
  name: Workday Procurement API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers are in our procurement system?
  - id: getSupplierById
    intent: Get a supplier
    question: What are the details of a specific supplier?
  - id: getPurchaseOrders
    intent: List purchase orders
    question: What purchase orders have been raised?
  phrasing_ops: 3
  slug: workday-procurement-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing recruiting prospects.
  name: Workday Prospects API
  phrasing_intents:
  - id: getProspects
    intent: List recruiting prospects
    question: Who are the recruiting prospects in Workday Recruiting?
  phrasing_ops: 1
  slug: workday-prospects-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for executing WQL queries.
  name: Workday Query API
  phrasing_intents:
  - id: executeWqlQuery
    intent: Run a Workday Query Language query
    question: Can I pull a list of active workers from Workday with a WQL query?
  phrasing_ops: 1
  slug: workday-query-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for accessing common reference data and lookup values.
  name: Workday Reference Data API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: Which countries are available for employee addresses?
  - id: getCountryById
    intent: Get a country
    question: What details are stored for a specific country?
  - id: getCurrencies
    intent: List currencies
    question: What currencies can I use for payroll?
  - id: getCurrencyById
    intent: Get a currency
    question: What are the details of one currency?
  - id: getLanguages
    intent: List the supported languages
    question: Which languages are supported in Workday?
  - id: getGenders
    intent: List gender values
    question: What gender values can I set on an employee?
  - id: getMaritalStatuses
    intent: List marital status values
    question: What marital status values can I use?
  phrasing_ops: 7
  slug: workday-reference-data-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for accessing custom report data via RaaS.
  name: Workday Reports API
  phrasing_intents:
  - id: getCustomReport
    intent: Run a custom published report
    question: How do I get data from a custom report published as a web service?
  phrasing_ops: 1
  slug: workday-reports-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing customer invoices.
  name: Workday Revenue API
  phrasing_intents:
  - id: getCustomerInvoices
    intent: List customer invoices
    question: What invoices have been issued to our customers?
  phrasing_ops: 1
  slug: workday-revenue-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing compensation scorecards and results.
  name: Workday Scorecards API
  phrasing_intents:
  - id: getCompensationScorecards
    intent: List compensation scorecards
    question: Which compensation scorecards exist for our annual review cycle?
  - id: getCompensationScorecardById
    intent: Get a compensation scorecard
    question: What are the details of one compensation scorecard?
  - id: getCompensationScorecardResults
    intent: Get results for a scorecard
    question: What are the results of a particular compensation scorecard?
  phrasing_ops: 3
  slug: workday-scorecards-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for staffing events and organization assignments.
  name: Workday Staffing API
  phrasing_intents:
  - id: getOrganizationAssignments
    intent: List a worker's organization assignments
    question: Which departments and roles has a worker been assigned to?
  - id: createJobChange
    intent: Request a job change for a worker
    question: How do I move a worker to a new position?
  - id: requestOneTimePayment
    intent: Request a one-time payment for a worker
    question: How do I pay a worker a one-off bonus?
  - id: terminateWorker
    intent: Terminate a worker
    question: How do I end an employee's employment?
  phrasing_ops: 4
  slug: workday-staffing-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing succession plans.
  name: Workday Succession Planning API
  phrasing_intents:
  - id: getSuccessionPlans
    intent: List succession plans
    question: Which succession plans exist for leadership talent?
  - id: getSuccessionPlanById
    intent: Get a succession plan
    question: What are the details of one succession plan?
  phrasing_ops: 2
  slug: workday-succession-planning-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing Prism Analytics tables.
  name: Workday Tables API
  phrasing_intents:
  - id: getTables
    intent: List Prism Analytics tables
    question: Which Prism Analytics tables exist in my tenant?
  - id: getTableById
    intent: Get a Prism Analytics table
    question: How do I see the details of one Prism Analytics table?
  phrasing_ops: 2
  slug: workday-tables-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing talent profiles and skills.
  name: Workday Talent Profiles API
  phrasing_intents:
  - id: getTalentProfile
    intent: Get a worker's talent profile
    question: What does a worker's talent profile include?
  - id: getWorkerSkills
    intent: List a worker's skills
    question: What skills does a worker have?
  - id: getWorkerCertifications
    intent: List a worker's certifications
    question: Which certifications does a worker hold?
  phrasing_ops: 3
  slug: workday-talent-profiles-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing time clock events.
  name: Workday Time Clock API
  phrasing_intents:
  - id: getTimeClockEvents
    intent: List a worker's time clock events
    question: What did a worker clock in and out for each day this week?
  - id: createTimeClockEvent
    intent: Clock a worker in or out
    question: How do I record a clock-in or clock-out for an employee?
  phrasing_ops: 2
  slug: workday-time-clock-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing time entries.
  name: Workday Time Entries API
  phrasing_intents:
  - id: getTimeEntries
    intent: List a worker's time entries
    question: How do I see the hours a worker has logged?
  - id: requestTimeEntry
    intent: Request a time entry for a worker
    question: How do I log hours for an employee?
  phrasing_ops: 2
  slug: workday-time-entries-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing time-off requests and entries.
  name: Workday Time Off API
  phrasing_intents:
  - id: requestTimeOff
    intent: Submit a time-off request
    question: How do I submit a vacation request for a worker?
  - id: getTimeOffEntries
    intent: List a worker's time-off entries
    question: What time-off entries have been recorded for a worker?
  - id: getTimeOffBalances
    intent: Get a worker's time-off balances
    question: How much time off does a worker have left?
  phrasing_ops: 3
  slug: workday-time-off-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing timesheets.
  name: Workday Timesheets API
  phrasing_intents:
  - id: getTimesheets
    intent: List a worker's timesheets
    question: What timesheets have I submitted as a worker?
  phrasing_ops: 1
  slug: workday-timesheets-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/
  baseurl_source: declared
  description: Endpoints for managing worker data.
  name: Workday Workers API
  phrasing_intents:
  - id: getWorkers
    intent: List workers
    question: How do I get a list of all workers in Workday?
  - id: getWorkerById
    intent: Get a worker's profile
    question: What does a single worker's profile contain?
  - id: getWorkerHistory
    intent: Get a worker's change history
    question: What has changed on a worker's record over time?
  - id: getWorkerPhoto
    intent: Get a worker's photo
    question: Where do I get an employee's profile photo?
  - id: getWorkerBusinessTitleChanges
    intent: Get a worker's business title history
    question: What business titles has an employee held?
  - id: getWorkerInboxTasks
    intent: Get a worker's inbox tasks
    question: What tasks are waiting in a worker's inbox?
  phrasing_ops: 6
  slug: workday-workers-api
- baseURL: https://api.workdayspend.com/services/
  baseurl_source: declared
  description: Endpoints for accessing pay slips.
  name: Workday Payslips API
  phrasing_intents:
  - id: getPaySlips
    intent: Get a worker's pay slips
    question: Where can I get a worker's pay slips?
  phrasing_ops: 1
  slug: workday-payslips-api
arazzos:
- description: Read a worker's current benefit elections and eligible plans, then initiate a benefit change event.
  name: Workday Change Benefits
  slug: workday-change-benefits-workflow
- description: Confirm a worker, look up the target job profile and position, then initiate a job change.
  name: Workday Change Worker Job
  slug: workday-change-worker-job-workflow
- description: Confirm a worker and read their recent clock events, then record a new clock in/out event.
  name: Workday Clock Time Event
  slug: workday-clock-time-event-workflow
- description: Search supervisory organizations, load the first match's detail, and list its workers.
  name: Workday Explore Supervisory Organization
  slug: workday-explore-supervisory-org-workflow
- description: Search workers by name, then load the matched worker's full detail and recent history.
  name: Workday Find Worker and Load Detail
  slug: workday-find-worker-detail-workflow
- description: Confirm a worker and review their existing badges, then give a new feedback badge.
  name: Workday Give Feedback Badge
  slug: workday-give-feedback-badge-workflow
- description: Confirm a worker and read their timesheets, then log a new time entry.
  name: Workday Log Time Entry
  slug: workday-log-time-entry-workflow
- description: Search people, load the first match's detail, then gather home and work contact information.
  name: Workday Person Contact 360
  slug: workday-person-contact-360-workflow
- description: Create a Prism dataset, stage a file container, create a data change task, and confirm its status.
  name: Workday Prism Load Dataset
  slug: workday-prism-load-dataset-workflow
- description: Read a worker's current compensation and available grades, then request a compensation change.
  name: Workday Request Compensation Change
  slug: workday-request-compensation-change-workflow
- description: Read a worker's goals and reviews, then request feedback from respondents.
  name: Workday Request Feedback
  slug: workday-request-feedback-workflow
- description: Confirm a worker, review existing leaves, then submit a new leave of absence request.
  name: Workday Request Leave of Absence
  slug: workday-request-leave-of-absence-workflow
- description: Confirm a worker and read their pay slips, then submit a one-time payment request.
  name: Workday Request One-Time Payment
  slug: workday-request-one-time-payment-workflow
- description: List expense reports, load the first report's detail, and cross-reference accounting journals.
  name: Workday Review Expense Reports
  slug: workday-review-expense-reports-workflow
- description: List job requisitions, load a requisition's detail and its posting, then review job applications.
  name: Workday Review Recruiting Pipeline
  slug: workday-review-recruiting-pipeline-workflow
- description: List suppliers, load the first supplier's detail, then review purchase orders and customer invoices.
  name: Workday Review Supplier Spend
  slug: workday-review-supplier-spend-workflow
- description: Confirm a worker, then assemble their talent profile, skills, and certifications.
  name: Workday Review Talent Profile
  slug: workday-review-talent-profile-workflow
- description: Confirm a worker, check eligible absence types and balances, then submit a time-off request.
  name: Workday Submit Time Off
  slug: workday-submit-time-off-workflow
- description: Confirm a worker and review their organization assignments, then initiate a termination event.
  name: Workday Terminate Worker
  slug: workday-terminate-worker-workflow
- description: Discover a WQL data source and its fields, then execute a WQL query against it.
  name: Workday WQL Discover and Query
  slug: workday-wql-discover-and-query-workflow
artifact_total: 744
collections:
- collection_type: postman
  name: Workday Absence Management API
  slug: postman-absenceManagement
- collection_type: postman
  name: Workday Benefits API
  slug: postman-benefits
- collection_type: postman
  name: Workday Compensation API
  slug: postman-compensation
- collection_type: postman
  name: Workday Financial Management API
  slug: postman-financialManagement
- collection_type: postman
  name: Workday HCM API
  slug: postman-hcm
- collection_type: postman
  name: Workday Payroll API
  slug: postman-payroll
- collection_type: postman
  name: Workday Performance Management API
  slug: postman-performanceManagement
- collection_type: postman
  name: Workday Person API
  slug: postman-person
- collection_type: postman
  name: Workday Prism Analytics API
  slug: postman-prismAnalytics
- collection_type: postman
  name: Workday Report-as-a-Service API
  slug: postman-raas
- collection_type: postman
  name: Workday Recruiting API
  slug: postman-recruiting
- collection_type: postman
  name: Workday Staffing API
  slug: postman-staffing
- collection_type: postman
  name: Workday Talent Management API
  slug: postman-talent
- collection_type: postman
  name: Workday Time Tracking API
  slug: postman-timeTracking
- collection_type: postman
  name: Workday WQL API
  slug: postman-wql
- collection_type: open
  name: Workday Absence Management API
  slug: open-absenceManagement
- collection_type: open
  name: Workday Benefits API
  slug: open-benefits
- collection_type: open
  name: Workday Common API
  slug: open-common
- collection_type: open
  name: Workday Compensation API
  slug: open-compensation
- collection_type: open
  name: Workday Financial Management API
  slug: open-financialManagement
- collection_type: open
  name: Workday HCM API
  slug: open-hcm
- collection_type: open
  name: Workday Payroll API
  slug: open-payroll
- collection_type: open
  name: Workday Performance Management API
  slug: open-performanceManagement
- collection_type: open
  name: Workday Person API
  slug: open-person
- collection_type: open
  name: Workday Prism Analytics API
  slug: open-prismAnalytics
- collection_type: open
  name: Workday Report-as-a-Service API
  slug: open-raas
- collection_type: open
  name: Workday Recruiting API
  slug: open-recruiting
- collection_type: open
  name: Workday Staffing API
  slug: open-staffing
- collection_type: open
  name: Workday Talent Management API
  slug: open-talent
- collection_type: open
  name: Workday Time Tracking API
  slug: open-timeTracking
- collection_type: open
  name: Workday Absence Management Absence Types API
  slug: open-workday-absence-types-api
- collection_type: open
  name: Workday Financial Management Accounting API
  slug: open-workday-accounting-api
- collection_type: open
  name: Workday Benefits Benefit Elections API
  slug: open-workday-benefit-elections-api
- collection_type: open
  name: Workday Benefits Benefit Plans API
  slug: open-workday-benefit-plans-api
- collection_type: open
  name: Workday Recruiting Candidates API
  slug: open-workday-candidates-api
- collection_type: open
  name: Workday Compensation Compensation Plans API
  slug: open-workday-compensation-plans-api
- collection_type: open
  name: Workday Person Contact Information API
  slug: open-workday-contact-information-api
- collection_type: open
  name: Workday Prism Analytics Data Change Tasks API
  slug: open-workday-data-change-tasks-api
- collection_type: open
  name: Workday WQL Data Sources API
  slug: open-workday-data-sources-api
- collection_type: open
  name: Workday Prism Analytics Datasets API
  slug: open-workday-datasets-api
- collection_type: open
  name: Workday Benefits Dependents API
  slug: open-workday-dependents-api
- collection_type: open
  name: Workday Financial Management Expenses API
  slug: open-workday-expenses-api
- collection_type: open
  name: Workday Performance Management Feedback API
  slug: open-workday-feedback-api
- collection_type: open
  name: Workday Prism Analytics File Containers API
  slug: open-workday-file-containers-api
- collection_type: open
  name: Workday Performance Management Goals API
  slug: open-workday-goals-api
- collection_type: open
  name: Workday Recruiting Job Applications API
  slug: open-workday-job-applications-api
- collection_type: open
  name: Workday Recruiting Job Postings API
  slug: open-workday-job-postings-api
- collection_type: open
  name: Workday Staffing Job Profiles API
  slug: open-workday-job-profiles-api
- collection_type: open
  name: Workday Recruiting Job Requisitions API
  slug: open-workday-job-requisitions-api
- collection_type: open
  name: Workday Absence Management Leave of Absence API
  slug: open-workday-leave-of-absence-api
- collection_type: open
  name: Workday HCM Locations API
  slug: open-workday-locations-api
- collection_type: open
  name: Workday Talent Management Mentorships API
  slug: open-workday-mentorships-api
- collection_type: open
  name: Workday Compensation One-Time Payments API
  slug: open-workday-one-time-payments-api
- collection_type: open
  name: Workday HCM Organizations API
  slug: open-workday-organizations-api
- collection_type: open
  name: Workday Payroll Pay Groups API
  slug: open-workday-pay-groups-api
- collection_type: open
  name: Workday Payroll Pay Slips API
  slug: open-workday-pay-slips-api
- collection_type: open
  name: Workday Payroll Payroll Inputs API
  slug: open-workday-payroll-inputs-api
- collection_type: open
  name: Workday Person People API
  slug: open-workday-people-api
- collection_type: open
  name: Workday Staffing Positions API
  slug: open-workday-positions-api
- collection_type: open
  name: Workday Financial Management Procurement API
  slug: open-workday-procurement-api
- collection_type: open
  name: Workday Recruiting Prospects API
  slug: open-workday-prospects-api
- collection_type: open
  name: Workday WQL Query API
  slug: open-workday-query-api
- collection_type: open
  name: Workday Common Reference Data API
  slug: open-workday-reference-data-api
- collection_type: open
  name: Workday Report-as-a-Service Reports API
  slug: open-workday-reports-api
- collection_type: open
  name: Workday Financial Management Revenue API
  slug: open-workday-revenue-api
- collection_type: open
  name: Workday Compensation Scorecards API
  slug: open-workday-scorecards-api
- collection_type: open
  name: Workday Staffing API
  slug: open-workday-staffing-api
- collection_type: open
  name: Workday Talent Management Succession Planning API
  slug: open-workday-succession-planning-api
- collection_type: open
  name: Workday Prism Analytics Tables API
  slug: open-workday-tables-api
- collection_type: open
  name: Workday Talent Management Talent Profiles API
  slug: open-workday-talent-profiles-api
- collection_type: open
  name: Workday Time Tracking Time Clock API
  slug: open-workday-time-clock-api
- collection_type: open
  name: Workday Time Tracking Time Entries API
  slug: open-workday-time-entries-api
- collection_type: open
  name: Workday Absence Management Time Off API
  slug: open-workday-time-off-api
- collection_type: open
  name: Workday Time Tracking Timesheets API
  slug: open-workday-timesheets-api
- collection_type: open
  name: Workday HCM Workers API
  slug: open-workday-workers-api
- collection_type: open
  name: Workday WQL API
  slug: open-wql
common:
- group: build
  href: https://artifacts.apis.io/workday/cli/workday-cli.yml
  title: ''
  type: CLI
  url: cli/workday-cli.yml
- group: operate
  href: https://artifacts.apis.io/workday/rate-limits/workday-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workday-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/workday/rules/workday-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday/rules/workday-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-rules.yml
- group: design
  href: https://artifacts.apis.io/workday/rules/workday-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday/json-ld/workday-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-context.jsonld
- group: design
  href: https://artifacts.apis.io/workday/vocabulary/workday-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workday/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/workday/lifecycle/workday-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/workday-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/workday/hosts/workday-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workday-hosts.yml
- group: build
  href: https://artifacts.apis.io/workday/integrations/workday-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/workday-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workday/vendors/workday-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workday-vendors.yml
- group: build
  href: https://artifacts.apis.io/workday/packages/workday-packages.yml
  title: ''
  type: SDKs
  url: packages/workday-packages.yml
- group: start
  title: ''
  type: Login
  url: https://signin.resourcecenter.workday.com/login/login.htm?fromURI=%2Fapp%2Fworkdayciam_workdaycommunity_1%2Fexk1lccolxpyQ8feC4x7%2Fsso%2Fsaml%3FSAMLRequest%3DfVJNb%252BIwEL3zKyrfiZMAaWoBUha2LRIFttA97AU5ztBaje3U4xT492uSfmxXKiMfPON5z%252FOePUSuyopltXvS9%252FBSA7rOhY%252BDKjWy5nBEaquZ4SiRaa4AmRNsnd3NWRyErLLGGWFK8h%252FsPIojgnXS6BY2m47IcvFzvryZLbYiTy8hT9L%252B1UCEvTAvYjHgOU9EwYtdClciTnuDXU%252B00N9g0fOMiKclnZYNsYaZRse18%252FUwTrpR7NcmTFg%252FZb3kTwuderFSc9fAn5yrkFGK8lFLHVhAU1sBArQDG%252ByNfS74MRBGUV5V9C0Xkqvt%252B94oVWvpjtuIwuE5KoV35VAdf6U7mPQPlxTR0JMz7eWrN99%252BSF1I%252FXjerrxtQna72ay6q%252BV605Jk7zZOjMZagV2DfZUCHu7nn4o%252BBvui4jQJ5QLJuGEannLWOGfHZ5FD%252Bm%252FrJ7hiCz%252F3bLoypRTHpn6Ka2MVd9%252FLi4Koqciiu2taGSguy6wo%252FBMg%252BeDJytLsJxa4gxFxtgZyQceddpiv%252F3f8Fw%253D%253D%26RelayState%3Dhttps%253A%252F%252Fcommunity.workday.com%252Ftrust%252Fstatus
- group: commercial
  href: https://artifacts.apis.io/workday/plans/workday-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday/finops/workday-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: other
  href: https://artifacts.apis.io/workday/capabilities/workday-capability-edges.yml
  title: Workday Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/workday/agentic-access/workday-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/workday/packages/workday-packages.yml
  title: ''
  type: Packages
  url: packages/workday-packages.yml
- group: design
  href: https://artifacts.apis.io/workday/components/workday-components.yml
  title: ''
  type: Components
  url: components/workday-components.yml
- group: agent
  href: https://artifacts.apis.io/workday/mcp/workday-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/workday-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workday/llms/workday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workday-llms.txt
- group: design
  href: https://artifacts.apis.io/workday/conformance/workday-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workday-conformance.yml
- group: design
  href: https://artifacts.apis.io/workday/errors/workday-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workday-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workday/lifecycle/workday-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workday-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workday/conventions/workday-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workday-conventions.yml
- group: design
  href: https://artifacts.apis.io/workday/data-model/workday-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workday-data-model.yml
- group: operate
  href: https://artifacts.apis.io/workday/changelog/workday-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workday-changelog.yml
- group: agent
  href: https://artifacts.apis.io/workday/well-known/workday-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workday-well-known.yml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-hcm-overlay.yaml
  title: Workday HCM enhancements
  type: Overlay
  url: overlays/workday-hcm-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-financialManagement-overlay.yaml
  title: Workday Financial Management enhancements
  type: Overlay
  url: overlays/workday-financialManagement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-recruiting-overlay.yaml
  title: Workday Recruiting enhancements
  type: Overlay
  url: overlays/workday-recruiting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-timeTracking-overlay.yaml
  title: Workday Time Tracking enhancements
  type: Overlay
  url: overlays/workday-timeTracking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-benefits-overlay.yaml
  title: Workday Benefits enhancements
  type: Overlay
  url: overlays/workday-benefits-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-absenceManagement-overlay.yaml
  title: Workday Absence Management enhancements
  type: Overlay
  url: overlays/workday-absenceManagement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-compensation-overlay.yaml
  title: Workday Compensation enhancements
  type: Overlay
  url: overlays/workday-compensation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-payroll-overlay.yaml
  title: Workday Payroll enhancements
  type: Overlay
  url: overlays/workday-payroll-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-person-overlay.yaml
  title: Workday Person enhancements
  type: Overlay
  url: overlays/workday-person-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-performanceManagement-overlay.yaml
  title: Workday Performance Management enhancements
  type: Overlay
  url: overlays/workday-performanceManagement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-talent-overlay.yaml
  title: Workday Talent enhancements
  type: Overlay
  url: overlays/workday-talent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-staffing-overlay.yaml
  title: Workday Staffing enhancements
  type: Overlay
  url: overlays/workday-staffing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-common-overlay.yaml
  title: Workday Common enhancements
  type: Overlay
  url: overlays/workday-common-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-prismAnalytics-overlay.yaml
  title: Workday Prism Analytics enhancements
  type: Overlay
  url: overlays/workday-prismAnalytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-raas-overlay.yaml
  title: Workday RaaS enhancements
  type: Overlay
  url: overlays/workday-raas-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday/overlays/workday-wql-overlay.yaml
  title: Workday WQL enhancements
  type: Overlay
  url: overlays/workday-wql-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/workday/security/workday-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday/security/workday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday/authentication/workday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday/scopes/workday-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday/overview
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-change-benefits-workflow.yml
  title: Workday Change Benefits
  type: Arazzo
  url: arazzo/workday-change-benefits-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-change-worker-job-workflow.yml
  title: Workday Change Worker Job
  type: Arazzo
  url: arazzo/workday-change-worker-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-clock-time-event-workflow.yml
  title: Workday Clock Time Event
  type: Arazzo
  url: arazzo/workday-clock-time-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-explore-supervisory-org-workflow.yml
  title: Workday Explore Supervisory Organization
  type: Arazzo
  url: arazzo/workday-explore-supervisory-org-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-find-worker-detail-workflow.yml
  title: Workday Find Worker and Load Detail
  type: Arazzo
  url: arazzo/workday-find-worker-detail-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-give-feedback-badge-workflow.yml
  title: Workday Give Feedback Badge
  type: Arazzo
  url: arazzo/workday-give-feedback-badge-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-log-time-entry-workflow.yml
  title: Workday Log Time Entry
  type: Arazzo
  url: arazzo/workday-log-time-entry-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-person-contact-360-workflow.yml
  title: Workday Person Contact 360
  type: Arazzo
  url: arazzo/workday-person-contact-360-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-prism-load-dataset-workflow.yml
  title: Workday Prism Load Dataset
  type: Arazzo
  url: arazzo/workday-prism-load-dataset-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-request-compensation-change-workflow.yml
  title: Workday Request Compensation Change
  type: Arazzo
  url: arazzo/workday-request-compensation-change-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-request-feedback-workflow.yml
  title: Workday Request Feedback
  type: Arazzo
  url: arazzo/workday-request-feedback-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-request-leave-of-absence-workflow.yml
  title: Workday Request Leave of Absence
  type: Arazzo
  url: arazzo/workday-request-leave-of-absence-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-request-one-time-payment-workflow.yml
  title: Workday Request One-Time Payment
  type: Arazzo
  url: arazzo/workday-request-one-time-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-review-expense-reports-workflow.yml
  title: Workday Review Expense Reports
  type: Arazzo
  url: arazzo/workday-review-expense-reports-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-review-recruiting-pipeline-workflow.yml
  title: Workday Review Recruiting Pipeline
  type: Arazzo
  url: arazzo/workday-review-recruiting-pipeline-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-review-supplier-spend-workflow.yml
  title: Workday Review Supplier Spend
  type: Arazzo
  url: arazzo/workday-review-supplier-spend-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-review-talent-profile-workflow.yml
  title: Workday Review Talent Profile
  type: Arazzo
  url: arazzo/workday-review-talent-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-submit-time-off-workflow.yml
  title: Workday Submit Time Off
  type: Arazzo
  url: arazzo/workday-submit-time-off-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-terminate-worker-workflow.yml
  title: Workday Terminate Worker
  type: Arazzo
  url: arazzo/workday-terminate-worker-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday/arazzo/workday-wql-discover-and-query-workflow.yml
  title: Workday WQL Discover and Query
  type: Arazzo
  url: arazzo/workday-wql-discover-and-query-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/workday
- group: auth
  title: ''
  type: Authentication
  url: https://community.workday.com/sites/default/files/file-hosting/restapi/index.html#authentication
- group: operate
  title: ''
  type: StatusPage
  url: https://community.workday.com/trust/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/api
- group: start
  title: ''
  type: Console
  url: https://developer.workday.com/about
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/application-development.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workday
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/services/support.html
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.workday.com/en-US/home
- group: company
  title: ''
  type: Partners
  url: https://www.workday.com/en-us/company/partners/overview.html
- group: docs
  title: ''
  type: APIReference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: other
  href: https://artifacts.apis.io/workday/soap/workday-wsdl-index.yml
  title: Workday SOAP Web Services WSDL index
  type: WSDL
  url: soap/workday-wsdl-index.yml
- group: design
  href: https://artifacts.apis.io/workday/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: design
  href: https://artifacts.apis.io/workday/rules/workday-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday/vocabulary/workday-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/workday/privacy/workday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday/compliance/workday-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/workday/WorkdayDeveloperAgentForClaude
created: '2024-01-15'
description: Workday provides a comprehensive suite of cloud‑based enterprise applications covering human capital management, financial management, planning, analytics, and platform extensibility. Its APIs enable programmatic access to core HR, payroll, procurement, adaptive planning, and custom extensions, supporting integration across the full Workday ecosystem for large organizations worldwide.
examples:
- key_count: 4
  name: Absencemanagement Absence Type Example
  slug: absenceManagement-absence-type-example
- key_count: 2
  name: Absencemanagement Error Response Example
  slug: absenceManagement-error-response-example
- key_count: 8
  name: Absencemanagement Leave Of Absence Example
  slug: absenceManagement-leave-of-absence-example
- key_count: 5
  name: Absencemanagement Leave Of Absence Request Example
  slug: absenceManagement-leave-of-absence-request-example
- key_count: 3
  name: Absencemanagement Resource Reference Example
  slug: absenceManagement-resource-reference-example
- key_count: 5
  name: Absencemanagement Time Off Balance Example
  slug: absenceManagement-time-off-balance-example
- key_count: 5
  name: Absencemanagement Time Off Entry Example
  slug: absenceManagement-time-off-entry-example
- key_count: 1
  name: Absencemanagement Time Off Request Example
  slug: absenceManagement-time-off-request-example
- key_count: 1
  name: Benefits Benefit Change Request Example
  slug: benefits-benefit-change-request-example
- key_count: 9
  name: Benefits Benefit Election Example
  slug: benefits-benefit-election-example
- key_count: 5
  name: Benefits Benefit Plan Example
  slug: benefits-benefit-plan-example
- key_count: 4
  name: Benefits Dependent Example
  slug: benefits-dependent-example
- key_count: 2
  name: Benefits Error Response Example
  slug: benefits-error-response-example
- key_count: 3
  name: Benefits Resource Reference Example
  slug: benefits-resource-reference-example
- key_count: 5
  name: Common Country Example
  slug: common-country-example
- key_count: 5
  name: Common Currency Example
  slug: common-currency-example
- key_count: 2
  name: Common Error Response Example
  slug: common-error-response-example
- key_count: 4
  name: Common Language Example
  slug: common-language-example
- key_count: 2
  name: Common Reference Value Example
  slug: common-reference-value-example
- key_count: 3
  name: Common Resource Reference Example
  slug: common-resource-reference-example
- key_count: 2
  name: Compensation Compensation Change Request Example
  slug: compensation-compensation-change-request-example
- key_count: 7
  name: Compensation Compensation Grade Example
  slug: compensation-compensation-grade-example
- key_count: 5
  name: Compensation Compensation Plan Example
  slug: compensation-compensation-plan-example
- key_count: 5
  name: Compensation Compensation Scorecard Example
  slug: compensation-compensation-scorecard-example
- key_count: 2
  name: Compensation Error Response Example
  slug: compensation-error-response-example
- key_count: 2
  name: Compensation One Time Payment Request Example
  slug: compensation-one-time-payment-request-example
- key_count: 3
  name: Compensation Resource Reference Example
  slug: compensation-resource-reference-example
- key_count: 7
  name: Compensation Scorecard Result Example
  slug: compensation-scorecard-result-example
- key_count: 7
  name: Financialmanagement Accounting Journal Example
  slug: financialManagement-accounting-journal-example
- key_count: 7
  name: Financialmanagement Customer Invoice Example
  slug: financialManagement-customer-invoice-example
- key_count: 2
  name: Financialmanagement Error Response Example
  slug: financialManagement-error-response-example
- key_count: 6
  name: Financialmanagement Expense Report Example
  slug: financialManagement-expense-report-example
- key_count: 6
  name: Financialmanagement Purchase Order Example
  slug: financialManagement-purchase-order-example
- key_count: 3
  name: Financialmanagement Resource Reference Example
  slug: financialManagement-resource-reference-example
- key_count: 7
  name: Financialmanagement Supplier Example
  slug: financialManagement-supplier-example
- key_count: 4
  name: Hcm Business Title Change Example
  slug: hcm-business-title-change-example
- key_count: 2
  name: Hcm Error Response Example
  slug: hcm-error-response-example
- key_count: 5
  name: Hcm Inbox Task Example
  slug: hcm-inbox-task-example
- key_count: 6
  name: Hcm Location Example
  slug: hcm-location-example
- key_count: 3
  name: Hcm Resource Reference Example
  slug: hcm-resource-reference-example
- key_count: 6
  name: Hcm Supervisory Organization Example
  slug: hcm-supervisory-organization-example
- key_count: 10
  name: Hcm Worker Example
  slug: hcm-worker-example
- key_count: 3
  name: Hcm Worker History Entry Example
  slug: hcm-worker-history-entry-example
- key_count: 7
  name: Hcm Worker Summary Example
  slug: hcm-worker-summary-example
- key_count: 2
  name: Payroll Error Response Example
  slug: payroll-error-response-example
- key_count: 6
  name: Payroll Pay Group Detail Example
  slug: payroll-pay-group-detail-example
- key_count: 4
  name: Payroll Pay Group Example
  slug: payroll-pay-group-example
- key_count: 9
  name: Payroll Pay Slip Example
  slug: payroll-pay-slip-example
- key_count: 7
  name: Payroll Payroll Input Example
  slug: payroll-payroll-input-example
- key_count: 3
  name: Payroll Resource Reference Example
  slug: payroll-resource-reference-example
- key_count: 2
  name: Performancemanagement Error Response Example
  slug: performanceManagement-error-response-example
- key_count: 4
  name: Performancemanagement Feedback Badge Example
  slug: performanceManagement-feedback-badge-example
- key_count: 1
  name: Performancemanagement Feedback Badge Request Example
  slug: performanceManagement-feedback-badge-request-example
- key_count: 3
  name: Performancemanagement Feedback Request Example
  slug: performanceManagement-feedback-request-example
- key_count: 8
  name: Performancemanagement Goal Example
  slug: performanceManagement-goal-example
- key_count: 4
  name: Performancemanagement Performance Review Example
  slug: performanceManagement-performance-review-example
- key_count: 3
  name: Performancemanagement Resource Reference Example
  slug: performanceManagement-resource-reference-example
- key_count: 3
  name: Person Contact Information Example
  slug: person-contact-information-example
- key_count: 2
  name: Person Error Response Example
  slug: person-error-response-example
- key_count: 4
  name: Person Person Example
  slug: person-person-example
- key_count: 6
  name: Person Person Name Example
  slug: person-person-name-example
- key_count: 3
  name: Person Person Summary Example
  slug: person-person-summary-example
- key_count: 3
  name: Person Personal Information Example
  slug: person-personal-information-example
- key_count: 3
  name: Person Resource Reference Example
  slug: person-resource-reference-example
- key_count: 8
  name: Prismanalytics Data Change Task Activity Example
  slug: prismAnalytics-data-change-task-activity-example
- key_count: 2
  name: Prismanalytics Data Change Task Create Request Example
  slug: prismAnalytics-data-change-task-create-request-example
- key_count: 7
  name: Prismanalytics Data Change Task Example
  slug: prismAnalytics-data-change-task-example
- key_count: 5
  name: Prismanalytics Dataset Create Request Example
  slug: prismAnalytics-dataset-create-request-example
- key_count: 10
  name: Prismanalytics Dataset Example
  slug: prismAnalytics-dataset-example
- key_count: 6
  name: Prismanalytics Dataset Field Example
  slug: prismAnalytics-dataset-field-example
- key_count: 4
  name: Prismanalytics Dataset Update Request Example
  slug: prismAnalytics-dataset-update-request-example
- key_count: 2
  name: Prismanalytics Error Response Example
  slug: prismAnalytics-error-response-example
- key_count: 3
  name: Prismanalytics File Container Example
  slug: prismAnalytics-file-container-example
- key_count: 3
  name: Prismanalytics Resource Reference Example
  slug: prismAnalytics-resource-reference-example
- key_count: 8
  name: Prismanalytics Table Example
  slug: prismAnalytics-table-example
- key_count: 2
  name: Raas Error Response Example
  slug: raas-error-response-example
- key_count: 1
  name: Raas Report Response Example
  slug: raas-report-response-example
- key_count: 3
  name: Raas Resource Reference Example
  slug: raas-resource-reference-example
- key_count: 6
  name: Recruiting Candidate Example
  slug: recruiting-candidate-example
- key_count: 2
  name: Recruiting Error Response Example
  slug: recruiting-error-response-example
- key_count: 5
  name: Recruiting Job Application Example
  slug: recruiting-job-application-example
- key_count: 9
  name: Recruiting Job Posting Example
  slug: recruiting-job-posting-example
- key_count: 8
  name: Recruiting Job Requisition Example
  slug: recruiting-job-requisition-example
- key_count: 5
  name: Recruiting Prospect Example
  slug: recruiting-prospect-example
- key_count: 3
  name: Recruiting Resource Reference Example
  slug: recruiting-resource-reference-example
- key_count: 2
  name: Staffing Error Response Example
  slug: staffing-error-response-example
- key_count: 3
  name: Staffing Job Change Example
  slug: staffing-job-change-example
- key_count: 2
  name: Staffing Job Change Request Example
  slug: staffing-job-change-request-example
- key_count: 6
  name: Staffing Job Profile Example
  slug: staffing-job-profile-example
- key_count: 2
  name: Staffing One Time Payment Request Example
  slug: staffing-one-time-payment-request-example
- key_count: 3
  name: Staffing Organization Assignment Example
  slug: staffing-organization-assignment-example
- key_count: 6
  name: Staffing Position Example
  slug: staffing-position-example
- key_count: 3
  name: Staffing Resource Reference Example
  slug: staffing-resource-reference-example
- key_count: 4
  name: Staffing Termination Request Example
  slug: staffing-termination-request-example
- key_count: 6
  name: Talent Certification Example
  slug: talent-certification-example
- key_count: 5
  name: Talent Education Entry Example
  slug: talent-education-entry-example
- key_count: 2
  name: Talent Error Response Example
  slug: talent-error-response-example
- key_count: 6
  name: Talent Job History Entry Example
  slug: talent-job-history-entry-example
- key_count: 3
  name: Talent Language Example
  slug: talent-language-example
- key_count: 5
  name: Talent Mentorship Example
  slug: talent-mentorship-example
- key_count: 3
  name: Talent Resource Reference Example
  slug: talent-resource-reference-example
- key_count: 3
  name: Talent Skill Example
  slug: talent-skill-example
- key_count: 5
  name: Talent Succession Plan Example
  slug: talent-succession-plan-example
- key_count: 8
  name: Talent Talent Profile Example
  slug: talent-talent-profile-example
- key_count: 2
  name: Timetracking Error Response Example
  slug: timeTracking-error-response-example
- key_count: 3
  name: Timetracking Resource Reference Example
  slug: timeTracking-resource-reference-example
- key_count: 5
  name: Timetracking Time Clock Event Example
  slug: timeTracking-time-clock-event-example
- key_count: 2
  name: Timetracking Time Clock Event Request Example
  slug: timeTracking-time-clock-event-request-example
- key_count: 6
  name: Timetracking Time Entry Example
  slug: timeTracking-time-entry-example
- key_count: 3
  name: Timetracking Time Entry Request Example
  slug: timeTracking-time-entry-request-example
- key_count: 7
  name: Timetracking Timesheet Example
  slug: timeTracking-timesheet-example
- key_count: 6
  name: Workday Changebenefits Example
  slug: workday-changebenefits-example
- key_count: 6
  name: Workday Createdatachangetask Example
  slug: workday-createdatachangetask-example
- key_count: 6
  name: Workday Createdataset Example
  slug: workday-createdataset-example
- key_count: 6
  name: Workday Createfilecontainer Example
  slug: workday-createfilecontainer-example
- key_count: 6
  name: Workday Createjobchange Example
  slug: workday-createjobchange-example
- key_count: 6
  name: Workday Createtimeclockevent Example
  slug: workday-createtimeclockevent-example
- key_count: 6
  name: Workday Executewqlquery Example
  slug: workday-executewqlquery-example
- key_count: 6
  name: Workday Getaccountingjournalbyid Example
  slug: workday-getaccountingjournalbyid-example
- key_count: 6
  name: Workday Getaccountingjournals Example
  slug: workday-getaccountingjournals-example
- key_count: 6
  name: Workday Getbenefitelections Example
  slug: workday-getbenefitelections-example
- key_count: 6
  name: Workday Getbenefitplans Example
  slug: workday-getbenefitplans-example
- key_count: 6
  name: Workday Getcandidatebyid Example
  slug: workday-getcandidatebyid-example
- key_count: 6
  name: Workday Getcandidates Example
  slug: workday-getcandidates-example
- key_count: 6
  name: Workday Getcompensationgrades Example
  slug: workday-getcompensationgrades-example
- key_count: 6
  name: Workday Getcompensationplans Example
  slug: workday-getcompensationplans-example
- key_count: 6
  name: Workday Getcompensationscorecardbyid Example
  slug: workday-getcompensationscorecardbyid-example
- key_count: 6
  name: Workday Getcompensationscorecardresults Example
  slug: workday-getcompensationscorecardresults-example
- key_count: 6
  name: Workday Getcompensationscorecards Example
  slug: workday-getcompensationscorecards-example
- key_count: 6
  name: Workday Getcountries Example
  slug: workday-getcountries-example
- key_count: 6
  name: Workday Getcountrybyid Example
  slug: workday-getcountrybyid-example
- key_count: 6
  name: Workday Getcurrencies Example
  slug: workday-getcurrencies-example
- key_count: 6
  name: Workday Getcurrencybyid Example
  slug: workday-getcurrencybyid-example
- key_count: 6
  name: Workday Getcustomerinvoices Example
  slug: workday-getcustomerinvoices-example
- key_count: 6
  name: Workday Getcustomreport Example
  slug: workday-getcustomreport-example
- key_count: 6
  name: Workday Getdatachangetaskactivities Example
  slug: workday-getdatachangetaskactivities-example
- key_count: 6
  name: Workday Getdatachangetaskbyid Example
  slug: workday-getdatachangetaskbyid-example
- key_count: 6
  name: Workday Getdatachangetasks Example
  slug: workday-getdatachangetasks-example
- key_count: 6
  name: Workday Getdatasetbyid Example
  slug: workday-getdatasetbyid-example
- key_count: 6
  name: Workday Getdatasets Example
  slug: workday-getdatasets-example
- key_count: 6
  name: Workday Getdatasourcebyid Example
  slug: workday-getdatasourcebyid-example
- key_count: 6
  name: Workday Getdatasourcefields Example
  slug: workday-getdatasourcefields-example
- key_count: 6
  name: Workday Getdatasources Example
  slug: workday-getdatasources-example
- key_count: 6
  name: Workday Getdependents Example
  slug: workday-getdependents-example
- key_count: 6
  name: Workday Geteligibleabsencetypes Example
  slug: workday-geteligibleabsencetypes-example
- key_count: 6
  name: Workday Geteligiblebenefitplans Example
  slug: workday-geteligiblebenefitplans-example
- key_count: 6
  name: Workday Getexpensereportbyid Example
  slug: workday-getexpensereportbyid-example
- key_count: 6
  name: Workday Getexpensereports Example
  slug: workday-getexpensereports-example
- key_count: 6
  name: Workday Getfeedbackbadges Example
  slug: workday-getfeedbackbadges-example
- key_count: 6
  name: Workday Getfilecontainerbyid Example
  slug: workday-getfilecontainerbyid-example
- key_count: 6
  name: Workday Getgenders Example
  slug: workday-getgenders-example
- key_count: 6
  name: Workday Gethomecontactinformation Example
  slug: workday-gethomecontactinformation-example
- key_count: 6
  name: Workday Getjobapplicationbyid Example
  slug: workday-getjobapplicationbyid-example
- key_count: 6
  name: Workday Getjobapplications Example
  slug: workday-getjobapplications-example
- key_count: 6
  name: Workday Getjobpostingbyid Example
  slug: workday-getjobpostingbyid-example
- key_count: 6
  name: Workday Getjobpostings Example
  slug: workday-getjobpostings-example
- key_count: 6
  name: Workday Getjobprofilebyid Example
  slug: workday-getjobprofilebyid-example
- key_count: 6
  name: Workday Getjobprofiles Example
  slug: workday-getjobprofiles-example
- key_count: 6
  name: Workday Getjobrequisitionbyid Example
  slug: workday-getjobrequisitionbyid-example
- key_count: 6
  name: Workday Getjobrequisitions Example
  slug: workday-getjobrequisitions-example
- key_count: 6
  name: Workday Getlanguages Example
  slug: workday-getlanguages-example
- key_count: 6
  name: Workday Getleavesofabsence Example
  slug: workday-getleavesofabsence-example
- key_count: 6
  name: Workday Getlocationbyid Example
  slug: workday-getlocationbyid-example
- key_count: 6
  name: Workday Getlocations Example
  slug: workday-getlocations-example
- key_count: 6
  name: Workday Getmaritalstatuses Example
  slug: workday-getmaritalstatuses-example
- key_count: 6
  name: Workday Getmentorships Example
  slug: workday-getmentorships-example
- key_count: 6
  name: Workday Getorganizationassignments Example
  slug: workday-getorganizationassignments-example
- key_count: 6
  name: Workday Getpaygroupbyid Example
  slug: workday-getpaygroupbyid-example
- key_count: 6
  name: Workday Getpaygroupdetails Example
  slug: workday-getpaygroupdetails-example
- key_count: 6
  name: Workday Getpaygroups Example
  slug: workday-getpaygroups-example
- key_count: 6
  name: Workday Getpayrollinputs Example
  slug: workday-getpayrollinputs-example
- key_count: 6
  name: Workday Getpayslips Example
  slug: workday-getpayslips-example
- key_count: 6
  name: Workday Getpeople Example
  slug: workday-getpeople-example
- key_count: 6
  name: Workday Getperformancereviews Example
  slug: workday-getperformancereviews-example
- key_count: 6
  name: Workday Getpersonalinformation Example
  slug: workday-getpersonalinformation-example
- key_count: 6
  name: Workday Getpersonbyid Example
  slug: workday-getpersonbyid-example
- key_count: 6
  name: Workday Getpositionbyid Example
  slug: workday-getpositionbyid-example
- key_count: 6
  name: Workday Getpositions Example
  slug: workday-getpositions-example
- key_count: 6
  name: Workday Getprospects Example
  slug: workday-getprospects-example
- key_count: 6
  name: Workday Getpurchaseorders Example
  slug: workday-getpurchaseorders-example
- key_count: 6
  name: Workday Getsuccessionplanbyid Example
  slug: workday-getsuccessionplanbyid-example
- key_count: 6
  name: Workday Getsuccessionplans Example
  slug: workday-getsuccessionplans-example
- key_count: 6
  name: Workday Getsupervisoryorganizationbyid Example
  slug: workday-getsupervisoryorganizationbyid-example
- key_count: 6
  name: Workday Getsupervisoryorganizations Example
  slug: workday-getsupervisoryorganizations-example
- key_count: 6
  name: Workday Getsupplierbyid Example
  slug: workday-getsupplierbyid-example
- key_count: 6
  name: Workday Getsuppliers Example
  slug: workday-getsuppliers-example
- key_count: 6
  name: Workday Gettablebyid Example
  slug: workday-gettablebyid-example
- key_count: 6
  name: Workday Gettables Example
  slug: workday-gettables-example
- key_count: 6
  name: Workday Gettalentprofile Example
  slug: workday-gettalentprofile-example
- key_count: 6
  name: Workday Gettimeclockevents Example
  slug: workday-gettimeclockevents-example
- key_count: 6
  name: Workday Gettimeentries Example
  slug: workday-gettimeentries-example
- key_count: 6
  name: Workday Gettimeoffbalances Example
  slug: workday-gettimeoffbalances-example
- key_count: 6
  name: Workday Gettimeoffentries Example
  slug: workday-gettimeoffentries-example
- key_count: 6
  name: Workday Gettimesheets Example
  slug: workday-gettimesheets-example
- key_count: 6
  name: Workday Getworkcontactinformation Example
  slug: workday-getworkcontactinformation-example
- key_count: 6
  name: Workday Getworkerbusinesstitlechanges Example
  slug: workday-getworkerbusinesstitlechanges-example
- key_count: 6
  name: Workday Getworkerbyid Example
  slug: workday-getworkerbyid-example
- key_count: 6
  name: Workday Getworkercertifications Example
  slug: workday-getworkercertifications-example
- key_count: 6
  name: Workday Getworkergoals Example
  slug: workday-getworkergoals-example
- key_count: 6
  name: Workday Getworkerhistory Example
  slug: workday-getworkerhistory-example
- key_count: 6
  name: Workday Getworkerinboxtasks Example
  slug: workday-getworkerinboxtasks-example
- key_count: 6
  name: Workday Getworkerphoto Example
  slug: workday-getworkerphoto-example
- key_count: 6
  name: Workday Getworkers Example
  slug: workday-getworkers-example
- key_count: 6
  name: Workday Getworkerskills Example
  slug: workday-getworkerskills-example
- key_count: 6
  name: Workday Givefeedbackbadge Example
  slug: workday-givefeedbackbadge-example
- key_count: 6
  name: Workday Requestcompensationchange Example
  slug: workday-requestcompensationchange-example
- key_count: 6
  name: Workday Requestfeedback Example
  slug: workday-requestfeedback-example
- key_count: 6
  name: Workday Requestleaveofabsence Example
  slug: workday-requestleaveofabsence-example
- key_count: 6
  name: Workday Requestonetimepayment Example
  slug: workday-requestonetimepayment-example
- key_count: 6
  name: Workday Requesttimeentry Example
  slug: workday-requesttimeentry-example
- key_count: 6
  name: Workday Requesttimeoff Example
  slug: workday-requesttimeoff-example
- key_count: 6
  name: Workday Terminateworker Example
  slug: workday-terminateworker-example
- key_count: 6
  name: Workday Updatedataset Example
  slug: workday-updatedataset-example
- key_count: 5
  name: Wql Data Source Example
  slug: wql-data-source-example
- key_count: 8
  name: Wql Data Source Field Example
  slug: wql-data-source-field-example
- key_count: 2
  name: Wql Error Response Example
  slug: wql-error-response-example
- key_count: 3
  name: Wql Resource Reference Example
  slug: wql-resource-reference-example
- key_count: 2
  name: Wql Wql Query Result Example
  slug: wql-wql-query-result-example
features:
- description: Comprehensive HCM suite for managing the entire employee lifecycle from hiring to retirement with global compliance.
  name: Human Capital Management
- description: Cloud-native financial management with real-time accounting, procurement, expenses, and revenue management.
  name: Financial Management
- description: Enterprise planning and budgeting with collaborative forecasting, scenario modeling, and rolling forecasts.
  name: Adaptive Planning
- description: Augmented analytics platform combining Workday and third-party data for actionable business intelligence.
  name: Prism Analytics
- description: End-to-end recruiting solution with job requisitions, candidate management, and interview scheduling.
  name: Recruiting
- description: Skills-based talent optimization with performance reviews, succession planning, and career development.
  name: Talent Management
- description: Global payroll processing with automated calculations, tax compliance, and pay slip generation.
  name: Payroll
- description: Automated time entry, timesheet management, leave balances, and absence request workflows.
  name: Time and Absence Tracking
- description: Low-code platform for building custom applications that integrate natively with the Workday ecosystem.
  name: Workday Extend
- description: Expose custom Workday reports as RESTful web services for programmatic data access and integration.
  name: Report-as-a-Service
- description: Automate new hire onboarding workflows including position assignment, benefits enrollment, and system provisioning.
  name: Employee Onboarding
- description: Model headcount scenarios, track open positions, and align workforce supply with business demand.
  name: Workforce Planning
- description: Streamline employee expense reporting with automated policy enforcement, approval workflows, and reimbursement.
  name: Expense Management
- description: Generate regulatory compliance reports for labor laws, tax requirements, and industry-specific mandates.
  name: Compliance Reporting
- description: Conduct structured performance evaluations with goal tracking, feedback collection, and calibration.
  name: Performance Reviews
- description: Integrate payroll data with third-party systems for tax filing, benefits administration, and general ledger posting.
  name: Payroll Integration
finops:
- has_sources: true
  method: generated
  name: Workday Finops
  primary_unit: ''
  service_category: Enterprise SaaS
  slug: workday-finops
  template: false
image: /assets/icons/workday.png
integrations:
- description: Sync workforce and customer data between Workday HCM and Salesforce CRM for unified employee and customer insights.
  name: Salesforce
- description: Integrate Workday with Microsoft Teams, Outlook, and Azure AD for single sign-on and productivity workflows.
  name: Microsoft 365
- description: Connect Workday HR processes with ServiceNow ITSM for automated employee service delivery and ticket management.
  name: ServiceNow
- description: Enable Workday notifications, approvals, and time-off requests directly within Slack channels and DMs.
  name: Slack
- description: Integrate Workday payroll with ADP for third-party payroll processing and tax filing services.
  name: ADP
- description: Connect Workday financial management with SAP ERP for cross-system accounting and procurement workflows.
  name: SAP
- description: Integrate Workday with Greenhouse recruiting for seamless candidate pipeline management and hiring workflows.
  name: Greenhouse
- description: Connect Workday with Okta for identity management, single sign-on, and automated user provisioning.
  name: Okta
json_schemas:
- name: AbsenceType
  property_count: 4
  slug: absenceManagement-absence-type
- name: ErrorResponse
  property_count: 2
  slug: absenceManagement-error-response
- name: LeaveOfAbsenceRequest
  property_count: 5
  slug: absenceManagement-leave-of-absence-request
- name: LeaveOfAbsence
  property_count: 8
  slug: absenceManagement-leave-of-absence
- name: ResourceReference
  property_count: 3
  slug: absenceManagement-resource-reference
- name: TimeOffBalance
  property_count: 5
  slug: absenceManagement-time-off-balance
- name: TimeOffEntry
  property_count: 5
  slug: absenceManagement-time-off-entry
- name: TimeOffRequest
  property_count: 1
  slug: absenceManagement-time-off-request
- name: BenefitChangeRequest
  property_count: 1
  slug: benefits-benefit-change-request
- name: BenefitElection
  property_count: 9
  slug: benefits-benefit-election
- name: BenefitPlan
  property_count: 5
  slug: benefits-benefit-plan
- name: Dependent
  property_count: 4
  slug: benefits-dependent
- name: ErrorResponse
  property_count: 2
  slug: benefits-error-response
- name: ResourceReference
  property_count: 3
  slug: benefits-resource-reference
- name: Country
  property_count: 5
  slug: common-country
- name: Currency
  property_count: 5
  slug: common-currency
- name: ErrorResponse
  property_count: 2
  slug: common-error-response
- name: Language
  property_count: 4
  slug: common-language
- name: ReferenceValue
  property_count: 2
  slug: common-reference-value
- name: ResourceReference
  property_count: 3
  slug: common-resource-reference
- name: CompensationChangeRequest
  property_count: 2
  slug: compensation-compensation-change-request
- name: CompensationGrade
  property_count: 7
  slug: compensation-compensation-grade
- name: CompensationPlan
  property_count: 5
  slug: compensation-compensation-plan
- name: CompensationScorecard
  property_count: 5
  slug: compensation-compensation-scorecard
- name: ErrorResponse
  property_count: 2
  slug: compensation-error-response
- name: OneTimePaymentRequest
  property_count: 2
  slug: compensation-one-time-payment-request
- name: ResourceReference
  property_count: 3
  slug: compensation-resource-reference
- name: ScorecardResult
  property_count: 7
  slug: compensation-scorecard-result
- name: Compensation
  property_count: 18
  slug: compensation
- name: AccountingJournal
  property_count: 7
  slug: financialManagement-accounting-journal
- name: CustomerInvoice
  property_count: 7
  slug: financialManagement-customer-invoice
- name: ErrorResponse
  property_count: 2
  slug: financialManagement-error-response
- name: ExpenseReport
  property_count: 6
  slug: financialManagement-expense-report
- name: PurchaseOrder
  property_count: 6
  slug: financialManagement-purchase-order
- name: ResourceReference
  property_count: 3
  slug: financialManagement-resource-reference
- name: Supplier
  property_count: 7
  slug: financialManagement-supplier
- name: BusinessTitleChange
  property_count: 4
  slug: hcm-business-title-change
- name: ErrorResponse
  property_count: 2
  slug: hcm-error-response
- name: InboxTask
  property_count: 5
  slug: hcm-inbox-task
- name: Location
  property_count: 6
  slug: hcm-location
- name: ResourceReference
  property_count: 3
  slug: hcm-resource-reference
- name: SupervisoryOrganization
  property_count: 6
  slug: hcm-supervisory-organization
- name: WorkerHistoryEntry
  property_count: 3
  slug: hcm-worker-history-entry
- name: Worker
  property_count: 10
  slug: hcm-worker
- name: WorkerSummary
  property_count: 7
  slug: hcm-worker-summary
- name: Organization
  property_count: 20
  slug: organization
- name: ErrorResponse
  property_count: 2
  slug: payroll-error-response
- name: PayGroupDetail
  property_count: 6
  slug: payroll-pay-group-detail
- name: PayGroup
  property_count: 4
  slug: payroll-pay-group
- name: PaySlip
  property_count: 9
  slug: payroll-pay-slip
- name: PayrollInput
  property_count: 7
  slug: payroll-payroll-input
- name: ResourceReference
  property_count: 3
  slug: payroll-resource-reference
- name: ErrorResponse
  property_count: 2
  slug: performanceManagement-error-response
- name: FeedbackBadgeRequest
  property_count: 1
  slug: performanceManagement-feedback-badge-request
- name: FeedbackBadge
  property_count: 4
  slug: performanceManagement-feedback-badge
- name: FeedbackRequest
  property_count: 3
  slug: performanceManagement-feedback-request
- name: Goal
  property_count: 8
  slug: performanceManagement-goal
- name: PerformanceReview
  property_count: 4
  slug: performanceManagement-performance-review
- name: ResourceReference
  property_count: 3
  slug: performanceManagement-resource-reference
- name: ContactInformation
  property_count: 3
  slug: person-contact-information
- name: ErrorResponse
  property_count: 2
  slug: person-error-response
- name: PersonName
  property_count: 6
  slug: person-person-name
- name: Person
  property_count: 4
  slug: person-person
- name: PersonSummary
  property_count: 3
  slug: person-person-summary
- name: PersonalInformation
  property_count: 3
  slug: person-personal-information
- name: ResourceReference
  property_count: 3
  slug: person-resource-reference
- name: Position
  property_count: 22
  slug: position
- name: DataChangeTaskActivity
  property_count: 8
  slug: prismAnalytics-data-change-task-activity
- name: DataChangeTaskCreateRequest
  property_count: 2
  slug: prismAnalytics-data-change-task-create-request
- name: DataChangeTask
  property_count: 7
  slug: prismAnalytics-data-change-task
- name: DatasetCreateRequest
  property_count: 5
  slug: prismAnalytics-dataset-create-request
- name: DatasetField
  property_count: 6
  slug: prismAnalytics-dataset-field
- name: Dataset
  property_count: 10
  slug: prismAnalytics-dataset
- name: DatasetUpdateRequest
  property_count: 4
  slug: prismAnalytics-dataset-update-request
- name: ErrorResponse
  property_count: 2
  slug: prismAnalytics-error-response
- name: FileContainer
  property_count: 3
  slug: prismAnalytics-file-container
- name: ResourceReference
  property_count: 3
  slug: prismAnalytics-resource-reference
- name: Table
  property_count: 8
  slug: prismAnalytics-table
- name: ErrorResponse
  property_count: 2
  slug: raas-error-response
- name: ReportResponse
  property_count: 1
  slug: raas-report-response
- name: ResourceReference
  property_count: 3
  slug: raas-resource-reference
- name: Candidate
  property_count: 6
  slug: recruiting-candidate
- name: ErrorResponse
  property_count: 2
  slug: recruiting-error-response
- name: JobApplication
  property_count: 5
  slug: recruiting-job-application
- name: JobPosting
  property_count: 9
  slug: recruiting-job-posting
- name: JobRequisition
  property_count: 8
  slug: recruiting-job-requisition
- name: Prospect
  property_count: 5
  slug: recruiting-prospect
- name: ResourceReference
  property_count: 3
  slug: recruiting-resource-reference
- name: ErrorResponse
  property_count: 2
  slug: staffing-error-response
- name: JobChangeRequest
  property_count: 2
  slug: staffing-job-change-request
- name: JobChange
  property_count: 3
  slug: staffing-job-change
- name: JobProfile
  property_count: 6
  slug: staffing-job-profile
- name: OneTimePaymentRequest
  property_count: 2
  slug: staffing-one-time-payment-request
- name: OrganizationAssignment
  property_count: 3
  slug: staffing-organization-assignment
- name: Position
  property_count: 6
  slug: staffing-position
- name: ResourceReference
  property_count: 3
  slug: staffing-resource-reference
- name: TerminationRequest
  property_count: 4
  slug: staffing-termination-request
- name: Certification
  property_count: 6
  slug: talent-certification
- name: EducationEntry
  property_count: 5
  slug: talent-education-entry
- name: ErrorResponse
  property_count: 2
  slug: talent-error-response
- name: JobHistoryEntry
  property_count: 6
  slug: talent-job-history-entry
- name: Language
  property_count: 3
  slug: talent-language
- name: Mentorship
  property_count: 5
  slug: talent-mentorship
- name: ResourceReference
  property_count: 3
  slug: talent-resource-reference
- name: Skill
  property_count: 3
  slug: talent-skill
- name: SuccessionPlan
  property_count: 5
  slug: talent-succession-plan
- name: TalentProfile
  property_count: 8
  slug: talent-talent-profile
- name: Time Off
  property_count: 13
  slug: time-off
- name: ErrorResponse
  property_count: 2
  slug: timeTracking-error-response
- name: ResourceReference
  property_count: 3
  slug: timeTracking-resource-reference
- name: TimeClockEventRequest
  property_count: 2
  slug: timeTracking-time-clock-event-request
- name: TimeClockEvent
  property_count: 5
  slug: timeTracking-time-clock-event
- name: TimeEntryRequest
  property_count: 3
  slug: timeTracking-time-entry-request
- name: TimeEntry
  property_count: 6
  slug: timeTracking-time-entry
- name: Timesheet
  property_count: 7
  slug: timeTracking-timesheet
- name: AbsenceType
  property_count: 4
  slug: workday-absencetype
- name: AccountingJournal
  property_count: 10
  slug: workday-accountingjournal
- name: BenefitChangeRequest
  property_count: 3
  slug: workday-benefitchangerequest
- name: BenefitElection
  property_count: 12
  slug: workday-benefitelection
- name: BenefitPlan
  property_count: 6
  slug: workday-benefitplan
- name: BusinessTitleChange
  property_count: 4
  slug: workday-businesstitlechange
- name: Candidate
  property_count: 8
  slug: workday-candidate
- name: Certification
  property_count: 6
  slug: workday-certification
- name: CompensationChangeRequest
  property_count: 3
  slug: workday-compensationchangerequest
- name: CompensationGrade
  property_count: 9
  slug: workday-compensationgrade
- name: CompensationPlan
  property_count: 10
  slug: workday-compensationplan
- name: CompensationScorecard
  property_count: 6
  slug: workday-compensationscorecard
- name: ContactInformation
  property_count: 3
  slug: workday-contactinformation
- name: Country
  property_count: 5
  slug: workday-country
- name: Currency
  property_count: 5
  slug: workday-currency
- name: CustomerInvoice
  property_count: 9
  slug: workday-customerinvoice
- name: DataChangeTask
  property_count: 9
  slug: workday-datachangetask
- name: DataChangeTaskActivity
  property_count: 8
  slug: workday-datachangetaskactivity
- name: DataChangeTaskCreateRequest
  property_count: 4
  slug: workday-datachangetaskcreaterequest
- name: Dataset
  property_count: 10
  slug: workday-dataset
- name: DatasetCreateRequest
  property_count: 5
  slug: workday-datasetcreaterequest
- name: DatasetField
  property_count: 6
  slug: workday-datasetfield
- name: DatasetUpdateRequest
  property_count: 4
  slug: workday-datasetupdaterequest
- name: DataSource
  property_count: 5
  slug: workday-datasource
- name: DataSourceField
  property_count: 8
  slug: workday-datasourcefield
- name: Dependent
  property_count: 6
  slug: workday-dependent
- name: EducationEntry
  property_count: 6
  slug: workday-educationentry
- name: ErrorResponse
  property_count: 2
  slug: workday-errorresponse
- name: ExpenseReport
  property_count: 8
  slug: workday-expensereport
- name: FeedbackBadge
  property_count: 6
  slug: workday-feedbackbadge
- name: FeedbackBadgeRequest
  property_count: 2
  slug: workday-feedbackbadgerequest
- name: FeedbackRequest
  property_count: 3
  slug: workday-feedbackrequest
- name: FileContainer
  property_count: 3
  slug: workday-filecontainer
- name: Goal
  property_count: 9
  slug: workday-goal
- name: InboxTask
  property_count: 7
  slug: workday-inboxtask
- name: JobApplication
  property_count: 8
  slug: workday-jobapplication
- name: JobChange
  property_count: 5
  slug: workday-jobchange
- name: JobChangeRequest
  property_count: 6
  slug: workday-jobchangerequest
- name: JobHistoryEntry
  property_count: 6
  slug: workday-jobhistoryentry
- name: JobPosting
  property_count: 11
  slug: workday-jobposting
- name: JobProfile
  property_count: 9
  slug: workday-jobprofile
- name: JobRequisition
  property_count: 13
  slug: workday-jobrequisition
- name: Language
  property_count: 4
  slug: workday-language
- name: LeaveOfAbsence
  property_count: 9
  slug: workday-leaveofabsence
- name: LeaveOfAbsenceRequest
  property_count: 7
  slug: workday-leaveofabsencerequest
- name: Location
  property_count: 8
  slug: workday-location
- name: Mentorship
  property_count: 8
  slug: workday-mentorship
- name: OneTimePaymentRequest
  property_count: 5
  slug: workday-onetimepaymentrequest
- name: OrganizationAssignment
  property_count: 5
  slug: workday-organizationassignment
- name: PaySlip
  property_count: 11
  slug: workday-pay-slip
- name: PayGroup
  property_count: 7
  slug: workday-paygroup
- name: PayGroupDetail
  property_count: 6
  slug: workday-paygroupdetail
- name: PayrollInput
  property_count: 9
  slug: workday-payrollinput
- name: PaySlip
  property_count: 11
  slug: workday-payslip
- name: PerformanceReview
  property_count: 8
  slug: workday-performancereview
- name: Person
  property_count: 9
  slug: workday-person
- name: PersonalInformation
  property_count: 9
  slug: workday-personalinformation
- name: PersonName
  property_count: 6
  slug: workday-personname
- name: PersonSummary
  property_count: 3
  slug: workday-personsummary
- name: Position
  property_count: 12
  slug: workday-position
- name: Prospect
  property_count: 7
  slug: workday-prospect
- name: PurchaseOrder
  property_count: 8
  slug: workday-purchaseorder
- name: ReferenceValue
  property_count: 2
  slug: workday-referencevalue
- name: ReportResponse
  property_count: 1
  slug: workday-reportresponse
- name: ResourceReference
  property_count: 3
  slug: workday-resourcereference
- name: ScorecardResult
  property_count: 9
  slug: workday-scorecardresult
- name: Skill
  property_count: 5
  slug: workday-skill
- name: SuccessionPlan
  property_count: 7
  slug: workday-successionplan
- name: SupervisoryOrganization
  property_count: 9
  slug: workday-supervisoryorganization
- name: Supplier
  property_count: 9
  slug: workday-supplier
- name: Table
  property_count: 8
  slug: workday-table
- name: TalentProfile
  property_count: 9
  slug: workday-talentprofile
- name: TerminationRequest
  property_count: 6
  slug: workday-terminationrequest
- name: TimeClockEvent
  property_count: 6
  slug: workday-timeclockevent
- name: TimeClockEventRequest
  property_count: 3
  slug: workday-timeclockeventrequest
- name: TimeEntry
  property_count: 8
  slug: workday-timeentry
- name: TimeEntryRequest
  property_count: 5
  slug: workday-timeentryrequest
- name: TimeOffBalance
  property_count: 6
  slug: workday-timeoffbalance
- name: TimeOffEntry
  property_count: 7
  slug: workday-timeoffentry
- name: TimeOffRequest
  property_count: 1
  slug: workday-timeoffrequest
- name: Timesheet
  property_count: 7
  slug: workday-timesheet
- name: Worker
  property_count: 13
  slug: workday-worker
- name: WorkerHistoryEntry
  property_count: 4
  slug: workday-workerhistoryentry
- name: WorkerSummary
  property_count: 8
  slug: workday-workersummary
- name: WqlQueryResult
  property_count: 2
  slug: workday-wqlqueryresult
- name: Worker
  property_count: 15
  slug: worker
- name: DataSourceField
  property_count: 8
  slug: wql-data-source-field
- name: DataSource
  property_count: 5
  slug: wql-data-source
- name: ErrorResponse
  property_count: 2
  slug: wql-error-response
- name: ResourceReference
  property_count: 3
  slug: wql-resource-reference
- name: WqlQueryResult
  property_count: 2
  slug: wql-wql-query-result
json_structures:
- name: Absencemanagement Absence Type Structure
  property_count: 4
  slug: absenceManagement-absence-type-structure
- name: Absencemanagement Error Response Structure
  property_count: 2
  slug: absenceManagement-error-response-structure
- name: Absencemanagement Leave Of Absence Request Structure
  property_count: 5
  slug: absenceManagement-leave-of-absence-request-structure
- name: Absencemanagement Leave Of Absence Structure
  property_count: 8
  slug: absenceManagement-leave-of-absence-structure
- name: Absencemanagement Resource Reference Structure
  property_count: 3
  slug: absenceManagement-resource-reference-structure
- name: Absencemanagement Time Off Balance Structure
  property_count: 5
  slug: absenceManagement-time-off-balance-structure
- name: Absencemanagement Time Off Entry Structure
  property_count: 5
  slug: absenceManagement-time-off-entry-structure
- name: Absencemanagement Time Off Request Structure
  property_count: 1
  slug: absenceManagement-time-off-request-structure
- name: Benefits Benefit Change Request Structure
  property_count: 1
  slug: benefits-benefit-change-request-structure
- name: Benefits Benefit Election Structure
  property_count: 9
  slug: benefits-benefit-election-structure
- name: Benefits Benefit Plan Structure
  property_count: 5
  slug: benefits-benefit-plan-structure
- name: Benefits Dependent Structure
  property_count: 4
  slug: benefits-dependent-structure
- name: Benefits Error Response Structure
  property_count: 2
  slug: benefits-error-response-structure
- name: Benefits Resource Reference Structure
  property_count: 3
  slug: benefits-resource-reference-structure
- name: Common Country Structure
  property_count: 5
  slug: common-country-structure
- name: Common Currency Structure
  property_count: 5
  slug: common-currency-structure
- name: Common Error Response Structure
  property_count: 2
  slug: common-error-response-structure
- name: Common Language Structure
  property_count: 4
  slug: common-language-structure
- name: Common Reference Value Structure
  property_count: 2
  slug: common-reference-value-structure
- name: Common Resource Reference Structure
  property_count: 3
  slug: common-resource-reference-structure
- name: Compensation Compensation Change Request Structure
  property_count: 2
  slug: compensation-compensation-change-request-structure
- name: Compensation Compensation Grade Structure
  property_count: 7
  slug: compensation-compensation-grade-structure
- name: Compensation Compensation Plan Structure
  property_count: 5
  slug: compensation-compensation-plan-structure
- name: Compensation Compensation Scorecard Structure
  property_count: 5
  slug: compensation-compensation-scorecard-structure
- name: Compensation Error Response Structure
  property_count: 2
  slug: compensation-error-response-structure
- name: Compensation One Time Payment Request Structure
  property_count: 2
  slug: compensation-one-time-payment-request-structure
- name: Compensation Resource Reference Structure
  property_count: 3
  slug: compensation-resource-reference-structure
- name: Compensation Scorecard Result Structure
  property_count: 7
  slug: compensation-scorecard-result-structure
- name: Financialmanagement Accounting Journal Structure
  property_count: 7
  slug: financialManagement-accounting-journal-structure
- name: Financialmanagement Customer Invoice Structure
  property_count: 7
  slug: financialManagement-customer-invoice-structure
- name: Financialmanagement Error Response Structure
  property_count: 2
  slug: financialManagement-error-response-structure
- name: Financialmanagement Expense Report Structure
  property_count: 6
  slug: financialManagement-expense-report-structure
- name: Financialmanagement Purchase Order Structure
  property_count: 6
  slug: financialManagement-purchase-order-structure
- name: Financialmanagement Resource Reference Structure
  property_count: 3
  slug: financialManagement-resource-reference-structure
- name: Financialmanagement Supplier Structure
  property_count: 7
  slug: financialManagement-supplier-structure
- name: Hcm Business Title Change Structure
  property_count: 4
  slug: hcm-business-title-change-structure
- name: Hcm Error Response Structure
  property_count: 2
  slug: hcm-error-response-structure
- name: Hcm Inbox Task Structure
  property_count: 5
  slug: hcm-inbox-task-structure
- name: Hcm Location Structure
  property_count: 6
  slug: hcm-location-structure
- name: Hcm Resource Reference Structure
  property_count: 3
  slug: hcm-resource-reference-structure
- name: Hcm Supervisory Organization Structure
  property_count: 6
  slug: hcm-supervisory-organization-structure
- name: Hcm Worker History Entry Structure
  property_count: 3
  slug: hcm-worker-history-entry-structure
- name: Hcm Worker Structure
  property_count: 10
  slug: hcm-worker-structure
- name: Hcm Worker Summary Structure
  property_count: 7
  slug: hcm-worker-summary-structure
- name: Payroll Error Response Structure
  property_count: 2
  slug: payroll-error-response-structure
- name: Payroll Pay Group Detail Structure
  property_count: 6
  slug: payroll-pay-group-detail-structure
- name: Payroll Pay Group Structure
  property_count: 4
  slug: payroll-pay-group-structure
- name: Payroll Pay Slip Structure
  property_count: 9
  slug: payroll-pay-slip-structure
- name: Payroll Payroll Input Structure
  property_count: 7
  slug: payroll-payroll-input-structure
- name: Payroll Resource Reference Structure
  property_count: 3
  slug: payroll-resource-reference-structure
- name: Performancemanagement Error Response Structure
  property_count: 2
  slug: performanceManagement-error-response-structure
- name: Performancemanagement Feedback Badge Request Structure
  property_count: 1
  slug: performanceManagement-feedback-badge-request-structure
- name: Performancemanagement Feedback Badge Structure
  property_count: 4
  slug: performanceManagement-feedback-badge-structure
- name: Performancemanagement Feedback Request Structure
  property_count: 3
  slug: performanceManagement-feedback-request-structure
- name: Performancemanagement Goal Structure
  property_count: 8
  slug: performanceManagement-goal-structure
- name: Performancemanagement Performance Review Structure
  property_count: 4
  slug: performanceManagement-performance-review-structure
- name: Performancemanagement Resource Reference Structure
  property_count: 3
  slug: performanceManagement-resource-reference-structure
- name: Person Contact Information Structure
  property_count: 3
  slug: person-contact-information-structure
- name: Person Error Response Structure
  property_count: 2
  slug: person-error-response-structure
- name: Person Person Name Structure
  property_count: 6
  slug: person-person-name-structure
- name: Person Person Structure
  property_count: 4
  slug: person-person-structure
- name: Person Person Summary Structure
  property_count: 3
  slug: person-person-summary-structure
- name: Person Personal Information Structure
  property_count: 3
  slug: person-personal-information-structure
- name: Person Resource Reference Structure
  property_count: 3
  slug: person-resource-reference-structure
- name: Prismanalytics Data Change Task Activity Structure
  property_count: 8
  slug: prismAnalytics-data-change-task-activity-structure
- name: Prismanalytics Data Change Task Create Request Structure
  property_count: 2
  slug: prismAnalytics-data-change-task-create-request-structure
- name: Prismanalytics Data Change Task Structure
  property_count: 7
  slug: prismAnalytics-data-change-task-structure
- name: Prismanalytics Dataset Create Request Structure
  property_count: 5
  slug: prismAnalytics-dataset-create-request-structure
- name: Prismanalytics Dataset Field Structure
  property_count: 6
  slug: prismAnalytics-dataset-field-structure
- name: Prismanalytics Dataset Structure
  property_count: 10
  slug: prismAnalytics-dataset-structure
- name: Prismanalytics Dataset Update Request Structure
  property_count: 4
  slug: prismAnalytics-dataset-update-request-structure
- name: Prismanalytics Error Response Structure
  property_count: 2
  slug: prismAnalytics-error-response-structure
- name: Prismanalytics File Container Structure
  property_count: 3
  slug: prismAnalytics-file-container-structure
- name: Prismanalytics Resource Reference Structure
  property_count: 3
  slug: prismAnalytics-resource-reference-structure
- name: Prismanalytics Table Structure
  property_count: 8
  slug: prismAnalytics-table-structure
- name: Raas Error Response Structure
  property_count: 2
  slug: raas-error-response-structure
- name: Raas Report Response Structure
  property_count: 1
  slug: raas-report-response-structure
- name: Raas Resource Reference Structure
  property_count: 3
  slug: raas-resource-reference-structure
- name: Recruiting Candidate Structure
  property_count: 6
  slug: recruiting-candidate-structure
- name: Recruiting Error Response Structure
  property_count: 2
  slug: recruiting-error-response-structure
- name: Recruiting Job Application Structure
  property_count: 5
  slug: recruiting-job-application-structure
- name: Recruiting Job Posting Structure
  property_count: 9
  slug: recruiting-job-posting-structure
- name: Recruiting Job Requisition Structure
  property_count: 8
  slug: recruiting-job-requisition-structure
- name: Recruiting Prospect Structure
  property_count: 5
  slug: recruiting-prospect-structure
- name: Recruiting Resource Reference Structure
  property_count: 3
  slug: recruiting-resource-reference-structure
- name: Staffing Error Response Structure
  property_count: 2
  slug: staffing-error-response-structure
- name: Staffing Job Change Request Structure
  property_count: 2
  slug: staffing-job-change-request-structure
- name: Staffing Job Change Structure
  property_count: 3
  slug: staffing-job-change-structure
- name: Staffing Job Profile Structure
  property_count: 6
  slug: staffing-job-profile-structure
- name: Staffing One Time Payment Request Structure
  property_count: 2
  slug: staffing-one-time-payment-request-structure
- name: Staffing Organization Assignment Structure
  property_count: 3
  slug: staffing-organization-assignment-structure
- name: Staffing Position Structure
  property_count: 6
  slug: staffing-position-structure
- name: Staffing Resource Reference Structure
  property_count: 3
  slug: staffing-resource-reference-structure
- name: Staffing Termination Request Structure
  property_count: 4
  slug: staffing-termination-request-structure
- name: Talent Certification Structure
  property_count: 6
  slug: talent-certification-structure
- name: Talent Education Entry Structure
  property_count: 5
  slug: talent-education-entry-structure
- name: Talent Error Response Structure
  property_count: 2
  slug: talent-error-response-structure
- name: Talent Job History Entry Structure
  property_count: 6
  slug: talent-job-history-entry-structure
- name: Talent Language Structure
  property_count: 3
  slug: talent-language-structure
- name: Talent Mentorship Structure
  property_count: 5
  slug: talent-mentorship-structure
- name: Talent Resource Reference Structure
  property_count: 3
  slug: talent-resource-reference-structure
- name: Talent Skill Structure
  property_count: 3
  slug: talent-skill-structure
- name: Talent Succession Plan Structure
  property_count: 5
  slug: talent-succession-plan-structure
- name: Talent Talent Profile Structure
  property_count: 8
  slug: talent-talent-profile-structure
- name: Timetracking Error Response Structure
  property_count: 2
  slug: timeTracking-error-response-structure
- name: Timetracking Resource Reference Structure
  property_count: 3
  slug: timeTracking-resource-reference-structure
- name: Timetracking Time Clock Event Request Structure
  property_count: 2
  slug: timeTracking-time-clock-event-request-structure
- name: Timetracking Time Clock Event Structure
  property_count: 5
  slug: timeTracking-time-clock-event-structure
- name: Timetracking Time Entry Request Structure
  property_count: 3
  slug: timeTracking-time-entry-request-structure
- name: Timetracking Time Entry Structure
  property_count: 6
  slug: timeTracking-time-entry-structure
- name: Timetracking Timesheet Structure
  property_count: 7
  slug: timeTracking-timesheet-structure
- name: Workday Structure
  property_count: 0
  slug: workday-structure
- name: Wql Data Source Field Structure
  property_count: 8
  slug: wql-data-source-field-structure
- name: Wql Data Source Structure
  property_count: 5
  slug: wql-data-source-structure
- name: Wql Error Response Structure
  property_count: 2
  slug: wql-error-response-structure
- name: Wql Resource Reference Structure
  property_count: 3
  slug: wql-resource-reference-structure
- name: Wql Wql Query Result Structure
  property_count: 2
  slug: wql-wql-query-result-structure
jsonld:
- class_count: 0
  name: Absencemanagement Context
  property_count: 0
  slug: absenceManagement-context
- class_count: 0
  name: Benefits Context
  property_count: 0
  slug: benefits-context
- class_count: 0
  name: Common Context
  property_count: 0
  slug: common-context
- class_count: 0
  name: Compensation Context
  property_count: 0
  slug: compensation-context
- class_count: 3
  name: context Context
  property_count: 19
  slug: context
- class_count: 0
  name: Financialmanagement Context
  property_count: 0
  slug: financialManagement-context
- class_count: 0
  name: Hcm Context
  property_count: 0
  slug: hcm-context
- class_count: 0
  name: Payroll Context
  property_count: 0
  slug: payroll-context
- class_count: 0
  name: Performancemanagement Context
  property_count: 0
  slug: performanceManagement-context
- class_count: 0
  name: Person Context
  property_count: 0
  slug: person-context
- class_count: 0
  name: Prismanalytics Context
  property_count: 0
  slug: prismAnalytics-context
- class_count: 0
  name: Raas Context
  property_count: 0
  slug: raas-context
- class_count: 0
  name: Recruiting Context
  property_count: 0
  slug: recruiting-context
- class_count: 0
  name: Staffing Context
  property_count: 0
  slug: staffing-context
- class_count: 0
  name: Talent Context
  property_count: 0
  slug: talent-context
- class_count: 0
  name: Timetracking Context
  property_count: 0
  slug: timeTracking-context
- class_count: 84
  name: Workday Context
  property_count: 269
  slug: workday-context
- class_count: 0
  name: Wql Context
  property_count: 0
  slug: wql-context
layout: provider
modified: '2026-06-20'
name: Workday
nav: Providers
network: true
overview: 'Workday publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Absence Types API, Accounting API, Benefit Elections API, and 47 more. Tagged areas include Cloud Computing, Enterprise Software, Financial Management, HCM, and Software-as-a-Service.


  The Workday catalog on APIs.io includes 18 JSON-LD contexts and 3 Spectral governance rulesets.


  Workday''s developer surface includes CLI, changelog, authentication, documentation, developer console, engineering blog, signup flow, and 85 more developer resources.'
plans:
- name: Workday Plans Pricing
  plan_count: 1
  slug: workday-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Workday Rate Limits
  slug: workday-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Workday — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: workday-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Workday API Rules
  rule_count: 78
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 12
  slug: workday-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Workday API Rules
  rule_count: 17
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 8
  slug: workday-spectral-rules
scopes:
- name: Workday Scopes
  scope_count: 29
  slug: workday-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.44
      facet: regulatory
      mean: 18.8
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.01
  coverage:
    artifact_dirs: 51
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 46.8
    contract_governance: 45.5
    contract_quality: 79.6
    developer_ergonomics: 54.1
    discoverability: 78.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday/workday-2026-06-20T201559.png
security:
- kind: authentication
  name: Workday Authentication
  slug: workday-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Workday Domain Security
  slug: workday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Trust Center
  slug: workday-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: workday-compensation-plan-update
  slug: workday-compensation-plan-update
  url: https://artifacts.apis.io/workday/skills/workday-compensation-plan-update.md
- name: workday-data-change-task-create-and-retrieve
  slug: workday-data-change-task-create-and-retrieve
  url: https://artifacts.apis.io/workday/skills/workday-data-change-task-create-and-retrieve.md
- name: workday-dataset-create-and-retrieve
  slug: workday-dataset-create-and-retrieve
  url: https://artifacts.apis.io/workday/skills/workday-dataset-create-and-retrieve.md
- name: workday-file-container-create-and-retrieve
  slug: workday-file-container-create-and-retrieve
  url: https://artifacts.apis.io/workday/skills/workday-file-container-create-and-retrieve.md
slug: workday
tags:
- Cloud Computing
- Enterprise Software
- Financial Management
- HCM
- Software-as-a-Service
website: https://www.workday.com/
---
