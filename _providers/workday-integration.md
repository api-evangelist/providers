---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Workday Integration Agentic Access
  operation_count: 193
  slug: workday-integration-agentic-access
  summary_line: 193 operations · 27 acting
api_count: 54
apis:
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Absence Types API from Workday Integration — 1 operation(s) for absence types.
  name: Workday Integration Absence Types API
  phrasing_intents:
  - id: getWorkerEligibleAbsenceTypes
    intent: List absence types a worker can request
    question: Which absence types is a given employee eligible to take?
  phrasing_ops: 1
  slug: workday-integration-absence-types-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The ACA Compliance API from Workday Integration — 2 operation(s) for aca compliance.
  name: Workday Integration ACA Compliance API
  phrasing_intents:
  - id: getACAReports
    intent: List ACA reports
    question: Which ACA reports have been submitted for my employees?
  - id: getACAReportById
    intent: Get an ACA report
    question: What details are in one ACA report?
  phrasing_ops: 2
  slug: workday-integration-aca-compliance-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Academic Advising API from Workday Integration — 2 operation(s) for academic advising.
  name: Workday Integration Academic Advising API
  phrasing_intents:
  - id: getAppointments
    intent: List student advising appointments
    question: Which advising appointments have been scheduled for a student?
  - id: getAppointmentById
    intent: Get one advising appointment
    question: What are the details of a specific advising appointment?
  phrasing_ops: 2
  slug: workday-integration-academic-advising-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Academic Foundation API from Workday Integration — 2 operation(s) for academic foundation.
  name: Workday Integration Academic Foundation API
  phrasing_intents:
  - id: getAcademicUnits
    intent: List academic units
    question: What academic units are configured in Workday?
  - id: getAcademicUnitById
    intent: Get an academic unit
    question: What details are stored for one academic unit?
  phrasing_ops: 2
  slug: workday-integration-academic-foundation-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Admissions API from Workday Integration — 2 operation(s) for admissions.
  name: Workday Integration Admissions API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications have been received for a given term?
  - id: getApplicationById
    intent: Get an application
    question: What details are on a specific application?
  phrasing_ops: 2
  slug: workday-integration-admissions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Adoption API from Workday Integration — 2 operation(s) for adoption.
  name: Workday Integration Adoption API
  phrasing_intents:
  - id: getAdoptionMetrics
    intent: List adoption metrics
    question: Which features are users adopting most in Workday?
  - id: getAdoptionMetricById
    intent: Get an adoption metric
    question: What does one adoption metric record contain?
  phrasing_ops: 2
  slug: workday-integration-adoption-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Assignments API from Workday Integration — 1 operation(s) for assignments.
  name: Workday Integration Assignments API
  phrasing_intents:
  - id: getWorkerLearningAssignments
    intent: List a worker's learning assignments
    question: What learning assignments has a worker been given?
  phrasing_ops: 1
  slug: workday-integration-assignments-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Audit API from Workday Integration — 1 operation(s) for audit.
  name: Workday Integration Audit API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who changed employee records in Workday recently?
  phrasing_ops: 1
  slug: workday-integration-audit-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Balances API from Workday Integration — 1 operation(s) for balances.
  name: Workday Integration Balances API
  phrasing_intents:
  - id: getAbsenceBalance
    intent: Get an absence plan balance
    question: How much leave balance does an employee have on an absence plan?
  phrasing_ops: 1
  slug: workday-integration-balances-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Bank Accounts API from Workday Integration — 2 operation(s) for bank accounts.
  name: Workday Integration Bank Accounts API
  phrasing_intents:
  - id: getBankAccounts
    intent: List bank accounts
    question: Which bank accounts are configured in my tenant?
  - id: getBankAccountById
    intent: Get a bank account and its balances
    question: What are the balances on a specific bank account?
  phrasing_ops: 2
  slug: workday-integration-bank-accounts-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Bank Statements API from Workday Integration — 1 operation(s) for bank statements.
  name: Workday Integration Bank Statements API
  phrasing_intents:
  - id: getBankStatements
    intent: List bank statements
    question: What bank statements have been processed for my accounts?
  phrasing_ops: 1
  slug: workday-integration-bank-statements-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Benefit Elections API from Workday Integration — 1 operation(s) for benefit elections.
  name: Workday Integration Benefit Elections API
  phrasing_intents:
  - id: getWorkerBenefitElections
    intent: Get a worker's benefit elections
    question: Which benefits has a worker elected, including dependents?
  phrasing_ops: 1
  slug: workday-integration-benefit-elections-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Benefit Plans API from Workday Integration — 1 operation(s) for benefit plans.
  name: Workday Integration Benefit Plans API
  phrasing_intents:
  - id: getWorkerBenefitPlans
    intent: List a worker's benefit plans
    question: Which benefit plans is a worker enrolled in?
  phrasing_ops: 1
  slug: workday-integration-benefit-plans-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Benefits Partners API from Workday Integration — 2 operation(s) for benefits partners.
  name: Workday Integration Benefits Partners API
  phrasing_intents:
  - id: getCarrierConnections
    intent: List carrier connections
    question: Which carrier connections exist for benefits partners?
  - id: getCarrierConnectionById
    intent: Get a carrier connection
    question: What details are stored for one carrier connection?
  phrasing_ops: 2
  slug: workday-integration-benefits-partners-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Campus Engagement API from Workday Integration — 2 operation(s) for campus engagement.
  name: Workday Integration Campus Engagement API
  phrasing_intents:
  - id: getEvents
    intent: List campus events
    question: What events are happening on campus this semester?
  - id: getEventById
    intent: Get a campus event
    question: What are the details of a specific campus event?
  phrasing_ops: 2
  slug: workday-integration-campus-engagement-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Cash Positions API from Workday Integration — 1 operation(s) for cash positions.
  name: Workday Integration Cash Positions API
  phrasing_intents:
  - id: getCashPositions
    intent: List cash positions across bank accounts
    question: What is the cash balance in each of my bank accounts right now?
  phrasing_ops: 1
  slug: workday-integration-cash-positions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Clock Events API from Workday Integration — 1 operation(s) for clock events.
  name: Workday Integration Clock Events API
  phrasing_intents:
  - id: createTimeClockEvent
    intent: Record a clock-in or clock-out event
    question: How do I record a worker's clock-in or clock-out?
  phrasing_ops: 1
  slug: workday-integration-clock-events-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Compensation Reviews API from Workday Integration — 3 operation(s) for compensation reviews.
  name: Workday Integration Compensation Reviews API
  phrasing_intents:
  - id: getCompensationReviewEvents
    intent: List compensation review cycles
    question: What merit, bonus and equity review cycles are open?
  - id: getCompensationReviewEventById
    intent: Get a compensation review event
    question: Who are the participants in a specific review cycle?
  - id: getCompensationReviewAwards
    intent: List awards for a review event
    question: What merit, bonus and equity awards were given in a review?
  phrasing_ops: 3
  slug: workday-integration-compensation-reviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Completions API from Workday Integration — 1 operation(s) for completions.
  name: Workday Integration Completions API
  phrasing_intents:
  - id: getWorkerLearningCompletions
    intent: Get a worker's learning completions
    question: Did a worker finish a course and have the completion recorded?
  phrasing_ops: 1
  slug: workday-integration-completions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Contracts API from Workday Integration — 2 operation(s) for contracts.
  name: Workday Integration Contracts API
  phrasing_intents:
  - id: getContracts
    intent: List revenue contracts
    question: Which revenue contracts have we signed?
  - id: getContractById
    intent: Get a revenue contract
    question: What are the details of one revenue contract?
  phrasing_ops: 2
  slug: workday-integration-contracts-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Courses API from Workday Integration — 2 operation(s) for courses.
  name: Workday Integration Courses API
  phrasing_intents:
  - id: getLearningCourses
    intent: List learning courses
    question: What learning courses are available in the Workday Learning catalog?
  - id: getLearningCourseById
    intent: Get a learning course
    question: How do I view the content and configuration of one learning course?
  phrasing_ops: 2
  slug: workday-integration-courses-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Customers API from Workday Integration — 3 operation(s) for customers.
  name: Workday Integration Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers are set up for accounts receivable?
  - id: getCustomerById
    intent: Get a customer
    question: What contact and account details are on file for a customer?
  - id: getCustomerActivities
    intent: List a customer's activities
    question: What transactions have been posted against a customer?
  phrasing_ops: 3
  slug: workday-integration-customers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Data Change Tasks API from Workday Integration — 2 operation(s) for data change tasks.
  name: Workday Integration Data Change Tasks API
  phrasing_intents:
  - id: getDataChangeTasks
    intent: List Prism Analytics data change tasks
    question: Which Prism Analytics data change tasks have I created?
  - id: createDataChangeTask
    intent: Load data into a Prism Analytics table
    question: How do I load a file into a Prism Analytics table?
  - id: getDataChangeTaskById
    intent: Get a Prism Analytics data change task
    question: What is the status of one Prism Analytics data change task?
  phrasing_ops: 3
  slug: workday-integration-data-change-tasks-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Data Translation API from Workday Integration — 2 operation(s) for data translation.
  name: Workday Integration Data Translation API
  phrasing_intents:
  - id: getTranslations
    intent: List tenant data translations
    question: Which language translations are configured for my Workday tenant?
  - id: getTranslationById
    intent: Get a tenant data translation
    question: What are the details of one tenant data translation?
  phrasing_ops: 2
  slug: workday-integration-data-translation-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Dependents API from Workday Integration — 1 operation(s) for dependents.
  name: Workday Integration Dependents API
  phrasing_intents:
  - id: getWorkerDependents
    intent: List a worker's dependents and beneficiaries
    question: Who is on a worker's benefits dependents list?
  phrasing_ops: 1
  slug: workday-integration-dependents-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Document Generation API from Workday Integration — 2 operation(s) for document generation.
  name: Workday Integration Document Generation API
  phrasing_intents:
  - id: getTemplates
    intent: List dynamic document templates
    question: Which offer letter and contract templates are available for dynamic document generation?
  - id: getTemplateById
    intent: Get a dynamic document template
    question: What are the details of one specific template?
  phrasing_ops: 2
  slug: workday-integration-document-generation-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Drive API from Workday Integration — 2 operation(s) for drive.
  name: Workday Integration Drive API
  phrasing_intents:
  - id: getFiles
    intent: List files in Workday Drive
    question: Which files are in my Workday Drive?
  - id: getFileById
    intent: Get a file in Workday Drive
    question: How do I look up one file by its ID in Workday Drive?
  phrasing_ops: 2
  slug: workday-integration-drive-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Extensibility API from Workday Integration — 2 operation(s) for extensibility.
  name: Workday Integration Extensibility API
  phrasing_intents:
  - id: getCustomObjects
    intent: List custom objects
    question: What custom objects have I created in Workday Extensibility?
  - id: getCustomObjectById
    intent: Get a custom object
    question: How do I look up one custom object by ID?
  phrasing_ops: 2
  slug: workday-integration-extensibility-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The External Integrations API from Workday Integration — 2 operation(s) for external integrations.
  name: Workday Integration External Integrations API
  phrasing_intents:
  - id: getConnections
    intent: List external integration connections
    question: Which external integrations are configured in Workday External Integrations?
  - id: getConnectionById
    intent: Get an external integration connection
    question: What are the details of one external integration connection?
  phrasing_ops: 2
  slug: workday-integration-external-integrations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Feedback API from Workday Integration — 2 operation(s) for feedback.
  name: Workday Integration Feedback API
  phrasing_intents:
  - id: getFeedbackBadges
    intent: List feedback badges
    question: What feedback badges can I award to employees?
  - id: getFeedbackBadgeById
    intent: Get a feedback badge
    question: What are the details of a specific feedback badge?
  phrasing_ops: 2
  slug: workday-integration-feedback-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The File Containers API from Workday Integration — 2 operation(s) for file containers.
  name: Workday Integration File Containers API
  phrasing_intents:
  - id: createFileContainer
    intent: Create a file container for data upload
    question: How do I create a container to upload data files for a data change task?
  - id: getFileContainerById
    intent: Check a file container's upload status
    question: Has the data upload to my file container finished?
  phrasing_ops: 2
  slug: workday-integration-file-containers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Financial Aid API from Workday Integration — 2 operation(s) for financial aid.
  name: Workday Integration Financial Aid API
  phrasing_intents:
  - id: getAwards
    intent: List financial aid awards
    question: Which financial aid awards have been granted to students?
  - id: getAwardById
    intent: Get a financial aid award
    question: What are the details of a specific financial aid award?
  phrasing_ops: 2
  slug: workday-integration-financial-aid-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Flex Teams API from Workday Integration — 2 operation(s) for flex teams.
  name: Workday Integration Flex Teams API
  phrasing_intents:
  - id: getTeams
    intent: List flexible teams
    question: Which cross-functional teams exist in Workday Flex Teams?
  - id: getTeamById
    intent: Get a flexible team
    question: What details are stored for one team?
  phrasing_ops: 2
  slug: workday-integration-flex-teams-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Goals API from Workday Integration — 1 operation(s) for goals.
  name: Workday Integration Goals API
  phrasing_intents:
  - id: getWorkerGoals
    intent: Get a worker's performance goals
    question: What performance goals has a particular employee been given?
  phrasing_ops: 1
  slug: workday-integration-goals-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Identity Management API from Workday Integration — 2 operation(s) for identity management.
  name: Workday Integration Identity Management API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts in identity management
    question: Which user accounts exist in Workday Identity Management?
  - id: getAccountById
    intent: Get an account
    question: What are the details of a specific account?
  phrasing_ops: 2
  slug: workday-integration-identity-management-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Integration Events API from Workday Integration — 2 operation(s) for integration events.
  name: Workday Integration Events API
  phrasing_intents:
  - id: getIntegrationEvents
    intent: List integration events
    question: Which integration runs succeeded or failed in Workday?
  - id: getIntegrationEventById
    intent: Get one integration event
    question: What was the status and error of a specific integration run?
  phrasing_ops: 2
  slug: workday-integration-integration-events-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Integration Systems API from Workday Integration — 3 operation(s) for integration systems.
  name: Workday Integration Systems API
  phrasing_intents:
  - id: getIntegrationSystems
    intent: List integration systems
    question: Which integration systems are configured in my tenant?
  - id: getIntegrationSystemById
    intent: Get an integration system
    question: What configuration does one integration system have?
  - id: launchIntegration
    intent: Run an integration system
    question: How do I trigger an integration system to run?
  phrasing_ops: 3
  slug: workday-integration-integration-systems-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Interviews API from Workday Integration — 2 operation(s) for interviews.
  name: Workday Integration Interviews API
  phrasing_intents:
  - id: getInterviews
    intent: List interviews for requisitions and candidates
    question: Which interviews are scheduled for a job requisition?
  - id: getInterviewFeedback
    intent: Get feedback for an interview
    question: What feedback was submitted for a specific interview?
  phrasing_ops: 2
  slug: workday-integration-interviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Inventory API from Workday Integration — 2 operation(s) for inventory.
  name: Workday Integration Inventory API
  phrasing_intents:
  - id: getInventoryItems
    intent: List inventory items
    question: What inventory items are in stock across my locations?
  - id: getInventoryItemById
    intent: Get an inventory item
    question: What are the details of a specific inventory item?
  phrasing_ops: 2
  slug: workday-integration-inventory-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Job Postings API from Workday Integration — 2 operation(s) for job postings.
  name: Workday Integration Job Postings API
  phrasing_intents:
  - id: getJobPostings
    intent: List job postings
    question: Which job postings are active in Workday Recruiting?
  - id: getJobPostingById
    intent: Get a job posting
    question: What are the requirements and posting status of a specific job?
  phrasing_ops: 2
  slug: workday-integration-job-postings-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Job Profiles API from Workday Integration — 2 operation(s) for job profiles.
  name: Workday Integration Job Profiles API
  phrasing_intents:
  - id: getJobProfiles
    intent: List staffing job profiles
    question: Which job profiles are configured in my Workday tenant?
  - id: getJobProfileById
    intent: Get a staffing job profile
    question: What qualifications are required for a specific job profile?
  phrasing_ops: 2
  slug: workday-integration-job-profiles-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Jobs API from Workday Integration — 1 operation(s) for jobs.
  name: Workday Integration Jobs API
  phrasing_intents:
  - id: getPayGroupForJob
    intent: Get a job's pay group
    question: Which pay group is a given job assigned to?
  phrasing_ops: 1
  slug: workday-integration-jobs-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Leave of Absence API from Workday Integration — 2 operation(s) for leave of absence.
  name: Workday Integration Leave of Absence API
  phrasing_intents:
  - id: getWorkerLeavesOfAbsence
    intent: List a worker's leaves of absence
    question: What leaves of absence has a worker taken?
  - id: getWorkerLeaveOfAbsenceById
    intent: Get one leave of absence for a worker
    question: How do I look up a single leave of absence record?
  phrasing_ops: 2
  slug: workday-integration-leave-of-absence-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Mentorships API from Workday Integration — 5 operation(s) for mentorships.
  name: Workday Integration Mentorships API
  phrasing_intents:
  - id: getMentorships
    intent: List mentorship relationships
    question: Which mentorships are currently active or completed?
  - id: createMentorshipForMe
    intent: Start a mentorship as the mentee
    question: How do I get a mentor as the person who asked for one?
  - id: createMentorshipForWorker
    intent: Start a mentorship for another worker
    question: Can I create a mentorship for someone else in the organization?
  - id: closeMentorship
    intent: Close an active mentorship
    question: How do I end a mentorship that has finished?
  - id: editMentorship
    intent: Change a mentorship's topic or end date
    question: Can I change the topic of an existing mentorship?
  phrasing_ops: 5
  slug: workday-integration-mentorships-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Messaging API from Workday Integration — 2 operation(s) for messaging.
  name: Workday Integration Messaging API
  phrasing_intents:
  - id: getMessages
    intent: List Workday Connect messages
    question: What messages have been sent through Workday Connect?
  - id: getMessageById
    intent: Get one Workday Connect message
    question: How do I read a single Workday Connect message?
  phrasing_ops: 2
  slug: workday-integration-messaging-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Metadata Translations API from Workday Integration — 2 operation(s) for metadata translations.
  name: Workday Integration Metadata Translations API
  phrasing_intents:
  - id: getMetadataTranslations
    intent: List metadata translations
    question: Which field labels and enumerations are translated into other languages?
  - id: getMetadataTranslationById
    intent: Get one metadata translation
    question: What are the translated labels for a specific metadata translation?
  phrasing_ops: 2
  slug: workday-integration-metadata-translations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Moments API from Workday Integration — 2 operation(s) for moments.
  name: Workday Integration Moments API
  phrasing_intents:
  - id: getMoments
    intent: List Workday Moments
    question: What personalized moments are available for employees?
  - id: getMomentById
    intent: Get a Workday Moment
    question: How do I read one Workday Moment by ID?
  phrasing_ops: 2
  slug: workday-integration-moments-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Notifications API from Workday Integration — 2 operation(s) for notifications.
  name: Workday Integration Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List notifications
    question: What notifications have been sent to me in Workday?
  - id: getNotificationById
    intent: Get a notification
    question: What does a specific notification say?
  phrasing_ops: 2
  slug: workday-integration-notifications-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Org Studio API from Workday Integration — 2 operation(s) for org studio.
  name: Workday Integration Org Studio API
  phrasing_intents:
  - id: getOrgDesigns
    intent: List org designs
    question: Which org designs exist in Org Studio?
  - id: getOrgDesignById
    intent: Get an org design
    question: What are the details of one org design?
  phrasing_ops: 2
  slug: workday-integration-org-studio-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Organizations API from Workday Integration — 8 operation(s) for organizations.
  name: Workday Integration Organizations API
  phrasing_intents:
  - id: getWorkerOrganizations
    intent: List a worker's organizational memberships
    question: Which company, cost center and supervisory organizations is a worker a member of?
  - id: getWorkerSupervisoryOrganizations
    intent: List the supervisory organizations a worker manages
    question: Which supervisory organizations does a worker manage?
  - id: getSupervisoryOrganizations
    intent: List supervisory organizations
    question: What supervisory organizations exist in the tenant?
  - id: getSupervisoryOrganizationById
    intent: Get a supervisory organization
    question: What is the hierarchy and members of a supervisory organization?
  - id: getSupervisoryOrganizationWorkers
    intent: List workers in a supervisory organization
    question: Who works in a given supervisory organization?
  - id: getOrganizations
    intent: List organizations
    question: What company, cost center and region organizations exist?
  - id: getOrganizationById
    intent: Get an organization
    question: What are the details of one organization?
  - id: getOrganizationTypes
    intent: List organization types
    question: Which organization types are available in the tenant?
  phrasing_ops: 8
  slug: workday-integration-organizations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Pay Groups API from Workday Integration — 5 operation(s) for pay groups.
  name: Workday Integration Pay Groups API
  phrasing_intents:
  - id: getPayGroups
    intent: List configured pay groups
    question: Which pay groups are configured for payroll processing in my tenant?
  - id: getPayGroupById
    intent: Get a pay group's configuration
    question: How do I see the schedule and parameters of one pay group?
  - id: getPayGroupDetails
    intent: List pay group details
    question: What are the pay period dates and processing status for each pay group?
  - id: getPayGroupDetailById
    intent: Get a pay group detail
    question: How do I see the pay period dates and processing status for one pay group detail?
  - id: getPayGroupForJob
    intent: Get the pay group assigned to a job
    question: Which pay group is assigned to a given job?
  phrasing_ops: 5
  slug: workday-integration-pay-groups-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Payments API from Workday Integration — 1 operation(s) for payments.
  name: Workday Integration Payments API
  phrasing_intents:
  - id: requestOneTimePayment
    intent: Request a one-time bonus or award payment
    question: How do I pay an employee a one-time bonus through Workday Integration?
  phrasing_ops: 1
  slug: workday-integration-payments-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Payroll API from Workday Integration — 1 operation(s) for payroll.
  name: Workday Integration Payroll API
  phrasing_intents:
  - id: getWorkerPaySlips
    intent: Get a worker's pay slips
    question: Can I pull the pay slips for one employee?
  phrasing_ops: 1
  slug: workday-integration-payroll-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Payroll Australia API from Workday Integration — 2 operation(s) for payroll australia.
  name: Workday Integration Payroll Australia API
  phrasing_intents:
  - id: getPayrollRuns
    intent: List payroll runs
    question: Which payroll runs have been processed in Workday Payroll Australia?
  - id: getPayrollRunById
    intent: Get a payroll run
    question: What are the details of one payroll run?
  phrasing_ops: 2
  slug: workday-integration-payroll-australia-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Payroll Inputs API from Workday Integration — 2 operation(s) for payroll inputs.
  name: Workday Integration Payroll Inputs API
  phrasing_intents:
  - id: getPayrollInputs
    intent: List payroll input entries
    question: What payroll inputs are waiting to be processed?
  - id: createPayrollInput
    intent: Add a payroll input for a worker
    question: How do I add a bonus or deduction to a worker's upcoming payroll?
  - id: getPayrollInputById
    intent: Get one payroll input entry
    question: What amount and dates are on a specific payroll input?
  - id: updatePayrollInput
    intent: Change an existing payroll input
    question: Can I change the amount on a payroll input that already exists?
  - id: deletePayrollInput
    intent: Delete a payroll input entry
    question: Can I remove a payroll input before the payroll run?
  phrasing_ops: 5
  slug: workday-integration-payroll-inputs-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Payroll Interface API from Workday Integration — 2 operation(s) for payroll interface.
  name: Workday Integration Payroll Interface API
  phrasing_intents:
  - id: getPayrollExports
    intent: List payroll exports
    question: Which payroll exports have been sent to the payroll processor?
  - id: getPayrollExportById
    intent: Get a payroll export
    question: What details are in a specific payroll export?
  phrasing_ops: 2
  slug: workday-integration-payroll-interface-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Performance Reviews API from Workday Integration — 1 operation(s) for performance reviews.
  name: Workday Integration Performance Reviews API
  phrasing_intents:
  - id: getWorkerPerformanceReviews
    intent: Get a worker's performance reviews
    question: What performance reviews has a worker completed?
  phrasing_ops: 1
  slug: workday-integration-performance-reviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Positions API from Workday Integration — 2 operation(s) for positions.
  name: Workday Integration Positions API
  phrasing_intents:
  - id: getPositions
    intent: List positions in the organization
    question: Which positions exist in our organization?
  - id: getPositionById
    intent: Get a position's job profile and restrictions
    question: What job profile and restrictions apply to a position?
  phrasing_ops: 2
  slug: workday-integration-positions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Professional Services API from Workday Integration — 2 operation(s) for professional services.
  name: Workday Integration Professional Services API
  phrasing_intents:
  - id: getProjects
    intent: List professional services projects
    question: Which projects are tracked in our professional services automation system?
  - id: getProjectById
    intent: Get a professional services project
    question: What are the details of one project?
  phrasing_ops: 2
  slug: workday-integration-professional-services-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Prospects API from Workday Integration — 4 operation(s) for prospects.
  name: Workday Integration Prospects API
  phrasing_intents:
  - id: getProspectEducations
    intent: Get a prospect's education history
    question: What degrees and schools did a candidate attend?
  - id: getProspectExperiences
    intent: Get a prospect's work experience
    question: What jobs has a candidate held before?
  - id: createProspectExperience
    intent: Add a work experience entry
    question: How do I record a new job on a candidate's profile?
  - id: getProspectResumeAttachments
    intent: Get a prospect's resume attachments
    question: Where can I download a candidate's resume?
  - id: getProspectSkills
    intent: Get a prospect's skills
    question: What skills does a candidate list on their profile?
  phrasing_ops: 5
  slug: workday-integration-prospects-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Requests API from Workday Integration — 2 operation(s) for requests.
  name: Workday Integration Requests API
  phrasing_intents:
  - id: getRequests
    intent: List service requests
    question: What service requests have been submitted in Workday?
  - id: getRequestById
    intent: Get a service request
    question: How do I see the details of one service request?
  phrasing_ops: 2
  slug: workday-integration-requests-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Resource Management API from Workday Integration — 2 operation(s) for resource management.
  name: Workday Integration Resource Management API
  phrasing_intents:
  - id: getResources
    intent: List resources from Resource Management
    question: Which resources are available in Workday Resource Management?
  - id: getResourceById
    intent: Get a resource by ID
    question: How do I look up one resource by its ID?
  phrasing_ops: 2
  slug: workday-integration-resource-management-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Revenue Schedules API from Workday Integration — 1 operation(s) for revenue schedules.
  name: Workday Integration Revenue Schedules API
  phrasing_intents:
  - id: getRevenueSchedules
    intent: List revenue recognition schedules
    question: What revenue schedules are set up for revenue recognition?
  phrasing_ops: 1
  slug: workday-integration-revenue-schedules-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Scheduling API from Workday Integration — 2 operation(s) for scheduling.
  name: Workday Integration Scheduling API
  phrasing_intents:
  - id: getSchedules
    intent: List employee schedules
    question: What employee schedules are set up in Workday?
  - id: getScheduleById
    intent: Get an employee schedule
    question: How do I view one employee schedule?
  phrasing_ops: 2
  slug: workday-integration-scheduling-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Scorecards API from Workday Integration — 4 operation(s) for scorecards.
  name: Workday Integration Scorecards API
  phrasing_intents:
  - id: getScorecardResults
    intent: List compensation scorecard results
    question: What overall scores did employees get on a compensation scorecard?
  - id: createScorecardResult
    intent: Record a scorecard result for a worker
    question: How do I record an employee's scorecard result?
  - id: getScorecardResultById
    intent: Get one scorecard result
    question: What scores did a specific employee get on a scorecard?
  - id: deleteScorecardResult
    intent: Delete a scorecard result
    question: How do I remove a scorecard result?
  - id: getCompensationScorecards
    intent: List compensation scorecards
    question: What compensation scorecards exist?
  - id: createCompensationScorecard
    intent: Create a compensation scorecard
    question: How do I create a new compensation scorecard?
  - id: getCompensationScorecardById
    intent: Get a compensation scorecard
    question: What configuration does a compensation scorecard have?
  - id: updateCompensationScorecard
    intent: Update a compensation scorecard
    question: How do I change a scorecard's name or effective date?
  phrasing_ops: 9
  slug: workday-integration-scorecards-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Settlement Services API from Workday Integration — 2 operation(s) for settlement services.
  name: Workday Integration Settlement Services API
  phrasing_intents:
  - id: getSettlements
    intent: List settlement runs
    question: Which settlement runs have been processed?
  - id: getSettlementById
    intent: Get a settlement run
    question: What details are in one settlement run?
  phrasing_ops: 2
  slug: workday-integration-settlement-services-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Student Core API from Workday Integration — 2 operation(s) for student core.
  name: Workday Integration Student Core API
  phrasing_intents:
  - id: getStudents
    intent: List students in Workday Student
    question: How do I get the student IDs for everyone enrolled in a course?
  - id: getStudentById
    intent: Get one student's record
    question: How do I look up a single student's details by ID?
  phrasing_ops: 2
  slug: workday-integration-student-core-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Student Finance API from Workday Integration — 2 operation(s) for student finance.
  name: Workday Integration Student Finance API
  phrasing_intents:
  - id: getStudentAccounts
    intent: List student accounts
    question: Which students have accounts set up in Workday Student Finance?
  - id: getStudentAccountById
    intent: Get a student account
    question: What are the details of one student account?
  phrasing_ops: 2
  slug: workday-integration-student-finance-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Student Records API from Workday Integration — 2 operation(s) for student records.
  name: Workday Integration Student Records API
  phrasing_intents:
  - id: getAcademicRecords
    intent: Search academic records
    question: How do I find a student's transcript or course history?
  - id: getAcademicRecordById
    intent: Get one academic record
    question: What are the details of a specific academic record?
  phrasing_ops: 2
  slug: workday-integration-student-records-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Student Recruiting API from Workday Integration — 2 operation(s) for student recruiting.
  name: Workday Integration Student Recruiting API
  phrasing_intents:
  - id: getProspects
    intent: List student prospects
    question: Which prospects are on my student recruiting pipeline?
  - id: getProspectById
    intent: Get a student prospect
    question: What details are stored for one prospect?
  phrasing_ops: 2
  slug: workday-integration-student-recruiting-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Suppliers API from Workday Integration — 2 operation(s) for suppliers.
  name: Workday Integration Suppliers API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers are set up for accounts payable?
  - id: getSupplierById
    intent: Get a supplier
    question: What payment terms and contact details does a supplier have?
  phrasing_ops: 2
  slug: workday-integration-suppliers-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Tables API from Workday Integration — 2 operation(s) for tables.
  name: Workday Integration Tables API
  phrasing_intents:
  - id: getTables
    intent: List Prism Analytics tables
    question: Which Prism Analytics tables exist in my tenant?
  - id: createTable
    intent: Create a Prism Analytics table
    question: How do I create a Prism Analytics table with a schema?
  - id: getTableById
    intent: Get a Prism Analytics table
    question: What fields does a Prism Analytics table have?
  - id: updateTable
    intent: Update a Prism Analytics table
    question: Can I change the fields of an existing Prism Analytics table?
  - id: deleteTable
    intent: Delete a Prism Analytics table
    question: Does deleting a Prism Analytics table also remove its data?
  phrasing_ops: 5
  slug: workday-integration-tables-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Talent Pools API from Workday Integration — 1 operation(s) for talent pools.
  name: Workday Integration Talent Pools API
  phrasing_intents:
  - id: getTalentPools
    intent: List talent pools for succession planning
    question: Which talent pools exist for succession planning?
  phrasing_ops: 1
  slug: workday-integration-talent-pools-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Tax Rates API from Workday Integration — 1 operation(s) for tax rates.
  name: Workday Integration Tax Rates API
  phrasing_intents:
  - id: getCompanySUIRates
    intent: List a company's SUI rates
    question: What state unemployment insurance rates apply to my company?
  - id: createCompanySUIRate
    intent: Add a company SUI rate
    question: How do I add a new state unemployment insurance rate for my company?
  phrasing_ops: 2
  slug: workday-integration-tax-rates-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Time Blocks API from Workday Integration — 2 operation(s) for time blocks.
  name: Workday Integration Time Blocks API
  phrasing_intents:
  - id: getWorkerTimeBlocks
    intent: List workers' time blocks
    question: How do I see the worked hours for several workers?
  - id: getWorkerTimeBlockById
    intent: Get one worker time block
    question: What start and end times does a specific worker time block have?
  phrasing_ops: 2
  slug: workday-integration-time-blocks-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Time Off API from Workday Integration — 2 operation(s) for time off.
  name: Workday Integration Time Off API
  phrasing_intents:
  - id: requestTimeOff
    intent: Request time off for a worker
    question: How do I submit a leave request for an employee?
  - id: getValidTimeOffDates
    intent: Get valid time off dates for a worker
    question: Which dates can a worker request time off?
  phrasing_ops: 2
  slug: workday-integration-time-off-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Time Reviews API from Workday Integration — 1 operation(s) for time reviews.
  name: Workday Integration Time Reviews API
  phrasing_intents:
  - id: createTimeReviewEvent
    intent: Start a time review for a worker
    question: How do I start a time review for a worker's hours?
  phrasing_ops: 1
  slug: workday-integration-time-reviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Transfer Credit API from Workday Integration — 2 operation(s) for transfer credit.
  name: Workday Integration Transfer Credit API
  phrasing_intents:
  - id: getTransferCredits
    intent: List transfer credit evaluations
    question: Which transfer credit evaluations have been processed for a student?
  - id: getTransferCreditById
    intent: Get one transfer credit evaluation
    question: What is the outcome of a specific transfer credit evaluation?
  phrasing_ops: 2
  slug: workday-integration-transfer-credit-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Validations API from Workday Integration — 1 operation(s) for validations.
  name: Workday Integration Validations API
  phrasing_intents:
  - id: getTimeValidations
    intent: Get validation results for time entries
    question: Which time entries have errors or warnings that need fixing?
  phrasing_ops: 1
  slug: workday-integration-validations-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Workforce Planning API from Workday Integration — 2 operation(s) for workforce planning.
  name: Workday Integration Workforce Planning API
  phrasing_intents:
  - id: getPlans
    intent: List workforce planning plans
    question: Which workforce planning plans exist in Workday?
  - id: getPlanById
    intent: Get a workforce planning plan
    question: How do I view the details of one planning plan?
  phrasing_ops: 2
  slug: workday-integration-workforce-planning-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Worktags API from Workday Integration — 1 operation(s) for worktags.
  name: Workday Integration Worktags API
  phrasing_intents:
  - id: validateWorktags
    intent: Validate worktags for financial transactions
    question: Are these worktags compatible and active for posting a journal entry?
  phrasing_ops: 1
  slug: workday-integration-worktags-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The WQL API from Workday Integration — 1 operation(s) for wql.
  name: Workday Integration WQL API
  phrasing_intents:
  - id: executeWQL
    intent: Run a Prism Analytics WQL query
    question: How do I run a Workday Query Language query against Prism Analytics?
  phrasing_ops: 1
  slug: workday-integration-wql-api
- description: Comprehensive SOAP-based web services for deep integration with Workday including Human Capital Management, Financial Management, and custom integrations.
  name: Workday SOAP Web Services
  slug: workday-soap-web-services
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Reference Data API from Workday Integration, for reference data.
  name: Workday Integration Reference Data API
  phrasing_intents:
  - id: getLeaveStatusValues
    intent: List leave of absence status values
    question: What statuses can a leave of absence have?
  - id: getTimeOffStatusValues
    intent: List time off request statuses
    question: What statuses can a time off request be in?
  - id: getBenefitPlanTypes
    intent: List benefit plan types
    question: What benefit plan types are configured in the tenant?
  - id: getJobChangeReasons
    intent: List job change reasons
    question: What reasons can I give for a staffing job change?
  - id: getCurrencies
    intent: List currencies
    question: Which currencies are configured in the tenant?
  - id: getPayComponents
    intent: List pay components for payroll inputs
    question: What pay components can I use in a payroll input?
  - id: getRunCategories
    intent: List payroll run categories
    question: What payroll run categories exist?
  - id: getCountries
    intent: List countries for recruiting
    question: Which countries are available for recruiting?
  phrasing_ops: 8
  slug: workday-integration-reference-data-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/service
  baseurl_source: declared
  description: The Workers API from Workday Integration, for workers.
  name: Workday Integration Workers API
  phrasing_intents:
  - id: getWorkers
    intent: List workers and staffing
    question: Which workers are currently staffed in our organization?
  - id: getWorkerById
    intent: Get a worker's profile
    question: What personal and employment details are on file for a worker?
  - id: getWorkerOrganizations
    intent: List a worker's organizations
    question: Which cost centers and supervisory organizations is a worker in?
  - id: getWorkerDirectReports
    intent: List a worker's direct reports
    question: Who reports directly to a given manager?
  - id: getWorkerHistory
    intent: List a worker's job and staffing history
    question: What jobs has a worker held over time?
  - id: getWorkerBusinessTitleChanges
    intent: List a worker's business title changes
    question: How has a worker's business title changed over time?
  - id: createBusinessTitleChange
    intent: Propose a business title change
    question: How do I propose a new business title for a worker?
  - id: createJobChange
    intent: Propose a job change
    question: How do I record a promotion or transfer for a worker?
  phrasing_ops: 11
  slug: workday-integration-workers-api
artifact_total: 538
collections:
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types API
  slug: postman-workday-integration-absence-types-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types ACA Compliance API
  slug: postman-workday-integration-aca-compliance-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Academic Advising API
  slug: postman-workday-integration-academic-advising-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Academic Foundation API
  slug: postman-workday-integration-academic-foundation-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Admissions API
  slug: postman-workday-integration-admissions-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Adoption API
  slug: postman-workday-integration-adoption-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Assignments API
  slug: postman-workday-integration-assignments-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Audit API
  slug: postman-workday-integration-audit-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Balances API
  slug: postman-workday-integration-balances-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Bank Accounts API
  slug: postman-workday-integration-bank-accounts-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Bank Statements API
  slug: postman-workday-integration-bank-statements-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Benefit Elections API
  slug: postman-workday-integration-benefit-elections-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Benefit Plans API
  slug: postman-workday-integration-benefit-plans-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Benefits Partners API
  slug: postman-workday-integration-benefits-partners-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Campus Engagement API
  slug: postman-workday-integration-campus-engagement-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Cash Positions API
  slug: postman-workday-integration-cash-positions-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Clock Events API
  slug: postman-workday-integration-clock-events-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Compensation Reviews API
  slug: postman-workday-integration-compensation-reviews-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Completions API
  slug: postman-workday-integration-completions-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Contracts API
  slug: postman-workday-integration-contracts-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Courses API
  slug: postman-workday-integration-courses-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Customers API
  slug: postman-workday-integration-customers-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Data Change Tasks API
  slug: postman-workday-integration-data-change-tasks-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Data Translation API
  slug: postman-workday-integration-data-translation-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Dependents API
  slug: postman-workday-integration-dependents-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Document Generation API
  slug: postman-workday-integration-document-generation-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Drive API
  slug: postman-workday-integration-drive-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Extensibility API
  slug: postman-workday-integration-extensibility-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types External Integrations API
  slug: postman-workday-integration-external-integrations-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Feedback API
  slug: postman-workday-integration-feedback-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types File Containers API
  slug: postman-workday-integration-file-containers-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Financial Aid API
  slug: postman-workday-integration-financial-aid-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Flex Teams API
  slug: postman-workday-integration-flex-teams-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Goals API
  slug: postman-workday-integration-goals-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Identity Management API
  slug: postman-workday-integration-identity-management-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Integration Events API
  slug: postman-workday-integration-integration-events-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Integration Systems API
  slug: postman-workday-integration-integration-systems-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Interviews API
  slug: postman-workday-integration-interviews-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Inventory API
  slug: postman-workday-integration-inventory-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Job Postings API
  slug: postman-workday-integration-job-postings-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Job Profiles API
  slug: postman-workday-integration-job-profiles-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Jobs API
  slug: postman-workday-integration-jobs-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Leave of Absence API
  slug: postman-workday-integration-leave-of-absence-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Mentorships API
  slug: postman-workday-integration-mentorships-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Messaging API
  slug: postman-workday-integration-messaging-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Metadata Translations API
  slug: postman-workday-integration-metadata-translations-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Moments API
  slug: postman-workday-integration-moments-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Notifications API
  slug: postman-workday-integration-notifications-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Org Studio API
  slug: postman-workday-integration-org-studio-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Organizations API
  slug: postman-workday-integration-organizations-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Pay Groups API
  slug: postman-workday-integration-pay-groups-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payments API
  slug: postman-workday-integration-payments-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll API
  slug: postman-workday-integration-payroll-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll Australia API
  slug: postman-workday-integration-payroll-australia-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll Canada API
  slug: postman-workday-integration-payroll-canada-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll France API
  slug: postman-workday-integration-payroll-france-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll Inputs API
  slug: postman-workday-integration-payroll-inputs-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll Interface API
  slug: postman-workday-integration-payroll-interface-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Payroll UK API
  slug: postman-workday-integration-payroll-uk-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Performance Reviews API
  slug: postman-workday-integration-performance-reviews-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Positions API
  slug: postman-workday-integration-positions-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Professional Services API
  slug: postman-workday-integration-professional-services-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Prospects API
  slug: postman-workday-integration-prospects-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Reference Data API
  slug: postman-workday-integration-reference-data-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Requests API
  slug: postman-workday-integration-requests-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Resource Management API
  slug: postman-workday-integration-resource-management-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Revenue Schedules API
  slug: postman-workday-integration-revenue-schedules-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Scheduling API
  slug: postman-workday-integration-scheduling-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Scorecards API
  slug: postman-workday-integration-scorecards-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Settlement Services API
  slug: postman-workday-integration-settlement-services-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Student Core API
  slug: postman-workday-integration-student-core-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Student Finance API
  slug: postman-workday-integration-student-finance-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Student Records API
  slug: postman-workday-integration-student-records-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Student Recruiting API
  slug: postman-workday-integration-student-recruiting-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Suppliers API
  slug: postman-workday-integration-suppliers-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Tables API
  slug: postman-workday-integration-tables-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Talent Pools API
  slug: postman-workday-integration-talent-pools-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Tax Rates API
  slug: postman-workday-integration-tax-rates-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Time Blocks API
  slug: postman-workday-integration-time-blocks-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Time Off API
  slug: postman-workday-integration-time-off-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Time Reviews API
  slug: postman-workday-integration-time-reviews-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Transfer Credit API
  slug: postman-workday-integration-transfer-credit-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Validations API
  slug: postman-workday-integration-validations-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Workers API
  slug: postman-workday-integration-workers-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Workforce Planning API
  slug: postman-workday-integration-workforce-planning-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types Worktags API
  slug: postman-workday-integration-worktags-api
- collection_type: postman
  name: Workday Integration Workday Absence Management Absence Types WQL API
  slug: postman-workday-integration-wql-api
- collection_type: open
  name: Workday Integration Workday Absence Management API
  slug: open-workday-integration-absence-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types API
  slug: open-workday-integration-absence-types-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types ACA Compliance API
  slug: open-workday-integration-aca-compliance-api
- collection_type: open
  name: Workday Integration Workday ACA Partner Integrations API
  slug: open-workday-integration-aca-partner-integrations
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Academic Advising API
  slug: open-workday-integration-academic-advising-api
- collection_type: open
  name: Workday Integration Workday Academic Advising API
  slug: open-workday-integration-academic-advising
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Academic Foundation API
  slug: open-workday-integration-academic-foundation-api
- collection_type: open
  name: Workday Integration Workday Academic Foundation API
  slug: open-workday-integration-academic-foundation
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Admissions API
  slug: open-workday-integration-admissions-api
- collection_type: open
  name: Workday Integration Workday Admissions API
  slug: open-workday-integration-admissions
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Adoption API
  slug: open-workday-integration-adoption-api
- collection_type: open
  name: Workday Integration Workday Adoption API
  slug: open-workday-integration-adoption
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Assignments API
  slug: open-workday-integration-assignments-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Audit API
  slug: open-workday-integration-audit-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Balances API
  slug: open-workday-integration-balances-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Bank Accounts API
  slug: open-workday-integration-bank-accounts-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Bank Statements API
  slug: open-workday-integration-bank-statements-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Benefit Elections API
  slug: open-workday-integration-benefit-elections-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Benefit Plans API
  slug: open-workday-integration-benefit-plans-api
- collection_type: open
  name: Workday Integration Workday Benefits Administration API
  slug: open-workday-integration-benefits-administration
- collection_type: open
  name: Workday Integration Workday Benefits Partner Program Integrations API
  slug: open-workday-integration-benefits-partner-program-integrations
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Benefits Partners API
  slug: open-workday-integration-benefits-partners-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Campus Engagement API
  slug: open-workday-integration-campus-engagement-api
- collection_type: open
  name: Workday Integration Workday Campus Engagement API
  slug: open-workday-integration-campus-engagement
- collection_type: open
  name: Workday Integration Workday Cash Management API
  slug: open-workday-integration-cash-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Cash Positions API
  slug: open-workday-integration-cash-positions-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Clock Events API
  slug: open-workday-integration-clock-events-api
- collection_type: open
  name: Workday Integration Workday Compensation API
  slug: open-workday-integration-compensation
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Completions API
  slug: open-workday-integration-completions-api
- collection_type: open
  name: Workday Integration Workday Connect API
  slug: open-workday-integration-connect
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Contracts API
  slug: open-workday-integration-contracts-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Courses API
  slug: open-workday-integration-courses-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Customers API
  slug: open-workday-integration-customers-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Data Change Tasks API
  slug: open-workday-integration-data-change-tasks-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Data Translation API
  slug: open-workday-integration-data-translation-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Dependents API
  slug: open-workday-integration-dependents-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Document Generation API
  slug: open-workday-integration-document-generation-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Drive API
  slug: open-workday-integration-drive-api
- collection_type: open
  name: Workday Integration Workday Drive API
  slug: open-workday-integration-drive
- collection_type: open
  name: Workday Integration Workday Dynamic Document Generation API
  slug: open-workday-integration-dynamic-document-generation
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Extensibility API
  slug: open-workday-integration-extensibility-api
- collection_type: open
  name: Workday Integration Workday Extensibility API
  slug: open-workday-integration-extensibility
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types External Integrations API
  slug: open-workday-integration-external-integrations-api
- collection_type: open
  name: Workday Integration Workday External Integrations API
  slug: open-workday-integration-external-integrations
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Feedback API
  slug: open-workday-integration-feedback-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types File Containers API
  slug: open-workday-integration-file-containers-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Financial Aid API
  slug: open-workday-integration-financial-aid-api
- collection_type: open
  name: Workday Integration Workday Financial Aid API
  slug: open-workday-integration-financial-aid
- collection_type: open
  name: Workday Integration Workday Financial Management API
  slug: open-workday-integration-financial-management
- collection_type: open
  name: Workday Integration Workday Flex Team API
  slug: open-workday-integration-flex-team
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Flex Teams API
  slug: open-workday-integration-flex-teams-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Goals API
  slug: open-workday-integration-goals-api
- collection_type: open
  name: Workday Integration Workday Human Capital Management API
  slug: open-workday-integration-human-capital-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Identity Management API
  slug: open-workday-integration-identity-management-api
- collection_type: open
  name: Workday Integration Workday Identity Management API
  slug: open-workday-integration-identity-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Integration Events API
  slug: open-workday-integration-integration-events-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Integration Systems API
  slug: open-workday-integration-integration-systems-api
- collection_type: open
  name: Workday Integration Workday Integrations API
  slug: open-workday-integration-integrations
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Interviews API
  slug: open-workday-integration-interviews-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Inventory API
  slug: open-workday-integration-inventory-api
- collection_type: open
  name: Workday Integration Workday Inventory API
  slug: open-workday-integration-inventory
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Job Postings API
  slug: open-workday-integration-job-postings-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Job Profiles API
  slug: open-workday-integration-job-profiles-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Jobs API
  slug: open-workday-integration-jobs-api
- collection_type: open
  name: Workday Integration Workday Learning API
  slug: open-workday-integration-learning
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Leave of Absence API
  slug: open-workday-integration-leave-of-absence-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Mentorships API
  slug: open-workday-integration-mentorships-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Messaging API
  slug: open-workday-integration-messaging-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Metadata Translations API
  slug: open-workday-integration-metadata-translations-api
- collection_type: open
  name: Workday Integration Workday Metadata Translations API
  slug: open-workday-integration-metadata-translations
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Moments API
  slug: open-workday-integration-moments-api
- collection_type: open
  name: Workday Integration Workday Moments API
  slug: open-workday-integration-moments
- collection_type: open
  name: Workday Integration Workday Notification API
  slug: open-workday-integration-notification
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Notifications API
  slug: open-workday-integration-notifications-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Org Studio API
  slug: open-workday-integration-org-studio-api
- collection_type: open
  name: Workday Integration Workday Org Studio API
  slug: open-workday-integration-org-studio
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Organizations API
  slug: open-workday-integration-organizations-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Pay Groups API
  slug: open-workday-integration-pay-groups-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payments API
  slug: open-workday-integration-payments-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll API
  slug: open-workday-integration-payroll-api
- collection_type: open
  name: Workday Integration Workday Payroll AUS API
  slug: open-workday-integration-payroll-aus
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll Australia API
  slug: open-workday-integration-payroll-australia-api
- collection_type: open
  name: Workday Integration Workday Payroll CAN API
  slug: open-workday-integration-payroll-can
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll Canada API
  slug: open-workday-integration-payroll-canada-api
- collection_type: open
  name: Workday Integration Workday Payroll FRA API
  slug: open-workday-integration-payroll-fra
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll France API
  slug: open-workday-integration-payroll-france-api
- collection_type: open
  name: Workday Integration Workday Payroll GBR API
  slug: open-workday-integration-payroll-gbr
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll Inputs API
  slug: open-workday-integration-payroll-inputs-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll Interface API
  slug: open-workday-integration-payroll-interface-api
- collection_type: open
  name: Workday Integration Workday Payroll Interface API
  slug: open-workday-integration-payroll-interface
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Payroll UK API
  slug: open-workday-integration-payroll-uk-api
- collection_type: open
  name: Workday Integration Workday Payroll API
  slug: open-workday-integration-payroll
- collection_type: open
  name: Workday Integration Workday Performance Management API
  slug: open-workday-integration-performance-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Positions API
  slug: open-workday-integration-positions-api
- collection_type: open
  name: Workday Integration Workday Prism Analytics API
  slug: open-workday-integration-prism-analytics
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Professional Services API
  slug: open-workday-integration-professional-services-api
- collection_type: open
  name: Workday Integration Workday Professional Services Automation API
  slug: open-workday-integration-professional-services-automation
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Prospects API
  slug: open-workday-integration-prospects-api
- collection_type: open
  name: Workday Integration Workday Recruiting API
  slug: open-workday-integration-recruiting
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Reference Data API
  slug: open-workday-integration-reference-data-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Requests API
  slug: open-workday-integration-requests-api
- collection_type: open
  name: Workday Integration Workday Requests API
  slug: open-workday-integration-requests
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Resource Management API
  slug: open-workday-integration-resource-management-api
- collection_type: open
  name: Workday Integration Workday Resource Management API
  slug: open-workday-integration-resource-management
- collection_type: open
  name: Workday Integration Workday Revenue Management API
  slug: open-workday-integration-revenue-management
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Revenue Schedules API
  slug: open-workday-integration-revenue-schedules-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Scheduling API
  slug: open-workday-integration-scheduling-api
- collection_type: open
  name: Workday Integration Workday Scheduling API
  slug: open-workday-integration-scheduling
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Scorecards API
  slug: open-workday-integration-scorecards-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Settlement Services API
  slug: open-workday-integration-settlement-services-api
- collection_type: open
  name: Workday Integration Workday Settlement Services API
  slug: open-workday-integration-settlement-services
- collection_type: open
  name: Workday Integration Workday Staffing API
  slug: open-workday-integration-staffing
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Student Core API
  slug: open-workday-integration-student-core-api
- collection_type: open
  name: Workday Integration Workday Student Core API
  slug: open-workday-integration-student-core
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Student Finance API
  slug: open-workday-integration-student-finance-api
- collection_type: open
  name: Workday Integration Workday Student Finance API
  slug: open-workday-integration-student-finance
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Student Records API
  slug: open-workday-integration-student-records-api
- collection_type: open
  name: Workday Integration Workday Student Records API
  slug: open-workday-integration-student-records
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Student Recruiting API
  slug: open-workday-integration-student-recruiting-api
- collection_type: open
  name: Workday Integration Workday Student Recruiting API
  slug: open-workday-integration-student-recruiting
- collection_type: open
  name: Workday Integration Workday Student Transfer Credit API
  slug: open-workday-integration-student-transfer-credit
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Suppliers API
  slug: open-workday-integration-suppliers-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Tables API
  slug: open-workday-integration-tables-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Talent Pools API
  slug: open-workday-integration-talent-pools-api
- collection_type: open
  name: Workday Integration Workday Talent API
  slug: open-workday-integration-talent
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Tax Rates API
  slug: open-workday-integration-tax-rates-api
- collection_type: open
  name: Workday Integration Workday Tenant Data Translation API
  slug: open-workday-integration-tenant-data-translation
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Time Blocks API
  slug: open-workday-integration-time-blocks-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Time Off API
  slug: open-workday-integration-time-off-api
- collection_type: open
  name: Workday Integration Workday Time Tracking API
  slug: open-workday-integration-time-tracking
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Transfer Credit API
  slug: open-workday-integration-transfer-credit-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Validations API
  slug: open-workday-integration-validations-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Workers API
  slug: open-workday-integration-workers-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Workforce Planning API
  slug: open-workday-integration-workforce-planning-api
- collection_type: open
  name: Workday Integration Workday Workforce Planning API
  slug: open-workday-integration-workforce-planning
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types Worktags API
  slug: open-workday-integration-worktags-api
- collection_type: open
  name: Workday Integration Workday Absence Management Absence Types WQL API
  slug: open-workday-integration-wql-api
common:
- group: build
  href: https://artifacts.apis.io/workday-integration/packages/workday-integration-packages.yml
  title: ''
  type: Packages
  url: packages/workday-integration-packages.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/rules/workday-integration-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-integration-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/rules/workday-integration-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-integration-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/workday-integration/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/data-model/workday-integration-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workday-integration-data-model.yml
- group: operate
  href: https://artifacts.apis.io/workday-integration/changelog/workday-integration-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workday-integration-changelog.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/conventions/workday-integration-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workday-integration-conventions.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/errors/workday-integration-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workday-integration-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/conformance/workday-integration-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workday-integration-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workday-integration/llms/workday-integration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workday-integration-llms.txt
- group: auth
  href: https://artifacts.apis.io/workday-integration/well-known/workday-integration-explore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workday-integration-explore-security.txt
- group: agent
  href: https://artifacts.apis.io/workday-integration/well-known/workday-integration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workday-integration-well-known.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/hosts/workday-integration-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workday-integration-hosts.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/vendors/workday-integration-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workday-integration-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/workday-integration/plans/workday-integration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-integration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/workday-integration/rate-limits/workday-integration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workday-integration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workday-integration/finops/workday-integration-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-integration-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/capabilities/workday-integration-capability-edges.yml
  title: Workday Integration Business Capability Map
  type: CapabilityMap
  url: capabilities/workday-integration-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-integration/overview
- group: agent
  href: https://artifacts.apis.io/workday-integration/agentic-access/workday-integration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-integration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-integration/security/workday-integration-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-integration-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-integration/security/workday-integration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-integration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-integration/authentication/workday-integration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-integration-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-integration/scopes/workday-integration-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-integration-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com
- group: start
  title: ''
  type: Portal
  url: https://developer.workday.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://doc.workday.com/
- group: docs
  title: ''
  type: Reference
  url: https://community.workday.com/sites/default/files/file-hosting/productionapi/index.html
- group: company
  title: ''
  type: Blog
  url: https://workday.github.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://community.workday.com/trust/status
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/services/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal/site-terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workday
- group: operate
  title: ''
  type: Community
  url: https://www.workday.com/en-us/services/community.html
- group: company
  title: ''
  type: Website
  url: https://www.workday.com
- group: start
  title: ''
  type: Login
  url: https://community.workday.com/user/login
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Workday/prism-python
- group: design
  href: https://artifacts.apis.io/workday-integration/json-ld/workday-integration-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-integration-context.jsonld
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-worker-schema.json
  title: ''
  type: JSON Schema (Worker)
  url: json-schema/workday-integration-worker-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-organization-schema.json
  title: ''
  type: JSON Schema (Organization)
  url: json-schema/workday-integration-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-position-schema.json
  title: ''
  type: JSON Schema (Position)
  url: json-schema/workday-integration-position-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-job-profile-schema.json
  title: ''
  type: JSON Schema (Job Profile)
  url: json-schema/workday-integration-job-profile-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-compensation-schema.json
  title: ''
  type: JSON Schema (Compensation)
  url: json-schema/workday-integration-compensation-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-absence-schema.json
  title: ''
  type: JSON Schema (Absence)
  url: json-schema/workday-integration-absence-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-payroll-schema.json
  title: ''
  type: JSON Schema (Payroll)
  url: json-schema/workday-integration-payroll-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-recruiting-schema.json
  title: ''
  type: JSON Schema (Recruiting)
  url: json-schema/workday-integration-recruiting-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-time-block-schema.json
  title: ''
  type: JSON Schema (Time Block)
  url: json-schema/workday-integration-time-block-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-benefit-plan-schema.json
  title: ''
  type: JSON Schema (Benefit Plan)
  url: json-schema/workday-integration-benefit-plan-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-integration-event-schema.json
  title: ''
  type: JSON Schema (Integration Event)
  url: json-schema/workday-integration-integration-event-schema.json
- group: docs
  href: https://artifacts.apis.io/workday-integration/json-schema/workday-integration-student-schema.json
  title: ''
  type: JSON Schema (Student)
  url: json-schema/workday-integration-student-schema.json
- group: design
  href: https://artifacts.apis.io/workday-integration/rules/workday-integration-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-integration-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-integration/json-structure/workday-integration-worker-structure.json
  title: ''
  type: JSON Structure (Worker)
  url: json-structure/workday-integration-worker-structure.json
- group: design
  href: https://artifacts.apis.io/workday-integration/json-structure/workday-integration-payroll-result-structure.json
  title: ''
  type: JSON Structure (Payroll Result)
  url: json-structure/workday-integration-payroll-result-structure.json
- group: design
  href: https://artifacts.apis.io/workday-integration/vocabulary/workday-integration-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-integration-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/workday-integration/examples/workday-integration-list-workers-example.json
  title: ''
  type: Example (List Workers)
  url: examples/workday-integration-list-workers-example.json
- group: build
  href: https://artifacts.apis.io/workday-integration/examples/workday-integration-list-job-requisitions-example.json
  title: ''
  type: Example (List Job Requisitions)
  url: examples/workday-integration-list-job-requisitions-example.json
- group: build
  href: https://artifacts.apis.io/workday-integration/examples/workday-integration-list-payroll-results-example.json
  title: ''
  type: Example (List Payroll Results)
  url: examples/workday-integration-list-payroll-results-example.json
- group: commercial
  href: https://artifacts.apis.io/workday-integration/terms/workday-integration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workday-integration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/privacy/workday-integration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-integration-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/compliance/workday-integration-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-integration-compliance.yml
- group: other
  href: https://artifacts.apis.io/workday-integration/eligibility/workday-integration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workday-integration-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workday-integration/ai-preferences/workday-integration-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workday-integration-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workday-integration/data-license/workday-integration-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workday-integration-data-license.yml
created: '2024-01-01'
description: Collection of Workday Integration APIs that enable enterprises to automate and streamline processes across human capital management, financial management, payroll, recruiting, and many other core business functions. These APIs provide programmatic access to Workday's cloud services, supporting integration, data exchange, and custom application development for large organizations.
examples:
- key_count: 3
  name: Workday Integration List Job Requisitions Example
  slug: workday-integration-list-job-requisitions-example
- key_count: 3
  name: Workday Integration List Payroll Results Example
  slug: workday-integration-list-payroll-results-example
- key_count: 3
  name: Workday Integration List Workers Example
  slug: workday-integration-list-workers-example
finops:
- has_sources: true
  method: generated
  name: Workday Integration Finops
  primary_unit: ''
  service_category: Integration / iPaaS
  slug: workday-integration-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-integration.png
json_schemas:
- name: AbsenceBalance
  property_count: 7
  slug: workday-integration-absence-balance
- name: Absence
  property_count: 11
  slug: workday-integration-absence
- name: AbsenceTypesResponse
  property_count: 2
  slug: workday-integration-absence-types-response
- name: AbsenceBalance
  property_count: 7
  slug: workday-integration-absencebalance
- name: AbsenceTypesResponse
  property_count: 2
  slug: workday-integration-absencetypesresponse
- name: ActivitiesResponse
  property_count: 2
  slug: workday-integration-activities-response
- name: ActivitiesResponse
  property_count: 2
  slug: workday-integration-activitiesresponse
- name: AssignmentsResponse
  property_count: 2
  slug: workday-integration-assignments-response
- name: AssignmentsResponse
  property_count: 2
  slug: workday-integration-assignmentsresponse
- name: AttachmentsResponse
  property_count: 2
  slug: workday-integration-attachments-response
- name: AttachmentsResponse
  property_count: 2
  slug: workday-integration-attachmentsresponse
- name: AuditLogsResponse
  property_count: 2
  slug: workday-integration-audit-logs-response
- name: AuditLogsResponse
  property_count: 2
  slug: workday-integration-auditlogsresponse
- name: AwardsResponse
  property_count: 2
  slug: workday-integration-awards-response
- name: AwardsResponse
  property_count: 2
  slug: workday-integration-awardsresponse
- name: BenefitElectionsResponse
  property_count: 2
  slug: workday-integration-benefit-elections-response
- name: Benefit Plan
  property_count: 9
  slug: workday-integration-benefit-plan
- name: BenefitPlansResponse
  property_count: 2
  slug: workday-integration-benefit-plans-response
- name: BenefitElectionsResponse
  property_count: 2
  slug: workday-integration-benefitelectionsresponse
- name: BenefitPlansResponse
  property_count: 2
  slug: workday-integration-benefitplansresponse
- name: BusinessTitleChangeRequest
  property_count: 2
  slug: workday-integration-business-title-change-request
- name: BusinessTitleChange
  property_count: 4
  slug: workday-integration-business-title-change
- name: BusinessTitleChange
  property_count: 4
  slug: workday-integration-businesstitlechange
- name: BusinessTitleChangeRequest
  property_count: 2
  slug: workday-integration-businesstitlechangerequest
- name: BusinessTitleChangesResponse
  property_count: 2
  slug: workday-integration-businesstitlechangesresponse
- name: CollectionResponse
  property_count: 2
  slug: workday-integration-collection-response
- name: CollectionResponse
  property_count: 2
  slug: workday-integration-collectionresponse
- name: Compensation
  property_count: 12
  slug: workday-integration-compensation
- name: CompletionsResponse
  property_count: 2
  slug: workday-integration-completions-response
- name: CompletionsResponse
  property_count: 2
  slug: workday-integration-completionsresponse
- name: Course
  property_count: 7
  slug: workday-integration-course
- name: CoursesResponse
  property_count: 2
  slug: workday-integration-courses-response
- name: CoursesResponse
  property_count: 2
  slug: workday-integration-coursesresponse
- name: CurrenciesResponse
  property_count: 2
  slug: workday-integration-currencies-response
- name: CurrenciesResponse
  property_count: 2
  slug: workday-integration-currenciesresponse
- name: Customer
  property_count: 7
  slug: workday-integration-customer
- name: CustomersResponse
  property_count: 2
  slug: workday-integration-customers-response
- name: CustomersResponse
  property_count: 2
  slug: workday-integration-customersresponse
- name: DataChangeTaskRequest
  property_count: 3
  slug: workday-integration-data-change-task-request
- name: DataChangeTask
  property_count: 6
  slug: workday-integration-data-change-task
- name: DataChangeTasksResponse
  property_count: 2
  slug: workday-integration-data-change-tasks-response
- name: DataChangeTask
  property_count: 6
  slug: workday-integration-datachangetask
- name: DataChangeTaskRequest
  property_count: 3
  slug: workday-integration-datachangetaskrequest
- name: DataChangeTasksResponse
  property_count: 2
  slug: workday-integration-datachangetasksresponse
- name: DependentsResponse
  property_count: 2
  slug: workday-integration-dependents-response
- name: DependentsResponse
  property_count: 2
  slug: workday-integration-dependentsresponse
- name: EducationsResponse
  property_count: 2
  slug: workday-integration-educations-response
- name: EducationsResponse
  property_count: 2
  slug: workday-integration-educationsresponse
- name: ErrorResponse
  property_count: 2
  slug: workday-integration-errorresponse
- name: ExperienceRequest
  property_count: 5
  slug: workday-integration-experience-request
- name: Experience
  property_count: 6
  slug: workday-integration-experience
- name: ExperienceRequest
  property_count: 5
  slug: workday-integration-experiencerequest
- name: ExperiencesResponse
  property_count: 2
  slug: workday-integration-experiences-response
- name: ExperiencesResponse
  property_count: 2
  slug: workday-integration-experiencesresponse
- name: FeedbackBadge
  property_count: 5
  slug: workday-integration-feedback-badge
- name: FeedbackBadgesResponse
  property_count: 2
  slug: workday-integration-feedback-badges-response
- name: FeedbackResponse
  property_count: 2
  slug: workday-integration-feedback-response
- name: FeedbackBadge
  property_count: 5
  slug: workday-integration-feedbackbadge
- name: FeedbackBadgesResponse
  property_count: 2
  slug: workday-integration-feedbackbadgesresponse
- name: FeedbackResponse
  property_count: 2
  slug: workday-integration-feedbackresponse
- name: FileContainerRequest
  property_count: 1
  slug: workday-integration-file-container-request
- name: FileContainer
  property_count: 3
  slug: workday-integration-file-container
- name: FileContainer
  property_count: 3
  slug: workday-integration-filecontainer
- name: FileContainerRequest
  property_count: 1
  slug: workday-integration-filecontainerrequest
- name: GoalsResponse
  property_count: 2
  slug: workday-integration-goals-response
- name: GoalsResponse
  property_count: 2
  slug: workday-integration-goalsresponse
- name: HistoryResponse
  property_count: 2
  slug: workday-integration-history-response
- name: HistoryResponse
  property_count: 2
  slug: workday-integration-historyresponse
- name: Integration Event
  property_count: 9
  slug: workday-integration-integration-event
- name: IntegrationEventsResponse
  property_count: 2
  slug: workday-integration-integration-events-response
- name: IntegrationLaunchRequest
  property_count: 1
  slug: workday-integration-integration-launch-request
- name: IntegrationSystem
  property_count: 6
  slug: workday-integration-integration-system
- name: IntegrationSystemsResponse
  property_count: 2
  slug: workday-integration-integration-systems-response
- name: IntegrationEvent
  property_count: 8
  slug: workday-integration-integrationevent
- name: IntegrationEventsResponse
  property_count: 2
  slug: workday-integration-integrationeventsresponse
- name: IntegrationLaunchRequest
  property_count: 1
  slug: workday-integration-integrationlaunchrequest
- name: IntegrationSystem
  property_count: 6
  slug: workday-integration-integrationsystem
- name: IntegrationSystemsResponse
  property_count: 2
  slug: workday-integration-integrationsystemsresponse
- name: InterviewsResponse
  property_count: 2
  slug: workday-integration-interviews-response
- name: InterviewsResponse
  property_count: 2
  slug: workday-integration-interviewsresponse
- name: JobChangeReasonsResponse
  property_count: 2
  slug: workday-integration-job-change-reasons-response
- name: JobChangeRequest
  property_count: 3
  slug: workday-integration-job-change-request
- name: JobPosting
  property_count: 8
  slug: workday-integration-job-posting
- name: JobPostingsResponse
  property_count: 2
  slug: workday-integration-job-postings-response
- name: Job Profile
  property_count: 10
  slug: workday-integration-job-profile
- name: JobProfilesResponse
  property_count: 2
  slug: workday-integration-job-profiles-response
- name: JobChange
  property_count: 3
  slug: workday-integration-jobchange
- name: JobChangeReasonsResponse
  property_count: 2
  slug: workday-integration-jobchangereasonsresponse
- name: JobChangeRequest
  property_count: 3
  slug: workday-integration-jobchangerequest
- name: JobPosting
  property_count: 8
  slug: workday-integration-jobposting
- name: JobPostingsResponse
  property_count: 2
  slug: workday-integration-jobpostingsresponse
- name: JobProfile
  property_count: 6
  slug: workday-integration-jobprofile
- name: JobProfilesResponse
  property_count: 2
  slug: workday-integration-jobprofilesresponse
- name: LeaveOfAbsence
  property_count: 8
  slug: workday-integration-leave-of-absence
- name: LeaveOfAbsence
  property_count: 8
  slug: workday-integration-leaveofabsence
- name: LeavesOfAbsenceResponse
  property_count: 2
  slug: workday-integration-leaves-of-absence-response
- name: LeavesOfAbsenceResponse
  property_count: 2
  slug: workday-integration-leavesofabsenceresponse
- name: MentorshipEditRequest
  property_count: 2
  slug: workday-integration-mentorship-edit-request
- name: MentorshipForWorkerRequest
  property_count: 3
  slug: workday-integration-mentorship-for-worker-request
- name: MentorshipRequest
  property_count: 2
  slug: workday-integration-mentorship-request
- name: Mentorship
  property_count: 7
  slug: workday-integration-mentorship
- name: MentorshipEditRequest
  property_count: 2
  slug: workday-integration-mentorshipeditrequest
- name: MentorshipForWorkerRequest
  property_count: 3
  slug: workday-integration-mentorshipforworkerrequest
- name: MentorshipRequest
  property_count: 2
  slug: workday-integration-mentorshiprequest
- name: MentorshipsResponse
  property_count: 2
  slug: workday-integration-mentorships-response
- name: MentorshipsResponse
  property_count: 2
  slug: workday-integration-mentorshipsresponse
- name: OneTimePaymentRequest
  property_count: 5
  slug: workday-integration-one-time-payment-request
- name: OneTimePayment
  property_count: 7
  slug: workday-integration-one-time-payment
- name: OneTimePayment
  property_count: 7
  slug: workday-integration-onetimepayment
- name: OneTimePaymentRequest
  property_count: 5
  slug: workday-integration-onetimepaymentrequest
- name: Organization
  property_count: 9
  slug: workday-integration-organization
- name: OrganizationTypesResponse
  property_count: 2
  slug: workday-integration-organization-types-response
- name: OrganizationsResponse
  property_count: 2
  slug: workday-integration-organizations-response
- name: OrganizationsResponse
  property_count: 2
  slug: workday-integration-organizationsresponse
- name: OrganizationTypesResponse
  property_count: 2
  slug: workday-integration-organizationtypesresponse
- name: PayGroupDetail
  property_count: 7
  slug: workday-integration-pay-group-detail
- name: PayGroupDetailsResponse
  property_count: 2
  slug: workday-integration-pay-group-details-response
- name: PayGroup
  property_count: 5
  slug: workday-integration-pay-group
- name: PayGroupsResponse
  property_count: 2
  slug: workday-integration-pay-groups-response
- name: PaySlipsResponse
  property_count: 2
  slug: workday-integration-pay-slips-response
- name: PayGroup
  property_count: 5
  slug: workday-integration-paygroup
- name: PayGroupDetail
  property_count: 7
  slug: workday-integration-paygroupdetail
- name: PayGroupDetailsResponse
  property_count: 2
  slug: workday-integration-paygroupdetailsresponse
- name: PayGroupsResponse
  property_count: 2
  slug: workday-integration-paygroupsresponse
- name: PayrollInput
  property_count: 7
  slug: workday-integration-payroll-input
- name: Payroll Input
  property_count: 11
  slug: workday-integration-payroll
- name: PayrollInput
  property_count: 7
  slug: workday-integration-payrollinput
- name: PayrollInputRequest
  property_count: 5
  slug: workday-integration-payrollinputrequest
- name: PayrollInputsResponse
  property_count: 2
  slug: workday-integration-payrollinputsresponse
- name: PaySlipsResponse
  property_count: 2
  slug: workday-integration-payslipsresponse
- name: PerformanceReviewsResponse
  property_count: 2
  slug: workday-integration-performance-reviews-response
- name: PerformanceReviewsResponse
  property_count: 2
  slug: workday-integration-performancereviewsresponse
- name: Position
  property_count: 12
  slug: workday-integration-position
- name: PositionsResponse
  property_count: 2
  slug: workday-integration-positions-response
- name: PositionsResponse
  property_count: 2
  slug: workday-integration-positionsresponse
- name: Job Posting
  property_count: 12
  slug: workday-integration-recruiting
- name: ReferenceValuesResponse
  property_count: 2
  slug: workday-integration-reference-values-response
- name: ReferenceValuesResponse
  property_count: 2
  slug: workday-integration-referencevaluesresponse
- name: ResourceInstance
  property_count: 3
  slug: workday-integration-resource-instance
- name: ResourceInstance
  property_count: 3
  slug: workday-integration-resourceinstance
- name: ResourceReference
  property_count: 3
  slug: workday-integration-resourcereference
- name: ReviewEvent
  property_count: 5
  slug: workday-integration-review-event
- name: ReviewEventsResponse
  property_count: 2
  slug: workday-integration-review-events-response
- name: ReviewEvent
  property_count: 5
  slug: workday-integration-reviewevent
- name: ReviewEventsResponse
  property_count: 2
  slug: workday-integration-revieweventsresponse
- name: ScorecardRequest
  property_count: 2
  slug: workday-integration-scorecard-request
- name: ScorecardResultRequest
  property_count: 3
  slug: workday-integration-scorecard-result-request
- name: ScorecardResult
  property_count: 6
  slug: workday-integration-scorecard-result
- name: ScorecardResultsResponse
  property_count: 2
  slug: workday-integration-scorecard-results-response
- name: Scorecard
  property_count: 5
  slug: workday-integration-scorecard
- name: ScorecardRequest
  property_count: 2
  slug: workday-integration-scorecardrequest
- name: ScorecardResult
  property_count: 6
  slug: workday-integration-scorecardresult
- name: ScorecardResultRequest
  property_count: 3
  slug: workday-integration-scorecardresultrequest
- name: ScorecardResultsResponse
  property_count: 2
  slug: workday-integration-scorecardresultsresponse
- name: ScorecardsResponse
  property_count: 2
  slug: workday-integration-scorecards-response
- name: ScorecardsResponse
  property_count: 2
  slug: workday-integration-scorecardsresponse
- name: SkillsResponse
  property_count: 2
  slug: workday-integration-skills-response
- name: SkillsResponse
  property_count: 2
  slug: workday-integration-skillsresponse
- name: Student
  property_count: 10
  slug: workday-integration-student
- name: SUIRateRequest
  property_count: 4
  slug: workday-integration-suirate-request
- name: SUIRate
  property_count: 6
  slug: workday-integration-suirate
- name: SUIRateRequest
  property_count: 4
  slug: workday-integration-suiraterequest
- name: SUIRatesResponse
  property_count: 2
  slug: workday-integration-suirates-response
- name: SUIRatesResponse
  property_count: 2
  slug: workday-integration-suiratesresponse
- name: SupervisoryOrganization
  property_count: 6
  slug: workday-integration-supervisory-organization
- name: SupervisoryOrganizationsResponse
  property_count: 2
  slug: workday-integration-supervisory-organizations-response
- name: SupervisoryOrganization
  property_count: 6
  slug: workday-integration-supervisoryorganization
- name: SupervisoryOrganizationsResponse
  property_count: 2
  slug: workday-integration-supervisoryorganizationsresponse
- name: Supplier
  property_count: 7
  slug: workday-integration-supplier
- name: SuppliersResponse
  property_count: 2
  slug: workday-integration-suppliers-response
- name: SuppliersResponse
  property_count: 2
  slug: workday-integration-suppliersresponse
- name: TableRequest
  property_count: 3
  slug: workday-integration-table-request
- name: Table
  property_count: 5
  slug: workday-integration-table
- name: TableRequest
  property_count: 3
  slug: workday-integration-tablerequest
- name: TablesResponse
  property_count: 2
  slug: workday-integration-tables-response
- name: TablesResponse
  property_count: 2
  slug: workday-integration-tablesresponse
- name: TalentPoolsResponse
  property_count: 2
  slug: workday-integration-talent-pools-response
- name: TalentPoolsResponse
  property_count: 2
  slug: workday-integration-talentpoolsresponse
- name: Time Block
  property_count: 10
  slug: workday-integration-time-block
- name: TimeBlocksResponse
  property_count: 2
  slug: workday-integration-time-blocks-response
- name: TimeClockEventRequest
  property_count: 4
  slug: workday-integration-time-clock-event-request
- name: TimeClockEvent
  property_count: 6
  slug: workday-integration-time-clock-event
- name: TimeOffEntry
  property_count: 8
  slug: workday-integration-time-off-entry
- name: TimeOffRequest
  property_count: 2
  slug: workday-integration-time-off-request
- name: TimeReviewEventRequest
  property_count: 2
  slug: workday-integration-time-review-event-request
- name: TimeReviewEvent
  property_count: 6
  slug: workday-integration-time-review-event
- name: TimeValidationsResponse
  property_count: 2
  slug: workday-integration-time-validations-response
- name: TimeBlock
  property_count: 8
  slug: workday-integration-timeblock
- name: TimeBlocksResponse
  property_count: 2
  slug: workday-integration-timeblocksresponse
- name: TimeClockEvent
  property_count: 6
  slug: workday-integration-timeclockevent
- name: TimeClockEventRequest
  property_count: 4
  slug: workday-integration-timeclockeventrequest
- name: TimeOffEntry
  property_count: 8
  slug: workday-integration-timeoffentry
- name: TimeOffRequest
  property_count: 2
  slug: workday-integration-timeoffrequest
- name: TimeReviewEvent
  property_count: 6
  slug: workday-integration-timereviewevent
- name: TimeReviewEventRequest
  property_count: 2
  slug: workday-integration-timerevieweventrequest
- name: TimeValidationsResponse
  property_count: 2
  slug: workday-integration-timevalidationsresponse
- name: ValidDatesResponse
  property_count: 2
  slug: workday-integration-valid-dates-response
- name: ValidDatesResponse
  property_count: 2
  slug: workday-integration-validdatesresponse
- name: Worker
  property_count: 16
  slug: workday-integration-worker
- name: WorkersResponse
  property_count: 2
  slug: workday-integration-workers-response
- name: WorkersResponse
  property_count: 2
  slug: workday-integration-workersresponse
- name: WorkerSummary
  property_count: 3
  slug: workday-integration-workersummary
- name: WorktagValidationRequest
  property_count: 1
  slug: workday-integration-worktag-validation-request
- name: WorktagValidationResponse
  property_count: 2
  slug: workday-integration-worktag-validation-response
- name: WorktagValidationRequest
  property_count: 1
  slug: workday-integration-worktagvalidationrequest
- name: WorktagValidationResponse
  property_count: 2
  slug: workday-integration-worktagvalidationresponse
- name: WQLRequest
  property_count: 1
  slug: workday-integration-wqlrequest
- name: WQLResponse
  property_count: 2
  slug: workday-integration-wqlresponse
json_structures:
- name: Workday Integration Payroll Result Structure
  property_count: 0
  slug: workday-integration-payroll-result-structure
- name: Workday Integration Structure
  property_count: 0
  slug: workday-integration-structure
- name: Workday Integration Worker Structure
  property_count: 0
  slug: workday-integration-worker-structure
jsonld:
- class_count: 0
  name: Workday Integration Context
  property_count: 14
  slug: workday-integration-context
layout: provider
modified: '2026-09-16'
name: Workday Integration
nav: Providers
network: true
overview: 'Workday Integration publishes 54 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Absence Types API, ACA Compliance API, Academic Advising API, and 82 more. Tagged areas include Enterprise, ERP, Finance, HCM, and Integration.


  The Workday Integration catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Integration''s developer surface includes changelog, authentication, developer portal, documentation, engineering blog, support, and 58 more developer resources.'
plans:
- name: Workday Integration Plans Pricing
  plan_count: 1
  slug: workday-integration-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Workday Integration Rate Limits
  slug: workday-integration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Workday Integration — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: workday-integration-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Workday Integration API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 7
  slug: workday-integration-rules
scopes:
- name: Workday Integration Scopes
  scope_count: 67
  slug: workday-integration-scopes
  summary_line: 67 scopes · authorizationCode
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.47
      facet: regulatory
      mean: 18.8
      score: 48.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.56
  coverage:
    artifact_dirs: 47
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 45.5
    contract_quality: 73.8
    developer_ergonomics: 42.4
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 84
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 48.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-integration/workday-integration-2026-06-20T201602.png
security:
- kind: authentication
  name: Workday Integration Authentication
  slug: workday-integration-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Workday Integration Domain Security
  slug: workday-integration-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Integration Trust Center
  slug: workday-integration-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: workday-integration-file-containers-upload
  slug: workday-integration-file-containers-upload
  url: https://artifacts.apis.io/workday-integration/skills/workday-integration-file-containers-upload.md
- name: workday-integration-get-prospect-full-profile
  slug: workday-integration-get-prospect-full-profile
  url: https://artifacts.apis.io/workday-integration/skills/workday-integration-get-prospect-full-profile.md
- name: workday-integration-launch-integration-system
  slug: workday-integration-launch-integration-system
  url: https://artifacts.apis.io/workday-integration/skills/workday-integration-launch-integration-system.md
- name: workday-integration-tables-crud
  slug: workday-integration-tables-crud
  url: https://artifacts.apis.io/workday-integration/skills/workday-integration-tables-crud.md
slug: workday-integration
tags:
- Enterprise
- ERP
- Finance
- HCM
- Integration
- Payroll
website: https://www.workday.com
---
