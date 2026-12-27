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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 163
  human_in_the_loop: 1
  name: Greenhouse Agentic Access
  operation_count: 301
  slug: greenhouse-agentic-access
  summary_line: 301 operations · 163 acting · 1 human-in-the-loop
api_count: 7
apis:
- description: The Assessment Partner API enables assessment platforms (code testing, video interviewing, personality testing) to seamlessly integrate with the Greenhouse interview workflow.
  name: Greenhouse Assessment API
  slug: assessment
- description: The Audit Log API offers a record of important events, providing insight into who accessed or edited information in Greenhouse.
  name: Greenhouse Audit Log API
  slug: audit-log
- description: Recruiting Webhooks deliver event notifications for Greenhouse Recruiting activities such as candidate updates, application stage changes, and offers.
  name: Greenhouse Recruiting Webhooks
  slug: recruiting-webhooks
- description: Onboarding Webhooks deliver event notifications for Greenhouse Onboarding activities such as new hires and employee updates.
  name: Greenhouse Onboarding Webhooks
  slug: onboarding-webhooks
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Applications API from Greenhouse — 5 operation(s) for applications.
  name: Greenhouse Applications API
  phrasing_intents:
  - id: getApplications
    intent: List applications
    question: Which applications are sitting in a particular job?
  - id: getApplicationsById
    intent: Get an application
    question: What stage is a specific application in?
  - id: patchApplicationsById
    intent: Update an application
    question: Can I change the recruiter on an application?
  - id: deleteApplication
    intent: Delete an application
    question: Can I delete an application I added by mistake?
  - id: postApplicationsByIdAdvance
    intent: Advance an application to the next stage
    question: How do I move an application to the next stage?
  - id: postApplicationsByIdHire
    intent: Hire an applicant
    question: Can I hire a candidate straight from their application record?
  - id: postApplicationsByIdReject
    intent: Reject an application
    question: How do I reject a candidate's application?
  - id: updateApplicationRejection
    intent: Update a rejection
    question: Can I change the rejection reason on an application I already rejected?
  phrasing_ops: 24
  slug: greenhouse-applications-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Candidates API from Greenhouse — 2 operation(s) for candidates.
  name: Greenhouse Candidates API
  phrasing_intents:
  - id: getCandidates
    intent: List candidates (legacy)
    question: How do I list all the candidates in my Greenhouse account with the legacy endpoint?
  - id: postCandidates
    intent: Create a candidate (legacy)
    question: How do I create a new candidate record with the legacy endpoint?
  - id: deleteCandidates
    intent: Delete candidates in bulk (legacy)
    question: How do I delete several candidate records at once with the legacy endpoint?
  - id: getCandidatesById
    intent: Retrieve a candidate (legacy)
    question: How do I look up one candidate's details with the legacy endpoint?
  - id: patchCandidatesById
    intent: Update a candidate (legacy)
    question: How do I update a candidate's name or email with the legacy endpoint?
  - id: deleteCandidatesById
    intent: Delete a candidate (legacy)
    question: How do I delete one candidate record with the legacy endpoint?
  - id: patchV3CandidatesByIdAnonymize
    intent: Anonymize a candidate
    question: How do I anonymize a candidate's personal data?
  - id: postV3Candidates
    intent: Create a candidate (v3)
    question: How do I create a candidate record with the v3 endpoint?
  phrasing_ops: 22
  slug: greenhouse-candidates-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Departments API from Greenhouse — 2 operation(s) for departments.
  name: Greenhouse Departments API
  phrasing_intents:
  - id: getDepartments
    intent: List recruiting departments
    question: Which departments do we have in recruiting?
  - id: createDepartment
    intent: Create a department (legacy)
    question: How do I create a department with the legacy endpoint?
  - id: postV3Departments
    intent: Create a department via v3
    question: How do I create a department with the v3 API?
  - id: getV3Departments
    intent: List departments via v3
    question: How do I list departments with the v3 API?
  - id: patchV3DepartmentsById
    intent: Update a department via v3
    question: How do I rename a department with the v3 API?
  - id: getDepartmentsByDepartmentId
    intent: Retrieve a department (legacy)
    question: How do I look up a department with the legacy endpoint?
  - id: getDepartment
    intent: Retrieve one recruiting department
    question: How do I look up one recruiting department?
  - id: updateDepartment
    intent: Update a department (legacy)
    question: How do I rename a department with the legacy endpoint?
  phrasing_ops: 8
  slug: greenhouse-departments-api
- baseURL: https://boards-api.greenhouse.io/v1/boards/{board_token}
  baseurl_source: declared
  conformant_ops: 0
  description: The Education API from Greenhouse — 3 operation(s) for education.
  name: Greenhouse Education API
  phrasing_intents:
  - id: getEducationDegrees
    intent: List academic degrees
    question: What degree names can I show on my careers page?
  - id: getEducationDisciplines
    intent: List academic disciplines
    question: What majors or disciplines can I list on my careers page?
  - id: getEducationSchools
    intent: List universities and colleges
    question: Which schools can I list on my careers page?
  phrasing_ops: 3
  slug: greenhouse-education-api
- baseURL: https://boards-api.greenhouse.io/v1/boards/{board_token}
  baseurl_source: declared
  description: The Greenhouse Job Board API API from Greenhouse — 1 operation(s) for greenhouse job board api.
  name: Greenhouse Job Board API
  phrasing_intents:
  - id: getRoot
    intent: Get the job board's organization and content
    question: What organization name and content does the job board show?
  phrasing_ops: 1
  slug: greenhouse-greenhouse-job-board-api-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Jobs API from Greenhouse — 3 operation(s) for jobs.
  name: Greenhouse Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List open jobs
    question: What jobs are currently open?
  - id: createJob
    intent: Create a job from a template
    question: How do I create a new job from a template job?
  - id: getJobsById
    intent: Retrieve a job (legacy endpoint)
    question: How do I fetch one job's details with the legacy endpoint?
  - id: patchJobsById
    intent: Update a job
    question: Can I edit the description of an existing job?
  - id: postV3Jobs
    intent: Create a job (v3)
    question: How do I create a job with the v3 API?
  - id: getV3Jobs
    intent: List jobs (v3)
    question: How do I list jobs with the v3 API?
  - id: patchV3JobsById
    intent: Update a job (v3)
    question: How do I edit a job with the v3 API?
  - id: getJobsByJobId
    intent: Retrieve one job
    question: What are the details of one specific job?
  phrasing_ops: 13
  slug: greenhouse-jobs-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Offices API from Greenhouse — 3 operation(s) for offices.
  name: Greenhouse Offices API
  phrasing_intents:
  - id: getOffices
    intent: List offices (legacy endpoint)
    question: Which offices are set up in our Greenhouse account?
  - id: createOffice
    intent: Create an office (legacy endpoint)
    question: How do I add a new office to our account with the older endpoint?
  - id: getOfficesById
    intent: Retrieve an office (legacy endpoint)
    question: What location and parent does a specific office have on the legacy endpoint?
  - id: updateOffice
    intent: Update an office (legacy endpoint)
    question: How do I change an office's location with the older endpoint?
  - id: postV3Offices
    intent: Create an office (v3 endpoint)
    question: How do I create an office using the v3 endpoint?
  - id: getV3Offices
    intent: List offices (v3 endpoint)
    question: Which offices were created or updated within a date range?
  - id: patchV3OfficesById
    intent: Update an office (v3 endpoint)
    question: How do I rename an office with the v3 endpoint?
  - id: getOfficesByOfficeId
    intent: Get one office
    question: Where is a particular office located?
  phrasing_ops: 8
  slug: greenhouse-offices-api
- baseURL: https://api.greenhouse.io/v1/partner
  baseurl_source: declared
  description: The Prospects API from Greenhouse — 1 operation(s) for prospects.
  name: Greenhouse Prospects API
  phrasing_intents:
  - id: getProspectPools
    intent: List prospect pools
    question: What prospect pools exist for sourcing partners?
  phrasing_ops: 1
  slug: greenhouse-prospects-api
- baseURL: https://boards-api.greenhouse.io/v1/boards/{board_token}
  baseurl_source: declared
  description: The Sections API from Greenhouse — 2 operation(s) for sections.
  name: Greenhouse Sections API
  phrasing_intents:
  - id: getSections
    intent: List sections on the job board
    question: What sections make up the careers page?
  - id: getSectionsBySectionId
    intent: Get one section
    question: How do I fetch a single section by its ID?
  phrasing_ops: 2
  slug: greenhouse-sections-api
- baseURL: https://api.greenhouse.io/v1/partner
  baseurl_source: declared
  description: The Tracking API from Greenhouse — 1 operation(s) for tracking.
  name: Greenhouse Tracking API
  phrasing_intents:
  - id: postTrackingLink
    intent: Generate a tracking link for a job
    question: How do I get a tracking link to send a candidate to a job?
  phrasing_ops: 1
  slug: greenhouse-tracking-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The Users API from Greenhouse — 3 operation(s) for users.
  name: Greenhouse Users API
  phrasing_intents:
  - id: getUsers
    intent: List users (legacy endpoint)
    question: Who are the users in my Greenhouse account?
  - id: createUser
    intent: Create a user (legacy endpoint)
    question: How do I create a user with the legacy /users endpoint?
  - id: getUsersById
    intent: Retrieve a user
    question: What are the details of one user?
  - id: patchUsersById
    intent: Update a user (legacy endpoint)
    question: How do I update a user with the legacy /users endpoint?
  - id: postV3UsersByIdActivate
    intent: Activate a user
    question: How do I reactivate a deactivated user?
  - id: postV3UsersByIdDeactivate
    intent: Deactivate a user
    question: How do I deactivate a user?
  - id: getV3Users
    intent: List users (v3 endpoint)
    question: Who are the users in my account, using the v3 endpoint?
  - id: postV3Users
    intent: Create a user (v3 endpoint)
    question: How do I create a user with the v3 endpoint?
  phrasing_ops: 12
  slug: greenhouse-users-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Graph QL API from Greenhouse — 1 operation(s) for graph ql.
  name: Greenhouse Graph QL API
  phrasing_intents:
  - id: getOnboardingIntrospectionDocs
    intent: Get the onboarding GraphQL schema introspection
    question: Where do I get the onboarding GraphQL schema introspection?
  - id: postGraphql
    intent: Run a GraphQL query or mutation
    question: How do I create a pending hire through the onboarding GraphQL endpoint?
  phrasing_ops: 2
  slug: greenhouse-graph-ql-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Per-candidate timeline of activity events.
  name: Greenhouse Activity Feed API
  phrasing_intents:
  - id: getCandidateActivityFeed
    intent: List a candidate's activity feed
    question: What has happened on a candidate's profile over time?
  phrasing_ops: 1
  slug: greenhouse-activity-feed-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Approval flows for jobs and offers.
  name: Greenhouse Approvals API
  phrasing_intents:
  - id: listUserPendingApprovals
    intent: List a user's pending approvals
    question: Which approval requests are waiting on a particular recruiter?
  - id: createApprovalFlow
    intent: Create an approval flow for a job
    question: How do I set up an approval chain for a new job?
  - id: getApprovalFlow
    intent: Retrieve an approval flow
    question: What approval groups and order does a flow use?
  - id: replaceApprover
    intent: Swap an approver in an approval flow
    question: Can I replace one person in an approval group?
  - id: listJobApprovalFlows
    intent: List approval flows for a job
    question: Which approval flows are set up for a given job?
  - id: replaceJobApprovalFlow
    intent: Replace a job's approval flow
    question: How do I overwrite the approval chain on a job?
  phrasing_ops: 6
  slug: greenhouse-approvals-api
- baseURL: https://auditlog.us.greenhouse.io
  baseurl_source: declared
  description: JWT access token issuance.
  name: Greenhouse Auth API
  phrasing_intents:
  - id: issueAuditAccessToken
    intent: Get a token to read the audit log
    question: How do I get a short-lived JWT to read the audit log?
  phrasing_ops: 1
  slug: greenhouse-auth-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: contract
  description: Org-defined custom fields and their options.
  name: Greenhouse Custom Fields API
  phrasing_intents:
  - id: postV3CustomFields
    intent: Create a custom field (v3)
    question: How do I add a new custom field through the v3 API?
  - id: getV3CustomFields
    intent: List custom fields (v3)
    question: What custom fields exist in the v3 API?
  - id: deleteV3CustomFieldsById
    intent: Delete a custom field (v3)
    question: How do I delete a custom field using the v3 API?
  - id: patchV3CustomFieldsById
    intent: Update a custom field (v3)
    question: How do I rename or deactivate a custom field in v3?
  - id: getV1CustomFields
    intent: List custom fields (v1)
    question: Which custom fields exist in the v1 API?
  - id: listCustomFields
    intent: List custom fields (legacy)
    question: What custom fields does the legacy custom_fields endpoint return?
  - id: createCustomField
    intent: Create a custom field (legacy)
    question: How do I create a custom field with the legacy custom_fields endpoint?
  - id: getCustomField
    intent: Retrieve a custom field (legacy)
    question: How do I look up one custom field by ID with the legacy endpoint?
  phrasing_ops: 14
  slug: greenhouse-custom-fields-api
- baseURL: https://auditlog.us.greenhouse.io
  baseurl_source: declared
  description: Audit log events.
  name: Greenhouse Events API
  phrasing_intents:
  - id: listAuditEvents
    intent: List audit log events
    question: Who changed a candidate's status in the last 24 hours?
  phrasing_ops: 1
  slug: greenhouse-events-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Individual openings under a Job.
  name: Greenhouse Job Openings API
  phrasing_intents:
  - id: listOpenings
    intent: List job openings
    question: Which job openings are currently open?
  - id: createOpening
    intent: Open a new job opening
    question: How do I open a new opening for a role?
  - id: deleteOpenings
    intent: Close several job openings at once
    question: Can I close multiple job openings in one request?
  - id: getOpening
    intent: Retrieve a job opening
    question: What status is a particular job opening in?
  - id: updateOpening
    intent: Close or edit a job opening
    question: How do I close an opening I already created?
  phrasing_ops: 5
  slug: greenhouse-job-openings-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: The interview/pipeline stages a job uses.
  name: Greenhouse Job stages API
  phrasing_intents:
  - id: listJobStages
    intent: List all job stages
    question: What job stages are configured in my Greenhouse instance?
  - id: getJobStage
    intent: Get one job stage
    question: How do I look up a single job stage by ID?
  - id: listJobStagesForJob
    intent: List a job's stages
    question: What stages are set up for a particular job?
  phrasing_ops: 3
  slug: greenhouse-job-stages-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Public-facing job postings and their statuses.
  name: Greenhouse Job Posts API
  phrasing_intents:
  - id: listJobPosts
    intent: List job posts
    question: Which job posts are live and active?
  - id: getJobPost
    intent: Get a job post
    question: What location and content does a specific job post have?
  - id: updateJobPost
    intent: Update a job post
    question: How do I change the title or location of a job post?
  - id: listJobPostCustomLocations
    intent: List custom locations on a job post
    question: Which custom locations are attached to a job post?
  - id: updateJobPostStatus
    intent: Change a job post's status
    question: How do I publish or unpublish a job post?
  - id: listJobJobPosts
    intent: List a job's job posts
    question: Which job posts belong to a particular job?
  - id: getJobJobPost
    intent: Get one job post on a job
    question: What are the details of a specific job post on a job?
  phrasing_ops: 7
  slug: greenhouse-jobposts-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: contract
  description: Offers extended to candidates.
  name: Greenhouse Offers API
  phrasing_intents:
  - id: postV3Offers
    intent: Create an offer (v3)
    question: How do I create an offer for an application using the v3 offers API?
  - id: getV3Offers
    intent: List offers (v3)
    question: How do I list offers made in the v3 offers API?
  - id: patchV3OffersById
    intent: Update an offer (v3)
    question: How do I change the start date of an offer with the v3 offers API?
  - id: listOffers
    intent: List offers (legacy)
    question: How do I list offers with the legacy offers endpoint?
  - id: getOffer
    intent: Retrieve an offer (legacy)
    question: How do I fetch one offer by id with the legacy offers endpoint?
  - id: updateCurrentOffer
    intent: Update the current offer on an application
    question: How do I accept or decline an offer on an application?
  - id: listApplicationOffers
    intent: List offers for an application
    question: What offers have been made to a particular application?
  - id: getCurrentApplicationOffer
    intent: Get the current offer on an application
    question: Which offer is the current one on an application?
  phrasing_ops: 8
  slug: greenhouse-offers-api
- baseURL: https://api.greenhouse.io/v1/partner
  baseurl_source: declared
  description: Read configured prospect pools and their stages.
  name: Greenhouse Prospect Pools API
  phrasing_intents:
  - id: getProspectPool
    intent: Get a prospect pool
    question: How do I look up one prospect pool by ID?
  phrasing_ops: 1
  slug: greenhouse-prospectpools-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Configured rejection reasons.
  name: Greenhouse Rejection Reasons API
  phrasing_intents:
  - id: listRejectionReasons
    intent: List candidate rejection reasons
    question: What rejection reasons can I set on a candidate?
  phrasing_ops: 1
  slug: greenhouse-rejectionreasons-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Scheduled interview events on the calendar.
  name: Greenhouse Scheduled Interviews API
  phrasing_intents:
  - id: listScheduledInterviews
    intent: List scheduled interviews
    question: Which interviews are scheduled for a candidate?
  - id: createScheduledInterview
    intent: Schedule an interview for an application
    question: How do I schedule an interview for a candidate?
  - id: getScheduledInterview
    intent: Retrieve a scheduled interview
    question: What time and location is a scheduled interview?
  - id: updateScheduledInterview
    intent: Update a scheduled interview
    question: Can I reschedule an interview or change its location?
  - id: deleteScheduledInterview
    intent: Delete a scheduled interview
    question: How do I cancel a scheduled interview?
  - id: listApplicationScheduledInterviews
    intent: List interviews scheduled for an application
    question: What interviews are scheduled for a particular application?
  phrasing_ops: 6
  slug: greenhouse-scheduledinterviews-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: contract
  description: Interview scorecards captured by interviewers.
  name: Greenhouse Scorecards API
  phrasing_intents:
  - id: postV3Scorecards
    intent: Submit an interview scorecard
    question: How do I record a candidate's rating after an interview?
  - id: getV3Scorecards
    intent: List scorecards
    question: Which interview scorecards have been submitted for a given application?
  - id: patchV3ScorecardsById
    intent: Update a scorecard
    question: Can I change the rating or notes on a scorecard after it's submitted?
  - id: listScorecards
    intent: List scorecards (legacy endpoint)
    question: What does the older scorecards list return?
  - id: getScorecard
    intent: Retrieve a scorecard
    question: How do I read one scorecard's details?
  - id: listApplicationScorecards
    intent: List scorecards for an application
    question: Which scorecards have been submitted for one application?
  phrasing_ops: 6
  slug: greenhouse-scorecards-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: contract
  description: Candidate-source taxonomy (where the candidate came from).
  name: Greenhouse Sources API
  phrasing_intents:
  - id: getV3Sources
    intent: List sources (v3)
    question: Which sources have been created or updated within a date range?
  - id: listSources
    intent: List sources (legacy)
    question: What sources exist in the legacy sources endpoint?
  phrasing_ops: 2
  slug: greenhouse-sources-api
- baseURL: https://harvest.greenhouse.io/v1
  baseurl_source: declared
  description: Candidate tags.
  name: Greenhouse Tags API
  phrasing_intents:
  - id: listCandidateTags
    intent: List candidate tags
    question: What candidate tags are defined in my Greenhouse account?
  - id: createCandidateTag
    intent: Create a candidate tag
    question: How do I add a new tag to candidates?
  - id: deleteCandidateTag
    intent: Delete a candidate tag
    question: Can I delete a candidate tag I no longer use?
  - id: listCandidateCandidateTags
    intent: List tags on a candidate
    question: Which tags are on a particular candidate?
  - id: replaceCandidateTags
    intent: Replace a candidate's tags
    question: How do I overwrite a candidate's tags with a new set?
  - id: removeCandidateTag
    intent: Remove a tag from a candidate
    question: How do I take a tag off one candidate?
  phrasing_ops: 6
  slug: greenhouse-tags-api
- baseURL: https://{partner_host}/{base_path}
  baseurl_source: declared
  description: Sending tests to candidates and reporting status.
  name: Greenhouse Test Delivery API
  phrasing_intents:
  - id: sendPartnerTest
    intent: Send an assessment to a candidate
    question: How does Greenhouse send an assessment to a candidate?
  - id: getPartnerTestStatus
    intent: Get a candidate's assessment status
    question: Has the candidate completed the assessment?
  - id: reportPartnerResponseErrors
    intent: Report validation errors from an assessment
    question: How do I report validation errors from an assessment?
  phrasing_ops: 3
  slug: greenhouse-testdelivery-api
- baseURL: https://{partner_host}/{base_path}
  baseurl_source: declared
  description: Available tests offered by the partner.
  name: Greenhouse Tests API
  phrasing_intents:
  - id: listPartnerTests
    intent: List the assessment tests offered
    question: Which assessments does my partner offer?
  phrasing_ops: 1
  slug: greenhouse-tests-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Access Token API from Greenhouse — 1 operation(s) for access token.
  name: Greenhouse Access Token API
  phrasing_intents:
  - id: postAuthToken
    intent: Generate an access token
    question: How do I get an access token for the Harvest API?
  phrasing_ops: 1
  slug: greenhouse-access-token-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Application Stages API from Greenhouse — 1 operation(s) for application stages.
  name: Greenhouse Application Stages API
  phrasing_intents:
  - id: getV3ApplicationStages
    intent: List application stages
    question: What application stages exist in my Greenhouse instance?
  phrasing_ops: 1
  slug: greenhouse-application-stages-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Applied Candidate Tags API from Greenhouse — 2 operation(s) for applied candidate tags.
  name: Greenhouse Applied Candidate Tags API
  phrasing_intents:
  - id: postV3AppliedCandidateTags
    intent: Apply a tag to a candidate
    question: How do I tag a candidate with a candidate tag?
  - id: getV3AppliedCandidateTags
    intent: List applied candidate tags
    question: Which candidate tags have been applied to a candidate?
  - id: deleteV3AppliedCandidateTagsById
    intent: Remove an applied candidate tag
    question: How do I remove a tag from a candidate?
  phrasing_ops: 3
  slug: greenhouse-applied-candidate-tags-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Approval Flows API from Greenhouse — 3 operation(s) for approval flows.
  name: Greenhouse Approval Flows API
  phrasing_intents:
  - id: postV3ApprovalFlows
    intent: Create an approval flow
    question: How do I require approval for a job offer?
  - id: getV3ApprovalFlows
    intent: List approval flows
    question: Which approval flows exist for a job or offer?
  - id: postV3ApprovalFlowsByIdRequestApprovals
    intent: Request approvals on an approval flow
    question: How do I kick off the approvals on an existing flow?
  - id: patchV3ApprovalFlowsById
    intent: Update an approval flow
    question: Can I change whether an approval flow is sequential?
  phrasing_ops: 4
  slug: greenhouse-approval-flows-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Approver Flows API from Greenhouse — 1 operation(s) for approver flows.
  name: Greenhouse Approver Flows API
  phrasing_intents:
  - id: putV3ApprovalFlowsByIdReplaceApproverGroups
    intent: Replace the approver groups on an approval flow
    question: How do I change which approver groups sit on an approval flow?
  phrasing_ops: 1
  slug: greenhouse-approver-flows-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Approver Groups API from Greenhouse — 2 operation(s) for approver groups.
  name: Greenhouse Approver Groups API
  phrasing_intents:
  - id: getV3ApproverGroups
    intent: List approval approver groups
    question: Which approval groups exist for my hiring workflow?
  - id: putV3ApproverGroupsByIdReplaceApprover
    intent: Swap an approver in an approval group
    question: How do I replace a hiring manager in an approval group?
  phrasing_ops: 2
  slug: greenhouse-approver-groups-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Approvers API from Greenhouse — 1 operation(s) for approvers.
  name: Greenhouse Approvers API
  phrasing_intents:
  - id: getV3Approvers
    intent: List hiring approvers
    question: Who are the hiring approvers in Greenhouse?
  phrasing_ops: 1
  slug: greenhouse-approvers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Attachments API from Greenhouse — 2 operation(s) for attachments.
  name: Greenhouse Attachments API
  phrasing_intents:
  - id: postV3Attachments
    intent: Upload an attachment to an application
    question: How do I upload a file to a candidate application?
  - id: getV3Attachments
    intent: List attachments
    question: Which attachments have been uploaded to applications?
  - id: deleteV3AttachmentsById
    intent: Delete an attachment
    question: How do I remove an attachment from an application?
  phrasing_ops: 3
  slug: greenhouse-attachments-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Bulk Requests API from Greenhouse — 4 operation(s) for bulk requests.
  name: Greenhouse Bulk Requests API
  phrasing_intents:
  - id: getV3BulkRequests
    intent: List bulk requests (v3)
    question: Which bulk requests have been run in Harvest v3?
  - id: getV3BulkRequestsAbc123Def456
    intent: Get a bulk request by UUID
    question: How do I check the status of a bulk request?
  - id: getV1BulkRequests
    intent: List bulk requests (v1)
    question: Which bulk requests were run in Onboarding v1?
  - id: getV1BulkRequestsByBulkActionUuid
    intent: Get a v1 bulk request by UUID
    question: What is the status of a specific v1 bulk request?
  phrasing_ops: 4
  slug: greenhouse-bulk-requests-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Candidate Attribute Types API from Greenhouse — 1 operation(s) for candidate attribute types.
  name: Greenhouse Candidate Attribute Types API
  phrasing_intents:
  - id: getV3CandidateAttributeTypes
    intent: List candidate attribute types
    question: What custom candidate attribute types are defined in Greenhouse?
  phrasing_ops: 1
  slug: greenhouse-candidate-attribute-types-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Candidate Educations API from Greenhouse — 2 operation(s) for candidate educations.
  name: Greenhouse Candidate Educations API
  phrasing_intents:
  - id: postV3CandidateEducations
    intent: Add a candidate's education
    question: How do I record a candidate's school and degree?
  - id: getV3CandidateEducations
    intent: List candidate education records
    question: What education history do I have on file for a candidate?
  - id: deleteV3CandidateEducationsById
    intent: Delete a candidate education record
    question: How do I remove a school entry from a candidate's education history?
  phrasing_ops: 3
  slug: greenhouse-candidate-educations-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Candidate Employments API from Greenhouse — 2 operation(s) for candidate employments.
  name: Greenhouse Candidate Employments API
  phrasing_intents:
  - id: postV3CandidateEmployments
    intent: Add a past job to a candidate's profile
    question: How do I record a previous job a candidate had before applying?
  - id: getV3CandidateEmployments
    intent: List a candidate's employment history
    question: What jobs has a candidate held before joining?
  - id: deleteV3CandidateEmploymentsById
    intent: Remove a candidate's employment record
    question: Can I delete an old job entry from a candidate's profile?
  phrasing_ops: 3
  slug: greenhouse-candidate-employments-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Candidate Tags API from Greenhouse — 2 operation(s) for candidate tags.
  name: Greenhouse Candidate Tags API
  phrasing_intents:
  - id: postV3CandidateTags
    intent: Create a candidate tag
    question: How do I create a new tag for candidates?
  - id: getV3CandidateTags
    intent: List candidate tags
    question: What candidate tags exist in my Greenhouse account?
  - id: deleteV3CandidateTagsById
    intent: Delete a candidate tag
    question: How do I remove a candidate tag?
  phrasing_ops: 3
  slug: greenhouse-candidate-tags-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Close Reasons API from Greenhouse — 1 operation(s) for close reasons.
  name: Greenhouse Close Reasons API
  phrasing_intents:
  - id: getV3CloseReasons
    intent: List candidate close reasons
    question: What reasons can recruiters give when closing a candidate?
  phrasing_ops: 1
  slug: greenhouse-close-reasons-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Countries API from Greenhouse — 1 operation(s) for countries.
  name: Greenhouse Countries API
  phrasing_intents:
  - id: getV1Countries
    intent: List countries and their states
    question: Which states belong to each country?
  phrasing_ops: 1
  slug: greenhouse-countries-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Custom Field Departments API from Greenhouse — 2 operation(s) for custom field departments.
  name: Greenhouse Custom Field Departments API
  phrasing_intents:
  - id: postV3CustomFieldDepartments
    intent: Link a department to a custom field
    question: How do I attach a department to a custom field?
  - id: getV3CustomFieldDepartments
    intent: List custom field departments
    question: Which departments are linked to a custom field?
  - id: deleteV3CustomFieldDepartmentsById
    intent: Unlink a custom field department
    question: How do I remove a department from a custom field?
  phrasing_ops: 3
  slug: greenhouse-custom-field-departments-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Custom Field Offices API from Greenhouse — 2 operation(s) for custom field offices.
  name: Greenhouse Custom Field Offices API
  phrasing_intents:
  - id: postV3CustomFieldOffices
    intent: Assign a custom field to an office
    question: How do I attach a custom field to an office?
  - id: getV3CustomFieldOffices
    intent: List offices a custom field is tagged to
    question: Which offices have a given custom field assigned to them?
  - id: deleteV3CustomFieldOfficesById
    intent: Remove a custom field office
    question: How do I delete a custom field office from the ATS?
  phrasing_ops: 3
  slug: greenhouse-custom-field-offices-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Custom Field Options API from Greenhouse — 2 operation(s) for custom field options.
  name: Greenhouse Custom Field Options API
  phrasing_intents:
  - id: postV3CustomFieldOptions
    intent: Add an option to a custom field
    question: How do I add a new option to a custom field?
  - id: getV3CustomFieldOptions
    intent: List custom field options
    question: What options are available for a custom field?
  - id: patchV3CustomFieldOptionsById
    intent: Update a custom field option
    question: Can I rename an existing custom field option?
  - id: deleteV3CustomFieldOptionsById
    intent: Delete a custom field option
    question: How do I remove an option from a custom field?
  phrasing_ops: 4
  slug: greenhouse-custom-field-options-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Default Interviewers API from Greenhouse — 1 operation(s) for default interviewers.
  name: Greenhouse Default Interviewers API
  phrasing_intents:
  - id: getV3DefaultInterviewers
    intent: List default interviewers
    question: Which interviewers are set as default for new jobs?
  phrasing_ops: 1
  slug: greenhouse-default-interviewers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Demographic Answer Options API from Greenhouse — 1 operation(s) for demographic answer options.
  name: Greenhouse Demographic Answer Options API
  phrasing_intents:
  - id: getV3DemographicAnswerOptions
    intent: List demographic answer options
    question: What answer options exist for demographic questions?
  phrasing_ops: 1
  slug: greenhouse-demographic-answer-options-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Demographic Answers API from Greenhouse — 1 operation(s) for demographic answers.
  name: Greenhouse Demographic Answers API
  phrasing_intents:
  - id: getV3DemographicAnswers
    intent: List demographic answers
    question: Which demographic answers have applicants given?
  phrasing_ops: 1
  slug: greenhouse-demographic-answers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Demographic Question Sets API from Greenhouse — 1 operation(s) for demographic question sets.
  name: Greenhouse Demographic Question Sets API
  phrasing_intents:
  - id: getV3DemographicQuestionSets
    intent: List demographic question sets
    question: Which demographic question sets are available for candidates?
  phrasing_ops: 1
  slug: greenhouse-demographic-question-sets-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Demographic Questions API from Greenhouse — 1 operation(s) for demographic questions.
  name: Greenhouse Demographic Questions API
  phrasing_intents:
  - id: getV3DemographicQuestions
    intent: List demographic questions
    question: Which demographic questions are set up in my Greenhouse account?
  phrasing_ops: 1
  slug: greenhouse-demographic-questions-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Documents API from Greenhouse — 1 operation(s) for documents.
  name: Greenhouse Documents API
  phrasing_intents:
  - id: getV1Documents
    intent: List documents
    question: Which documents have been created for a given employee?
  phrasing_ops: 1
  slug: greenhouse-documents-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The EEOC API from Greenhouse — 1 operation(s) for eeoc.
  name: Greenhouse EEOC API
  phrasing_intents:
  - id: getV3Eeoc
    intent: List EEOC forms
    question: Which EEOC forms have been submitted for a given application?
  phrasing_ops: 1
  slug: greenhouse-eeoc-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Email Templates API from Greenhouse — 1 operation(s) for email templates.
  name: Greenhouse Email Templates API
  phrasing_intents:
  - id: getV3EmailTemplates
    intent: List email templates
    question: What email templates are available for sending to candidates?
  phrasing_ops: 1
  slug: greenhouse-email-templates-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Employees API from Greenhouse — 2 operation(s) for employees.
  name: Greenhouse Employees API
  phrasing_intents:
  - id: getV1Employees
    intent: List employees
    question: Which employees are onboarding in a given department?
  - id: patchV1EmployeesById
    intent: Update an employee's profile
    question: How do I change an employee's manager or title?
  phrasing_ops: 2
  slug: greenhouse-employees-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Focus Candidate Attributes API from Greenhouse — 1 operation(s) for focus candidate attributes.
  name: Greenhouse Focus Candidate Attributes API
  phrasing_intents:
  - id: getV3FocusCandidateAttributes
    intent: List focus candidate attributes
    question: What attributes are used to mark a candidate as a focus candidate?
  phrasing_ops: 1
  slug: greenhouse-focus-candidate-attributes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Future Job Permissions API from Greenhouse — 2 operation(s) for future job permissions.
  name: Greenhouse Future Job Permissions API
  phrasing_intents:
  - id: postV3FutureJobPermissions
    intent: Give a user future job permissions
    question: How do I let a recruiter see future jobs in a department?
  - id: getV3FutureJobPermissions
    intent: List future job permissions
    question: Which users have future job permissions for a department?
  - id: deleteV3FutureJobPermissionsById
    intent: Revoke a future job permission
    question: How do I stop a user from seeing future jobs?
  phrasing_ops: 3
  slug: greenhouse-future-job-permissions-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Interview Kits API from Greenhouse — 1 operation(s) for interview kits.
  name: Greenhouse Interview Kits API
  phrasing_intents:
  - id: getV3InterviewKits
    intent: List interview kits
    question: Which interview kits are set up for a job?
  phrasing_ops: 1
  slug: greenhouse-interview-kits-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Interviewer Tags API from Greenhouse — 1 operation(s) for interviewer tags.
  name: Greenhouse Interviewer Tags API
  phrasing_intents:
  - id: getV3InterviewerTags
    intent: List interviewer tags
    question: What tags are used to identify interviewers?
  phrasing_ops: 1
  slug: greenhouse-interviewer-tags-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Interviewers API from Greenhouse — 1 operation(s) for interviewers.
  name: Greenhouse Interviewers API
  phrasing_intents:
  - id: getV3Interviewers
    intent: List interviewers
    question: Who are the interviewers in our Greenhouse instance?
  phrasing_ops: 1
  slug: greenhouse-interviewers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Interviews API from Greenhouse — 2 operation(s) for interviews.
  name: Greenhouse Interviews API
  phrasing_intents:
  - id: postV3Interviews
    intent: Schedule an interview
    question: How do I schedule an interview for an application?
  - id: getV3Interviews
    intent: List interviews
    question: Which interviews are scheduled for a given job?
  - id: deleteV3InterviewsById
    intent: Delete an interview
    question: How do I cancel an interview?
  - id: patchV3InterviewsById
    intent: Update an interview
    question: Can I move an interview to a different time?
  phrasing_ops: 4
  slug: greenhouse-interviews-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Board Custom Locations API from Greenhouse — 1 operation(s) for job board custom locations.
  name: Greenhouse Job Board Custom Locations API
  phrasing_intents:
  - id: getV3JobBoardCustomLocations
    intent: List job board custom locations
    question: Which custom locations are set up on our job board?
  phrasing_ops: 1
  slug: greenhouse-job-board-custom-locations-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Candidate Attributes API from Greenhouse — 1 operation(s) for job candidate attributes.
  name: Greenhouse Job Candidate Attributes API
  phrasing_intents:
  - id: getV3JobCandidateAttributes
    intent: List job candidate attributes
    question: What candidate attributes are stored for a job?
  phrasing_ops: 1
  slug: greenhouse-job-candidate-attributes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Hiring Managers API from Greenhouse — 2 operation(s) for job hiring managers.
  name: Greenhouse Job Hiring Managers API
  phrasing_intents:
  - id: postV3JobHiringManagers
    intent: Assign a hiring manager to a job
    question: How do I assign a recruiter as the hiring manager for a job?
  - id: getV3JobHiringManagers
    intent: List hiring managers on jobs
    question: Which hiring managers are assigned to a given job?
  - id: deleteV3JobHiringManagersById
    intent: Remove a hiring manager from a job
    question: How do I take a hiring manager off a job?
  phrasing_ops: 3
  slug: greenhouse-job-hiring-managers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Interview Stages API from Greenhouse — 1 operation(s) for job interview stages.
  name: Greenhouse Job Interview Stages API
  phrasing_intents:
  - id: getV3JobInterviewStages
    intent: List interview stages
    question: What interview stages exist for a job?
  phrasing_ops: 1
  slug: greenhouse-job-interview-stages-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Interviews API from Greenhouse — 1 operation(s) for job interviews.
  name: Greenhouse Job Interviews API
  phrasing_intents:
  - id: getV3JobInterviews
    intent: List job interviews
    question: Which interviews are scheduled for a given job?
  phrasing_ops: 1
  slug: greenhouse-job-interviews-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Notes API from Greenhouse — 2 operation(s) for job notes.
  name: Greenhouse Job Notes API
  phrasing_intents:
  - id: postV3JobNotes
    intent: Add a note to a job
    question: How do I leave a note on a candidate's job record?
  - id: getV3JobNotes
    intent: List interview notes on jobs
    question: Can I see notes left on a particular job?
  - id: deleteV3JobNotesById
    intent: Delete a job note
    question: Can I remove a note from a job?
  - id: patchV3JobNotesById
    intent: Edit a job note
    question: Can I change the text of a note on a job?
  phrasing_ops: 4
  slug: greenhouse-job-notes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Owners API from Greenhouse — 2 operation(s) for job owners.
  name: Greenhouse Job Owners API
  phrasing_intents:
  - id: postV3JobOwners
    intent: Assign a user as a job owner
    question: How do I make a recruiter the owner of a job?
  - id: getV3JobOwners
    intent: List job owners
    question: Who owns each job in our Greenhouse instance?
  - id: deleteV3JobOwnersById
    intent: Remove a job owner
    question: How do I take a recruiter off a job they no longer own?
  phrasing_ops: 3
  slug: greenhouse-job-owners-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Post Locations API from Greenhouse — 2 operation(s) for job post locations.
  name: Greenhouse Job Post Locations API
  phrasing_intents:
  - id: postV3JobPostLocations
    intent: Add a location to a job post
    question: How do I add a new office location to a job post?
  - id: getV3JobPostLocations
    intent: List locations jobs are posted in
    question: Which offices are listed as locations on job posts?
  - id: deleteV3JobPostLocationsById
    intent: Remove a job post location
    question: How do I remove an office location from a job post?
  phrasing_ops: 3
  slug: greenhouse-job-post-locations-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Job Posts API from Greenhouse — 2 operation(s) for job posts.
  name: Greenhouse Job Posts API
  phrasing_intents:
  - id: getV3JobPosts
    intent: List job posts
    question: Which job posts are currently live on my job board?
  - id: patchV3JobPostsById
    intent: Update a job post
    question: How do I change the title or content of a job post?
  phrasing_ops: 2
  slug: greenhouse-job-posts-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Notes API from Greenhouse — 1 operation(s) for notes.
  name: Greenhouse Notes API
  phrasing_intents:
  - id: postV3Notes
    intent: Add a note to a candidate or application
    question: How do I add a private note to a candidate's profile?
  phrasing_ops: 1
  slug: greenhouse-notes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Openings API from Greenhouse — 2 operation(s) for openings.
  name: Greenhouse Openings API
  phrasing_intents:
  - id: postV3Openings
    intent: Create a job opening
    question: How do I open a new job opening for a job?
  - id: getV3Openings
    intent: List job openings
    question: Which job openings are still open?
  - id: deleteV3OpeningsById
    intent: Close a job opening
    question: How do I close a job opening?
  - id: patchV3OpeningsById
    intent: Update a job opening
    question: Can I change the status of an existing opening?
  phrasing_ops: 4
  slug: greenhouse-openings-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Other Criteria API from Greenhouse — 1 operation(s) for other criteria.
  name: Greenhouse Other Criteria API
  phrasing_intents:
  - id: getV1OtherCriteria
    intent: List other criteria
    question: What other criteria are set up for onboarding?
  phrasing_ops: 1
  slug: greenhouse-other-criteria-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Pending Hires API from Greenhouse — 2 operation(s) for pending hires.
  name: Greenhouse Pending Hires API
  phrasing_intents:
  - id: postV1PendingHires
    intent: Create a pending hire
    question: How do I add a candidate to pending hires?
  - id: getV1PendingHires
    intent: List pending hires
    question: Which candidates are still pending hire?
  - id: deleteV1PendingHiresById
    intent: Delete a pending hire
    question: How do I remove a candidate from pending hires?
  - id: patchV1PendingHiresById
    intent: Update a pending hire
    question: Can I change the start date of a pending hire?
  phrasing_ops: 4
  slug: greenhouse-pending-hires-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Prospect Details API from Greenhouse — 1 operation(s) for prospect details.
  name: Greenhouse Prospect Details API
  phrasing_intents:
  - id: getV3ProspectDetails
    intent: List prospect details
    question: How do I pull the details of a candidate's application?
  phrasing_ops: 1
  slug: greenhouse-prospect-details-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Prospect Pool Stages API from Greenhouse — 1 operation(s) for prospect pool stages.
  name: Greenhouse Prospect Pool Stages API
  phrasing_intents:
  - id: getV3ProspectPoolStages
    intent: List prospect pool stages
    question: What stages exist in my applicant pools?
  phrasing_ops: 1
  slug: greenhouse-prospect-pool-stages-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Prospect Pools API from Greenhouse — 1 operation(s) for prospect pools.
  name: Greenhouse Prospect Pools API
  phrasing_intents:
  - id: getV3ProspectPools
    intent: List prospect pools
    question: What prospect pools exist for a department or office?
  phrasing_ops: 1
  slug: greenhouse-prospect-pools-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Referrers API from Greenhouse — 1 operation(s) for referrers.
  name: Greenhouse Referrers API
  phrasing_intents:
  - id: getV3Referrers
    intent: List referrers
    question: Which referrers have been added to our careers site?
  phrasing_ops: 1
  slug: greenhouse-referrers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Rejection Details API from Greenhouse — 2 operation(s) for rejection details.
  name: Greenhouse Rejection Details API
  phrasing_intents:
  - id: getV3RejectionDetails
    intent: List rejection details
    question: Which rejection reasons have been recorded for rejected applications?
  - id: patchV3RejectionDetailsById
    intent: Update a rejection detail
    question: How do I change the rejection reason on an application rejection?
  phrasing_ops: 2
  slug: greenhouse-rejection-details-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Rejection Reasons API from Greenhouse — 1 operation(s) for rejection reasons.
  name: Greenhouse Rejection Reasons API
  phrasing_intents:
  - id: getV3RejectionReasons
    intent: List rejection reasons
    question: What rejection reasons can I attach to a declined candidate?
  phrasing_ops: 1
  slug: greenhouse-rejection-reasons-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Candidate Attributes API from Greenhouse — 2 operation(s) for scorecard candidate attributes.
  name: Greenhouse Scorecard Candidate Attributes API
  phrasing_intents:
  - id: getV3ScorecardCandidateAttributes
    intent: List scorecard candidate attributes
    question: Which candidate attributes have been scored on a scorecard?
  - id: postV3ScorecardCandidateAttributes
    intent: Score a candidate attribute on a scorecard
    question: How do I add a score to a candidate attribute on a scorecard?
  - id: patchV3ScorecardCandidateAttributesById
    intent: Update a scorecard candidate attribute
    question: Can I change the rating on a candidate attribute I already scored?
  phrasing_ops: 3
  slug: greenhouse-scorecard-candidate-attributes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Question Answer Options API from Greenhouse — 1 operation(s) for scorecard question answer options.
  name: Greenhouse Scorecard Question Answer Options API
  phrasing_intents:
  - id: getV3ScorecardQuestionAnswerOptions
    intent: List scorecard answer options
    question: What answer options are available for a scorecard question?
  - id: postV3ScorecardQuestionAnswerOptions
    intent: Link an answer option to a question
    question: How do I attach an answer option to a scorecard question?
  phrasing_ops: 2
  slug: greenhouse-scorecard-question-answer-options-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Question Answers API from Greenhouse — 2 operation(s) for scorecard question answers.
  name: Greenhouse Scorecard Question Answers API
  phrasing_intents:
  - id: getV3ScorecardQuestionAnswers
    intent: List scorecard answers
    question: What did a candidate answer on a scorecard question?
  - id: postV3ScorecardQuestionAnswers
    intent: Answer a scorecard question
    question: How do I record a candidate's answer on a scorecard?
  - id: patchV3ScorecardQuestionAnswersById
    intent: Update a scorecard answer
    question: Can I change a candidate's answer on a scorecard?
  phrasing_ops: 3
  slug: greenhouse-scorecard-question-answers-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Question Candidate Attributes API from Greenhouse — 1 operation(s) for scorecard question candidate attributes.
  name: Greenhouse Scorecard Question Candidate Attributes API
  phrasing_intents:
  - id: getV3ScorecardQuestionCandidateAttributes
    intent: List scorecard question candidate attributes
    question: Which candidate attributes are attached to a scorecard question?
  phrasing_ops: 1
  slug: greenhouse-scorecard-question-candidate-attributes-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Question Options API from Greenhouse — 1 operation(s) for scorecard question options.
  name: Greenhouse Scorecard Question Options API
  phrasing_intents:
  - id: getV3ScorecardQuestionOptions
    intent: List scorecard question options
    question: What answer options are available for a scorecard question?
  phrasing_ops: 1
  slug: greenhouse-scorecard-question-options-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Scorecard Questions API from Greenhouse — 1 operation(s) for scorecard questions.
  name: Greenhouse Scorecard Questions API
  phrasing_intents:
  - id: getV3ScorecardQuestions
    intent: List scorecard questions
    question: What questions are on the scorecard for an interview kit?
  phrasing_ops: 1
  slug: greenhouse-scorecard-questions-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Signature Request Templates API from Greenhouse — 1 operation(s) for signature request templates.
  name: Greenhouse Signature Request Templates API
  phrasing_intents:
  - id: getV1SignatureRequestTemplates
    intent: List signature request templates
    question: Which signature request templates are available for sending contracts?
  phrasing_ops: 1
  slug: greenhouse-signature-request-templates-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Signature Requests API from Greenhouse — 1 operation(s) for signature requests.
  name: Greenhouse Signature Requests API
  phrasing_intents:
  - id: getV1SignatureRequests
    intent: List signature requests
    question: Which documents are waiting on a signature?
  phrasing_ops: 1
  slug: greenhouse-signature-requests-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Team Categories API from Greenhouse — 1 operation(s) for team categories.
  name: Greenhouse Team Categories API
  phrasing_intents:
  - id: getV1TeamCategories
    intent: List team categories
    question: What team categories exist in Greenhouse?
  phrasing_ops: 1
  slug: greenhouse-team-categories-api
- baseURL: https://onboarding-api.greenhouse.io
  baseurl_source: declared
  description: The Teams API from Greenhouse — 3 operation(s) for teams.
  name: Greenhouse Teams API
  phrasing_intents:
  - id: postV1TeamsBulk
    intent: Create teams in bulk
    question: How do I create many teams at once from a list?
  - id: deleteV1TeamsBulk
    intent: Delete teams in bulk
    question: How do I remove several teams at once?
  - id: patchV1TeamsBulk
    intent: Update teams in bulk
    question: Can I update many teams' fields in one request?
  - id: postV1Teams
    intent: Create a team
    question: How do I create a new team for onboarding?
  - id: getV1Teams
    intent: List teams
    question: Which teams exist in the onboarding system?
  - id: deleteV1TeamsById
    intent: Delete a team
    question: How do I delete a single team?
  - id: patchV1TeamsById
    intent: Update a team
    question: How do I rename an existing team?
  phrasing_ops: 7
  slug: greenhouse-teams-api
- baseURL: https://auth.greenhouse.io
  baseurl_source: declared
  description: The Token API from Greenhouse — 1 operation(s) for token.
  name: Greenhouse Token API
  phrasing_intents:
  - id: generate-token
    intent: Generate a client credentials token
    question: How do I get a token for my client credentials?
  phrasing_ops: 1
  slug: greenhouse-token-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Tracking Links API from Greenhouse — 1 operation(s) for tracking links.
  name: Greenhouse Tracking Links API
  phrasing_intents:
  - id: getV3TrackingLinks
    intent: List tracking links
    question: Which tracking links have been created for a given job?
  phrasing_ops: 1
  slug: greenhouse-tracking-links-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The User Emails API from Greenhouse — 1 operation(s) for user emails.
  name: Greenhouse User Emails API
  phrasing_intents:
  - id: postV3UserEmails
    intent: Add an email to a user
    question: How do I add a new email address to a candidate?
  - id: getV3UserEmails
    intent: List user email addresses
    question: Which email addresses belong to users in Greenhouse?
  phrasing_ops: 2
  slug: greenhouse-user-emails-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The User Job Permissions API from Greenhouse — 2 operation(s) for user job permissions.
  name: Greenhouse User Job Permissions API
  phrasing_intents:
  - id: postV3UserJobPermissions
    intent: Give a user a role on a job
    question: How do I let a recruiter view a specific job?
  - id: getV3UserJobPermissions
    intent: List user job permissions
    question: Which users have which roles on which jobs?
  - id: deleteV3UserJobPermissionsById
    intent: Revoke a user's job permission
    question: How do I stop a user from viewing a job?
  phrasing_ops: 3
  slug: greenhouse-user-job-permissions-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The User Roles API from Greenhouse — 1 operation(s) for user roles.
  name: Greenhouse User Roles API
  phrasing_intents:
  - id: getV3UserRoles
    intent: List user roles
    question: What roles can users have in Greenhouse?
  phrasing_ops: 1
  slug: greenhouse-user-roles-api
- baseURL: https://harvest.greenhouse.io
  baseurl_source: declared
  description: The Webhooks API from Greenhouse — 2 operation(s) for webhooks.
  name: Greenhouse Webhooks API
  phrasing_intents:
  - id: postV3Webhooks
    intent: Create a webhook
    question: How do I send Greenhouse events to my own endpoint?
  - id: getV3Webhooks
    intent: List webhooks
    question: Which webhooks are configured to receive Greenhouse events?
  - id: deleteV3WebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: patchV3WebhooksById
    intent: Update a webhook
    question: Can I change the endpoint URL of an existing webhook?
  phrasing_ops: 4
  slug: greenhouse-webhooks-api
artifact_total: 148
asyncapis:
- description: ''
  name: Greenhouse Webhooks
  slug: greenhouse-webhooks
collections:
- collection_type: open
  name: Greenhouse Harvest Applications API
  slug: open-greenhouse-applications-api
- collection_type: open
  name: Greenhouse Harvest Applications Candidates API
  slug: open-greenhouse-candidates-api
- collection_type: open
  name: Greenhouse Harvest Applications Departments API
  slug: open-greenhouse-departments-api
- collection_type: open
  name: Greenhouse Harvest Applications Education API
  slug: open-greenhouse-education-api
- collection_type: open
  name: Greenhouse Harvest Applications Graphql API
  slug: open-greenhouse-graphql-api
- collection_type: open
  name: Greenhouse Harvest Applications Greenhouse Job Board API API
  slug: open-greenhouse-greenhouse-job-board-api-api
- collection_type: open
  name: Greenhouse Harvest API
  slug: open-greenhouse-harvest
- collection_type: open
  name: Greenhouse Candidate Ingestion API
  slug: open-greenhouse-ingestion
- collection_type: open
  name: Greenhouse Job Board API
  slug: open-greenhouse-job-board
- collection_type: open
  name: Greenhouse Harvest Applications Jobs API
  slug: open-greenhouse-jobs-api
- collection_type: open
  name: Greenhouse Harvest Applications Offices API
  slug: open-greenhouse-offices-api
- collection_type: open
  name: Greenhouse Onboarding API
  slug: open-greenhouse-onboarding
- collection_type: open
  name: Greenhouse Harvest Applications Prospects API
  slug: open-greenhouse-prospects-api
- collection_type: open
  name: Greenhouse Harvest Applications Sections API
  slug: open-greenhouse-sections-api
- collection_type: open
  name: Greenhouse Harvest Applications Tracking API
  slug: open-greenhouse-tracking-api
- collection_type: open
  name: Greenhouse Harvest Applications Users API
  slug: open-greenhouse-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/greenhouse/overview
- group: start
  title: ''
  type: Portal
  url: https://www.greenhouse.com
- group: other
  title: ''
  type: Customers
  url: https://www.greenhouse.com/customers
- group: build
  title: ''
  type: Integrations
  url: https://integrations.greenhouse.com
- group: company
  title: ''
  type: Careers
  url: https://www.greenhouse.com/jobs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Greenhouse
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/grnhse/greenhouse-api-docs
- group: design
  href: https://artifacts.apis.io/greenhouse/json-ld/greenhouse-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/greenhouse-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/greenhouse/rules/greenhouse-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/greenhouse-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/rules/greenhouse-rules.yml
  title: ''
  type: Spectral
  url: rules/greenhouse-rules.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/json-ld/greenhouse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/greenhouse-context.jsonld
- group: design
  href: https://artifacts.apis.io/greenhouse/vocabulary/greenhouse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/greenhouse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/greenhouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/asyncapi/greenhouse-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/greenhouse-webhooks.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/data-model/greenhouse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/greenhouse-data-model.yml
- group: operate
  href: https://artifacts.apis.io/greenhouse/changelog/greenhouse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/greenhouse-changelog.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/conventions/greenhouse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/greenhouse-conventions.yml
- group: start
  href: https://artifacts.apis.io/greenhouse/sandbox/greenhouse-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/greenhouse-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.greenhouse.com/
- group: operate
  href: https://artifacts.apis.io/greenhouse/lifecycle/greenhouse-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/greenhouse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/lifecycle/greenhouse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/greenhouse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/errors/greenhouse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/greenhouse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/greenhouse/conformance/greenhouse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenhouse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greenhouse/llms/greenhouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greenhouse-llms.txt
- group: build
  href: https://artifacts.apis.io/greenhouse/mcp/greenhouse-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/greenhouse-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/greenhouse/mcp/greenhouse-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/greenhouse-mcp.yml
- group: agent
  href: https://artifacts.apis.io/greenhouse/well-known/greenhouse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greenhouse-well-known.yml
- group: other
  href: https://artifacts.apis.io/greenhouse/hosts/greenhouse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenhouse-hosts.yml
- group: build
  href: https://artifacts.apis.io/greenhouse/integrations/greenhouse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/greenhouse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/greenhouse/vendors/greenhouse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greenhouse-vendors.yml
- group: build
  href: https://artifacts.apis.io/greenhouse/packages/greenhouse-packages.yml
  title: ''
  type: SDKs
  url: packages/greenhouse-packages.yml
- group: build
  href: https://artifacts.apis.io/greenhouse/packages/greenhouse-packages.yml
  title: ''
  type: Packages
  url: packages/greenhouse-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.greenhouse.com/security
- group: other
  title: ''
  type: Leadership
  url: https://www.greenhouse.com/leadership
- group: auth
  href: https://artifacts.apis.io/greenhouse/security/greenhouse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/greenhouse-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/greenhouse/plans/greenhouse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greenhouse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/greenhouse/rate-limits/greenhouse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/greenhouse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/greenhouse/finops/greenhouse-finops.yml
  title: ''
  type: FinOps
  url: finops/greenhouse-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.greenhouse.com/blog
- group: other
  href: https://artifacts.apis.io/greenhouse/capabilities/greenhouse-capability-edges.yml
  title: Greenhouse Business Capability Map
  type: CapabilityMap
  url: capabilities/greenhouse-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.greenhouse.com
- group: agent
  href: https://artifacts.apis.io/greenhouse/agentic-access/greenhouse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greenhouse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/greenhouse/security/greenhouse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greenhouse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greenhouse/security/greenhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenhouse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/greenhouse/authentication/greenhouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/greenhouse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/greenhouse/scopes/greenhouse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/greenhouse-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greenhouse-inc-
- group: docs
  title: Greenhouse Developer Docs
  type: Documentation
  url: https://developers.greenhouse.io/
- group: build
  title: Greenhouse GitHub
  type: GitHubOrganization
  url: https://github.com/grnhse
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.greenhouse.io/
- group: docs
  title: ''
  type: APIReference
  url: https://harvestdocs.greenhouse.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://harvestdocs.greenhouse.io/docs/overview-and-philosophy
- group: operate
  title: ''
  type: Support
  url: https://support.greenhouse.io/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greenhouse.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greenhouse.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenhouse.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://harvestdocs.greenhouse.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.greenhouse.io/
- group: company
  title: ''
  type: Newsroom
  url: https://www.greenhouse.com/newsroom
- group: docs
  title: Harvest API
  type: Documentation
  url: https://developers.greenhouse.io/harvest.html
- group: docs
  title: Job Board API
  type: Documentation
  url: https://developers.greenhouse.io/job-board.html
- group: docs
  title: Recruiting Webhooks
  type: Documentation
  url: https://developers.greenhouse.io/webhooks.html
- group: docs
  title: Onboarding Webhooks
  type: Documentation
  url: https://developers.greenhouse.io/onboarding_webhooks.html
- group: docs
  title: Onboarding API
  type: Documentation
  url: https://developers.greenhouse.io/gho.html
- group: docs
  title: Candidate Ingestion API
  type: Documentation
  url: https://developers.greenhouse.io/candidate-ingestion.html
- group: docs
  title: Assessment API
  type: Documentation
  url: https://developers.greenhouse.io/assessment.html
- group: docs
  title: Audit Log API
  type: Documentation
  url: https://developers.greenhouse.io/audit-log.html
- group: other
  href: https://artifacts.apis.io/greenhouse/privacy/greenhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greenhouse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greenhouse/compliance/greenhouse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/greenhouse-compliance.yml
created: '2025-01-07'
description: Greenhouse is an applicant tracking system (ATS) and recruiting software platform. It exposes a family of APIs and webhooks that let partners and customers manage candidates, jobs, applications, onboarding, audit logs, and assessment integrations.
finops:
- has_sources: true
  method: derived
  name: Greenhouse Finops
  primary_unit: ''
  service_category: ''
  slug: greenhouse-finops
  template: true
graphqls:
- description: A GraphQL API for Greenhouse Onboarding. Provides queries and mutations for employees, departments, locations, custom fields, teams, and pending hires.
  name: Greenhouse GraphQL API
  slug: greenhouse-graphql
- description: The Greenhouse Onboarding (GHO) API is a single GraphQL endpoint covering employees,
  name: Greenhouse GraphQL API
  slug: greenhouse-io-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenhouse.png
json_schemas:
- name: ApplicationCreate
  property_count: 5
  slug: greenhouse-application-create
- name: Application
  property_count: 17
  slug: greenhouse-application
- name: ApplicationSubmission
  property_count: 13
  slug: greenhouse-application-submission
- name: Attachment
  property_count: 5
  slug: greenhouse-attachment
- name: Greenhouse Candidate
  property_count: 21
  slug: greenhouse-candidate
- name: Department
  property_count: 6
  slug: greenhouse-department
- name: Education
  property_count: 5
  slug: greenhouse-education
- name: Employment
  property_count: 4
  slug: greenhouse-employment
- name: HiringTeam
  property_count: 4
  slug: greenhouse-hiring-team
- name: JobCreate
  property_count: 6
  slug: greenhouse-job-create
- name: Greenhouse Job
  property_count: 15
  slug: greenhouse-job
- name: Office
  property_count: 6
  slug: greenhouse-office
- name: User
  property_count: 12
  slug: greenhouse-user
json_structures:
- name: Greenhouse Structure
  property_count: 0
  slug: greenhouse-structure
jsonld:
- class_count: 102
  name: Greenhouse Context
  property_count: 371
  slug: greenhouse-context
- class_count: 0
  name: Greenhouse Io Context
  property_count: 11
  slug: greenhouse-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.greenhouse.io over HTTP requiring OAuth; 29 tools listed.
  name: Greenhouse MCP Server
  slug: greenhouse
modified: '2026-11-05'
name: Greenhouse
nav: Providers
network: true
overview: 'Greenhouse publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 101 APIs, including Applications API, Candidates API, Departments API, and 98 more. Tagged areas include Human Resources, Greenhouse, Applicant Tracking, Recruiting, and Candidates.


  The Greenhouse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Greenhouse''s developer surface includes developer portal, changelog, sandbox, engineering blog, authentication, documentation, API reference, and 62 more developer resources.'
plans:
- name: Greenhouse Plans Pricing
  plan_count: 3
  slug: greenhouse-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Greenhouse Rate Limits
  slug: greenhouse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Greenhouse API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 13
  slug: greenhouse-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Greenhouse API Rules
  rule_count: 17
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 11
  slug: greenhouse-spectral-rules
scopes:
- name: Greenhouse Scopes
  scope_count: 174
  slug: greenhouse-scopes
  summary_line: 174 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 71.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.49
      facet: regulatory
      mean: 18.8
      score: 48.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.56
  coverage:
    artifact_dirs: 46
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 71.8
    developer_ergonomics: 68.6
    discoverability: 75.0
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 97
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/greenhouse/greenhouse-2026-06-20T182356.png
security:
- kind: authentication
  name: Greenhouse Authentication
  slug: greenhouse-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Greenhouse Domain Security
  slug: greenhouse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Greenhouse Vulnerability Disclosure
  slug: greenhouse-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Greenhouse Trust Center
  slug: greenhouse-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
slug: greenhouse
tags:
- Human Resources
- Greenhouse
- Applicant Tracking
- Recruiting
- Candidates
- Job
- Onboarding
- Hiring
- Talent Acquisition
- Enterprise Saas
website: https://www.greenhouse.com
---
