---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 256
  human_in_the_loop: 6
  name: Harri Agentic Access
  operation_count: 385
  slug: harri-agentic-access
  summary_line: 385 operations · 256 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Absences API from Harri — 7 operation(s) for absences.
  name: Harri Absences API
  phrasing_intents:
  - id: api_v1_employees_absences_requests_list
    intent: List an employee's absence requests
    question: What absence requests have been submitted by an employee?
  - id: api_v1_employees_absences_requests_create
    intent: Submit an absence request for an employee
    question: How do I submit a leave request for an employee?
  - id: api_v1_employees_absences_requests_update
    intent: Update an employee's absence request
    question: Can I change the dates on an absence request after it's submitted?
  - id: api_v1_employees_absences_requests_delete
    intent: Delete an employee's absence request
    question: How do I cancel an absence request for an employee?
  - id: api_v1_absences_requests_list
    intent: List absence requests for a location
    question: Which absence requests have been submitted across a location?
  - id: api_v1_absences_reason_options_list
    intent: List absence reason options
    question: What reason options can I choose when submitting an absence request?
  - id: api_v1_employees_absences_requests_get_by_id
    intent: Get one absence request for an employee
    question: What are the details of a single absence request for an employee?
  - id: api_v1_employees_absences_requests_listV2
    intent: List an employee's absence requests (v2)
    question: Can I page through an employee's absence requests with the v2 endpoint?
  phrasing_ops: 11
  slug: harri-absences-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The AnnualRates API from Harri — 3 operation(s) for annualrates.
  name: Harri Annual Rates API
  phrasing_intents:
  - id: GetEmployeeAnnualRate
    intent: Get an employee's annual rate
    question: What is an employee's annual rate for a given pay type?
  - id: CreateEmployeeAnnualRate
    intent: Define an employee's annual rate
    question: How do I set an employee's annual rate for a pay type?
  - id: UpdateEmployeeAnnualRate
    intent: Update an employee's annual rate
    question: Can I change an existing annual rate's value or start date?
  - id: DeleteEmployeeAnnualRate
    intent: Delete an employee's annual rate
    question: How do I remove an annual rate from an employee?
  phrasing_ops: 4
  slug: harri-annualrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Corporate Users API from Harri — 2 operation(s) for corporate users.
  name: Harri Corporate Users API
  phrasing_intents:
  - id: ListCorporateUsers
    intent: List corporate users
    question: Which employees are set up as corporate users?
  - id: CreateCorporateUser
    intent: Create a corporate user
    question: How do I add an employee as a corporate user?
  - id: RetrieveCorporateUser
    intent: Get a corporate user
    question: What are the details of one corporate user?
  - id: UpdateCorporateUser
    intent: Update a corporate user
    question: How do I change an employee's phone number?
  - id: DeleteCorporateUser
    intent: Delete a corporate user
    question: How do I remove an employee from corporate users?
  phrasing_ops: 5
  slug: harri-corporate-users-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated AnnualRates API from Harri — 2 operation(s) for deprecated annualrates.
  name: Harri Deprecated AnnualRates API
  phrasing_intents:
  - id: DeprecatedCreateEmployeeAnnualRate
    intent: Define an employee's annual rate
    question: How do I set an employee's annual rate for a pay type?
  - id: DeprecatedUpdateEmployeeAnnualRate
    intent: Change an employee's annual rate
    question: Can I change an employee's annual rate after it's been set?
  - id: DeprecatedDeleteEmployeeAnnualRate
    intent: Delete an employee's annual rate
    question: How do I remove an old annual rate for an employee?
  phrasing_ops: 3
  slug: harri-deprecated-annualrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated BankAccounts API from Harri — 1 operation(s) for deprecated bankaccounts.
  name: Harri Deprecated BankAccounts API
  phrasing_intents:
  - id: DeprecatedGetBankAccountsByEmployeeId
    intent: List an employee's bank accounts
    question: What bank accounts are on file for an employee?
  - id: DeprecatedUpdateEmployeeBankAccount
    intent: Set or update an employee's bank account
    question: How do I add a bank account for an employee?
  phrasing_ops: 2
  slug: harri-deprecated-bankaccounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Employee API from Harri — 17 operation(s) for deprecated employee.
  name: Harri Deprecated Employee API
  phrasing_intents:
  - id: DeprecatedCreateEmployee
    intent: Create an employee (v3)
    question: How do I create an employee with the v3 create endpoint?
  - id: DeprecactedgetEmployees
    intent: List employees (v3)
    question: How do I list employees from the v3 employees endpoint?
  - id: DeprecatedCreateEmployeeV4
    intent: Create an employee (v4)
    question: How do I create an employee with the v4 create endpoint?
  - id: DeprecatedCreateEmployeeV2
    intent: Create an employee (v5)
    question: How do I create an employee with the v5 create endpoint?
  - id: CreateEmployee
    intent: Create an employee (v6)
    question: How do I create an employee with the v6 create endpoint?
  - id: DeprecactedgetEmployeesV2
    intent: List employees (v2)
    question: How do I list employees from the v2 employees endpoint?
  - id: DeprecatedGetEmployeeByIdV3
    intent: Get an employee (v3)
    question: How do I fetch an employee by ID with the v3 endpoint?
  - id: GetEmployeeById
    intent: Get an employee (v4)
    question: How do I fetch an employee by ID with the v4 endpoint?
  phrasing_ops: 18
  slug: harri-deprecated-employee-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated EmployeeLocation API from Harri — 4 operation(s) for deprecated employeelocation.
  name: Harri Deprecated EmployeeLocation API
  phrasing_intents:
  - id: DeprecatedAttachEmployeeToLocation
    intent: Attach an employee to a location
    question: How do I add an employee to a new location?
  - id: DeprecatedDetachEmployeeToLocation
    intent: Detach an employee from a location
    question: How do I remove an employee from a location?
  - id: DeprecatedEditEmployeeLocationInfo
    intent: Edit an employee's payroll or POS ID at a location
    question: How do I change an employee's payroll ID at a location?
  - id: DeprecatedSetShareEndDate
    intent: End location sharing for an employee
    question: How do I stop sharing an employee with a location?
  - id: DeprecatedUpdateEmployeeLocationPeriod
    intent: Update a location period for an employee
    question: How do I change the start and end dates of an employee's location period?
  phrasing_ops: 5
  slug: harri-deprecated-employeelocation-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated EmployeePositions API from Harri — 8 operation(s) for deprecated employeepositions.
  name: Harri Deprecated EmployeePositions API
  phrasing_intents:
  - id: DeprecatedUpdateEmployeePositionV2
    intent: Update a fixed or flexible hourly employee's position
    question: How do I change the cost centers on a fixed hourly employee's position?
  - id: DeprecatedAttachEmployeePosition
    intent: Attach a position to an employee (v1)
    question: How do I add a position to an employee using the v1 endpoint?
  - id: DeprecatedDeleteEmployeePosition
    intent: Remove an employee's position (v1)
    question: How do I detach a position from an employee using the v1 endpoint?
  - id: DeprecatedSetPrimaryEmployeePosition
    intent: Set an employee's primary position
    question: How do I make a position the primary one for an employee?
  - id: DeprecatedAttachEmployeePositionV2
    intent: Attach a position to an employee (v2)
    question: How do I attach a position to an employee with the v2 endpoint?
  - id: DeprecatedAttachPositionToEmployees
    intent: Attach a position to an employee
    question: How do I assign a position to an hourly employee?
  - id: DeprecatedDeleteEmployeePositionForFixedPayType
    intent: Remove an employee's position (fixed pay type)
    question: How do I remove a position from a fixed hourly employee?
  - id: DeprecatedGetEmployeePositions
    intent: List an employee's positions (v2)
    question: What positions does an employee hold, using the v2 endpoint?
  phrasing_ops: 9
  slug: harri-deprecated-employeepositions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Employment API from Harri — 8 operation(s) for deprecated employment.
  name: Harri Deprecated Employment API
  phrasing_intents:
  - id: GetTerminationReasons
    intent: List termination reasons
    question: What reasons can I give when terminating an employee?
  - id: DeprecatedTerminateEmployee
    intent: Terminate an employee (v1)
    question: How do I terminate an employee with the older v1 endpoint?
  - id: TerminateEmployee
    intent: Terminate an employee (v2)
    question: Can I terminate an employee on the v2 endpoint?
  - id: DeprecatedRehireEmployee
    intent: Rehire an employee (v1)
    question: How do I rehire an employee with the older v1 endpoint?
  - id: DeprecatedRehireEmployeeV2
    intent: Rehire an employee (v2)
    question: Can I set max weekly hours and a tronc point when rehiring on v2?
  - id: DeprecatedEditHireDate
    intent: Change an employee's hire date (v1)
    question: How do I change an employee's hire date with the older v1 endpoint?
  - id: DeprecatedIncludeInSchedule
    intent: Include an employee in the schedule (v1)
    question: How do I include an employee in the schedule with the older v1 endpoint?
  - id: RehireEmployeeV4
    intent: Rehire an employee (v4)
    question: How do I rehire an employee on the v4 endpoint?
  phrasing_ops: 8
  slug: harri-deprecated-employment-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Event API from Harri — 1 operation(s) for deprecated event.
  name: Harri Deprecated Event API
  phrasing_intents:
  - id: GetEvents
    intent: List events
    question: Which events have been published at a location?
  phrasing_ops: 1
  slug: harri-deprecated-event-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Financial API from Harri — 4 operation(s) for deprecated financial.
  name: Harri Deprecated Financial API
  phrasing_intents:
  - id: DeprecatedGetEmployeePayType
    intent: Get an employee's pay type
    question: What pay type is an employee on, hourly or salaried?
  - id: DeprecatedUpdateEmployeePayTypeV2
    intent: Update an employee's pay type
    question: Can I change an employee's annual pay rate or max weekly hours?
  - id: DeprecatedCreateEmployeePayType
    intent: Define a new pay type for an employee
    question: How do I start a new employment period with a full pay type?
  - id: DeprecatedUpdateLocationEmployeePosition
    intent: Set a flexible employee's rate at a location
    question: How do I set a tipped hourly rate for a flexible employee at one location?
  - id: DeprecatedUpdateEmployeePosition
    intent: Update a fixed employee's pay rate
    question: Can I change the hourly pay rate for a fixed hourly employee?
  phrasing_ops: 5
  slug: harri-deprecated-financial-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee AnnualRates API from Harri — 2 operation(s) for deprecated franchisee annualrates.
  name: Harri Deprecated Franchisee AnnualRates API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployeeAnnualRate
    intent: Define an employee's annual rate
    question: How do I set an employee's annual rate for a pay type?
  - id: DeprecatedFranshiseesUpdateEmployeeAnnualRate
    intent: Update an employee's annual rate
    question: Can I change an existing annual rate for an employee?
  - id: DeprecatedFranshiseesDeleteEmployeeAnnualRate
    intent: Delete an employee annual rate
    question: How do I remove an employee's annual rate?
  phrasing_ops: 3
  slug: harri-deprecated-franchisee-annualrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee BankAccounts API from Harri — 1 operation(s) for deprecated franchisee bankaccounts.
  name: Harri Deprecated Franchisee BankAccounts API
  phrasing_intents:
  - id: DeprecatedFranshiseesGetBankAccountsByEmployeeIdV1
    intent: Get an employee's bank accounts (deprecated)
    question: How do I read the bank account details for a franchisee employee?
  - id: DeprecatedFranshiseesUpdateEmployeeBankAccountV1
    intent: Set or update an employee's bank account (deprecated)
    question: How do I set a US employee's routing and account number?
  phrasing_ops: 2
  slug: harri-deprecated-franchisee-bankaccounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee Employee API from Harri — 16 operation(s) for deprecated franchisee employee.
  name: Harri Deprecated Franchisee Employee API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployee
    intent: Create an employee (v4)
    question: How do I add a new employee to a franchisee's roster on v4?
  - id: DeprecatedFranshiseesCreateEmployeeV5
    intent: Create an employee (v5)
    question: How do I create an employee using the v5 endpoint with a title?
  - id: FranshiseesCreateEmployeeV5
    intent: Create an employee (v6)
    question: How do I add an employee through the v6 API?
  - id: DeprecatedFranshiseesGetEmployees
    intent: List employees (v2)
    question: How do I list all employees for a franchisee on v2?
  - id: DeprecatedFranshiseesGetEmployeeById
    intent: Get an employee (v4)
    question: How do I fetch an employee by ID on v4?
  - id: FranshiseesGetEmployeeById
    intent: Get an employee (v5)
    question: How do I fetch an employee by ID on v5?
  - id: DeprecatedFranshiseesGetEmployeeProfile
    intent: Get an employee profile (v2)
    question: How do I get an employee's full profile on v2?
  - id: DeprecatedFranshiseesGetEmployeeProfileV3
    intent: Get an employee profile (v3)
    question: How do I get an employee's profile on v3?
  phrasing_ops: 16
  slug: harri-deprecated-franchisee-employee-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee EmployeeLocation API from Harri — 4 operation(s) for deprecated franchisee employeelocation.
  name: Harri Deprecated Franchisee EmployeeLocation API
  phrasing_intents:
  - id: DeprecatedFranshiseesAttachEmployeeToLocation
    intent: Add an employee to a location
    question: How do I assign an existing employee to a new location?
  - id: DeprecatedFranshiseesDetachEmployeeToLocation
    intent: Remove an employee from a location
    question: How do I stop sharing an employee with a location?
  - id: DeprecatedFranshiseesEditEmployeeLocationInfo
    intent: Edit an employee's payroll or POS ID at a location
    question: How do I update an employee's payroll ID at a location?
  - id: DeprecatedFranshiseesUpdateEmployeeLocationPeriod
    intent: Set a location period for an employee
    question: How do I set the start and end dates for an employee's time at a location?
  - id: DeprecatedFranshiseesSetShareEndDateV1
    intent: End location sharing for an employee
    question: How do I stop sharing an employee with a location on a specific date?
  phrasing_ops: 5
  slug: harri-deprecated-franchisee-employeelocation-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee EmployeePositions API from Harri — 8 operation(s) for deprecated franchisee employeepositions.
  name: Harri Deprecated Franchisee EmployeePositions API
  phrasing_intents:
  - id: DeprecatedFranshiseesAttachEmployeePositionV2
    intent: Attach a position to an employee (v2)
    question: How do I add a new position to an employee in a location using the v2 API?
  - id: DeprecatedFranshiseesUpdateEmployeePosition
    intent: Update a position's cost centers (v3)
    question: Can I change the cost centers on an employee's position with the v3 endpoint?
  - id: DeprecatedFranshiseesAttachEmployeePosition
    intent: Attach a position to an employee (v1)
    question: How do I add a position to a franchisee employee in the v1 API?
  - id: DeprecatedFranshiseesDeleteEmployeePosition
    intent: Remove a position from an employee (v1)
    question: How do I remove a position from an hourly employee at a location with the v1 API?
  - id: DeprecatedFranshiseesSetPrimaryEmployeePosition
    intent: Make a position the employee's primary one
    question: How do I set an employee's primary position at a franchisee?
  - id: DeprecatedFranshiseesDeleteEmployeePositionForFixedPayTypeV1
    intent: Remove a fixed pay position from an employee (v1)
    question: How do I delete a fixed pay position from an employee with the v1 API?
  - id: FranshiseesGetEmployeePositionsV1
    intent: List an employee's positions (v1)
    question: What positions does an employee hold at a franchisee?
  - id: DeprecatedGetEmployeePositionsFranchisee
    intent: List an employee's positions (v2)
    question: How do I list an employee's positions with the v2 API?
  phrasing_ops: 9
  slug: harri-deprecated-franchisee-employeepositions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee Employment API from Harri — 8 operation(s) for deprecated franchisee employment.
  name: Harri Deprecated Franchisee Employment API
  phrasing_intents:
  - id: FranshiseesGetTerminationReasons
    intent: List a franchisee's termination reasons
    question: What reasons can a franchisee give for terminating an employee?
  - id: DeprecatedFranshiseesTerminateEmployee
    intent: Terminate an employee (v1)
    question: How do I fire an employee through the v1 API?
  - id: FranshiseesTerminateEmployee
    intent: Terminate an employee (v2)
    question: Can I fire an employee through the v2 API?
  - id: FranshiseesDeprecatedRehireEmployee
    intent: Rehire an employee (v1)
    question: How do I bring an employee back under the v1 API?
  - id: DeprecatedFranshiseesRehireEmployee
    intent: Rehire an employee (v2)
    question: Can I set an annual rate and tronc point when rehiring through v2?
  - id: DeprecatedFranshiseesEditHireDate
    intent: Change an employee's hire date (v1)
    question: How do I change an employee's hire date through the v1 API?
  - id: DeprecatedFranshiseesIncludeInSchedule
    intent: Include an employee in the schedule (v1)
    question: How do I include an employee in the schedule through the v1 API?
  - id: FranshiseesRehireEmployeeV4
    intent: Rehire an employee (v4)
    question: Can I set an annual rate and tronc amount when rehiring through v4?
  phrasing_ops: 8
  slug: harri-deprecated-franchisee-employment-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee Financial API from Harri — 3 operation(s) for deprecated franchisee financial.
  name: Harri Deprecated Franchisee Financial API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployeePayTypeV1
    intent: Define a new pay type for an employee
    question: How do I set up a new pay type for an employee?
  - id: DeprecatedGetEmployeePayTypeFranchisee
    intent: Get an employee's pay type
    question: What pay type is an employee on?
  - id: DeprecatedUpdateEmployeePayTypeV2Franchisee
    intent: Update an employee's annual pay rate or max weekly hours
    question: Can I raise an employee's annual pay rate?
  - id: DeprecatedUpdateEmployeePositionFranchisee
    intent: Update a fixed employee position's pay rate
    question: How do I change the pay rate for a fixed hourly position?
  phrasing_ops: 4
  slug: harri-deprecated-franchisee-financial-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee HourlyRates API from Harri — 4 operation(s) for deprecated franchisee hourlyrates.
  name: Harri Deprecated Franchisee HourlyRates API
  phrasing_intents:
  - id: DeprecatedFranshiseesGetEmployeePayRates
    intent: Get an employee's hourly rate on a position (v1)
    question: What hourly rate is set for an employee on a specific position in the v1 API?
  - id: DeprecatedFranshiseesCreateEmployeePayRate
    intent: Set an employee's hourly rate on a position (v1)
    question: How do I set an hourly rate for an employee on a position in the v1 API?
  - id: DeprecatedFranshiseesUpdateEmployeePayRate
    intent: Change an existing hourly rate on a position (v1)
    question: How do I change an hourly rate an employee already has on a position in the v1 API?
  - id: FranshiseesDeleteEmployeePayRate
    intent: Delete an hourly rate on a position (v1)
    question: How do I delete an hourly rate an employee has on a position in the v1 API?
  - id: DeprecatedFranshiseesGetEmployeePayRatesV2
    intent: Get an employee's hourly rate on a position (v2)
    question: What hourly rate is set for an employee on a position in the v2 API?
  - id: DeprecatedFranshiseesCreateEmployeePayRateV2
    intent: Set an employee's hourly rate on a position (v2)
    question: How do I set an hourly rate for an employee on a position in the v2 API?
  - id: DeprecatedFranshiseesUpdateEmployeePayRateV2
    intent: Change an existing hourly rate on a position (v2)
    question: How do I change an hourly rate an employee already has on a position in the v2 API?
  - id: DeprecatedFranshiseesDeleteEmployeePayRateV2
    intent: Delete an hourly rate on a position (v2)
    question: How do I delete an hourly rate an employee has on a position in the v2 API?
  phrasing_ops: 8
  slug: harri-deprecated-franchisee-hourlyrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee MaxWeeklyHours API from Harri — 2 operation(s) for deprecated franchisee maxweeklyhours.
  name: Harri Deprecated Franchisee MaxWeeklyHours API
  phrasing_intents:
  - id: DeprecatedFranshiseesGetEmployeeMaxWeeklyHours
    intent: Get an employee's max weekly hours
    question: What is the maximum number of hours an employee can work at a location?
  - id: DeprecatedFranshiseesCreateEmployeeMaxWeeklyHours
    intent: Set an employee's max weekly hours
    question: How do I cap how many hours an employee can work per week?
  - id: DeprecatedFranshiseesUpdateEmployeeMaxWeeklyHours
    intent: Change an employee's max weekly hours
    question: Can I raise or lower an employee's weekly hour limit?
  - id: DeprecatedFranshiseesDeleteEmployeeMaxWeeklyHours
    intent: Delete an employee max weekly hours entry
    question: Can I remove a max weekly hours entry for an employee?
  phrasing_ops: 4
  slug: harri-deprecated-franchisee-maxweeklyhours-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee PayTypes API from Harri — 3 operation(s) for deprecated franchisee paytypes.
  name: Harri Deprecated Franchisee PayTypes API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployeePayTypes
    intent: Set a deprecated v1 pay type for an employee
    question: How do I set a pay type for an employee on the v1 API?
  - id: DeprecatedFranshiseesCreateEmployeePayTypesV2
    intent: Set a deprecated v2 pay type for an employee
    question: How do I set a pay type for an employee on the v2 API?
  - id: FranshiseesCreateEmployeePayTypes
    intent: Set a pay type for an employee
    question: How do I set a pay type for an employee on the v3 API?
  phrasing_ops: 3
  slug: harri-deprecated-franchisee-paytypes-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee TippedStatuses API from Harri — 2 operation(s) for deprecated franchisee tippedstatuses.
  name: Harri Deprecated Franchisee TippedStatuses API
  phrasing_intents:
  - id: DeprecatedFranshiseesGetEmployeeTippedStatuses
    intent: Get an employee's tipped status on a position
    question: Has a tipped status been set for an employee on a specific position?
  - id: DeprecatedFranshiseesCreateEmployeeTippedStatus
    intent: Set a tipped status for an employee on a position
    question: How do I mark an employee as tipped on a specific position?
  - id: DeprecatedFranshiseesUpdateEmployeeTippedStatus
    intent: Update an employee's tipped status on a position
    question: Can I change an existing tipped status for an employee on a position?
  - id: DeprecatedFranshiseesDeleteEmployeeTippedStatus
    intent: Delete an employee's tipped status on a position
    question: How do I remove a tipped status from an employee on a position?
  phrasing_ops: 4
  slug: harri-deprecated-franchisee-tippedstatuses-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee TroncAmounts API from Harri — 2 operation(s) for deprecated franchisee troncamounts.
  name: Harri Deprecated Franchisee TroncAmounts API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployeeTroncAmount
    intent: Set an employee's tronc amount
    question: How do I set a tronc amount for a barman at a franchisee?
  - id: DeprecatedFranshiseesUpdateEmployeeTroncAmount
    intent: Change an employee's tronc amount
    question: Can I change an existing tronc amount for an employee?
  - id: DeprecatedFranshiseesDeleteEmployeeTroncAmount
    intent: Delete an employee's tronc amount
    question: How do I remove a tronc amount from an employee?
  phrasing_ops: 3
  slug: harri-deprecated-franchisee-troncamounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated Franchisee TroncPoints API from Harri — 2 operation(s) for deprecated franchisee troncpoints.
  name: Harri Deprecated Franchisee TroncPoints API
  phrasing_intents:
  - id: DeprecatedFranshiseesCreateEmployeeTroncPoint
    intent: Define a new tronc point for an employee
    question: How do I set a new tronc point for a barista?
  - id: DeprecatedFranshiseesUpdateEmployeeTroncPoint
    intent: Update an existing employee tronc point
    question: Can I change an existing tronc point for an employee?
  - id: DeprecatedFranshiseesDeleteEmployeeTroncPoint
    intent: Delete an employee tronc point
    question: How do I remove a tronc point from an employee?
  phrasing_ops: 3
  slug: harri-deprecated-franchisee-troncpoints-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated HourlyRates API from Harri — 4 operation(s) for deprecated hourlyrates.
  name: Harri Deprecated HourlyRates API
  phrasing_intents:
  - id: DeprecatedGetEmployeePayRates
    intent: Get an employee's hourly pay rate (v1)
    question: What hourly rate is set for an employee on a position in the v1 API?
  - id: DeprecatedCreateEmployeePayRate
    intent: Create an hourly pay rate (v1)
    question: How do I set an hourly rate for an employee on a position with the v1 API?
  - id: DeprecatedUpdateEmployeePayRate
    intent: Update an hourly pay rate (v1)
    question: How do I change an existing hourly rate for a position with the v1 API?
  - id: DeprecatedDeleteEmployeePayRate
    intent: Delete an hourly pay rate (v1)
    question: How do I remove an hourly rate record for a position with the v1 API?
  - id: DeprecatedGetEmployeePayRatesV2
    intent: Get an employee's hourly pay rate (v2)
    question: What hourly rate is set for an employee on a position in the v2 API?
  - id: DeprecatedCreateEmployeePayRateV2
    intent: Create an hourly pay rate (v2)
    question: How do I set an hourly rate for an employee on a position with the v2 API?
  - id: DeprecatedUpdateEmployeePayRateV2
    intent: Update an hourly pay rate (v2)
    question: How do I change an existing hourly rate for a position with the v2 API?
  - id: DeprecatedDeleteEmployeePayRateV2
    intent: Delete an hourly pay rate (v2)
    question: How do I remove an hourly rate record for a position with the v2 API?
  phrasing_ops: 8
  slug: harri-deprecated-hourlyrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated MaxWeeklyHours API from Harri — 2 operation(s) for deprecated maxweeklyhours.
  name: Harri Deprecated MaxWeeklyHours API
  phrasing_intents:
  - id: DeprecatedGetEmployeeMaxWeeklyHours
    intent: Get an employee's max weekly hours
    question: What is the maximum number of hours an employee can work per week at a location?
  - id: DeprecatedCreateEmployeeMaxWeeklyHours
    intent: Set an employee's max weekly hours
    question: How do I set the maximum weekly hours for an employee at a location?
  - id: DeprecatedUpdateEmployeeMaxWeeklyHours
    intent: Update an employee's max weekly hours
    question: Can I change an existing max weekly hours value?
  - id: DeprecatedDeleteEmployeeMaxWeeklyHours
    intent: Delete an employee's max weekly hours
    question: How do I remove a max weekly hours limit?
  phrasing_ops: 4
  slug: harri-deprecated-maxweeklyhours-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated PayTypes API from Harri — 4 operation(s) for deprecated paytypes.
  name: Harri Deprecated PayTypes API
  phrasing_intents:
  - id: DeprecatedCreateEmployeePayTypes
    intent: Create an employee pay type (v1)
    question: How do I set up a new pay type for an employee on the v1 API?
  - id: DeprecatedUpdateEmployeePayType
    intent: Update an employee pay type (v1)
    question: How do I change the pay type on an existing employee pay type record?
  - id: DeprecatedDeleteEmployeePayTypes
    intent: Delete an employee pay type (v1)
    question: How do I delete an employee pay type record?
  - id: DeprecatedCreateEmployeePayTypesV2
    intent: Create an employee pay type (v2)
    question: How do I create an employee pay type with tronc point and amount?
  - id: CreateEmployeePayTypesV2
    intent: Create an employee pay type (v3)
    question: How do I add a new pay type to an employee using the v3 API?
  phrasing_ops: 5
  slug: harri-deprecated-paytypes-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated TippedStatuses API from Harri — 2 operation(s) for deprecated tippedstatuses.
  name: Harri Deprecated TippedStatuses API
  phrasing_intents:
  - id: DeprecatedGetEmployeeTippedStatuses
    intent: Get an employee's tipped status on a position
    question: Is this employee tipped on their barista position?
  - id: DeprecatedCreateEmployeeTippedStatus
    intent: Set a tipped status for an employee
    question: How do I mark an employee as tipped on a position?
  - id: DeprecatedUpdateEmployeeTippedStatus
    intent: Update an employee's tipped status for a position
    question: Can I change an employee's tipped status for one position?
  - id: DeprecatedDeleteEmployeeTippedStatus
    intent: Remove an employee's tipped status
    question: How do I remove a tipped status from an employee?
  phrasing_ops: 4
  slug: harri-deprecated-tippedstatuses-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated TroncAmounts API from Harri — 2 operation(s) for deprecated troncamounts.
  name: Harri Deprecated TroncAmounts API
  phrasing_intents:
  - id: DeprecatedCreateEmployeeTroncAmount
    intent: Define a tronc amount for an employee
    question: How do I set a tronc amount for a barman on a pay type?
  - id: DeprecatedUpdateEmployeeTroncAmount
    intent: Update an employee's tronc amount
    question: Can I change an existing tronc amount for a barman?
  - id: DeprecatedDeleteEmployeeTroncAmount
    intent: Delete an employee's tronc amount
    question: How do I remove a tronc amount from an employee?
  phrasing_ops: 3
  slug: harri-deprecated-troncamounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Deprecated TroncPoints API from Harri — 2 operation(s) for deprecated troncpoints.
  name: Harri Deprecated TroncPoints API
  phrasing_intents:
  - id: DeprecatedCreateEmployeeTroncPoint
    intent: Define a tronc point for a pay type
    question: How do I set a tronc point for a specific pay type on an employee?
  - id: DeprecatedUpdateEmployeeTroncPoint
    intent: Update an employee's tronc point
    question: How do I change an existing tronc point on an employee?
  - id: DeprecatedDeleteEmployeeTroncPoint
    intent: Delete an employee's tronc point
    question: How do I remove a tronc point from an employee?
  phrasing_ops: 3
  slug: harri-deprecated-troncpoints-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Employee API from Harri — 5 operation(s) for employee.
  name: Harri Employee API
  phrasing_intents:
  - id: UpdateEmployee
    intent: Update an employee's basic info
    question: How do I change an employee's email or phone number?
  - id: ListEmployeesV4
    intent: List employees
    question: Which employees are active at a location?
  - id: GetEmployeeProfileV5
    intent: Get an employee's profile
    question: What is an employee's full profile including job titles?
  - id: GetEmployeeByIdV6
    intent: Get an employee by ID
    question: How do I fetch an employee's basic details from their ID?
  - id: CreateEmployeeV7
    intent: Create an employee
    question: How do I add a new employee with a hire date and pay type?
  phrasing_ops: 5
  slug: harri-employee-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The EmployeeJobTitle API from Harri — 2 operation(s) for employeejobtitle.
  name: Harri Employee Job Title API
  phrasing_intents:
  - id: GetJobTitlesByEmployeeId
    intent: List an employee's job titles
    question: What job titles has an employee held?
  - id: AttachJobTitleToEmployee
    intent: Add a job title to an employee
    question: How do I give an employee a new job title?
  - id: UpdateEmployeeJobTitle
    intent: Update an employee's job title level
    question: How do I change the level of an existing job title on an employee?
  - id: DeleteEmployeeJobTitle
    intent: Remove a job title from an employee
    question: How do I take a job title off an employee?
  phrasing_ops: 4
  slug: harri-employeejobtitle-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The EmployeeLocation API from Harri — 3 operation(s) for employeelocation.
  name: Harri Employee Location API
  phrasing_intents:
  - id: AttachEmployeeToLocation
    intent: Add an employee to a location
    question: How do I assign an existing employee to a new location?
  - id: DetachEmployeeToLocation
    intent: Remove an employee from a location
    question: How do I detach an employee from a location?
  - id: EditEmployeeLocationInfo
    intent: Edit an employee's payroll or POS ID at a location
    question: How do I change an employee's payroll ID at a location?
  - id: UpdateEmployeeLocationPeriod
    intent: Set or edit a location period for an employee
    question: How do I set the start and end dates for an employee's time at a location?
  phrasing_ops: 4
  slug: harri-employeelocation-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The EmployeePositions API from Harri — 5 operation(s) for employeepositions.
  name: Harri Employee Positions API
  phrasing_intents:
  - id: GetEmployeePositions
    intent: List an employee's positions
    question: Which positions does an employee hold across their locations?
  - id: AttachEmployeePosition
    intent: Add a position to an employee
    question: How do I add a new position to an employee at a location?
  - id: UpdateEmployeePosition
    intent: Update a position's cost center
    question: Can I change the cost center on an employee's position?
  - id: SetPrimaryEmployeePosition
    intent: Set an employee's primary position
    question: How do I make a position the primary one for an employee?
  - id: DeleteEmployeePosition
    intent: Remove an employee's position
    question: How do I remove a position from an employee?
  phrasing_ops: 5
  slug: harri-employeepositions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Employer APIs API from Harri — 2 operation(s) for employer apis.
  name: Harri Employer APIs API
  phrasing_intents:
  - id: createUser
    intent: Add a brand admin user
    question: How do I add a new admin user for my brands?
  - id: retrieveUsersByBusinessId
    intent: List brand admin users
    question: Which brand admin users are set up for my account?
  - id: updateUser
    intent: Change a brand admin user's access
    question: How do I change which brands an admin user can access?
  - id: deleteUser
    intent: Remove a brand admin user
    question: How do I remove an admin user from my account?
  - id: retrieveUser
    intent: Get a brand admin user
    question: What brands and roles does a specific admin user have?
  phrasing_ops: 5
  slug: harri-employer-apis-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Employer APIs V2 API from Harri — 2 operation(s) for employer apis v2.
  name: Harri Employer APIs V2 API
  phrasing_intents:
  - id: createEmployerV2
    intent: Create an employer with location roles
    question: How do I add a new employer with location roles?
  - id: listEmployersV2
    intent: List employers with location roles
    question: Which employers have location roles set up?
  - id: getEmployerV2
    intent: Get an employer by external ID
    question: How do I look up an employer by its external ID?
  - id: updateEmployerV2
    intent: Update an employer's roles
    question: How do I change an employer's location roles?
  - id: deleteEmployerV2
    intent: Delete an employer and their roles
    question: How do I remove an employer and their location roles?
  phrasing_ops: 5
  slug: harri-employer-apis-v2-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Employment API from Harri — 8 operation(s) for employment.
  name: Harri Employment API
  phrasing_intents:
  - id: GetTerminationReasonsV2
    intent: List termination reasons
    question: What termination reasons can I choose when ending an employee's contract?
  - id: GetTerminationReasonGroups
    intent: List termination reason groups
    question: What termination reason groups exist for a brand?
  - id: TerminateEmployeeV3
    intent: Terminate an employee
    question: How do I end an employee's contract and set their leave date?
  - id: RehireEmployee
    intent: Rehire an employee (v3)
    question: Can I bring back an employee who left?
  - id: EditHireDate
    intent: Change an employee's hire date
    question: Can I correct the start date on an employee's employment period?
  - id: UndoTermination
    intent: Undo an employee termination
    question: Can I reverse a termination and bring an employee back?
  - id: IncludeInSchedule
    intent: Include an employee in the schedule
    question: Can I make an employee available for scheduling?
  - id: RehireEmployeeV5
    intent: Rehire an employee (v5)
    question: Is there a v5 endpoint for rehiring an employee?
  phrasing_ops: 8
  slug: harri-employment-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Event API from Harri — 2 operation(s) for event.
  name: Harri Event API
  phrasing_intents:
  - id: GetEventById
    intent: Get an event by ID
    question: How do I fetch one event's details by its ID?
  - id: v2_events_list
    intent: List events
    question: Which events have been published at a location?
  phrasing_ops: 2
  slug: harri-event-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Absences API from Harri — 7 operation(s) for franchisee absences.
  name: Harri Franchisee Absences API
  phrasing_intents:
  - id: franchisees_api_v1_employees_absences_requests_list
    intent: List an employee's absence requests (v1)
    question: What absence requests has an employee submitted at a location?
  - id: franchisees_api_v1_employees_absences_requests_create
    intent: Submit an absence request for an employee (v1)
    question: How do I submit a leave request for an employee at a location?
  - id: franchisees_api_v1_employees_absences_requests_update
    intent: Update an employee absence request (v1)
    question: Can I change the end date of an employee's absence request?
  - id: franchisees_api_v1_employees_absences_requests_delete
    intent: Delete an employee absence request (v1)
    question: How do I cancel an employee's absence request?
  - id: franchisees_api_v1_absences_requests_list
    intent: List absence requests for a location (v1)
    question: Which absence requests are pending at a location?
  - id: franchisees_api_v1_absences_reason_options_list
    intent: List absence reason options (v1)
    question: What reason options can I choose when submitting an absence request?
  - id: api_v1_franchisees_employees_absences_requests_get_by_id
    intent: Get an employee absence request (v1)
    question: What are the details of one absence request for an employee?
  - id: franchisees_api_v1_employees_absences_requests_listV2
    intent: List an employee's absence requests (v2)
    question: Can I page through an employee's absence requests with v2?
  phrasing_ops: 11
  slug: harri-franchisee-absences-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee AnnualRates API from Harri — 3 operation(s) for franchisee annualrates.
  name: Harri Franchisee AnnualRates API
  phrasing_intents:
  - id: FranshiseesGetEmployeeAnnualRate
    intent: Get one pay type's annual rate for an employee
    question: What is a specific employee's annual rate for a given pay type?
  - id: FranshiseesCreateEmployeeAnnualRate
    intent: Define an annual rate for an employee
    question: How do I set an employee's annual rate for a pay type?
  - id: FranshiseesUpdateEmployeeAnnualRate
    intent: Update an employee's annual rate
    question: Can I change an employee's annual rate after it is set?
  - id: FranshiseesDeleteEmployeeAnnualRate
    intent: Delete an employee's annual rate
    question: How do I remove an employee's annual rate record?
  phrasing_ops: 4
  slug: harri-franchisee-annualrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee BankAccounts API from Harri — 1 operation(s) for franchisee bankaccounts.
  name: Harri Franchisee BankAccounts API
  phrasing_intents:
  - id: FranshiseesGetEmployeeBankAccounts
    intent: Get an employee's bank account details
    question: What bank account is on file for an employee?
  - id: FranshiseesUpdateEmployeeBankAccount
    intent: Update or create an employee's bank account
    question: How do I add or change an employee's bank account?
  phrasing_ops: 2
  slug: harri-franchisee-bankaccounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee CostCenters API from Harri — 1 operation(s) for franchisee costcenters.
  name: Harri Franchisee CostCenters API
  phrasing_intents:
  - id: FranchiseesGetLocationCostCenters
    intent: List cost centers at a location
    question: Which cost centers are set up for a location?
  phrasing_ops: 1
  slug: harri-franchisee-costcenters-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Employee API from Harri — 6 operation(s) for franchisee employee.
  name: Harri Franchisee Employee API
  phrasing_intents:
  - id: FranshiseesGetEmployees
    intent: List employees at a franchisee
    question: Which employees work at a franchisee location?
  - id: FranshiseesUpdateEmployee
    intent: Update an employee's basic info
    question: How do I change an employee's phone number or address?
  - id: FranchiseesListEmployeesV4
    intent: List employees at a franchisee (v4)
    question: Is there a v4 endpoint for listing a franchisee's employees?
  - id: FranchiseesGetEmployeeProfileV5
    intent: Get an employee's profile
    question: What personal and employment details are in an employee's profile?
  - id: FranchiseesGetEmployeeByIdV6
    intent: Get an employee by ID
    question: How do I fetch an employee's basic details using their Harri employee ID?
  - id: FranchiseesCreateEmployeeV7
    intent: Create an employee at a franchisee
    question: How do I add a new employee to a franchisee location?
  phrasing_ops: 6
  slug: harri-franchisee-employee-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee EmployeeJobTitle API from Harri — 2 operation(s) for franchisee employeejobtitle.
  name: Harri Franchisee EmployeeJobTitle API
  phrasing_intents:
  - id: FranshiseesGetJobTitlesByEmployeeId
    intent: List a franchisee employee's job titles
    question: Which job titles has a franchisee employee held?
  - id: FranshiseesAttachJobTitleToEmployee
    intent: Assign a job title to an employee
    question: How do I give a franchisee employee a new job title?
  - id: FranshiseesUpdateEmployeeJobTitle
    intent: Update an employee's job title level
    question: How do I change the level of an employee's existing job title?
  - id: FranshiseesDeleteEmployeeJobTitle
    intent: Remove a job title from an employee
    question: How do I take a job title away from a franchisee employee?
  phrasing_ops: 4
  slug: harri-franchisee-employeejobtitle-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee EmployeeLocation API from Harri — 3 operation(s) for franchisee employeelocation.
  name: Harri Franchisee EmployeeLocation API
  phrasing_intents:
  - id: FranshiseesAttachEmployeeToLocation
    intent: Add an employee to a location
    question: How do I assign an existing employee to a new location?
  - id: FranshiseesDetachEmployeeToLocation
    intent: Remove an employee from a location
    question: How do I detach an employee from a location?
  - id: FranshiseesEditEmployeeLocationInfo
    intent: Edit an employee's payroll or POS ID at a location
    question: How do I update an employee's payroll ID at a location?
  - id: FranshiseesUpdateEmployeeLocationPeriod
    intent: Set or edit a location period for an employee
    question: How do I set the start and end dates for an employee's time at a location?
  phrasing_ops: 4
  slug: harri-franchisee-employeelocation-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee EmployeePositions API from Harri — 5 operation(s) for franchisee employeepositions.
  name: Harri Franchisee EmployeePositions API
  phrasing_intents:
  - id: FranshiseesGetEmployeePositions
    intent: Get an employee's positions at a franchisee
    question: Which positions does a particular employee hold at a franchisee?
  - id: FranshiseesDeleteEmployeePosition
    intent: Remove an employee's position at a location
    question: How do I remove a fixed or flexible employee's position at a location?
  - id: FranshiseesAttachEmployeePosition
    intent: Add a position to an employee at a location
    question: How do I add a new position to an employee at a location?
  - id: FranshiseesUpdateEmployeePosition
    intent: Update an employee's position at a location
    question: Can I change the cost center on an employee's position?
  - id: FranshiseesSetPrimaryEmployeePosition
    intent: Make an employee's position primary
    question: How do I set an employee's primary position?
  phrasing_ops: 5
  slug: harri-franchisee-employeepositions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Employer APIs API from Harri — 2 operation(s) for franchisee employer apis.
  name: Harri Franchisee Employer APIs API
  phrasing_intents:
  - id: franshiseeCreateUser
    intent: Add a brand admin user
    question: How do I add a new admin user for my brands?
  - id: franshiseeRetrieveUsersByBusinessId
    intent: List brand admin users
    question: Which brand admin users are set up for my business?
  - id: franshiseeUpdateUser
    intent: Change a brand admin's brands
    question: How do I change which brands an admin user can access?
  - id: franshiseeDeleteUser
    intent: Delete a brand admin user
    question: How do I remove an admin user and their access?
  - id: franshiseeRetrieveUser
    intent: Get one brand admin user
    question: What brands and roles does a particular admin user have?
  phrasing_ops: 5
  slug: harri-franchisee-employer-apis-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Employer APIs V2 API from Harri — 2 operation(s) for franchisee employer apis v2.
  name: Harri Franchisee Employer APIs V2 API
  phrasing_intents:
  - id: createFranchiseeEmployerV2
    intent: Add an employer to a franchisee
    question: How do I add a new employer to my franchisee?
  - id: listFranchiseeEmployersV2
    intent: List a franchisee's employers
    question: Which employers are set up under my franchisee?
  - id: getFranchiseeEmployerV2
    intent: Get an employer under a franchisee
    question: What roles does a specific employer hold under my franchisee?
  - id: updateFranchiseeEmployerV2
    intent: Update an employer under a franchisee
    question: How do I change an employer's email or roles?
  - id: deleteFranchiseeEmployerV2
    intent: Delete an employer under a franchisee
    question: How do I remove an employer from my franchisee?
  phrasing_ops: 5
  slug: harri-franchisee-employer-apis-v2-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Employment API from Harri — 8 operation(s) for franchisee employment.
  name: Harri Franchisee Employment API
  phrasing_intents:
  - id: FranchiseesGetTerminationReasonsV2
    intent: List a franchisee's termination reasons
    question: What reasons can a franchisee give for terminating an employee?
  - id: FranchiseesGetTerminationReasonGroups
    intent: List termination reason groups for a franchisee
    question: What termination reason groups exist for a franchisee's brand?
  - id: FranshiseesTerminateEmployeeV3
    intent: Terminate an employee at a franchisee
    question: How do I fire an employee at a franchisee location?
  - id: FranshiseesRehireEmployee
    intent: Rehire an employee at a franchisee (v3)
    question: How do I bring back an employee at a franchisee location?
  - id: FranshiseesEditHireDate
    intent: Change an employee's hire date at a franchisee
    question: Can I change the hire date of an employee at a franchisee?
  - id: FranshiseesUndoTermination
    intent: Undo an employee termination at a franchisee
    question: How do I reverse an employee termination at a franchisee?
  - id: FranshiseesIncludeInSchedule
    intent: Include an employee in a franchisee's schedule
    question: How do I make an employee available in the schedule?
  - id: FranchiseesRehireEmployeeV5
    intent: Rehire an employee at a franchisee (v5)
    question: Can I rehire an employee at a franchisee with an annual rate and tronc?
  phrasing_ops: 8
  slug: harri-franchisee-employment-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Event API from Harri — 3 operation(s) for franchisee event.
  name: Harri Franchisee Event API
  phrasing_intents:
  - id: FranchiseesGetEventById
    intent: Get one event for a franchisee
    question: How do I look up a single event on a franchisee's page?
  - id: franchisees_v2_events_list
    intent: List a franchisee's events
    question: Which events has a franchisee published?
  - id: ListFranchiseeEvents
    intent: List a franchisee's events (legacy v1)
    question: What does the older v1 endpoint return for a franchisee's events?
  phrasing_ops: 3
  slug: harri-franchisee-event-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee HourlyRates API from Harri — 2 operation(s) for franchisee hourlyrates.
  name: Harri Franchisee HourlyRates API
  phrasing_intents:
  - id: FranshiseesGetEmployeePayRatesV2
    intent: Get an employee's hourly pay rate
    question: What is a specific employee's hourly rate for a given position?
  - id: FranshiseesCreateEmployeePayRateV2
    intent: Set a new hourly pay rate
    question: How do I set a new hourly rate for an employee?
  - id: FranshiseesUpdateEmployeePayRateV2
    intent: Update an hourly pay rate
    question: Can I change an employee's hourly rate?
  - id: FranshiseesDeleteEmployeePayRateV2
    intent: Delete an hourly pay rate
    question: How do I remove an hourly rate?
  phrasing_ops: 4
  slug: harri-franchisee-hourlyrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee JobTitle API from Harri — 1 operation(s) for franchisee jobtitle.
  name: Harri Franchisee JobTitle API
  phrasing_intents:
  - id: FranshiseesGetAllJobTitles
    intent: List a franchisee's job titles
    question: What job titles are available at a franchisee?
  phrasing_ops: 1
  slug: harri-franchisee-jobtitle-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Location API from Harri — 1 operation(s) for franchisee location.
  name: Harri Franchisee Location API
  phrasing_intents:
  - id: FranshiseesGetAllLocations
    intent: List a franchisee's locations
    question: Which locations does a franchisee operate?
  phrasing_ops: 1
  slug: harri-franchisee-location-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Mapping API from Harri — 11 operation(s) for franchisee mapping.
  name: Harri Franchisee Mapping API
  phrasing_intents:
  - id: franshisees_api_v1_employees_mappings_list
    intent: List employee mappings for a franchisee (v1)
    question: Which of my franchisee's employees are mapped to external IDs in the v1 API?
  - id: franchisees_api_v1_employees_mappings_create
    intent: Create employee mappings for a franchisee (v1)
    question: How do I bulk map employees to external IDs for a franchisee in the v1 API?
  - id: franchisees_api_v1_employees_mappings_update
    intent: Update an employee mapping (v1)
    question: How do I change the external ID an employee is mapped to in the v1 API?
  - id: franchisees_api_v1_locations_mappings_list
    intent: List location mappings for a franchisee (v1)
    question: Which of my franchisee's locations are mapped to external IDs in the v1 API?
  - id: franchisees_api_v1_locations_mappings_create
    intent: Create location mappings for a franchisee (v1)
    question: How do I bulk map locations to external IDs for a franchisee in the v1 API?
  - id: franchisees_api_v1_locations_mappings_update
    intent: Update a location mapping (v1)
    question: How do I change the external ID a location is mapped to in the v1 API?
  - id: franchisees_api_v1_positions_mappings_list
    intent: List position mappings for a franchisee (v1)
    question: Which of my franchisee's positions are mapped to external IDs in the v1 API?
  - id: franchisees_api_v1_positions_mappings_create
    intent: Create position mappings for a franchisee (v1)
    question: How do I bulk map positions to external IDs for a franchisee in the v1 API?
  phrasing_ops: 16
  slug: harri-franchisee-mapping-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee MaxWeeklyHours API from Harri — 6 operation(s) for franchisee maxweeklyhours.
  name: Harri Franchisee MaxWeeklyHours API
  phrasing_intents:
  - id: FranshiseesGetEmployeeMaxWeeklyHours
    intent: Get an employee's max weekly hours at a location
    question: What is the maximum number of hours an employee can work per week at a specific location?
  - id: FranshiseesCreateEmployeeMaxWeeklyHours
    intent: Set max weekly hours for an employee at a location
    question: How do I set the maximum hours an employee can work at a location?
  - id: FranshiseesUpdateEmployeeMaxWeeklyHours
    intent: Update an employee's max weekly hours at a location
    question: Can I change an employee's weekly hour limit at a location?
  - id: FranshiseesDeleteEmployeeMaxWeeklyHours
    intent: Delete an employee's max weekly hours at a location
    question: Can I remove an employee's weekly hour limit at a location?
  - id: FranshiseesGetEmployeeMaxWeeklyHoursV1
    intent: Get an employee's max weekly hours (legacy v1)
    question: What does the older v1 endpoint return for an employee's max weekly hours?
  - id: FranshiseesCreateEmployeeMaxWeeklyHoursV1
    intent: Set max weekly hours for an employee (legacy v1)
    question: How do I cap an employee's hours with the legacy v1 endpoint?
  - id: FranshiseesUpdateEmployeeMaxWeeklyHoursV1
    intent: Update an employee's max weekly hours (legacy v1)
    question: Can I edit an existing max weekly hours entry with the legacy v1 path?
  - id: FranshiseesDeleteEmployeeMaxWeeklyHoursV1
    intent: Delete an employee's max weekly hours (legacy v1)
    question: Can I delete an employee's weekly hours cap with the legacy v1 path?
  phrasing_ops: 12
  slug: harri-franchisee-maxweeklyhours-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee PayTypes API from Harri — 4 operation(s) for franchisee paytypes.
  name: Harri Franchisee PayTypes API
  phrasing_intents:
  - id: FranshiseesGetEmployeePayTypes
    intent: Get an employee's pay types
    question: What pay types are defined for an employee?
  - id: FranshiseesUpdateEmployeePayType
    intent: Update a pay type version start date
    question: How do I change when a pay type version starts?
  - id: FranshiseesDeleteEmployeePayTypes
    intent: Delete a pay type (v1)
    question: Can I delete an employee pay type with the v1 endpoint?
  - id: UpdateEmployeePayTypeFranchisee
    intent: Update a pay type version start date
    question: How do I change a pay type version start date with the v2 endpoint?
  - id: DeleteEmployeePayTypesFranchisee
    intent: Delete a pay type (v2)
    question: Can I delete an employee pay type with the v2 endpoint?
  - id: FranchiseesCreatePayTypeV4
    intent: Create an employee pay type
    question: How do I define a new pay type for an employee?
  phrasing_ops: 6
  slug: harri-franchisee-paytypes-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Position API from Harri — 1 operation(s) for franchisee position.
  name: Harri Franchisee Position API
  phrasing_intents:
  - id: FranshiseesGetAllPositions
    intent: List a franchisee's positions
    question: What positions are available at a franchisee?
  phrasing_ops: 1
  slug: harri-franchisee-position-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Subscriptions API from Harri — 1 operation(s) for franchisee subscriptions.
  name: Harri Franchisee Subscriptions API
  phrasing_intents:
  - id: ListFranchiseeSubscriptions
    intent: List a franchisee's subscriptions
    question: Which subscriptions does a franchisee have?
  phrasing_ops: 1
  slug: harri-franchisee-subscriptions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee TippedStatuses API from Harri — 2 operation(s) for franchisee tippedstatuses.
  name: Harri Franchisee TippedStatuses API
  phrasing_intents:
  - id: FranshiseesGetEmployeeTippedStatuses
    intent: Get an employee's tipped status on a position
    question: Is a particular employee tipped on a given position?
  - id: FranshiseesCreateEmployeeTippedStatus
    intent: Define a tipped status for an employee
    question: How do I mark an employee as tipped on a position?
  - id: FranshiseesUpdateEmployeeTippedStatus
    intent: Update an employee's tipped status
    question: Can I change an employee's tipped status on a position?
  - id: FranshiseesDeleteEmployeeTippedStatus
    intent: Delete an employee's tipped status
    question: How do I remove a tipped status from an employee?
  phrasing_ops: 4
  slug: harri-franchisee-tippedstatuses-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee TroncAmounts API from Harri — 3 operation(s) for franchisee troncamounts.
  name: Harri Franchisee TroncAmounts API
  phrasing_intents:
  - id: FranshiseesGetEmployeeTroncAmounts
    intent: Get an employee's tronc amount
    question: What is a barista's tronc amount for a given pay type?
  - id: FranshiseesCreateEmployeeTroncAmount
    intent: Set a new tronc amount for an employee
    question: How do I set a new tronc amount for a barista?
  - id: FranshiseesUpdateEmployeeTroncAmount
    intent: Update an employee's tronc amount
    question: Can I change an existing tronc amount for an employee?
  - id: FranshiseesDeleteEmployeeTroncAmount
    intent: Delete an employee's tronc amount
    question: How do I remove a tronc amount from an employee?
  phrasing_ops: 4
  slug: harri-franchisee-troncamounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee TroncPoints API from Harri — 3 operation(s) for franchisee troncpoints.
  name: Harri Franchisee TroncPoints API
  phrasing_intents:
  - id: FranshiseesGetEmployeeTroncPoints
    intent: Get one employee's tronc points for a pay type
    question: How many tronc points does a specific employee have for a given pay type?
  - id: FranshiseesCreateEmployeeTroncPoint
    intent: Define a new tronc point for an employee
    question: How do I add a new tronc point to an employee's record?
  - id: FranshiseesUpdateEmployeeTroncPoint
    intent: Update an existing employee tronc point
    question: Can I change an existing tronc point on an employee?
  - id: FranshiseesDeleteEmployeeTroncPoint
    intent: Delete an employee tronc point
    question: How do I remove a tronc point from an employee?
  phrasing_ops: 4
  slug: harri-franchisee-troncpoints-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisee Troncs API from Harri — 2 operation(s) for franchisee troncs.
  name: Harri Franchisee Troncs API
  phrasing_intents:
  - id: FranshiseesGetEmployeeTronc
    intent: List an employee's troncs for a pay type
    question: How do I see an employee's troncs for a given pay type at a franchise?
  - id: FranshiseesCreateEmployeeTronc
    intent: Define a new tronc for an employee
    question: How do I set up a new tronc for an employee on a pay type?
  - id: FranshiseesUpdateEmployeeTronc
    intent: Update an employee's tronc
    question: Can I change the value of an existing employee tronc?
  - id: FranshiseesDeleteEmployeeTronc
    intent: Delete an employee's tronc
    question: How do I remove a tronc from an employee?
  phrasing_ops: 4
  slug: harri-franchisee-troncs-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Franchisees API from Harri — 1 operation(s) for franchisees.
  name: Harri Franchisees API
  phrasing_intents:
  - id: FranshiseesGetAllFranchisees
    intent: List all franchisees
    question: Which franchisees are set up in the system?
  phrasing_ops: 1
  slug: harri-franchisees-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The HourlyRates API from Harri — 2 operation(s) for hourlyrates.
  name: Harri Hourly Rates API
  phrasing_intents:
  - id: GetEmployeePayRates
    intent: Get an employee's hourly rate for a position
    question: What is a given employee's hourly rate for a particular position at a location?
  - id: CreateEmployeePayRate
    intent: Create an hourly rate for an employee on a position
    question: How do I set an hourly rate for an employee on a specific position?
  - id: UpdateEmployeePayRate
    intent: Update an hourly rate for an employee on a position
    question: How do I change an existing hourly rate for an employee on a position?
  - id: DeleteEmployeePayRateV2
    intent: Delete an hourly rate for an employee on a position
    question: How do I remove an hourly rate for an employee on a position?
  phrasing_ops: 4
  slug: harri-hourlyrates-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Location API from Harri — 1 operation(s) for location.
  name: Harri Location API
  phrasing_intents:
  - id: GetAllLocations
    intent: List all locations
    question: What locations are set up in Harri?
  phrasing_ops: 1
  slug: harri-location-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Mapping API from Harri — 11 operation(s) for mapping.
  name: Harri Mapping API
  phrasing_intents:
  - id: api_v1_employees_mappings_list
    intent: List payroll system mappings for employees
    question: How do I see which employees are mapped to payroll system fields?
  - id: api_v1_employees_mappings_create
    intent: Create employee mappings
    question: How do I map several internal employees to external payroll IDs at once?
  - id: api_v2_employees_mappings_list
    intent: List employee mappings (v2)
    question: Which employees are mapped in the v2 employee mapping list?
  - id: api_v1_employees_mappings_update
    intent: Update an employee mapping
    question: How do I change the external ID an employee maps to?
  - id: api_v1_locations_mappings_list
    intent: List location mappings
    question: Which internal locations map to which external IDs?
  - id: api_v1_locations_mappings_create
    intent: Create location mappings
    question: How do I map internal locations to external IDs?
  - id: api_v1_locations_mappings_update
    intent: Update a location mapping
    question: How do I change the external ID a location maps to?
  - id: api_v1_positions_mappings_list
    intent: List position mappings
    question: Which internal positions map to which external job titles?
  phrasing_ops: 15
  slug: harri-mapping-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The MaxWeeklyHours API from Harri — 6 operation(s) for maxweeklyhours.
  name: Harri Max Weekly Hours API
  phrasing_intents:
  - id: GetEmployeeLocationMaxWeeklyHours
    intent: Get an employee's max weekly hours at a location
    question: What is the maximum number of hours an employee is allowed to work per week at a specific location?
  - id: CreateEmployeeLocationMaxWeeklyHours
    intent: Set an employee's max weekly hours at a location
    question: How do I cap an employee's hours at a particular location?
  - id: UpdateEmployeeLocationMaxWeeklyHours
    intent: Change an employee's max weekly hours at a location
    question: Can I raise or lower an employee's weekly hours cap at a location?
  - id: DeleteEmployeeLocationMaxWeeklyHours
    intent: Remove an employee's max weekly hours at a location
    question: How do I remove a weekly hours cap at a location?
  - id: GetEmployeeMaxWeeklyHours
    intent: Get an employee's max weekly hours across all locations
    question: What is the maximum weekly hours an employee can work overall?
  - id: CreateEmployeeMaxWeeklyHours
    intent: Set an employee's max weekly hours overall
    question: How do I cap an employee's hours across all locations?
  - id: UpdateEmployeeMaxWeeklyHours
    intent: Change an employee's max weekly hours overall
    question: Can I change an employee's overall weekly hours cap?
  - id: DeleteEmployeeMaxWeeklyHours
    intent: Remove an employee's max weekly hours overall
    question: How do I remove an employee's overall weekly hours cap?
  phrasing_ops: 12
  slug: harri-maxweeklyhours-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Minor Details API from Harri — 2 operation(s) for minor details.
  name: Harri Minor Details API
  phrasing_intents:
  - id: GetLocationSchoolTemplates
    intent: List a location's school calendar templates
    question: Which school calendar templates are active at a location?
  - id: GetLocationMinorTypes
    intent: List a location's minor types
    question: What minor types are defined for a location?
  phrasing_ops: 2
  slug: harri-minor-details-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The PayTypes API from Harri — 3 operation(s) for paytypes.
  name: Harri Pay Types API
  phrasing_intents:
  - id: GetEmployeePayTypes
    intent: List an employee's pay types
    question: What pay types are set up for an employee?
  - id: UpdateEmployeePayType
    intent: Change a pay type's start date
    question: How do I change the start date of an existing pay type?
  - id: DeleteEmployeePayTypes
    intent: Delete an employee pay type
    question: How do I remove a pay type from an employee?
  - id: CreatePayTypeV4
    intent: Create an employee pay type
    question: How do I set up a new pay type for an employee?
  phrasing_ops: 4
  slug: harri-paytypes-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Position API from Harri — 1 operation(s) for position.
  name: Harri Position API
  phrasing_intents:
  - id: GetAllPositions
    intent: List all open positions
    question: What positions are currently open?
  phrasing_ops: 1
  slug: harri-position-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Subscriptions API from Harri — 1 operation(s) for subscriptions.
  name: Harri Subscriptions API
  phrasing_intents:
  - id: ListClientSubscriptions
    intent: List my subscriptions
    question: Which subscriptions does my client have?
  phrasing_ops: 1
  slug: harri-subscriptions-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The TippedStatuses API from Harri — 2 operation(s) for tippedstatuses.
  name: Harri Tipped Statuses API
  phrasing_intents:
  - id: GetEmployeeTippedStatuses
    intent: Get tipped status for an employee on a position
    question: Is an employee tipped on a specific position at a location?
  - id: CreateEmployeeTippedStatus
    intent: Set tipped status for an employee on a position
    question: How do I mark an employee as tipped on a position?
  - id: UpdateEmployeeTippedStatus
    intent: Update an employee's existing tipped status
    question: How do I change a tipped status record I already created for an employee's position?
  - id: DeleteEmployeeTippedStatus
    intent: Delete an employee's tipped status on a position
    question: How do I remove an employee's tipped status on a position?
  phrasing_ops: 4
  slug: harri-tippedstatuses-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The TroncAmounts API from Harri — 3 operation(s) for troncamounts.
  name: Harri Tronc Amounts API
  phrasing_intents:
  - id: GetEmployeeTroncAmounts
    intent: Get an employee's tronc amounts
    question: How much tronc does an employee have for a given pay type?
  - id: CreateEmployeeTroncAmount
    intent: Define a new tronc amount for an employee
    question: How do I set a new tronc amount for an employee?
  - id: UpdateEmployeeTroncAmount
    intent: Update an existing tronc amount
    question: Can I change an existing tronc amount for an employee?
  - id: DeleteEmployeeTroncAmount
    intent: Delete an employee tronc amount
    question: How do I remove a tronc amount from an employee?
  phrasing_ops: 4
  slug: harri-troncamounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The TroncPoints API from Harri — 3 operation(s) for troncpoints.
  name: Harri Tronc Points API
  phrasing_intents:
  - id: GetEmployeeTroncPoints
    intent: Get an employee's tronc points
    question: How many tronc points does a barista have?
  - id: CreateEmployeeTroncPoint
    intent: Define a new tronc point for an employee
    question: How do I add a new tronc point to an employee's record?
  - id: UpdateEmployeeTroncPoint
    intent: Update an employee's tronc point
    question: Can I change an existing tronc point on an employee?
  - id: DeleteEmployeeTroncPoint
    intent: Delete an employee's tronc point
    question: How do I remove a tronc point from an employee?
  phrasing_ops: 4
  slug: harri-troncpoints-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Troncs API from Harri — 2 operation(s) for troncs.
  name: Harri Troncs API
  phrasing_intents:
  - id: GetEmployeeTronc
    intent: Get a pay type's troncs for an employee
    question: Can I see an employee's troncs for a specific pay type?
  - id: CreateEmployeeTronc
    intent: Define a new employee tronc
    question: How do I set up a new tronc for an employee on a pay type?
  - id: UpdateEmployeeTronc
    intent: Update an employee tronc
    question: Can I change the value of an existing employee tronc?
  - id: DeleteEmployeeTronc
    intent: Delete an employee tronc
    question: How do I remove an employee tronc?
  phrasing_ops: 4
  slug: harri-troncs-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Bank Accounts API from Harri — 1 operation(s) for bank accounts.
  name: Harri Bank Accounts API
  phrasing_intents:
  - id: GetEmployeeBankAccounts
    intent: Get an employee's bank accounts
    question: Which bank accounts are on file for an employee?
  - id: UpdateEmployeeBankAccount
    intent: Update or create an employee's bank account
    question: How do I add or update an employee's bank account?
  phrasing_ops: 2
  slug: harri-bank-accounts-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Cost Centers API from Harri — 1 operation(s) for cost centers.
  name: Harri Cost Centers API
  phrasing_intents:
  - id: GetLocationCostCenters
    intent: List a location's cost centers
    question: Which cost centers are set up for a location?
  phrasing_ops: 1
  slug: harri-cost-centers-api
- baseURL: https://gateway.harri.com/open-api-hub
  baseurl_source: declared
  description: The Job Title API from Harri — 1 operation(s) for job title.
  name: Harri Job Title API
  phrasing_intents:
  - id: GetAllJobTitles
    intent: List all job titles
    question: What job titles are available in the Harri system?
  phrasing_ops: 1
  slug: harri-job-title-api
artifact_total: 168
asyncapis:
- description: ''
  name: Harri Webhooks
  slug: harri-webhooks
collections:
- collection_type: open
  name: Harri Employee Open Absences API
  slug: open-harri-absences-api
- collection_type: open
  name: Harri Employee Open Annual Rates API
  slug: open-harri-annualrates-api
- collection_type: open
  name: Harri Employee Open Bank Accounts API
  slug: open-harri-bankaccounts-api
- collection_type: open
  name: Harri Employee Open Corporate Users API
  slug: open-harri-corporate-users-api
- collection_type: open
  name: Harri Employee Open Cost Centers API
  slug: open-harri-costcenters-api
- collection_type: open
  name: Harri Employee Open Deprecated AnnualRates API
  slug: open-harri-deprecated-annualrates-api
- collection_type: open
  name: Harri Employee Open Deprecated BankAccounts API
  slug: open-harri-deprecated-bankaccounts-api
- collection_type: open
  name: Harri Employee Open Deprecated Employee API
  slug: open-harri-deprecated-employee-api
- collection_type: open
  name: Harri Employee Open Deprecated EmployeeLocation API
  slug: open-harri-deprecated-employeelocation-api
- collection_type: open
  name: Harri Employee Open Deprecated EmployeePositions API
  slug: open-harri-deprecated-employeepositions-api
- collection_type: open
  name: Harri Employee Open Deprecated Employment API
  slug: open-harri-deprecated-employment-api
- collection_type: open
  name: Harri Employee Open Deprecated Event API
  slug: open-harri-deprecated-event-api
- collection_type: open
  name: Harri Employee Open Deprecated Financial API
  slug: open-harri-deprecated-financial-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee AnnualRates API
  slug: open-harri-deprecated-franchisee-annualrates-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee BankAccounts API
  slug: open-harri-deprecated-franchisee-bankaccounts-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee Employee API
  slug: open-harri-deprecated-franchisee-employee-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee EmployeeLocation API
  slug: open-harri-deprecated-franchisee-employeelocation-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee EmployeePositions API
  slug: open-harri-deprecated-franchisee-employeepositions-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee Employment API
  slug: open-harri-deprecated-franchisee-employment-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee Financial API
  slug: open-harri-deprecated-franchisee-financial-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee HourlyRates API
  slug: open-harri-deprecated-franchisee-hourlyrates-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee MaxWeeklyHours API
  slug: open-harri-deprecated-franchisee-maxweeklyhours-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee PayTypes API
  slug: open-harri-deprecated-franchisee-paytypes-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee TippedStatuses API
  slug: open-harri-deprecated-franchisee-tippedstatuses-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee TroncAmounts API
  slug: open-harri-deprecated-franchisee-troncamounts-api
- collection_type: open
  name: Harri Employee Open Deprecated Franchisee TroncPoints API
  slug: open-harri-deprecated-franchisee-troncpoints-api
- collection_type: open
  name: Harri Employee Open Deprecated HourlyRates API
  slug: open-harri-deprecated-hourlyrates-api
- collection_type: open
  name: Harri Employee Open Deprecated MaxWeeklyHours API
  slug: open-harri-deprecated-maxweeklyhours-api
- collection_type: open
  name: Harri Employee Open Deprecated PayTypes API
  slug: open-harri-deprecated-paytypes-api
- collection_type: open
  name: Harri Employee Open Deprecated TippedStatuses API
  slug: open-harri-deprecated-tippedstatuses-api
- collection_type: open
  name: Harri Employee Open Deprecated TroncAmounts API
  slug: open-harri-deprecated-troncamounts-api
- collection_type: open
  name: Harri Employee Open Deprecated TroncPoints API
  slug: open-harri-deprecated-troncpoints-api
- collection_type: open
  name: Harri Open Employee API
  slug: open-harri-employee-api
- collection_type: open
  name: Harri Employee Open Employee Job Title API
  slug: open-harri-employeejobtitle-api
- collection_type: open
  name: Harri Employee Open Employee Location API
  slug: open-harri-employeelocation-api
- collection_type: open
  name: Harri Employee Open Employee Positions API
  slug: open-harri-employeepositions-api
- collection_type: open
  name: Harri - External Brand Management Employer APIs API
  slug: open-harri-employer-apis-api
- collection_type: open
  name: Harri - External Brand Management Employer APIs V2 API
  slug: open-harri-employer-apis-v2-api
- collection_type: open
  name: Harri Employee Open Employment API
  slug: open-harri-employment-api
- collection_type: open
  name: Harri Employee Open Event API
  slug: open-harri-event-api
- collection_type: open
  name: Harri Employee Open Franchisee Absences API
  slug: open-harri-franchisee-absences-api
- collection_type: open
  name: Harri Employee Open Franchisee AnnualRates API
  slug: open-harri-franchisee-annualrates-api
- collection_type: open
  name: Harri Employee Open Franchisee BankAccounts API
  slug: open-harri-franchisee-bankaccounts-api
- collection_type: open
  name: Harri Employee Open Franchisee CostCenters API
  slug: open-harri-franchisee-costcenters-api
- collection_type: open
  name: Harri Employee Open Franchisee Employee API
  slug: open-harri-franchisee-employee-api
- collection_type: open
  name: Harri Employee Open Franchisee EmployeeJobTitle API
  slug: open-harri-franchisee-employeejobtitle-api
- collection_type: open
  name: Harri Employee Open Franchisee EmployeeLocation API
  slug: open-harri-franchisee-employeelocation-api
- collection_type: open
  name: Harri Employee Open Franchisee EmployeePositions API
  slug: open-harri-franchisee-employeepositions-api
- collection_type: open
  name: Harri - External Brand Management Franchisee Employer APIs API
  slug: open-harri-franchisee-employer-apis-api
- collection_type: open
  name: Harri - External Brand Management Franchisee Employer APIs V2 API
  slug: open-harri-franchisee-employer-apis-v2-api
- collection_type: open
  name: Harri Employee Open Franchisee Employment API
  slug: open-harri-franchisee-employment-api
- collection_type: open
  name: Harri Employee Open Franchisee Event API
  slug: open-harri-franchisee-event-api
- collection_type: open
  name: Harri Employee Open Franchisee HourlyRates API
  slug: open-harri-franchisee-hourlyrates-api
- collection_type: open
  name: Harri Employee Open Franchisee JobTitle API
  slug: open-harri-franchisee-jobtitle-api
- collection_type: open
  name: Harri Employee Open Franchisee Location API
  slug: open-harri-franchisee-location-api
- collection_type: open
  name: Harri Franchisee Mapping API
  slug: open-harri-franchisee-mapping-api
- collection_type: open
  name: Harri Employee Open Franchisee MaxWeeklyHours API
  slug: open-harri-franchisee-maxweeklyhours-api
- collection_type: open
  name: Harri Employee Open Franchisee PayTypes API
  slug: open-harri-franchisee-paytypes-api
- collection_type: open
  name: Harri Employee Open Franchisee Position API
  slug: open-harri-franchisee-position-api
- collection_type: open
  name: Harri Employee Open Franchisee Subscriptions API
  slug: open-harri-franchisee-subscriptions-api
- collection_type: open
  name: Harri Employee Open Franchisee TippedStatuses API
  slug: open-harri-franchisee-tippedstatuses-api
- collection_type: open
  name: Harri Employee Open Franchisee TroncAmounts API
  slug: open-harri-franchisee-troncamounts-api
- collection_type: open
  name: Harri Employee Open Franchisee TroncPoints API
  slug: open-harri-franchisee-troncpoints-api
- collection_type: open
  name: Harri Employee Open Franchisee Troncs API
  slug: open-harri-franchisee-troncs-api
- collection_type: open
  name: Harri Employee Open Franchisees API
  slug: open-harri-franchisees-api
- collection_type: open
  name: Harri Employee Open Hourly Rates API
  slug: open-harri-hourlyrates-api
- collection_type: open
  name: Harri Employee Open Job Title API
  slug: open-harri-jobtitle-api
- collection_type: open
  name: Harri Employee Open Location API
  slug: open-harri-location-api
- collection_type: open
  name: Harri Mapping API
  slug: open-harri-mapping-api
- collection_type: open
  name: Harri Employee Open Max Weekly Hours API
  slug: open-harri-maxweeklyhours-api
- collection_type: open
  name: Harri Employee Open Minor Details API
  slug: open-harri-minor-details-api
- collection_type: open
  name: Harri Employee Open Pay Types API
  slug: open-harri-paytypes-api
- collection_type: open
  name: Harri Employee Open Position API
  slug: open-harri-position-api
- collection_type: open
  name: Harri Employee Open Subscriptions API
  slug: open-harri-subscriptions-api
- collection_type: open
  name: Harri Employee Open Tipped Statuses API
  slug: open-harri-tippedstatuses-api
- collection_type: open
  name: Harri Employee Open Tronc Amounts API
  slug: open-harri-troncamounts-api
- collection_type: open
  name: Harri Employee Open Tronc Points API
  slug: open-harri-troncpoints-api
- collection_type: open
  name: Harri Employee Open Troncs API
  slug: open-harri-troncs-api
common:
- group: other
  href: https://artifacts.apis.io/harri/capabilities/harri-capability-edges.yml
  title: Harri Business Capability Map
  type: CapabilityMap
  url: capabilities/harri-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/harri/overlays/harri-employee-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/harri-employee-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/harri/agentic-access/harri-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harri-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harri/security/harri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harri-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/harri/scopes/harri-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/harri-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://harri.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.harri.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.harri.com/about-api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.harri.com/employees/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.harri.com/authentication/
- group: auth
  href: https://artifacts.apis.io/harri/authentication/harri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harri-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://developer.harri.com/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://harri.com/request-a-demo/
- group: company
  title: ''
  type: Blog
  url: https://resources.harri.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HarriLLC
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harri.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harri.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.harri.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.harri.com/api-release-notes/
- group: design
  href: https://artifacts.apis.io/harri/lifecycle/harri-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harri-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/harri/changelog/harri-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harri-changelog.yml
- group: design
  href: https://artifacts.apis.io/harri/asyncapi/harri-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/harri-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/harri/rate-limits/harri-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harri-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/harri/errors/harri-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harri-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harri/conventions/harri-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harri-conventions.yml
- group: design
  href: https://artifacts.apis.io/harri/conformance/harri-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harri-conformance.yml
- group: design
  href: https://artifacts.apis.io/harri/data-model/harri-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harri-data-model.yml
- group: build
  href: https://artifacts.apis.io/harri/packages/harri-packages.yml
  title: ''
  type: Packages
  url: packages/harri-packages.yml
- group: agent
  href: https://artifacts.apis.io/harri/well-known/harri-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harri-well-known.yml
- group: agent
  href: https://artifacts.apis.io/harri/mcp/harri-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/harri-mcp.yml
- group: agent
  href: https://artifacts.apis.io/harri/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/harri/llms/harri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harri-llms.txt
- group: commercial
  href: https://artifacts.apis.io/harri/terms/harri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harri/privacy/harri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harri/eligibility/harri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harri-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harri/ai-preferences/harri-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harri-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harri/data-license/harri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harri-data-license.yml
created: '2026-08-04'
description: Harri is a hospitality-first human capital management (HCM) and workforce management platform used by enterprise restaurants, hotels, retailers, grocers and care operators to run the full employee lifecycle — talent acquisition and onboarding, scheduling and demand forecasting, time and attendance, labor compliance, payroll data export and workforce analytics. Harri exposes a public Open API Hub through its developer portal at developer.harri.com, secured with OAuth 2.0 client credentials and fronted by an API gateway at gateway.harri.com. The published surface covers employee records, locations, positions, job titles, pay types, hourly and annual rates, tronc and tip distribution, employment periods, absences, max weekly hours and working patterns, external-system ID mappings, platform events and webhook subscriptions, plus an employer/brand-management surface for above-store admin users. A parallel franchisee-scoped path set mirrors the corporate endpoints for multi-brand
  and franchise operators.
image: https://cdn.harri.com/10c3cd15-ec51-41c0-ba18-3227e664ad83/images/icons/apple-touch-icon.png
layout: provider
modified: '2026-08-04'
name: Harri
nav: Providers
network: true
overview: 'Harri publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Absences API, Annual Rates API, Corporate Users API, and 75 more. Tagged areas include Human Resources, Workforce Management, Hospitality, Restaurant, and Scheduling.


  The Harri catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Harri''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, support, engineering blog, and 30 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 1
  name: Harri Rate Limits
  slug: harri-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Harri API Rules
  rule_count: 56
  severity_counts:
    error: 41
    hint: 0
    info: 6
    warn: 9
  slug: harri-rules
scopes:
- name: Harri Scopes
  scope_count: 0
  slug: harri-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.8
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.15
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 52.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/harri/harri-2026-08-07T165958.png
security:
- kind: authentication
  name: Harri Authentication
  slug: harri-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Harri Domain Security
  slug: harri-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: Manage Harri employers, brands and above-store admin users
  slug: harri-manage-employers-and-admins
  url: https://artifacts.apis.io/harri/skills/harri-manage-employers-and-admins.md
- name: Monitor Harri platform events and webhook delivery
  slug: harri-monitor-events
  url: https://artifacts.apis.io/harri/skills/harri-monitor-events.md
- name: Onboard a new hire into Harri
  slug: harri-onboard-new-hire
  url: https://artifacts.apis.io/harri/skills/harri-onboard-new-hire.md
- name: Reconcile Harri records with an external payroll or POS system
  slug: harri-reconcile-payroll-ids
  url: https://artifacts.apis.io/harri/skills/harri-reconcile-payroll-ids.md
- name: Terminate or rehire an employee in Harri
  slug: harri-terminate-and-rehire
  url: https://artifacts.apis.io/harri/skills/harri-terminate-and-rehire.md
slug: harri
tags:
- Human Resources
- Workforce Management
- Hospitality
- Restaurant
- Scheduling
- Time and Attendance
- Payroll
- Talent Acquisition
- Labor Compliance
- HCM
website: https://harri.com/
---
