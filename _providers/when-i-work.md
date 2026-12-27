---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: When I Work Agentic Access
  operation_count: 119
  slug: when-i-work-agentic-access
  summary_line: 119 operations · 71 acting
api_count: 1
apis:
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'Accounts (aka Workplaces) are objects that define a business account with When I Work. Each user is associated with an account enabling them to access Shifts or other data. For more information about '
  name: When I Work Accounts API
  phrasing_intents:
  - id: get2Account
    intent: Get the account tied to my token
    question: Which account does my current login token belong to?
  - id: post2Account
    intent: Create a new account
    question: How do I create a new account for a company?
  - id: put2AccountById
    intent: Update an existing account
    question: How do I change the company name or timezone on an account?
  - id: post2AccountSettings
    intent: Update account settings
    question: Can I change the industry or employee count for my account?
  - id: get2AccountByIdAdmins
    intent: List admins of an account
    question: Who are the admins of a given account?
  phrasing_ops: 5
  slug: when-i-work-accounts-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'Annotations convey important information to all staff for the given schedules (locations) and date range. Any or none of the following tags may apply to an Annotation: * Time Off Not Allowed * Busines'
  name: When I Work Annotations API
  phrasing_intents:
  - id: get2Annotations
    intent: List shift annotations
    question: How do I list the business closed and announcement annotations on my schedule?
  - id: post2Annotations
    intent: Create a shift annotation
    question: How do I add a business-closed or announcement annotation to the schedule?
  - id: get2AnnotationsById
    intent: Get a shift annotation
    question: What title and message does a specific annotation have?
  - id: put2AnnotationsById
    intent: Update a shift annotation
    question: How do I change the message on an existing announcement annotation?
  - id: delete2AnnotationsById
    intent: Delete a shift annotation
    question: How do I remove an old announcement annotation?
  phrasing_ops: 5
  slug: when-i-work-annotations-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Set your availability preferences to let your employer know when you prefer to work and when you prefer not to work. For more information about using Availabilities, visit the [Help Center](https://he
  name: When I Work Availabilities API
  phrasing_intents:
  - id: get2Availabilityevents
    intent: List availability events
    question: Which employees are unavailable or preferred over a date range?
  - id: post2Availabilityevents
    intent: Create an availability event
    question: How do I mark myself unavailable for a shift?
  - id: get2AvailabilityeventsById
    intent: Get one availability event
    question: What are the details of a single availability event?
  - id: put2AvailabilityeventsById
    intent: Update an availability event
    question: How do I change the time of an existing availability event?
  - id: delete2AvailabilityeventsById
    intent: Delete an availability event
    question: How do I remove an availability event I no longer need?
  - id: post2AvailabilityeventsByIdExceptions
    intent: Add a one-time exception to a recurring availability event
    question: How do I mark a single shift as unavailable in the middle of a recurring schedule?
  phrasing_ops: 6
  slug: when-i-work-availabilities-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'The import API is used to import a variety of When I Work resources from user-provided CSV or Excel files. ### Import Types All available import types and their columns are listed here. Where possible'
  name: When I Work Import API
  phrasing_intents:
  - id: post2Import
    intent: Start a data import
    question: How do I import a schedule or employee file into When I Work?
  - id: get2ImportById
    intent: Check an import in progress
    question: Has my import finished yet?
  - id: post2ImportByIdPreview
    intent: Preview an import
    question: Can I see how my file will be mapped before finalizing the import?
  - id: post2ImportByIdFinalize
    intent: Finalize an import
    question: How do I complete the import once I've mapped the columns?
  phrasing_ops: 4
  slug: when-i-work-import-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Shift Bidding, also called “OpenShift Requests”, is an option within an OpenShift that allows employees to express interest in the shift. Management can then view who has requested to pick up the Open
  name: When I Work OpenShift Requests API
  phrasing_intents:
  - id: get2Openshiftapprovalrequests
    intent: List OpenShift approval requests
    question: Which employees asked to take an open shift at my location?
  - id: delete2OpenshiftapprovalrequestsByRequestId
    intent: Delete an OpenShift approval request
    question: Can I delete an entire OpenShift approval request?
  - id: get2OpenshiftapprovalrequestsByRequestId
    intent: Get an OpenShift approval request
    question: What are the details of one OpenShift approval request?
  - id: put2OpenshiftapprovalrequestsByRequestId
    intent: Update an OpenShift approval request
    question: Can I change the status of an open shift approval request?
  - id: delete2OpenshiftapprovarequestsByRequestIdUserRequests
    intent: Cancel one person's open shift request
    question: Can I cancel just one employee's request to take an open shift?
  phrasing_ops: 5
  slug: when-i-work-openshift-requests-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'Payrolls allows you to select a pay period date range and hours worked within that range. Default range if not supplied is today + 3 days. > Please note that payrolls cannot be created or deleted via '
  name: When I Work Payrolls API
  phrasing_intents:
  - id: get2Payrolls
    intent: List payroll periods and totals
    question: What pay periods were run in a date range?
  - id: get2PayrollsById
    intent: Get a payroll period
    question: How do I look up one pay period by ID?
  - id: put2PayrollsById
    intent: Update a payroll period
    question: Can I change the start or end date of a pay period?
  - id: get2PayrollsByIdStats
    intent: Get current hours statistics for a payroll
    question: How many hours are in a payroll period right now?
  - id: get2PayrollsNotices
    intent: List attendance notices
    question: What absences or late clock-ins have been flagged?
  phrasing_ops: 5
  slug: when-i-work-payrolls-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Positions (aka, job or duty) are used to define labor allocation. Users can be tagged (associated) with one or more Positions. When I Work uses this association for shift eligibility, Alert notificati
  name: When I Work Positions API
  phrasing_intents:
  - id: get2Positions
    intent: List positions
    question: What positions are set up in my account?
  - id: post2Positions
    intent: Create a position
    question: How do I add a new position like manager or barista?
  - id: get2PositionsById
    intent: Get a position
    question: What are the details of one position?
  - id: put2PositionsById
    intent: Update a position
    question: How do I rename or recolor an existing position?
  - id: delete2PositionsById
    intent: Delete a position
    question: How do I delete a position I no longer need?
  - id: put2PositionsBulk
    intent: Update several positions at once
    question: Can I update many positions in one request?
  phrasing_ops: 6
  slug: when-i-work-positions-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: A punch is an event where a user clocks in or clocks out. Punches can be managed to restrict where an employee can clock in/out and from what devices. If a user forgets to clock out, they will be allo
  name: When I Work Punch API
  phrasing_intents:
  - id: post2TimesClockin
    intent: Clock a user in
    question: How do I clock a team member in at a job site?
  - id: post2TimesClockout
    intent: Clock a user out
    question: How do I clock a team member out?
  - id: get2PunchState
    intent: Check a user's punch state
    question: Is a user currently clocked in?
  phrasing_ops: 3
  slug: when-i-work-punch-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Types of time off that can be selected when submitting a time off request. For more information about using Time Off Requests, visit the [Help Center](https://help.wheniwork.com/articles/requesting-ti
  name: When I Work Request Type API
  phrasing_intents:
  - id: get2Requesttypes
    intent: List time off request types
    question: What kinds of time off can employees request?
  - id: post2Requesttypes
    intent: Create or update time off request types
    question: How do I add a new type of time off request?
  - id: get2RequesttypesById
    intent: Get a time off request type
    question: How do I look up one time off request type by ID?
  - id: delete2RequesttypesById
    intent: Delete a time off request type
    question: How do I remove a time off request type?
  phrasing_ops: 4
  slug: when-i-work-request-type-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Schedule templates allow you to create a daily or weekly schedule that is reusable. If your schedules are very similar from day to day or week to week, use a template to save time and avoid creating s
  name: When I Work Schedule Templates API
  phrasing_intents:
  - id: get2Templates
    intent: List schedule templates
    question: What shift templates are set up in my account?
  - id: post2Templates
    intent: Create a schedule template
    question: How do I create a recurring shift pattern for a future schedule?
  - id: get2TemplatesById
    intent: Get a schedule template
    question: What shifts are in a particular schedule template?
  - id: put2TemplatesById
    intent: Update a schedule template
    question: How do I rename or edit an existing schedule template?
  - id: delete2TemplatesById
    intent: Delete a schedule template
    question: How do I remove a schedule template I no longer need?
  phrasing_ops: 5
  slug: when-i-work-schedule-templates-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Schedules are logical groupings of users that are working together. Schedules can be physical offices with addresses or logical groups like departments. Users can be tagged (associated) to one or more
  name: When I Work Schedules (Locations) API
  phrasing_intents:
  - id: get2Locations
    intent: List schedule locations
    question: Which locations are set up for scheduling?
  - id: post2Locations
    intent: Create a schedule location
    question: How do I add a new location to a schedule?
  - id: get2LocationsById
    intent: Get a schedule location
    question: What are the details of one schedule location?
  - id: put2LocationsById
    intent: Update a schedule location
    question: How do I change the address of an existing schedule location?
  - id: delete2LocationsById
    intent: Delete a schedule location
    question: How do I remove a schedule location I no longer need?
  phrasing_ops: 5
  slug: when-i-work-schedules-locations-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'When the Attendance setting is enabled to Ask Employees About Paid Rest Breaks the feedback on whether or not breaks were taken is provided here. Note: This endpoint requires the request header for w-'
  name: When I Work Shift Break - Paid Rest API
  phrasing_intents:
  - id: getV3ShiftBreakAudits
    intent: List paid rest break records
    question: Which employees took their paid rest breaks in a given shift?
  - id: postV3ShiftBreakAudits
    intent: Record a paid rest break
    question: How do I log that an employee took their paid rest break?
  - id: getV3ShiftBreakAuditsById
    intent: Get a paid rest break record
    question: What note was left on a specific paid rest break record?
  - id: deleteV3ShiftBreakAuditsById
    intent: Delete a paid rest break record
    question: How do I remove a paid rest break record?
  phrasing_ops: 4
  slug: when-i-work-shift-break-paid-rest-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Two types of breaks are provided. First; Scheduled Shift Breaks are break records associated with scheduled shifts. Second; Shift Breaks are break records associated with time worked. For Shift Breaks
  name: When I Work Shift Breaks API
  phrasing_intents:
  - id: getV3ScheduledBreaks
    intent: List scheduled shift breaks
    question: Which breaks are scheduled for a shift?
  - id: getV3ShiftBreaks
    intent: List actual shift breaks
    question: What breaks did an employee actually clock in for?
  - id: postV3ShiftBreaks
    intent: Record an actual shift break
    question: How do I record that an employee actually took a break?
  - id: getV3ShiftBreaksById
    intent: Get one actual shift break
    question: What are the start, end and length of a specific break?
  - id: patchV3ShiftBreaksById
    intent: Update an actual shift break
    question: Can I edit a break that was already recorded?
  - id: deleteV3ShiftBreaksById
    intent: Delete an actual shift break
    question: How do I remove a break an employee clocked in for by mistake?
  phrasing_ops: 6
  slug: when-i-work-shift-breaks-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'If you’re unable to work one of your shifts, you can give it to one of your coworkers (drop the shift) or trade shifts with one of your coworkers (swap shifts). For more information about using Shift '
  name: When I Work Shift Requests API
  phrasing_intents:
  - id: get2Swaps
    intent: List shift swap and drop requests
    question: Which shifts are people swapping or dropping right now?
  - id: post2Swaps
    intent: Create a shift swap or drop request
    question: How do I swap my shift with a coworker?
  - id: delete2SwapsBySwapId
    intent: Delete a shift request
    question: How do I cancel a shift swap request I posted?
  - id: get2SwapsBySwapId
    intent: Get a shift request
    question: What are the details of one shift swap request?
  - id: put2SwapsBySwapId
    intent: Accept, decline or cancel a shift request
    question: How do I accept a shift swap request?
  phrasing_ops: 5
  slug: when-i-work-shift-requests-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'Shift templates save you time when you need to schedule shifts that have a consistent start and end time. Instead of manually entering in custom shift details one-by-one, shift templates allow you to '
  name: When I Work Shift Templates (Blocks) API
  phrasing_intents:
  - id: get2Blocks
    intent: List shift templates
    question: What shift templates are set up in my account?
  - id: post2Blocks
    intent: Create a shift template
    question: How do I create a recurring shift template?
  - id: get2BlocksById
    intent: Get a shift template
    question: How do I look up one shift template by ID?
  - id: put2BlocksById
    intent: Update a shift template
    question: How do I change the breaks on an existing shift template?
  - id: delete2BlocksById
    intent: Delete shift templates
    question: How do I delete a shift template I no longer need?
  phrasing_ops: 5
  slug: when-i-work-shift-templates-blocks-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Shifts provide the basis for scheduling. Many other objects, including Schedules (aka Locations), Positions, Sites, Users, Tasks, and Tags all link through Shifts. For more information about how to us
  name: When I Work Shifts API
  phrasing_intents:
  - id: get2Shifts
    intent: List shifts
    question: Which shifts are scheduled for a given employee?
  - id: post2Shifts
    intent: Create a shift
    question: How do I add a new shift to the schedule?
  - id: delete2Shifts
    intent: Bulk delete shifts
    question: How do I delete several shifts in one bulk call?
  - id: get2ShiftsById
    intent: Get a shift
    question: What are the details of one shift?
  - id: put2ShiftsById
    intent: Update a shift
    question: How do I change the time or assignee of an existing shift?
  - id: delete2ShiftsById
    intent: Delete a shift
    question: How do I delete one shift that is no longer needed?
  - id: post2ShiftsUnassign
    intent: Release shifts to open
    question: How do I turn assigned shifts back into OpenShifts?
  - id: post2ShiftsByIdAssign
    intent: Assign users to an OpenShift
    question: How do I assign several employees to an OpenShift?
  phrasing_ops: 17
  slug: when-i-work-shifts-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: 'Sites communicate additional information about a given shift to the recipient. Typical usage is when you schedule employees for shifts that are at different physical sites (addresses) compared to the '
  name: When I Work Sites API
  phrasing_intents:
  - id: get2Sites
    intent: List sites
    question: Which sites are set up in my account?
  - id: post2Sites
    intent: Create a site
    question: How do I add a new site for my locations?
  - id: get2SitesById
    intent: Get a site
    question: What are the details of one site?
  - id: put2SitesById
    intent: Update a site
    question: How do I rename or move an existing site?
  - id: delete2SitesById
    intent: Delete a site
    question: How do I remove a site I no longer need?
  phrasing_ops: 5
  slug: when-i-work-sites-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: The Swaps API from When I Work — 1 operation(s) for swaps.
  name: When I Work Swaps API
  phrasing_intents:
  - id: get2ShiftsByIdSwapusers
    intent: List users who can take a dropped shift
    question: Which employees are eligible to cover a shift I dropped?
  phrasing_ops: 1
  slug: when-i-work-swaps-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: When you need to take time off from work, use When I Work to send the request to your manager for approval. Time off can be submitted as unpaid, paid (PTO), sick, or holiday. For more information abou
  name: When I Work Time Off Requests API
  phrasing_intents:
  - id: get2Requests
    intent: List time off requests
    question: Which employees have requested time off between two dates?
  - id: post2Requests
    intent: Request time off
    question: How do I ask for a paid day off for an employee?
  - id: get2RequestsByRequestId
    intent: Get a time off request
    question: What are the details of one time off request?
  - id: put2RequestsByRequestId
    intent: Update a time off request
    question: Can I change the dates or hours on an existing time off request?
  - id: delete2RequestsByRequestId
    intent: Delete a time off request
    question: Can I cancel a time off request before it's approved?
  phrasing_ops: 5
  slug: when-i-work-time-off-requests-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: Time records are a listing of the worked hours and can be select by date range. Records are sourced from timeclock terminal, web clock In/Out, mobile clock In/Out, timesheet edits, and API record crea
  name: When I Work Times API
  phrasing_intents:
  - id: get2Times
    intent: List timesheets
    question: How do I list all shifts for a given date range?
  - id: post2Times
    intent: Create a timesheet entry
    question: How do I record a shift for an employee?
  - id: get2TimesById
    intent: Get a timesheet entry
    question: How do I look up one timesheet entry by ID?
  - id: put2TimesById
    intent: Update a timesheet entry
    question: How do I correct the end time on a timesheet?
  - id: delete2TimesById
    intent: Delete a timesheet entry
    question: How do I remove a timesheet entry I no longer need?
  phrasing_ops: 5
  slug: when-i-work-times-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  conformant_ops: 1
  description: Timezones for When I work workplaces including Olson ID
  name: When I Work Timezones API
  phrasing_intents:
  - id: get2Timezones
    intent: List timezones
    question: Which timezones can I set for my team's schedule?
  - id: get2TimezonesById
    intent: Get a timezone by ID
    question: How do I look up one timezone by its ID?
  phrasing_ops: 2
  slug: when-i-work-timezones-api
- baseURL: https://api.wheniwork.com/2
  baseurl_source: declared
  description: A person on the When I Work platform is associated with a two tier record. The persons email/password is associated to a person_id. For each Workplace the person belongs to a user_id record exists. Th
  name: When I Work Users API
  phrasing_intents:
  - id: get2Users
    intent: List users in an account
    question: Who are the users in my account?
  - id: post2Users
    intent: Create a user
    question: How do I add a new employee to the account?
  - id: get2UsersById
    intent: Get a user
    question: What are the details of one employee?
  - id: put2UsersById
    intent: Update a user
    question: How do I change an employee's role or hourly rate?
  - id: delete2UsersById
    intent: Delete a user
    question: How do I remove an employee from the account?
  - id: post2UsersAvatarById
    intent: Upload a user's avatar
    question: How do I upload a photo for an employee?
  - id: post2UsersBulkupdate
    intent: Create many users at once
    question: Can I add a batch of employees in one request?
  - id: get2UsersProfile
    intent: Get the logged-in user's profile
    question: What profile information is available for the user making the request?
  phrasing_ops: 12
  slug: when-i-work-users-api
artifact_total: 79
collections:
- collection_type: open
  name: When I Work API Documentation Accounts API
  slug: open-when-i-work-accounts-api
- collection_type: open
  name: When I Work API Documentation Accounts Annotations API
  slug: open-when-i-work-annotations-api
- collection_type: open
  name: When I Work API Documentation Accounts Availabilities API
  slug: open-when-i-work-availabilities-api
- collection_type: open
  name: When I Work API Documentation Accounts Import API
  slug: open-when-i-work-import-api
- collection_type: open
  name: When I Work API Documentation Accounts OpenShift Requests API
  slug: open-when-i-work-openshift-requests-api
- collection_type: open
  name: When I Work API Documentation Accounts Payrolls API
  slug: open-when-i-work-payrolls-api
- collection_type: open
  name: When I Work API Documentation Accounts Positions API
  slug: open-when-i-work-positions-api
- collection_type: open
  name: When I Work API Documentation Accounts Punch API
  slug: open-when-i-work-punch-api
- collection_type: open
  name: When I Work API Documentation Accounts Request Type API
  slug: open-when-i-work-request-type-api
- collection_type: open
  name: When I Work API Documentation Accounts Schedule Templates API
  slug: open-when-i-work-schedule-templates-api
- collection_type: open
  name: When I Work API Documentation Accounts Schedules (Locations) API
  slug: open-when-i-work-schedules-locations-api
- collection_type: open
  name: When I Work API Documentation Accounts Shift Break - Paid Rest API
  slug: open-when-i-work-shift-break-paid-rest-api
- collection_type: open
  name: When I Work API Documentation Accounts Shift Breaks API
  slug: open-when-i-work-shift-breaks-api
- collection_type: open
  name: When I Work API Documentation Accounts Shift Requests API
  slug: open-when-i-work-shift-requests-api
- collection_type: open
  name: When I Work API Documentation Accounts Shift Templates (Blocks) API
  slug: open-when-i-work-shift-templates-blocks-api
- collection_type: open
  name: When I Work API Documentation Accounts Shifts API
  slug: open-when-i-work-shifts-api
- collection_type: open
  name: When I Work API Documentation Accounts Sites API
  slug: open-when-i-work-sites-api
- collection_type: open
  name: When I Work API Documentation Accounts Swaps API
  slug: open-when-i-work-swaps-api
- collection_type: open
  name: When I Work API Documentation Accounts Time Off Requests API
  slug: open-when-i-work-time-off-requests-api
- collection_type: open
  name: When I Work API Documentation Accounts Times API
  slug: open-when-i-work-times-api
- collection_type: open
  name: When I Work API Documentation Accounts Timezones API
  slug: open-when-i-work-timezones-api
- collection_type: open
  name: When I Work API Documentation Accounts Users API
  slug: open-when-i-work-users-api
common:
- group: design
  href: https://artifacts.apis.io/when-i-work/rules/when-i-work-rules.yml
  title: ''
  type: Spectral
  url: rules/when-i-work-rules.yml
- group: design
  href: https://artifacts.apis.io/when-i-work/rules/when-i-work-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/when-i-work-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/when-i-work/json-ld/when-i-work-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/when-i-work-context.jsonld
- group: agent
  href: https://artifacts.apis.io/when-i-work/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/when-i-work/data-model/when-i-work-data-model.yml
  title: ''
  type: DataModel
  url: data-model/when-i-work-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wheniwork.com/
- group: design
  href: https://artifacts.apis.io/when-i-work/errors/when-i-work-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/when-i-work-problem-types.yml
- group: design
  href: https://artifacts.apis.io/when-i-work/conformance/when-i-work-conformance.yml
  title: ''
  type: Conformance
  url: conformance/when-i-work-conformance.yml
- group: other
  href: https://artifacts.apis.io/when-i-work/overlays/when-i-work-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/when-i-work-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/when-i-work/hosts/when-i-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/when-i-work-hosts.yml
- group: build
  href: https://artifacts.apis.io/when-i-work/integrations/when-i-work-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/when-i-work-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/when-i-work/vendors/when-i-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/when-i-work-vendors.yml
- group: build
  href: https://artifacts.apis.io/when-i-work/packages/when-i-work-packages.yml
  title: ''
  type: SDKs
  url: packages/when-i-work-packages.yml
- group: build
  href: https://artifacts.apis.io/when-i-work/packages/when-i-work-packages.yml
  title: ''
  type: Packages
  url: packages/when-i-work-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wheniwork.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.wheniwork.com
- group: start
  title: ''
  type: SignUp
  url: https://wheniwork.com/signup
- group: auth
  title: ''
  type: Security
  url: https://wheniwork.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wheniwork.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://wheniwork.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://help.wheniwork.com/article-categories/getting-started/
- group: other
  href: https://artifacts.apis.io/when-i-work/capabilities/when-i-work-capability-edges.yml
  title: When I Work Business Capability Map
  type: CapabilityMap
  url: capabilities/when-i-work-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/when-i-work/agentic-access/when-i-work-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/when-i-work-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/when-i-work/security/when-i-work-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/when-i-work-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/when-i-work/security/when-i-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/when-i-work-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/when-i-work/authentication/when-i-work-authentication.yml
  title: ''
  type: Authentication
  url: authentication/when-i-work-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wheniwork.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.wheniwork.com/external/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wheniwork
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wheniwork
- group: company
  title: ''
  type: Blog
  url: https://wheniwork.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://wheniwork.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wheniwork.com
- group: other
  title: ''
  type: X
  url: https://x.com/wheniwork
- group: commercial
  href: https://artifacts.apis.io/when-i-work/plans/when-i-work-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/when-i-work-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/when-i-work/rate-limits/when-i-work-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/when-i-work-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/when-i-work/finops/when-i-work-finops.yml
  title: ''
  type: FinOps
  url: finops/when-i-work-finops.yml
- group: other
  href: https://artifacts.apis.io/when-i-work/compliance/when-i-work-compliance.yml
  title: ''
  type: Attestations
  url: compliance/when-i-work-compliance.yml
created: '2026-06-12'
description: When I Work is an employee scheduling and workforce management platform serving over 200,000 workplaces in industries such as restaurants, retail, healthcare, and hospitality. The platform provides a REST API that enables developers and integration partners to manage shifts, schedules, users, time clock records, attendance, and team communication programmatically. API access is restricted to the Premium plan tier, which also includes webhook support and SAML/SSO capabilities. Authentication follows a token-based model where a private developer key and user credentials are exchanged for a bearer token used in subsequent requests. When I Work also publishes webhooks for real-time event notifications, making it suitable for building payroll, HR, and operations integrations.
examples:
- key_count: 1
  name: When I Work Examples
  slug: when-i-work-examples
finops:
- has_sources: false
  method: generated
  name: When I Work Finops
  primary_unit: ''
  service_category: ''
  slug: when-i-work-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/when-i-work.png
json_schemas:
- name: Annotation
  property_count: 16
  slug: when-i-work-annotation
- name: AvailabilityEvent
  property_count: 13
  slug: when-i-work-availability-event
- name: ColumnMappingsRequest
  property_count: 0
  slug: when-i-work-column-mappings-request
- name: components-schemas-User
  property_count: 28
  slug: when-i-work-components-schemas-user
- name: EmployeeExtra
  property_count: 1
  slug: when-i-work-employee-extra
- name: Import
  property_count: 4
  slug: when-i-work-import
- name: ImportType
  property_count: 0
  slug: when-i-work-import-type
- name: Position
  property_count: 8
  slug: when-i-work-position
- name: Request
  property_count: 16
  slug: when-i-work-request
- name: RequestType
  property_count: 11
  slug: when-i-work-request-type
- name: Schedule
  property_count: 19
  slug: when-i-work-schedule
- name: ScheduledBreak
  property_count: 3
  slug: when-i-work-scheduled-break
- name: schemas-Account
  property_count: 16
  slug: when-i-work-schemas-account
- name: ShiftBreakAudit
  property_count: 5
  slug: when-i-work-shift-break-audit
- name: ShiftBreak
  property_count: 14
  slug: when-i-work-shift-break
- name: Shift
  property_count: 30
  slug: when-i-work-shift
- name: ShiftTemplate
  property_count: 12
  slug: when-i-work-shifttemplate
- name: Site
  property_count: 16
  slug: when-i-work-site
- name: Time
  property_count: 27
  slug: when-i-work-time
- name: Timezones
  property_count: 4
  slug: when-i-work-timezones
- name: User
  property_count: 23
  slug: when-i-work-user
jsonld:
- class_count: 9
  name: When I Work Context
  property_count: 4
  slug: when-i-work-context
layout: provider
modified: '2026-06-12'
name: When I Work
nav: Providers
network: true
overview: 'When I Work publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Accounts API, Annotations API, Availabilities API, and 19 more. Tagged areas include Employee Scheduling, Workforce Management, Time Tracking, Time Clock, and Shift Management.


  The When I Work catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  When I Work''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: When I Work Plans Pricing
  plan_count: 3
  slug: when-i-work-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: When I Work Rate Limits
  slug: when-i-work-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: When I Work — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: when-i-work-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: When I Work API Rules
  rule_count: 59
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 15
  slug: when-i-work-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.96
      facet: regulatory
      mean: 18.8
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 71.4
    developer_ergonomics: 43.5
    discoverability: 67.9
    operational_transparency: 33.3
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/when-i-work/when-i-work-2026-06-20T201428.png
security:
- kind: authentication
  name: When I Work Authentication
  slug: when-i-work-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: When I Work Domain Security
  slug: when-i-work-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: When I Work Trust Center
  slug: when-i-work-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: when-i-work-create-account
  slug: when-i-work-create-account
  url: https://artifacts.apis.io/when-i-work/skills/when-i-work-create-account.md
- name: when-i-work-schedule-location-create
  slug: when-i-work-schedule-location-create
  url: https://artifacts.apis.io/when-i-work/skills/when-i-work-schedule-location-create.md
- name: when-i-work-shift-requests
  slug: when-i-work-shift-requests
  url: https://artifacts.apis.io/when-i-work/skills/when-i-work-shift-requests.md
slug: when-i-work
tags:
- Employee Scheduling
- Workforce Management
- Time Tracking
- Time Clock
- Shift Management
- Attendance
- Team Messaging
- Hourly Workers
- Labor Forecasting
- Human Resources
- Scheduling
website: https://wheniwork.com
---
