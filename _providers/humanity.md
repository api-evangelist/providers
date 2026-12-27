---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 120
  human_in_the_loop: 0
  name: Humanity Agentic Access
  operation_count: 212
  slug: humanity-agentic-access
  summary_line: 212 operations · 120 acting
api_count: 4
apis:
- description: The Humanity HVII Public API is a REST API for workforce management — employees, positions, locations, shifts, shift swaps and trades, timeclocks, leaves, messages, training, tasks (master/shift/emplo
  name: Humanity HVII Public API
  slug: humanity-hvii-public-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Availabilities API from Humanity — 1 operation(s) for availabilities.
  name: Humanity Availabilities API
  phrasing_intents:
  - id: put-future-availability
    intent: Set future availability
    question: How do I mark myself unavailable for a future date?
  - id: delete-future-availability
    intent: Delete a future availability
    question: How do I remove a future availability I set?
  phrasing_ops: 2
  slug: humanity-availabilities-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Breakrules API from Humanity — 2 operation(s) for breakrules.
  name: Humanity Breakrules API
  phrasing_intents:
  - id: delete-position-break-rules
    intent: Delete a position break rule
    question: How do I remove a break rule from a position?
  - id: post-position-break-rules
    intent: Set a break rule for a position
    question: How do I require a break after a certain number of hours on a position?
  phrasing_ops: 2
  slug: humanity-breakrules-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Companies API from Humanity — 2 operation(s) for companies.
  name: Humanity Companies API
  phrasing_intents:
  - id: get-companies
    intent: List companies
    question: Which companies are in our account?
  - id: get-company
    intent: Get a company
    question: How do I look up a company's details by ID?
  phrasing_ops: 2
  slug: humanity-companies-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Company API from Humanity — 4 operation(s) for company.
  name: Humanity Company API
  phrasing_intents:
  - id: get-business
    intent: Get the company's business details
    question: What are the basic details of my company's business profile?
  - id: put-group-permissions
    intent: Set group permissions for the company
    question: How do I change the group permissions for my company?
  - id: get-number-of-requests
    intent: Count company requests
    question: How many requests has my company made?
  - id: get-company-settings
    intent: Get company settings
    question: What are the current settings for my company?
  - id: put-company-settings
    intent: Update company settings
    question: How do I turn on overtime tracking for my company?
  phrasing_ops: 5
  slug: humanity-company-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Customfields API from Humanity — 2 operation(s) for customfields.
  name: Humanity Customfields API
  phrasing_intents:
  - id: get-custom-fields
    intent: Get a custom field
    question: Can I fetch the details of one custom field?
  - id: post-custom-fields
    intent: Create a custom field
    question: How do I add a custom field for employees to fill in?
  - id: get-custom-field
    intent: Get a custom field
    question: What type and access does a specific custom field have?
  - id: put-custom-fields
    intent: Update a custom field
    question: How do I change the type or values of an existing custom field?
  - id: delete-custom-field
    intent: Delete a custom field
    question: How do I remove a custom field we no longer use?
  phrasing_ops: 5
  slug: humanity-customfields-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Dashboard API from Humanity — 1 operation(s) for dashboard.
  name: Humanity Dashboard API
  phrasing_intents:
  - id: get-onnow
    intent: List employees who are late for work
    question: Who is running late for work today?
  phrasing_ops: 1
  slug: humanity-dashboard-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Default API from Humanity — 1 operation(s) for default.
  name: Humanity Default API
  phrasing_intents:
  - id: delete-leave-type
    intent: Delete a leave type
    question: How do I remove a leave type from the leave types list?
  phrasing_ops: 1
  slug: humanity-default-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Demand Driven Scheduling API from Humanity — 3 operation(s) for demand driven scheduling.
  name: Humanity Demand Driven Scheduling API
  phrasing_intents:
  - id: get-data-points
    intent: Get demand forecasting data points
    question: How do I pull historical demand data points for a metric?
  - id: update-data-points
    intent: Update demand forecasting data points
    question: How do I overwrite existing demand data points for a metric?
  - id: create-data-points
    intent: Create demand forecasting data points
    question: How do I add new demand data points for a metric?
  - id: create-driver
    intent: Create a demand forecasting metric
    question: How do I create a new metric to forecast demand?
  - id: get-driver
    intent: Get a demand forecasting metric
    question: What increment and name does a demand forecasting metric have?
  - id: delete-driver
    intent: Delete a demand forecasting metric
    question: How do I delete a demand forecasting metric?
  - id: get-drivers-from-company
    intent: Get demand driven scheduling metrics
    question: What does demand driven scheduling report for my company?
  phrasing_ops: 7
  slug: humanity-demand-driven-scheduling-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Employee Id API from Humanity — 1 operation(s) for employee id.
  name: Humanity Employee Id API
  phrasing_intents:
  - id: get-employee-manage-positions
    intent: Get an employee's manage positions
    question: Which positions can an employee manage?
  phrasing_ops: 1
  slug: humanity-employee-id-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Employee Tasks API from Humanity — 1 operation(s) for employee tasks.
  name: Humanity Employee Tasks API
  phrasing_intents:
  - id: get_new-endpoint-2
    intent: Get activity on an employee task
    question: What activity has been logged on an employee task?
  - id: put_new-endpoint-2
    intent: Record activity on an employee task
    question: How do I log an activity update on an employee task?
  phrasing_ops: 2
  slug: humanity-employee-tasks-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Employees API from Humanity — 25 operation(s) for employees.
  name: Humanity Employees API
  phrasing_intents:
  - id: get-employees
    intent: List employees
    question: Which employees work at a particular location?
  - id: post-employee
    intent: Add an employee
    question: How do I add a new employee with a schedule and timezone?
  - id: get-employees-preclockin
    intent: View an employee's pre-clock-in details
    question: What pre-clock-in information is on record for an employee?
  - id: get-availability-in-date-period
    intent: Get employee availability for a date range
    question: How do I see which employees are available over a given period?
  - id: approve-availability
    intent: Approve a pending availability request
    question: How do I approve a leave request that is still pending?
  - id: create-single-availability
    intent: Create one employee availability slot
    question: How do I add a single availability slot for an employee?
  - id: get-multiple
    intent: Get several availability records
    question: How do I fetch multiple availability records by ID?
  - id: reject-availability
    intent: Reject employee availability
    question: How do I reject an employee's availability?
  phrasing_ops: 37
  slug: humanity-employees-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Forecast API from Humanity — 15 operation(s) for forecast.
  name: Humanity Forecast API
  phrasing_intents:
  - id: post-copy-datapoints-by-datatype-unique-id
    intent: Copy a forecast datatype by unique ID
    question: How do I duplicate a whole forecast datatype using its unique ID?
  - id: post-copy-datapoints
    intent: Copy forecast datapoints to a new date range by ID
    question: How do I copy the datapoints of a forecast datatype to another period using its numeric ID?
  - id: put-datapoint-by-the-datatype-unique-id
    intent: Update a forecast datapoint by unique ID
    question: How do I change a single forecast datapoint using its unique ID?
  - id: get-datapoint
    intent: Get a forecast datapoint
    question: Can I fetch one forecast datapoint by its ID?
  - id: put-datapoint
    intent: Update a forecast datapoint
    question: Can I update a forecast datapoint's value?
  - id: delete-datapoint
    intent: Delete a forecast datapoint
    question: Can I delete a forecast datapoint?
  - id: post-datapoint
    intent: Create a forecast datapoint
    question: Can I add a new datapoint to a forecast?
  - id: get-datapoint-by-datapoints-unique-id
    intent: Get datapoints by unique ID for a date range
    question: What values does the datapoint with a given unique ID hold across a range of days?
  phrasing_ops: 18
  slug: humanity-forecast-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Groupaccounts API from Humanity — 1 operation(s) for groupaccounts.
  name: Humanity Groupaccounts API
  phrasing_intents:
  - id: get-group-reports
    intent: Get a group schedule report
    question: How many hours did a group of employees work over a date range?
  phrasing_ops: 1
  slug: humanity-groupaccounts-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Labour Forecasting API from Humanity — 1 operation(s) for labour forecasting.
  name: Humanity Labour Forecasting API
  phrasing_intents:
  - id: put-forecastdatatypes-by-unique-id-copy
    intent: Update imported historical labour data
    question: How do I correct a batch of imported historical labour forecast values?
  phrasing_ops: 1
  slug: humanity-labour-forecasting-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Leave Types API from Humanity — 3 operation(s) for leave types.
  name: Humanity Leave Types API
  phrasing_intents:
  - id: put-leave-type
    intent: Update a leave type
    question: How do I change the maximum number of staff allowed on a leave type at once?
  - id: get-leave-types-1
    intent: List leave types
    question: What leave types are configured for our organization?
  - id: post-leave-types
    intent: Create a new leave type
    question: How do I create a new leave type like parental leave in Humanity?
  phrasing_ops: 3
  slug: humanity-leave-types-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Leaves API from Humanity — 4 operation(s) for leaves.
  name: Humanity Leaves API
  phrasing_intents:
  - id: put-leaves
    intent: Update a leave request
    question: Can I change the dates of a leave request I already submitted?
  - id: get-leave
    intent: Get a leave request
    question: What are the dates and status of one leave request?
  - id: delete-leave
    intent: Cancel a leave request
    question: Can an employee cancel their own leave request?
  - id: put-rejecting-leave-request
    intent: Approve or reject a leave request
    question: Can an approver reject a leave request through the API?
  - id: get-leaves
    intent: List leave requests
    question: Which employees have upcoming leave?
  - id: post-leave-request-hourly
    intent: Request hourly leave
    question: Can an employee request a few hours off instead of a full day?
  phrasing_ops: 6
  slug: humanity-leaves-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Locations API from Humanity — 2 operation(s) for locations.
  name: Humanity Locations API
  phrasing_intents:
  - id: get-locations
    intent: List locations
    question: Which offices and remote sites are set up in Humanity?
  - id: post-location
    intent: Create a location
    question: How do I add a new office location?
  - id: get-location
    intent: Get a location
    question: What details are stored for one location?
  - id: put-location
    intent: Update a location
    question: How do I change the address or timezone of an existing location?
  - id: delete-location
    intent: Delete a location
    question: How do I close a location and delete it?
  phrasing_ops: 5
  slug: humanity-locations-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Master Tasks API from Humanity — 1 operation(s) for master tasks.
  name: Humanity Master Tasks API
  phrasing_intents:
  - id: delete_new-endpoint-2
    intent: Delete a master task
    question: How do I delete a master task by its ID?
  - id: patch_master-tasks{taskId}
    intent: Update a master task
    question: Can I change the status of a master task?
  phrasing_ops: 2
  slug: humanity-master-tasks-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Me API from Humanity — 1 operation(s) for me.
  name: Humanity Me API
  phrasing_intents:
  - id: get-me
    intent: Get my own profile
    question: How do I see my own profile details?
  phrasing_ops: 1
  slug: humanity-me-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Messages API from Humanity — 6 operation(s) for messages.
  name: Humanity Messages API
  phrasing_intents:
  - id: get-messages
    intent: List messages
    question: How do I see the messages I've received or sent?
  - id: post-message
    intent: Send a message
    question: How do I send a message to a manager or supervisor?
  - id: delete-message
    intent: Delete messages
    question: How do I delete messages from my inbox or sent box?
  - id: get-notices
    intent: List notices
    question: What notices are posted for me?
  - id: post-nottice
    intent: Post a notice
    question: How do I post a notice to a group of people?
  - id: get-nottice
    intent: Get a notice
    question: How do I read a posted notice?
  - id: put-nottice
    intent: Edit a notice
    question: How do I change the message or groups on a notice?
  - id: delete-nottice
    intent: Delete a notice
    question: How do I remove a posted notice?
  phrasing_ops: 13
  slug: humanity-messages-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The New Endpoint 1 API from Humanity — 1 operation(s) for new endpoint 1.
  name: Humanity New Endpoint 1 API
  phrasing_intents:
  - id: get_new-endpoint-1
    intent: Get new endpoint 1
    question: What does new endpoint 1 return?
  phrasing_ops: 1
  slug: humanity-new-endpoint-1-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The New Endpoint API from Humanity — 1 operation(s) for new endpoint.
  name: Humanity New Endpoint API
  phrasing_intents:
  - id: get_new-endpoint
    intent: Get the new endpoint
    question: What does the new endpoint return?
  phrasing_ops: 1
  slug: humanity-new-endpoint-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Notes API from Humanity — 2 operation(s) for notes.
  name: Humanity Notes API
  phrasing_intents:
  - id: get-notes
    intent: List notes for a date range
    question: Can I pull notes taken between two dates?
  - id: post-note
    intent: Add a note for a date
    question: How do I record a note for today?
  - id: get-note
    intent: Get a note
    question: Can I read one note by its ID?
  - id: put-note
    intent: Update a note
    question: Can I edit the text of an existing note?
  - id: delete-note
    intent: Delete a note
    question: How do I delete a note?
  phrasing_ops: 5
  slug: humanity-notes-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Payroll API from Humanity — 3 operation(s) for payroll.
  name: Humanity Payroll API
  phrasing_intents:
  - id: get-billing-packages
    intent: List payroll ratecards
    question: What ratecards are available for payroll billing?
  - id: get-ratecards
    intent: Create a payroll ratecard
    question: How do I create a new ratecard for a location?
  - id: get-ratecard
    intent: Get a payroll ratecard
    question: What rates are in a specific ratecard?
  - id: put-ratecards
    intent: Update a payroll ratecard
    question: How do I change the rates in an existing ratecard?
  - id: delete-ratecards
    intent: Delete a payroll ratecard
    question: How do I delete a ratecard?
  - id: get-payroll-report
    intent: Get a payroll report
    question: How many hours did an employee work between two dates?
  phrasing_ops: 6
  slug: humanity-payroll-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Positions API from Humanity — 3 operation(s) for positions.
  name: Humanity Positions API
  phrasing_intents:
  - id: get-positions
    intent: List positions
    question: Which job positions are set up in Humanity?
  - id: post-position
    intent: Create a position
    question: How do I add a new job position?
  - id: get-position
    intent: Get a position
    question: What are the details of one position?
  - id: put-position
    intent: Update a position
    question: How do I change a position's name or job code?
  - id: delete-position
    intent: Delete a position
    question: How do I delete a position?
  - id: get-position-breakrules
    intent: List a position's break rules
    question: What break rules apply to a position?
  phrasing_ops: 6
  slug: humanity-positions-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Preclockins API from Humanity — 1 operation(s) for preclockins.
  name: Humanity Preclockins API
  phrasing_intents:
  - id: get-preclockins
    intent: List pre-clock-in records
    question: What pre-clock-in records exist for my employees?
  phrasing_ops: 1
  slug: humanity-preclockins-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Reports API from Humanity — 6 operation(s) for reports.
  name: Humanity Reports API
  phrasing_intents:
  - id: get-custom-report
    intent: Run a custom report
    question: Can I pull a custom report for a date range and a skill?
  - id: get-daily-peak-hours-report
    intent: Report daily peak hours
    question: When are the busiest hours at a location each day?
  - id: get-employee-report
    intent: Report an employee's attendance or leave
    question: Can I get an employee's attendance record for a period?
  - id: get-schedule-report
    intent: Report a schedule
    question: Can I get a summary of a schedule for a period?
  - id: get-timesheets-report
    intent: Report timesheets
    question: Can I get a summary of timesheets for a period?
  - id: get-workunits-daily-report
    intent: Report daily workunit progress
    question: Can I see daily progress for a workunit?
  phrasing_ops: 6
  slug: humanity-reports-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Sales API from Humanity — 1 operation(s) for sales.
  name: Humanity Sales API
  phrasing_intents:
  - id: get-budget
    intent: Get a sales budget
    question: What is our sales budget for a quarter?
  - id: post-budget
    intent: Create a sales budget
    question: How do I set a new sales budget for a position?
  phrasing_ops: 2
  slug: humanity-sales-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: The Shifts API from Humanity — 8 operation(s) for shifts.
  name: Humanity Shifts API
  phrasing_intents:
  - id: get-shifts
    intent: List shifts across schedules
    question: How do I list all shifts for a schedule?
  - id: post-shift
    intent: Create a shift
    question: How do I create a new shift for an employee?
  - id: get-clear
    intent: Clear or restore shifts
    question: How do I clear shifts that were deleted by mistake?
  - id: get-publish
    intent: Publish shifts to employees
    question: How do I publish shifts to employees?
  - id: get-shift
    intent: Get a shift
    question: What are the details of one shift?
  - id: put-shift
    intent: Update a shift
    question: How do I change the time of an existing shift?
  - id: delete-shift
    intent: Delete a shift
    question: How do I delete a shift?
  - id: get-shifts-approve
    intent: View a shift's approval status
    question: Is a particular shift approved yet?
  phrasing_ops: 17
  slug: humanity-shifts-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Skills API from Humanity — 3 operation(s) for skills.
  name: Humanity Skills API
  phrasing_intents:
  - id: get-skills
    intent: List skills
    question: What skills are available to track?
  - id: post-skills
    intent: Create a skill
    question: How do I add a new skill like Python to the list?
  - id: get-skill
    intent: Get a skill
    question: What is the name of a specific skill?
  - id: put-skill
    intent: Update a skill
    question: Can I rename an existing skill?
  - id: delete-skill
    intent: Delete a skill
    question: How do I remove a skill we no longer use?
  - id: get_skills{skill_id}employees{employee_id}expiration
    intent: Set an employee's skill expiration
    question: How do I record when an employee's skill expires?
  phrasing_ops: 6
  slug: humanity-skills-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Swap API from Humanity — 1 operation(s) for swap.
  name: Humanity Swap API
  phrasing_intents:
  - id: put-swap
    intent: Activate, cancel or accept a shift swap
    question: How do I accept a shift swap request?
  phrasing_ops: 1
  slug: humanity-swap-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Terminal API from Humanity — 3 operation(s) for terminal.
  name: Humanity Terminal API
  phrasing_intents:
  - id: timeclock-terminal-clockin
    intent: Clock an employee in at a terminal
    question: How do I clock an employee in at a terminal with a photo?
  - id: post-timeclock-terminal-clockout
    intent: Clock an employee out at a terminal
    question: How do I clock an employee out at a terminal?
  - id: post-timeclock-terminal-login
    intent: Log an employee in at a terminal
    question: How do I log an employee in at a terminal?
  phrasing_ops: 3
  slug: humanity-terminal-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Timeclock API from Humanity — 4 operation(s) for timeclock.
  name: Humanity Timeclock API
  phrasing_intents:
  - id: post-add-clock-time
    intent: Add a clock-in and clock-out time
    question: How do I record a shift for an employee when they clock in and out?
  - id: put-manage-time-clock-1
    intent: Force an employee to clock out
    question: How do I force an employee to clock out if they are still clocked in?
  - id: put-manage-time-clock
    intent: Approve, reject or delete a time clock record
    question: How do I approve a time clock record so it shows up in payroll?
  - id: post-save-note
    intent: Add a note to a time clock record
    question: How do I add a note to an existing time clock record?
  phrasing_ops: 4
  slug: humanity-timeclock-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Timeclocks API from Humanity — 9 operation(s) for timeclocks.
  name: Humanity Timeclocks API
  phrasing_intents:
  - id: get-timeclocks
    intent: List employee timeclock records
    question: How do I pull all the timeclock records for one employee?
  - id: post-timeclocks
    intent: Record a new timeclock entry
    question: How do I record an employee's clock-in time?
  - id: get-timeclock-event
    intent: Get the events for a timeclock
    question: What break and location events are on a timeclock?
  - id: post-timeclock-event
    intent: Add an event to a timeclock
    question: How do I record a break-in or break-out on a timeclock?
  - id: put-timeclock-event
    intent: Update a timeclock event
    question: How do I change the notes on a timeclock event?
  - id: delete-timeclock-event
    intent: Delete or restore events on a timeclock
    question: How do I remove a break event from a timeclock?
  - id: get-timeclock-location
    intent: List timeclock locations
    question: Which IP addresses and computer names are configured as timeclock locations?
  - id: post-timeclock-location
    intent: Add a timeclock location
    question: How do I add a new IP address as a timeclock location?
  phrasing_ops: 18
  slug: humanity-timeclocks-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Trade API from Humanity — 2 operation(s) for trade.
  name: Humanity Trade API
  phrasing_intents:
  - id: get-trade
    intent: Get a trade
    question: What does a specific trade contain?
  - id: get-trades
    intent: List trades
    question: Which trades are available for a given mode?
  phrasing_ops: 2
  slug: humanity-trade-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  description: The Trades API from Humanity — 2 operation(s) for trades.
  name: Humanity Trades API
  phrasing_intents:
  - id: post-trade
    intent: Trade a shift with coworkers
    question: How do I swap my shift for a colleague's?
  - id: put-trade
    intent: Activate, cancel or accept a shift trade
    question: Can I accept a shift trade I was offered?
  phrasing_ops: 2
  slug: humanity-trades-api
- baseURL: https://www.humanity.com/api/v2/
  baseurl_source: declared
  conformant_ops: 0
  description: The Trainings API from Humanity — 9 operation(s) for trainings.
  name: Humanity Trainings API
  phrasing_intents:
  - id: get-training-modules
    intent: List training modules
    question: What training modules are available to assign to learners?
  - id: post-training-modules
    intent: Create a training module
    question: How do I create a new training module with a video?
  - id: put-training-module
    intent: Update a training module
    question: How do I change the due date or estimated time of an existing training module?
  - id: get-training-module
    intent: Get a training module
    question: What are the details of one training module?
  - id: delete-training-module
    intent: Delete a training module
    question: How do I remove a training module?
  - id: put-training-module-complete
    intent: Mark a training module complete
    question: How do I mark a learner's training module as complete?
  - id: get-training-module-comments
    intent: List comments on a training module
    question: What comments have been left on a training module?
  - id: put-training-module-comments
    intent: Comment on a training module
    question: How do I comment on a training module?
  phrasing_ops: 16
  slug: humanity-trainings-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/humanity/capabilities/humanity-capability-edges.yml
  title: Humanity Business Capability Map
  type: CapabilityMap
  url: capabilities/humanity-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/humanity/plans/humanity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humanity-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/humanity/agentic-access/humanity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humanity-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/humanity/rules/humanity-rules.yml
  title: ''
  type: Spectral
  url: rules/humanity-rules.yml
- group: design
  href: https://artifacts.apis.io/humanity/errors/humanity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanity-problem-types.yml
- group: other
  href: https://artifacts.apis.io/humanity/hosts/humanity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanity-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanity/vendors/humanity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanity-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tcpsoftware.com/security/
- group: company
  title: ''
  type: Website
  url: https://www.humanity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.humanity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.humanity.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform.humanity.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.humanity.com/docs/getting-started-with-authentication
- group: auth
  href: https://artifacts.apis.io/humanity/authentication/humanity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humanity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/humanity/security/humanity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/humanity/well-known/humanity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanity-well-known.yml
- group: agent
  href: https://artifacts.apis.io/humanity/llms/humanity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanity-llms.txt
- group: agent
  href: https://artifacts.apis.io/humanity/mcp/humanity-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/humanity-mcp.yml
- group: design
  href: https://artifacts.apis.io/humanity/conformance/humanity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanity-conformance.yml
- group: operate
  title: ''
  type: Support
  url: https://community.tcpsoftware.com/s/
- group: company
  title: ''
  type: Blog
  url: https://tcpsoftware.com/resource-library/?type=post
- group: commercial
  title: ''
  type: Pricing
  url: https://tcpsoftware.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.humanity.com/app/
- group: start
  title: ''
  type: Login
  url: https://www.humanity.com/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tcpsoftware.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tcpsoftware.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://tcpsoftware.com/products/integrations/
created: '2026-07-17'
description: Humanity (Humanity Schedule) is an employee scheduling and workforce management platform owned by TCP Software (TimeClock Plus, LLC). It automates shift planning, closes coverage gaps, forecasts demand, and manages labor compliance across employees, positions, and locations, with time tracking, leave management, training, tasks, and payroll integration. Humanity exposes a public REST API (v1.0 and v2.0) documented on its ReadMe-hosted developer platform, using OAuth2 for authentication, so integrators can synchronize employees, shifts, timeclocks, leaves, reports, skills, and tasks with external HR, payroll, and workforce systems.
finops:
- has_sources: true
  method: derived
  name: Humanity Finops
  primary_unit: employee
  service_category: ''
  slug: humanity-finops
  template: false
image: https://tcpsoftware.com/products/humanity/
layout: provider
modified: '2026-07-19'
name: Humanity
nav: Providers
network: true
overview: 'Humanity publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Availabilities API, Breakrules API, Companies API, and 35 more. Tagged areas include Company, Workforce Management, Employee Scheduling, Shift Planning, and Time Tracking.


  The Humanity catalog on APIs.io includes 1 Spectral governance ruleset.


  Humanity''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Humanity Plans Pricing
  plan_count: 3
  slug: humanity-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Humanity API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 7
  slug: humanity-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 18.8
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.45
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 64.7
    developer_ergonomics: 52.3
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humanity/humanity-2026-07-25T221658.png
security:
- kind: authentication
  name: Humanity Authentication
  slug: humanity-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Humanity Domain Security
  slug: humanity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humanity
tags:
- Company
- Workforce Management
- Employee Scheduling
- Shift Planning
- Time Tracking
- Human Resources
- Leave Management
- Payroll
- Workforce
- Scheduling
website: https://www.humanity.com
---
