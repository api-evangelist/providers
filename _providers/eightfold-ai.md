---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 117
  human_in_the_loop: 0
  name: Eightfold AI Agentic Access
  operation_count: 221
  slug: eightfold-ai-agentic-access
  summary_line: 221 operations · 117 acting
api_count: 2
apis:
- description: Core AI platform that powers candidate matching, skills inference, career-path recommendations, and internal mobility decisions across the Eightfold suite. Customer-facing APIs are made available to e
  name: Eightfold Talent Intelligence Platform
  slug: talent-intelligence
- description: Recruiting product that surfaces candidates by skills, potential, and fit rather than resumes alone, with agentic workflows for sourcing, screening, and pipelining. Integrated with the customer ATS ov
  name: Eightfold Talent Acquisition
  slug: talent-acquisition
- description: Single view of internal talent for retention, skills development, career planning, and succession. Powers manager and employee experiences against the same Talent Intelligence model used for hiring.
  name: Eightfold Talent Management
  slug: talent-management
- description: Internal mobility marketplace that lets employees discover roles, gigs, mentors, and learning paths matched to their skills and aspirations.
  name: Eightfold Workforce Exchange
  slug: workforce-exchange
- description: Project staffing product that matches consultants and employees to billable work using AI-driven skills matching, primarily used by professional services and consulting organisations.
  name: Eightfold Resource Management
  slug: resource-management
- description: Autonomous agentic interviewer that conducts structured candidate interviews end-to-end and returns scored, skills-anchored evaluations. Embedded into customer workflows directly and via partner platf
  name: Eightfold AI Interviewer
  slug: ai-interviewer
- description: Real-time copilot for human-led interviews, providing skills-based prompts, structured note-taking, and consistent evaluation across the interview loop.
  name: Eightfold AI Interview Companion
  slug: ai-interview-companion
- description: Build-it-yourself layer that lets customers compose custom talent applications on top of the Talent Intelligence Platform without long engineering cycles.
  name: Eightfold TalentForge
  slug: talentforge
- description: Marketplace of certified partner and customer-built applications that extend the Eightfold Talent Intelligence Platform.
  name: Eightfold App Marketplace
  slug: app-marketplace
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Approval Workflow API from Eightfold AI — 1 operation(s) for approval workflow.
  name: Eightfold AI Approval Workflow API
  phrasing_intents:
  - id: get_approval_workflow_by_id
    intent: Get an approval workflow
    question: What steps are in the approval workflow for a requisition?
  - id: create_approval_workflow
    intent: Create and start an approval workflow
    question: How do I create an approval workflow for a requisition and kick off approvals?
  phrasing_ops: 2
  slug: eightfold-ai-approval-workflow-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Async API Status API from Eightfold AI — 1 operation(s) for async api status.
  name: Eightfold AI Async API Status API
  phrasing_intents:
  - id: get_async_api_status_transactions_by_id
    intent: Check an asynchronous API transaction
    question: Has my asynchronous API call finished?
  phrasing_ops: 1
  slug: eightfold-ai-async-api-status-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The ATS Candidate API from Eightfold AI — 2 operation(s) for ats candidate.
  name: Eightfold AI ATS Candidate API
  phrasing_intents:
  - id: list_ats_candidate
    intent: List candidates in an ATS system
    question: How do I pull all the candidates from an applicant tracking system?
  - id: create_ats_candidate
    intent: Add a candidate to an ATS system
    question: How do I add a new candidate to an applicant tracking system?
  - id: get_ats_candidate_by_id
    intent: Get one candidate from an ATS system
    question: How do I fetch a single candidate's profile from an applicant tracking system?
  - id: update_ats_candidate
    intent: Replace a candidate's profile in an ATS system
    question: How do I overwrite a candidate's entire profile in an applicant tracking system?
  - id: patch_ats_candidate
    intent: Patch a candidate's profile in an ATS system
    question: How do I change just a candidate's phone number in an applicant tracking system?
  phrasing_ops: 5
  slug: eightfold-ai-ats-candidate-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The ATS Position API from Eightfold AI — 3 operation(s) for ats position.
  name: Eightfold AI ATS Position API
  phrasing_intents:
  - id: list_ats_position
    intent: List positions from an ATS system
    question: How do I pull all the job requisitions from an applicant tracking system?
  - id: create_ats_position
    intent: Create a position in an ATS system
    question: How do I add a new job requisition to an ATS?
  - id: get_ats_position_by_id
    intent: Get one position from an ATS system
    question: How do I look up a single job requisition by its ATS ID?
  - id: update_ats_position
    intent: Replace an ATS position's details
    question: How do I overwrite every field of a job requisition at once?
  - id: patch_ats_position
    intent: Patch selected fields of an ATS position
    question: Can I change just the hiring manager of a requisition without resending everything?
  - id: create_ats_position_attachments
    intent: Upload files to an ATS position
    question: How do I attach documents like a job description to a requisition?
  phrasing_ops: 6
  slug: eightfold-ai-ats-position-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Booking API from Eightfold AI — 3 operation(s) for booking.
  name: Eightfold AI Booking API
  phrasing_intents:
  - id: create_booking
    intent: Book an employee on a demand
    question: How do I book an employee on a demand?
  - id: list_booking
    intent: List employee bookings
    question: Which employees have booked time on a demand or leave?
  - id: booking_batch_fetch
    intent: Fetch several bookings by id
    question: Can I fetch multiple bookings by their ids in one call?
  - id: get_booking_by_id
    intent: Get a booking
    question: What are the details of one booking?
  - id: patch_booking
    intent: Change part of a booking
    question: Can I change just the status of a booking without resending everything?
  - id: update_booking
    intent: Replace a booking's details
    question: How do I fully replace a booking's details?
  - id: delete_booking
    intent: Delete a booking
    question: How do I delete a booking?
  phrasing_ops: 7
  slug: eightfold-ai-booking-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Career Navigator API from Eightfold AI — 2 operation(s) for career navigator.
  name: Eightfold AI Career Navigator API
  phrasing_intents:
  - id: list_career_navigator_recommended_courses
    intent: List recommended courses for a role
    question: Which courses does Career Navigator recommend for a given role?
  - id: get_career_navigator_recommended_paths_by_id
    intent: Get career paths recommended for a user
    question: What career paths does Career Navigator recommend for a given job seeker?
  phrasing_ops: 2
  slug: eightfold-ai-career-navigator-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Careerhub API from Eightfold AI — 5 operation(s) for careerhub.
  name: Eightfold AI Careerhub API
  phrasing_intents:
  - id: list_careerhub_recommended_courses
    intent: Get courses recommended for a role
    question: Which courses are recommended for a user's selected role?
  - id: patch_careerhub_
    intent: Set a user's preferred role
    question: How do I set the role a user prefers in Career Planner?
  - id: list_careerhub_roles
    intent: List a user's preferred or recommended roles
    question: What roles are recommended for a user?
  - id: list_careerhub_skill_gap_analysis
    intent: Analyze skill gaps for a role
    question: What skills am I missing for a particular role?
  - id: get_careerhub_suggest_skills_by_id
    intent: Suggest skills for a profile section
    question: What skills should a user add to their experience section?
  phrasing_ops: 5
  slug: eightfold-ai-careerhub-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Comment API from Eightfold AI — 6 operation(s) for comment.
  name: Eightfold AI Comment API
  phrasing_intents:
  - id: list_comments_comments
    intent: List comments for an entity
    question: What comments have been left on a program, project or demand?
  - id: get_comments_comments_by_id
    intent: Get a comment
    question: How do I read one comment by its ID?
  - id: comments_entity__batch_fetch
    intent: Batch fetch comments for internal entity IDs
    question: Can I fetch comments for many internal program, project or demand IDs at once?
  - id: list_comments_entity_comments
    intent: List comments for an internal entity ID
    question: How do I list comments on a program, project or demand using its internal ID?
  - id: delete_comments_entity_comments
    intent: Delete all comments on an internal entity ID
    question: How do I clear every comment from a program, project or demand using its internal ID?
  - id: create_comments_entity_comments
    intent: Add comments to an internal entity ID
    question: How do I add comments to a program, project or demand using its internal ID?
  - id: comments_ext_entity__batch_fetch
    intent: Batch fetch comments for external entity IDs
    question: Can I fetch comments for a list of external program, project or demand IDs?
  - id: list_comments_ext_entity_comments
    intent: List comments on a program, project or demand
    question: How do I see the comments on a demand program?
  phrasing_ops: 9
  slug: eightfold-ai-comment-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Course API from Eightfold AI — 2 operation(s) for course.
  name: Eightfold AI Course API
  phrasing_intents:
  - id: list_course
    intent: List learning courses
    question: What courses are available in the learning catalog?
  - id: create_course
    intent: Create a learning course
    question: How do I add a new course to the learning catalog?
  - id: get_course_by_id
    intent: Get a learning course
    question: How do I look up one course by its ID?
  - id: delete_course
    intent: Delete a learning course
    question: How do I remove a course from the catalog?
  - id: patch_course
    intent: Update a learning course
    question: How do I change the description of an existing course?
  phrasing_ops: 5
  slug: eightfold-ai-course-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Demand API from Eightfold AI — 4 operation(s) for demand.
  name: Eightfold AI Demand API
  phrasing_intents:
  - id: list_employee_matched_demands
    intent: List demands matched to an employee
    question: Which open roles match an employee's profile, sorted by match score?
  - id: create_demand
    intent: Create a new demand
    question: How do I create a new open demand for a role?
  - id: list_demand
    intent: Search and list demands
    question: How do I search open demands by keyword?
  - id: demand_batch_fetch
    intent: Fetch several demands by id
    question: How do I fetch multiple demands at once by their ids?
  - id: get_demand_by_id
    intent: Get one demand
    question: What are all the attributes of a single demand?
  - id: patch_demand
    intent: Partially update a demand
    question: Can I change just the status of a demand without resending everything?
  - id: update_demand
    intent: Replace a demand's details
    question: How do I replace a demand's capacity and dates?
  - id: delete_demand
    intent: Delete a demand
    question: How do I delete a demand I no longer need?
  phrasing_ops: 8
  slug: eightfold-ai-demand-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Email Delivery Feedback API from Eightfold AI — 3 operation(s) for email delivery feedback.
  name: Eightfold AI Email Delivery Feedback API
  phrasing_intents:
  - id: list_email_delivery_feedback
    intent: List email delivery feedback
    question: Which emails failed to deliver to a candidate?
  - id: email_delivery_feedback_batch_fetch
    intent: Fetch several email delivery feedback records
    question: Can I fetch delivery feedback for a batch of email ids at once?
  - id: get_email_delivery_feedback_by_id
    intent: Get one email delivery feedback record
    question: What happened when a specific email was delivered to a candidate?
  phrasing_ops: 3
  slug: eightfold-ai-email-delivery-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Employee API from Eightfold AI — 8 operation(s) for employee.
  name: Eightfold AI Employee API
  phrasing_intents:
  - id: create_employee
    intent: Create an employee profile
    question: How do I add a new employee to the HR system?
  - id: list_employee
    intent: List employee profiles
    question: How do I pull all employee profiles from the HR system?
  - id: employee_batch_fetch
    intent: Fetch employees by profile id
    question: Can I fetch several employee profiles at once by their profile id?
  - id: list_employee_role_match_score
    intent: List employees' match scores against roles
    question: How well do my employees match their current roles?
  - id: list_employee_matched_positions
    intent: List recommended jobs for an employee
    question: What jobs are recommended for a given employee?
  - id: get_employee_by_id
    intent: Get an employee profile
    question: How do I look up one employee's profile by id?
  - id: patch_employee
    intent: Update an employee's profile
    question: How do I change an employee's manager or location in Eightfold?
  - id: update_employee
    intent: Update an employee profile
    question: How do I change an employee's title or job code?
  phrasing_ops: 12
  slug: eightfold-ai-employee-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Employee Role API from Eightfold AI — 2 operation(s) for employee role.
  name: Eightfold AI Employee Role API
  phrasing_intents:
  - id: create_employee_role
    intent: Create an employee role
    question: How do I create a new employee role with skill proficiencies?
  - id: get_employee_role_by_id
    intent: Get an employee role
    question: What skill proficiencies does a given employee role have?
  phrasing_ops: 2
  slug: eightfold-ai-employee-role-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Entity Changelog API from Eightfold AI — 1 operation(s) for entity changelog.
  name: Eightfold AI Entity Changelog API
  phrasing_intents:
  - id: list_entity_changelog_changelog
    intent: List entity IDs changed in a time window
    question: Which profiles were changed between two timestamps?
  phrasing_ops: 1
  slug: eightfold-ai-entity-changelog-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Entity Profile Application API from Eightfold AI — 3 operation(s) for entity profile application.
  name: Eightfold AI Entity Profile Application API
  phrasing_intents:
  - id: list_entity_profile_application
    intent: List entity profile applications
    question: Which entity profile applications exist for a planned event?
  - id: entity_profile_application_batch_fetch
    intent: Fetch several entity profile applications
    question: Can I fetch up to 100 entity profile applications by id at once?
  - id: get_entity_profile_application_by_id
    intent: Get one entity profile application
    question: How do I read a single entity profile application by id?
  phrasing_ops: 3
  slug: eightfold-ai-entity-profile-application-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Event Candidate Activity API from Eightfold AI — 3 operation(s) for event candidate activity.
  name: Eightfold AI Event Candidate Activity API
  phrasing_intents:
  - id: list_event_candidate_activity
    intent: List candidate event activities
    question: What activities have been logged for a candidate on a planned event?
  - id: event_candidate_activity_batch_fetch
    intent: Fetch candidate event activities by id
    question: Can I fetch several candidate event activities by their ids in one request?
  - id: get_event_candidate_activity_by_id
    intent: Get one candidate event activity
    question: How do I read a single candidate event activity by its id?
  phrasing_ops: 3
  slug: eightfold-ai-event-candidate-activity-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Events API from Eightfold AI — 3 operation(s) for events.
  name: Eightfold AI Events API
  phrasing_intents:
  - id: list_events_planned_events
    intent: List planned events
    question: What planned events are scheduled for a candidate?
  - id: events_batch_fetch
    intent: Fetch several planned events at once
    question: Can I fetch up to 100 planned events by id in one call?
  - id: get_events_planned_events_by_id
    intent: Get one planned event
    question: How do I look up a single planned event by its id?
  phrasing_ops: 3
  slug: eightfold-ai-events-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext AI Interview API from Eightfold AI — 3 operation(s) for ext ai interview.
  name: Eightfold AI Ext AI Interview API
  phrasing_intents:
  - id: list_ext_ai_interview_guides
    intent: List external interview guides
    question: What interview guides are available for my external system?
  - id: list_ext_ai_interview_interview_feedback_link
    intent: Get an interview feedback portal link
    question: Where can a candidate submit interview feedback for a job?
  - id: create_ext_ai_interview_schedule_interview
    intent: Schedule an interview via external AI
    question: How do I schedule an interview through an external AI interview system?
  phrasing_ops: 3
  slug: eightfold-ai-ext-ai-interview-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Booking API from Eightfold AI — 2 operation(s) for ext booking.
  name: Eightfold AI Ext Booking API
  phrasing_intents:
  - id: create_external_booking_ext_bookings
    intent: Create an external booking
    question: How do I book an employee's capacity from an external system?
  - id: get_external_booking_ext_bookings_by_id
    intent: Get an external booking
    question: What status and dates does an external booking have?
  - id: patch_external_booking_ext_bookings
    intent: Patch an external booking
    question: Can I change just the status of an external booking?
  - id: update_external_booking_ext_bookings
    intent: Replace an external booking
    question: How do I fully replace an external booking's details?
  - id: delete_external_booking_ext_bookings
    intent: Delete an external booking
    question: How do I remove an external booking?
  phrasing_ops: 5
  slug: eightfold-ai-ext-booking-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Demand API from Eightfold AI — 3 operation(s) for ext demand.
  name: Eightfold AI Ext Demand API
  phrasing_intents:
  - id: create_external_demand_ext_demands
    intent: Create an external demand
    question: How do I import a demand from an external system as an external demand?
  - id: list_external_demand_ext_demands
    intent: List external demands from the external system
    question: How do I pull external demands from the external system into Eightfold?
  - id: get_external_demand_ext_demands_by_id
    intent: Get an external demand
    question: How do I look up one external demand by its external ID?
  - id: patch_external_demand_ext_demands
    intent: Patch an external demand
    question: How do I change just the title of an external demand?
  - id: update_external_demand_ext_demands
    intent: Replace an external demand
    question: How do I fully overwrite an external demand with new values?
  - id: delete_external_demand_ext_demands
    intent: Delete an external demand
    question: How do I remove an external demand from the external system?
  - id: create_external_demand_employee_create_or_advance_application_stage
    intent: Create or advance an employee's application stage
    question: How do I move an employee's application to a new stage?
  phrasing_ops: 7
  slug: eightfold-ai-ext-demand-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Ext Demand Org Unit API from Eightfold AI — 2 operation(s) for ext demand org unit.
  name: Eightfold AI Ext Demand Org Unit API
  phrasing_intents:
  - id: create_external_demand_org_unit_ext_demand_org_units
    intent: Create an external demand org unit
    question: How do I map a program or project from my external system as a demand org unit?
  - id: get_external_demand_org_unit_ext_demand_org_units_by_id
    intent: Get an external demand org unit
    question: What are the details of an external demand org unit?
  - id: patch_external_demand_org_unit_ext_demand_org_units
    intent: Update an external demand org unit
    question: How do I change the status of an external demand org unit?
  phrasing_ops: 3
  slug: eightfold-ai-ext-demand-org-unit-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Foundational Data API from Eightfold AI — 2 operation(s) for foundational data.
  name: Eightfold AI Foundational Data API
  phrasing_intents:
  - id: list_foundational_data
    intent: List foundational data objects
    question: What foundational data objects exist in the ATS?
  - id: create_foundational_data
    intent: Create a foundational data object
    question: How do I create a foundational data object for an org unit?
  - id: get_foundational_data_by_id
    intent: Get a foundational data object
    question: How do I look up one foundational data object by external ID?
  - id: patch_foundational_data
    intent: Update a foundational data object
    question: How do I change the status of an existing foundational data object?
  phrasing_ops: 4
  slug: eightfold-ai-foundational-data-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Hiring Company API from Eightfold AI — 1 operation(s) for hiring company.
  name: Eightfold AI Hiring Company API
  phrasing_intents:
  - id: get_workforce_exchange_hiring_company_hiring_company_by_id
    intent: Get a hiring company's profile
    question: What details are stored for a hiring company on the Workforce Exchange?
  - id: patch_workforce_exchange_hiring_company_hiring_company
    intent: Update a hiring company's profile
    question: How do I change a hiring company's status or reject it?
  phrasing_ops: 2
  slug: eightfold-ai-hiring-company-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Holiday API from Eightfold AI — 3 operation(s) for holiday.
  name: Eightfold AI Holiday API
  phrasing_intents:
  - id: create_holiday
    intent: Create a holiday
    question: How do I add a new public holiday for a region?
  - id: list_holiday
    intent: List holidays
    question: What holidays are observed in a given region?
  - id: holiday_batch_fetch
    intent: Fetch several holidays by ID
    question: Can I fetch multiple holidays at once by their IDs?
  - id: get_holiday_by_id
    intent: Get a holiday
    question: What date and type does a specific holiday have?
  - id: patch_holiday
    intent: Patch a holiday
    question: Can I change just a holiday's name or region without resending everything?
  - id: update_holiday
    intent: Replace a holiday
    question: How do I replace a holiday's date and type in full?
  - id: delete_holiday
    intent: Delete a holiday
    question: How do I delete a holiday?
  phrasing_ops: 7
  slug: eightfold-ai-holiday-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The HRIS Employee API from Eightfold AI — 2 operation(s) for hris employee.
  name: Eightfold AI HRIS Employee API
  phrasing_intents:
  - id: list_HRIS_employee_hris_employees
    intent: List employees from an HR system
    question: How do I pull all the employee profiles from an HR system?
  - id: get_HRIS_employee_hris_employees_by_id
    intent: Get an employee from an HR system
    question: How do I look up one employee's profile by email or ID?
  phrasing_ops: 2
  slug: eightfold-ai-hris-employee-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Insights API from Eightfold AI — 3 operation(s) for insights.
  name: Eightfold AI Insights API
  phrasing_intents:
  - id: list_insights_employees
    intent: Get employee diversity insights
    question: What diversity metrics does Eightfold report for my employees?
  - id: list_insights_profile_insights
    intent: Get profile insights for candidates
    question: What profile insights are available for my candidates?
  - id: create_insights_talent_traits
    intent: Query talent traits
    question: How do I find talent traits for a given title or seniority?
  phrasing_ops: 3
  slug: eightfold-ai-insights-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The JIE API from Eightfold AI — 3 operation(s) for jie.
  name: Eightfold AI JIE API
  phrasing_intents:
  - id: list_JIE_insights
    intent: Get succession plan information
    question: What succession plan information is available for my group?
  - id: create_JIE_roles
    intent: Create a role in the JIE system
    question: How do I create a new role with a title and experience?
  - id: list_JIE_roles
    intent: List roles in the JIE system
    question: Which roles are configured in the JIE system?
  - id: get_JIE_roles_by_id
    intent: Get a JIE role
    question: What are the details of a specific role?
  - id: update_JIE_roles
    intent: Update a JIE role
    question: How do I change the experience or education requirements on an existing role?
  - id: delete_JIE_roles
    intent: Delete a JIE role
    question: How do I delete a role from the JIE system?
  phrasing_ops: 6
  slug: eightfold-ai-jie-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Join Talent Pool API from Eightfold AI — 1 operation(s) for join talent pool.
  name: Eightfold AI Join Talent Pool API
  phrasing_intents:
  - id: create_talent_pool
    intent: Add a candidate to a talent pool
    question: How do I add a candidate to a talent pool so they get job matches?
  phrasing_ops: 1
  slug: eightfold-ai-join-talent-pool-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Offer API from Eightfold AI — 3 operation(s) for offer.
  name: Eightfold AI Offer API
  phrasing_intents:
  - id: list_offer
    intent: List offers
    question: Which offers have been made to candidates in the ATS?
  - id: create_offer
    intent: Create a draft offer for a candidate
    question: How do I create a draft offer for a candidate on a position?
  - id: patch_offer_ats_positions
    intent: Upsert an offer by ATS IDs
    question: Can I create or update an offer using only the ATS candidate and position IDs?
  - id: get_offer_by_id
    intent: Get an offer
    question: How do I view all details of one offer?
  - id: patch_offer
    intent: Update an offer's fields
    question: How do I change the salary or bonus on an existing offer?
  - id: delete_offer
    intent: Delete a draft offer
    question: Can I delete a draft offer that hasn't progressed yet?
  phrasing_ops: 6
  slug: eightfold-ai-offer-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Org Unit API from Eightfold AI — 1 operation(s) for org unit.
  name: Eightfold AI Org Unit API
  phrasing_intents:
  - id: list_org_unit
    intent: List org units
    question: How do I list all org units in an account?
  phrasing_ops: 1
  slug: eightfold-ai-org-unit-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Performance Feedback API from Eightfold AI — 4 operation(s) for performance feedback.
  name: Eightfold AI Performance Feedback API
  phrasing_intents:
  - id: list_careerhub_performance_feedback
    intent: List performance feedback for a candidate
    question: How do I see the performance feedback given for a candidate?
  - id: create_careerhub_provide
    intent: Give performance feedback on a candidate
    question: How do I submit performance feedback for a candidate?
  - id: create_careerhub_request
    intent: Request performance feedback from reviewers
    question: How do I ask colleagues to give performance feedback on a candidate?
  - id: get_careerhub_performance_feedback_by_id
    intent: Get one performance feedback
    question: How do I fetch a single performance feedback review?
  phrasing_ops: 4
  slug: eightfold-ai-performance-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Position API from Eightfold AI — 8 operation(s) for position.
  name: Eightfold AI Position API
  phrasing_intents:
  - id: list_employee_matched_positions
    intent: List jobs recommended to an employee
    question: Which jobs does the Career Hub recommend to a specific employee?
  - id: list_profile_applicants
    intent: List applicants for a position
    question: Who are the applicants for a given job opening?
  - id: list_position
    intent: Search and list job openings
    question: How do I find job openings by title or description?
  - id: create_position
    intent: Create a new job opening
    question: How do I add a new job opening to Eightfold?
  - id: get_position_apply_form_questions_by_id
    intent: Get the apply form for a position
    question: What questions does a candidate see when applying to a job?
  - id: position_batch_fetch
    intent: Fetch several positions by ID
    question: Can I fetch up to 100 positions in one request?
  - id: get_position_by_id
    intent: Get a job opening's details
    question: What are the full details of one job opening?
  - id: update_position
    intent: Replace a job opening's details
    question: Does updating a position overwrite fields I leave out?
  phrasing_ops: 11
  slug: eightfold-ai-position-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile API from Eightfold AI — 8 operation(s) for profile.
  name: Eightfold AI Profile API
  phrasing_intents:
  - id: list_profile
    intent: Search and list candidate profiles
    question: How do I find profiles matching a job title or company?
  - id: create_profile
    intent: Create a candidate profile
    question: How do I add a new candidate profile with a resume?
  - id: profile_batch_fetch
    intent: Fetch several profiles by ID
    question: Can I fetch up to 100 profiles in one request?
  - id: get_profile_by_id
    intent: Get a candidate profile
    question: How do I view one candidate's full profile?
  - id: update_profile
    intent: Replace a candidate profile
    question: Does updating a profile overwrite fields I leave out?
  - id: delete_profile
    intent: Delete a candidate profile
    question: How do I permanently delete a candidate profile?
  - id: patch_profile
    intent: Patch a candidate profile
    question: Can I change just a candidate's email without resending the whole profile?
  - id: create_profile_stages
    intent: Advance a candidate's application stage
    question: How do I move a candidate to the next interview stage?
  phrasing_ops: 12
  slug: eightfold-ai-profile-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Application API from Eightfold AI — 3 operation(s) for profile application.
  name: Eightfold AI Profile Application API
  phrasing_intents:
  - id: list_profile_application
    intent: List profile applications
    question: Which applications has a candidate submitted to a position?
  - id: profile_application_batch_fetch
    intent: Fetch several profile applications at once
    question: Can I fetch a batch of profile applications by id in one call?
  - id: get_profile_application_by_id
    intent: Get one profile application
    question: How do I see the full details of a single application?
  phrasing_ops: 3
  slug: eightfold-ai-profile-application-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Feedback API from Eightfold AI — 3 operation(s) for profile feedback.
  name: Eightfold AI Profile Feedback API
  phrasing_intents:
  - id: list_profile_feedback
    intent: List profile feedbacks
    question: What feedback has been given on a candidate's profile?
  - id: profile_feedback_batch_fetch
    intent: Fetch several profile feedbacks at once
    question: Can I fetch many profile feedbacks in one request?
  - id: get_profile_feedback_by_id
    intent: Get one profile feedback
    question: What does a single profile feedback contain?
  phrasing_ops: 3
  slug: eightfold-ai-profile-feedback-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Note API from Eightfold AI — 3 operation(s) for profile note.
  name: Eightfold AI Profile Note API
  phrasing_intents:
  - id: list_profile_note
    intent: List notes on a candidate profile
    question: How do I see all notes left on a candidate's profile?
  - id: create_profile_note
    intent: Add a note to a candidate profile
    question: How do I leave a note on a candidate's profile?
  - id: profile_note_batch_fetch
    intent: Fetch several profile notes by ID
    question: Can I fetch a batch of profile notes from a list of IDs?
  - id: get_profile_note_by_id
    intent: Get one profile note
    question: How do I read a single note on a candidate's profile?
  phrasing_ops: 4
  slug: eightfold-ai-profile-note-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Profile Tag API from Eightfold AI — 3 operation(s) for profile tag.
  name: Eightfold AI Profile Tag API
  phrasing_intents:
  - id: list_profile_tag
    intent: List profile tags
    question: Which profile tags have been applied to a candidate?
  - id: create_profile_tag
    intent: Tag a candidate profile
    question: How do I tag a candidate profile with a skill or experience?
  - id: profile_tag_batch_fetch
    intent: Fetch several profile tags at once
    question: Can I fetch many profile tags by their IDs in one call?
  - id: get_profile_tag_by_id
    intent: Get one profile tag
    question: What attributes does a single profile tag have?
  phrasing_ops: 4
  slug: eightfold-ai-profile-tag-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Question API from Eightfold AI — 2 operation(s) for question.
  name: Eightfold AI Question API
  phrasing_intents:
  - id: list_question_options
    intent: List state and region options for a country
    question: What states or regions are valid for a candidate's location in a given country?
  - id: get_question_template_by_id
    intent: Get a question template for a form
    question: How do I fetch the questions and metadata for a form template?
  phrasing_ops: 2
  slug: eightfold-ai-question-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Succession Plan API from Eightfold AI — 8 operation(s) for succession plan.
  name: Eightfold AI Succession Plan API
  phrasing_intents:
  - id: list_succession_plan
    intent: List succession plans
    question: Which positions have succession plans in CareerHub?
  - id: create_succession_plan
    intent: Create a succession plan
    question: How do I create a succession plan for a critical role?
  - id: get_succession_plan_by_id
    intent: Get a succession plan
    question: Who are the incumbents and successors on a succession plan?
  - id: delete_succession_plan
    intent: Delete a succession plan
    question: Can I delete a succession plan by position ID?
  - id: patch_succession_plan
    intent: Update succession plan metadata
    question: Can I rename a succession plan or change its description?
  - id: create_succession_plan_caretakers
    intent: Add a caretaker to a succession plan
    question: How do I add an employee as a caretaker on a succession plan?
  - id: delete_succession_plan_caretakers
    intent: Remove a caretaker from a succession plan
    question: Can I remove a caretaker from a succession plan?
  - id: list_succession_plan_incumbents
    intent: List incumbents on a succession plan
    question: Who currently holds the position in a succession plan?
  phrasing_ops: 12
  slug: eightfold-ai-succession-plan-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Upskill Plan Assignment API from Eightfold AI — 3 operation(s) for upskill plan assignment.
  name: Eightfold AI Upskill Plan Assignment API
  phrasing_intents:
  - id: list_careerhub_upskill_plan_assignment
    intent: List upskilling plan assignments for a profile
    question: Which upskilling plans have been assigned to a candidate?
  - id: create_careerhub_upskill_plan_assignment
    intent: Assign an upskilling plan to an employee
    question: How do I assign a new upskilling plan to an employee from an external system?
  - id: get_careerhub_ext_by_id
    intent: Get an upskilling plan by external id
    question: Can I fetch an upskilling plan using the external id I assigned?
  - id: patch_careerhub_ext
    intent: Update an upskilling plan by external id
    question: Can I change the duration or target date of an upskilling plan using my external id?
  - id: delete_careerhub_ext
    intent: Delete an upskilling plan by external id
    question: How do I delete an upskilling plan using the external id I assigned?
  - id: get_careerhub_upskill_plan_assignment_by_id
    intent: Get an upskilling plan assignment
    question: Can I fetch an upskilling plan assignment by its internal id?
  - id: patch_careerhub_upskill_plan_assignment
    intent: Update an upskilling plan assignment
    question: Can I change the skills or target date of an upskilling plan assignment?
  - id: delete_careerhub_upskill_plan_assignment
    intent: Delete an upskilling plan assignment
    question: How do I delete an upskilling plan assignment by its internal id?
  phrasing_ops: 8
  slug: eightfold-ai-upskill-plan-assignment-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Upskill Plan Template API from Eightfold AI — 3 operation(s) for upskill plan template.
  name: Eightfold AI Upskill Plan Template API
  phrasing_intents:
  - id: list_upskill_plan_template
    intent: List upskilling plan templates
    question: Which upskilling plan templates exist in my CareerHub tenant?
  - id: create_upskill_plan_template
    intent: Create an upskilling plan template
    question: How do I import an upskilling plan from an external system?
  - id: get_upskill_plan_template_ext_by_id
    intent: Get an upskilling plan template by external id
    question: How do I fetch an upskilling plan template using my own external id?
  - id: patch_upskill_plan_template_ext
    intent: Update an upskilling plan template by external id
    question: How do I rename an upskilling plan template using its external id?
  - id: delete_upskill_plan_template_ext
    intent: Delete an upskilling plan template by external id
    question: How do I delete an upskilling plan template using my external id?
  - id: get_upskill_plan_template_by_id
    intent: Get an upskilling plan template by plan ID
    question: Can I fetch a single upskilling plan template using its internal planId?
  - id: patch_upskill_plan_template
    intent: Update an upskilling plan template
    question: How do I rename a plan template?
  - id: delete_upskill_plan_template
    intent: Delete an upskilling plan template by plan ID
    question: Can I delete a plan template using its internal planId?
  phrasing_ops: 8
  slug: eightfold-ai-upskill-plan-template-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Calendar Event API from Eightfold AI — 3 operation(s) for user calendar event.
  name: Eightfold AI User Calendar Event API
  phrasing_intents:
  - id: list_user_calendar_event
    intent: List calendar events for a candidate
    question: Which interviews or meetings are scheduled for a candidate?
  - id: user_calendar_event_batch_fetch
    intent: Fetch several calendar events by id
    question: Can I fetch a batch of calendar events by their ids?
  - id: get_user_calendar_event_by_id
    intent: Get a calendar event
    question: What are the details of one calendar event?
  phrasing_ops: 3
  slug: eightfold-ai-user-calendar-event-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Campaign API from Eightfold AI — 3 operation(s) for user campaign.
  name: Eightfold AI User Campaign API
  phrasing_intents:
  - id: list_user_campaign
    intent: List user campaigns
    question: Which user campaigns exist in Eightfold?
  - id: user_campaign_batch_fetch
    intent: Fetch several user campaigns at once
    question: Can I fetch up to 100 user campaigns by id in one call?
  - id: get_user_campaign_by_id
    intent: Get one user campaign
    question: How do I read a single user campaign by its id?
  phrasing_ops: 3
  slug: eightfold-ai-user-campaign-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Groups API from Eightfold AI — 4 operation(s) for user groups.
  name: Eightfold AI User Groups API
  phrasing_intents:
  - id: create_user_group
    intent: Create a user group
    question: How do I create a user group for a product line?
  - id: list_user_group
    intent: List user groups
    question: Which user groups exist in my tenant?
  - id: get_user_group_by_id
    intent: Get a user group and its member counts
    question: How many members does a user group have?
  - id: delete_user_group
    intent: Delete a user group
    question: What happens to users when I delete a user group?
  - id: patch_user_group
    intent: Update a user group
    question: How do I rename a user group?
  - id: create_user_group_users
    intent: Assign users to a user group
    question: How do I add users to a user group?
  - id: list_user_group_users
    intent: List members of a user group
    question: Who are the members of a user group?
  - id: delete_user_group_users
    intent: Remove an assigned member from a user group
    question: How do I remove a user from a user group?
  phrasing_ops: 8
  slug: eightfold-ai-user-groups-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The User Message API from Eightfold AI — 3 operation(s) for user message.
  name: Eightfold AI User Message API
  phrasing_intents:
  - id: list_user_message
    intent: List user messages
    question: What messages has a candidate received in a campaign?
  - id: user_message_batch_fetch
    intent: Fetch several user messages by id
    question: Can I fetch up to 100 user messages by their ids in one call?
  - id: get_user_message_by_id
    intent: Get one user message
    question: How do I read a single user message by its id?
  phrasing_ops: 3
  slug: eightfold-ai-user-message-api
- baseURL: https://app.eightfold.ai
  baseurl_source: declared
  description: The Users API from Eightfold AI — 3 operation(s) for users.
  name: Eightfold AI Users API
  phrasing_intents:
  - id: list_user_login_users
    intent: List users
    question: Who are the users in Eightfold?
  - id: create_user_login_users
    intent: Create a user
    question: How do I add a new user with an email and name?
  - id: user_login_batch_fetch
    intent: Fetch users by ID
    question: Can I fetch several users at once by their IDs?
  - id: get_user_login_users_by_id
    intent: Get a user
    question: How do I look up one user by ID?
  - id: delete_user_login_users
    intent: Delete a user
    question: How do I delete a user?
  - id: patch_user_login_users
    intent: Update a user's roles or groups
    question: How do I change a user's roles or groups?
  phrasing_ops: 6
  slug: eightfold-ai-users-api
artifact_total: 134
common:
- group: other
  href: https://artifacts.apis.io/eightfold-ai/capabilities/eightfold-ai-capability-edges.yml
  title: Eightfold AI Business Capability Map
  type: CapabilityMap
  url: capabilities/eightfold-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/agentic-access/eightfold-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eightfold-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/rules/eightfold-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eightfold-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/json-ld/eightfold-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eightfold-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eightfold-ai/vocabulary/eightfold-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eightfold-ai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/eightfold-ai/changelog/eightfold-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eightfold-ai-changelog.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/hosts/eightfold-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eightfold-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/integrations/eightfold-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eightfold-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/vendors/eightfold-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eightfold-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/eightfold-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.eightfold.ai/site/terms
- group: company
  title: ''
  type: Newsroom
  url: https://eightfold.ai/company/press/
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/plans/eightfold-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eightfold-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eightfold-ai/rate-limits/eightfold-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eightfold-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/finops/eightfold-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/eightfold-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eightfold-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eightfold-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eightfold.ai
- group: other
  title: ''
  type: Products
  url: https://eightfold.ai/products/
- group: other
  title: ''
  type: Marketplace
  url: https://app.eightfold.ai/app_marketplace/
- group: operate
  title: ''
  type: Community
  url: https://community.eightfold.ai/
- group: company
  title: ''
  type: Blog
  url: https://eightfold.ai/engineering-blog/
- group: operate
  title: ''
  type: Contact
  url: https://eightfold.ai/company/contact-us/
- group: agent
  title: ''
  type: LlmsText
  url: https://eightfold.ai/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.eightfold.ai
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.eightfold.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.eightfold.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.eightfold.ai/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EightfoldAI
- group: start
  title: ''
  type: Login
  url: https://app.eightfold.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eightfold.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://eightfold.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eightfold.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.eightfold.ai/changelog/eightfold-api-release-notes
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/llms/eightfold-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eightfold-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/authentication/eightfold-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eightfold-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/scopes/eightfold-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eightfold-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/conventions/eightfold-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eightfold-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/conformance/eightfold-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eightfold-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/lifecycle/eightfold-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eightfold-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/mcp/eightfold-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eightfold-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eightfold-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/data-model/eightfold-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eightfold-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: Packages
  url: packages/eightfold-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/eightfold-ai/packages/eightfold-ai-packages.yml
  title: ''
  type: Components
  url: packages/eightfold-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/eightfold-ai/security/eightfold-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eightfold-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/terms/eightfold-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eightfold-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/privacy/eightfold-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eightfold-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eightfold-ai/compliance/eightfold-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eightfold-ai-compliance.yml
- group: docs
  href: https://artifacts.apis.io/eightfold-ai/ai-preferences/eightfold-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eightfold-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eightfold-ai/data-license/eightfold-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eightfold-ai-data-license.yml
created: '2026-05-23'
description: Eightfold AI is an agentic Talent Intelligence Platform that combines enterprise HR data with insights from more than a billion career profiles to power talent acquisition, talent management, workforce planning, internal mobility, resource management, and AI-driven interviewing. The platform is delivered as enterprise SaaS with sales-led onboarding; APIs and ATS/HRIS integrations are exposed to customers and certified partners (e.g. Oracle Fusion Cloud Recruiting) under contract rather than via a public, self-serve developer portal.
finops:
- has_sources: false
  method: generated
  name: Eightfold AI Finops
  primary_unit: ''
  service_category: API
  slug: eightfold-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eightfold-ai.png
json_schemas:
- name: ApprovalWorkflowSchema
  property_count: 9
  slug: eightfold-ai-approval-workflow-schema
- name: ATSPositionDataSchema
  property_count: 53
  slug: eightfold-ai-atsposition-data-schema
- name: BatchFetchEntityRequestSchema
  property_count: 1
  slug: eightfold-ai-batch-fetch-entity-request-schema
- name: BatchFetchMetaSchema
  property_count: 1
  slug: eightfold-ai-batch-fetch-meta-schema
- name: BookingSchema
  property_count: 18
  slug: eightfold-ai-booking-schema
- name: CareerNavigatorRecommendedCourseSchema
  property_count: 11
  slug: eightfold-ai-career-navigator-recommended-course-schema
- name: CareerNavigatorSearchResponseSchema
  property_count: 2
  slug: eightfold-ai-career-navigator-search-response-schema
- name: CareerPlannerRecommendedCourseSchema
  property_count: 8
  slug: eightfold-ai-career-planner-recommended-course-schema
- name: CareerPlannerRoleSchema
  property_count: 3
  slug: eightfold-ai-career-planner-role-schema
- name: CareerPlannerSkillGapSchema
  property_count: 2
  slug: eightfold-ai-career-planner-skill-gap-schema
- name: CommentBatchFetchByEntityIdsRequestSchema
  property_count: 2
  slug: eightfold-ai-comment-batch-fetch-by-entity-ids-request-schema
- name: CommentBatchFetchByExternalEntityIdsRequestSchema
  property_count: 2
  slug: eightfold-ai-comment-batch-fetch-by-external-entity-ids-request-schema
- name: CommentSchema
  property_count: 10
  slug: eightfold-ai-comment-schema
- name: CourseSchema
  property_count: 20
  slug: eightfold-ai-course-schema
- name: CreateATSProfileSchema
  property_count: 44
  slug: eightfold-ai-create-atsprofile-schema
- name: CreateOrUpdateOfferSchema
  property_count: 47
  slug: eightfold-ai-create-or-update-offer-schema
- name: DataTransactionSchema
  property_count: 1
  slug: eightfold-ai-data-transaction-schema
- name: DeleteCommentsByEntityIdResponseSchema
  property_count: 4
  slug: eightfold-ai-delete-comments-by-entity-id-response-schema
- name: DemandSchema
  property_count: 22
  slug: eightfold-ai-demand-schema
- name: EmailDeliveryFeedbackSchema
  property_count: 5
  slug: eightfold-ai-email-delivery-feedback-schema
- name: EmployeeDiversityInsightsSchema
  property_count: 2
  slug: eightfold-ai-employee-diversity-insights-schema
- name: EmployeeRoleSchema
  property_count: 16
  slug: eightfold-ai-employee-role-schema
- name: EmployeeSchema
  property_count: 76
  slug: eightfold-ai-employee-schema
- name: EntityProfileApplicationSchema
  property_count: 16
  slug: eightfold-ai-entity-profile-application-schema
- name: EventCandidateActivitySchema
  property_count: 13
  slug: eightfold-ai-event-candidate-activity-schema
- name: ExtBookingSchema
  property_count: 15
  slug: eightfold-ai-ext-booking-schema
- name: ExtDemandDataSchema
  property_count: 32
  slug: eightfold-ai-ext-demand-data-schema
- name: ExtDemandEmployeeCreateOrAdvanceApplicationStageSchema
  property_count: 8
  slug: eightfold-ai-ext-demand-employee-create-or-advance-application-stage-schema
- name: ExtDemandOrgUnitSchema
  property_count: 16
  slug: eightfold-ai-ext-demand-org-unit-schema
- name: ExternalJIERoleSchema
  property_count: 16
  slug: eightfold-ai-external-jierole-schema
- name: ExternalProfileSchema
  property_count: 65
  slug: eightfold-ai-external-profile-schema
- name: ExternalRoleSchema
  property_count: 9
  slug: eightfold-ai-external-role-schema
- name: FetchCommentsByEntityIdsResponseSchema
  property_count: 3
  slug: eightfold-ai-fetch-comments-by-entity-ids-response-schema
- name: FetchCommentsByExternalEntityIdsResponseSchema
  property_count: 4
  slug: eightfold-ai-fetch-comments-by-external-entity-ids-response-schema
- name: FoundationalDataCreateRequestSchema
  property_count: 8
  slug: eightfold-ai-foundational-data-create-request-schema
- name: FoundationalDataPatchRequestSchema
  property_count: 6
  slug: eightfold-ai-foundational-data-patch-request-schema
- name: FoundationalDataResponseSchema
  property_count: 10
  slug: eightfold-ai-foundational-data-response-schema
- name: HiringCompanySchema
  property_count: 14
  slug: eightfold-ai-hiring-company-schema
- name: HolidaySchema
  property_count: 11
  slug: eightfold-ai-holiday-schema
- name: HRISEmployeeSchema
  property_count: 63
  slug: eightfold-ai-hrisemployee-schema
- name: InsightsSchema
  property_count: 2
  slug: eightfold-ai-insights-schema
- name: JIEInsightsSchema
  property_count: 1
  slug: eightfold-ai-jieinsights-schema
- name: LocationOptionSchema
  property_count: 2
  slug: eightfold-ai-location-option-schema
- name: MatchingDemandsSchema
  property_count: 6
  slug: eightfold-ai-matching-demands-schema
- name: MetaSchema
  property_count: 3
  slug: eightfold-ai-meta-schema
- name: ModifiedEntityIdSchema
  property_count: 1
  slug: eightfold-ai-modified-entity-id-schema
- name: NoteCreateRequestSchema
  property_count: 4
  slug: eightfold-ai-note-create-request-schema
- name: Note
  property_count: 7
  slug: eightfold-ai-note
- name: OrgUnitSchema
  property_count: 16
  slug: eightfold-ai-org-unit-schema
- name: PerformanceFeedbackProvideSchema
  property_count: 4
  slug: eightfold-ai-performance-feedback-provide-schema
- name: PerformanceFeedbackRequestSchema
  property_count: 6
  slug: eightfold-ai-performance-feedback-request-schema
- name: PerformanceFeedbackSchema
  property_count: 29
  slug: eightfold-ai-performance-feedback-schema
- name: PlannedEventSchema
  property_count: 28
  slug: eightfold-ai-planned-event-schema
- name: PlannedEventsSchema
  property_count: 2
  slug: eightfold-ai-planned-events-schema
- name: ProfileApplicationSchema
  property_count: 30
  slug: eightfold-ai-profile-application-schema
- name: ProfileFeedbackSchema
  property_count: 29
  slug: eightfold-ai-profile-feedback-schema
- name: ProfileSuggestSkillSchema
  property_count: 1
  slug: eightfold-ai-profile-suggest-skill-schema
- name: QuestionTemplateSchema
  property_count: 5
  slug: eightfold-ai-question-template-schema
- name: SuccessMessageSchema
  property_count: 1
  slug: eightfold-ai-success-message-schema
- name: SuccessionPlanSchema
  property_count: 15
  slug: eightfold-ai-succession-plan-schema
- name: SuccessionPlanSuccessorSchema
  property_count: 7
  slug: eightfold-ai-succession-plan-successor-schema
- name: TagCreateRequestSchema
  property_count: 3
  slug: eightfold-ai-tag-create-request-schema
- name: Tag
  property_count: 10
  slug: eightfold-ai-tag
- name: TalentPoolSchema
  property_count: 4
  slug: eightfold-ai-talent-pool-schema
- name: TalentTraitSchema
  property_count: 8
  slug: eightfold-ai-talent-trait-schema
- name: TalentTraitsRequestSchema
  property_count: 6
  slug: eightfold-ai-talent-traits-request-schema
jsonld:
- class_count: 120
  name: Eightfold Ai Context
  property_count: 535
  slug: eightfold-ai-context
layout: provider
modified: '2026-08-08'
name: Eightfold AI
nav: Providers
network: true
overview: 'Eightfold AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Approval Workflow API, Async API Status API, ATS Candidate API, and 52 more. Tagged areas include Talent Intelligence, Talent Acquisition, Talent Management, AI Interviewing, and Human Resources.


  The Eightfold AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eightfold AI''s developer surface includes changelog, engineering blog, documentation, API reference, getting-started guide, authentication, and 45 more developer resources.'
plans:
- name: Eightfold AI Plans Pricing
  plan_count: 1
  slug: eightfold-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Eightfold AI Rate Limits
  slug: eightfold-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Eightfold AI API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: eightfold-ai-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.29
      facet: regulatory
      mean: 18.8
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 57.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.08
  coverage:
    artifact_dirs: 40
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/eightfold-ai/eightfold-ai-2026-07-25T213004.png
security:
- kind: authentication
  name: Eightfold AI Authentication
  slug: eightfold-ai-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Eightfold AI Domain Security
  slug: eightfold-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eightfold AI Vulnerability Disclosure
  slug: eightfold-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Eightfold AI Trust Center
  slug: eightfold-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017
skill_count: 3
skills:
- name: Find internal mobility matches for an employee
  slug: eightfold-ai-employee-internal-mobility
  url: https://artifacts.apis.io/eightfold-ai/skills/eightfold-ai-employee-internal-mobility.md
- name: Match candidates to an open position
  slug: eightfold-ai-match-candidates-to-position
  url: https://artifacts.apis.io/eightfold-ai/skills/eightfold-ai-match-candidates-to-position.md
- name: Create a candidate profile and advance their application stage
  slug: eightfold-ai-source-and-advance-candidate
  url: https://artifacts.apis.io/eightfold-ai/skills/eightfold-ai-source-and-advance-candidate.md
slug: eightfold-ai
tags:
- Talent Intelligence
- Talent Acquisition
- Talent Management
- AI Interviewing
- Human Resources
- Workforce Planning
- AI Agents
website: https://eightfold.ai
---
