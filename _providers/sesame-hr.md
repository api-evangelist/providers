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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Sesame HR Agentic Access
  operation_count: 33
  slug: sesame-hr-agentic-access
  summary_line: 33 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Vacation and absence calendars, day-off requests, holidays, and leave.
  name: Sesame HR Absences and Leave API
  phrasing_intents:
  - id: listVacationDayOffRequests
    intent: List vacation day-off requests
    question: Which vacation day-off requests are pending for an employee?
  - id: createVacationDayOffRequest
    intent: Request a vacation day-off
    question: How do I request a vacation day-off for an employee?
  - id: acceptVacationDayOffRequest
    intent: Approve a vacation day-off request
    question: How do I approve a pending vacation day-off request?
  - id: rejectVacationDayOffRequest
    intent: Reject a vacation day-off request
    question: How do I reject a vacation day-off request?
  - id: listHolidays
    intent: List company holidays
    question: What holidays are defined across the company's calendars?
  phrasing_ops: 5
  slug: sesame-hr-absences-and-leave-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Departments, offices, and the organization chart.
  name: Sesame HR Departments and Org API
  phrasing_intents:
  - id: listDepartments
    intent: List company departments
    question: Which departments exist in our company?
  - id: createDepartment
    intent: Create a department
    question: How do I create a new department?
  - id: updateDepartment
    intent: Rename a department
    question: How do I rename an existing department?
  - id: deleteDepartment
    intent: Delete a department
    question: How do I remove a department?
  - id: listEmployeeDepartments
    intent: List an employee's department assignments
    question: Which departments is a given employee assigned to?
  - id: assignEmployeeDepartment
    intent: Assign an employee to a department
    question: How do I put an employee in a department?
  - id: listOffices
    intent: List company offices
    question: Which offices or work centers does the company have?
  - id: createOffice
    intent: Create an office
    question: How do I add a new office?
  phrasing_ops: 9
  slug: sesame-hr-departments-and-org-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Employee records and their manager relationships.
  name: Sesame HR Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees in our company?
  - id: createEmployee
    intent: Add an employee
    question: How do I add a new employee to the company?
  - id: getEmployee
    intent: Get an employee
    question: What are the details of a specific employee?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an employee's phone number?
  - id: deleteEmployee
    intent: Delete an employee
    question: How do I remove an employee from the company?
  - id: listEmployeeManagers
    intent: List an employee's managers
    question: Who are the managers assigned to an employee?
  - id: assignEmployeeManager
    intent: Assign a manager to an employee
    question: How do I assign a manager to an employee?
  phrasing_ops: 7
  slug: sesame-hr-employees-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Token and account metadata.
  name: Sesame HR Meta API
  phrasing_intents:
  - id: getTokenInfo
    intent: Check my API token and company
    question: Is my Sesame HR API token still valid?
  phrasing_ops: 1
  slug: sesame-hr-meta-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Planners, shifts, and schedule templates.
  name: Sesame HR Scheduling API
  phrasing_intents:
  - id: listPlanners
    intent: List scheduling planners
    question: Who are the company's scheduling planners?
  - id: assignPlannerShifts
    intent: Assign shifts to employees
    question: How do I assign shifts to employees within a planner?
  - id: listShifts
    intent: List shift definitions
    question: What shift definitions exist in the company?
  - id: createShift
    intent: Create a shift definition
    question: How do I create a new shift definition?
  - id: listScheduleTemplates
    intent: List schedule templates
    question: Which reusable schedule templates are available?
  phrasing_ops: 5
  slug: sesame-hr-scheduling-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Clock in / out, work entries, and worked-hours analytics.
  name: Sesame HR Time Tracking API
  phrasing_intents:
  - id: clockIn
    intent: Clock an employee in
    question: How do I record an employee's check-in?
  - id: clockOut
    intent: Clock an employee out
    question: How do I record an employee's check-out?
  - id: listWorkEntries
    intent: List an employee's time-clock records
    question: What did an employee clock in and out for on a given day?
  - id: createWorkEntry
    intent: Add a manual time-clock record
    question: How do I add a corrected check-in and check-out for an employee?
  - id: listWorkedHours
    intent: Get worked hours totals per employee
    question: How many hours has each employee worked this month?
  phrasing_ops: 5
  slug: sesame-hr-time-tracking-api
- baseURL: https://api-eu1.sesametime.com/core/v3
  baseurl_source: declared
  description: Webhook subscription management.
  name: Sesame HR Webhooks API
  phrasing_intents:
  - id: manageWebhooks
    intent: Subscribe to Sesame HR events
    question: How do I get notified when employees clock in or out?
  phrasing_ops: 1
  slug: sesame-hr-webhooks-api
artifact_total: 23
collections:
- collection_type: open
  name: Sesame HR Public Absences and Leave API
  slug: open-sesame-hr-absences-and-leave-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Departments and Org API
  slug: open-sesame-hr-departments-and-org-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Employees API
  slug: open-sesame-hr-employees-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Meta API
  slug: open-sesame-hr-meta-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Scheduling API
  slug: open-sesame-hr-scheduling-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Time Tracking API
  slug: open-sesame-hr-time-tracking-api
- collection_type: open
  name: Sesame HR Public Absences and Leave Webhooks API
  slug: open-sesame-hr-webhooks-api
- collection_type: open
  name: Sesame HR Public API
  slug: open-sesame-hr
common:
- group: auth
  href: https://artifacts.apis.io/sesame-hr/security/sesame-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sesame-hr-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sesamehr.com/blog/
- group: other
  href: https://artifacts.apis.io/sesame-hr/capabilities/sesame-hr-capability-edges.yml
  title: Sesame HR Business Capability Map
  type: CapabilityMap
  url: capabilities/sesame-hr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sesame-hr/agentic-access/sesame-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sesame-hr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sesame-hr/authentication/sesame-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sesame-hr-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sesamehr
- group: company
  title: ''
  type: Website
  url: https://www.sesamehr.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.sesametime.com/introduction
- group: commercial
  href: https://artifacts.apis.io/sesame-hr/plans/sesame-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sesame-hr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sesame-hr/rate-limits/sesame-hr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sesame-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sesame-hr/finops/sesame-hr-finops.yml
  title: ''
  type: FinOps
  url: finops/sesame-hr-finops.yml
created: '2026-07-11'
description: Sesame HR is an all-in-one HR and time-tracking platform used by small and mid-sized companies across Spain, Latin America, and beyond to manage employees, time clock (check-in / check-out), work hours, shifts and scheduling, vacations, absences and leave, contracts, payroll data, and recruitment. The Sesame Public API (v3) exposes that same functionality over a documented REST interface authenticated with a Bearer API token, letting teams sync HRIS data with payroll and ERP systems, build custom dashboards, and automate onboarding, shift assignment, and absence-approval workflows.
finops:
- has_sources: true
  method: generated
  name: Sesame HR Finops
  primary_unit: ''
  service_category: Human Resources and Workforce Management
  slug: sesame-hr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sesame-hr.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sesametime.com over HTTP.
  name: Sesame HR MCP Server
  slug: sesame-hr
modified: '2026-10-06'
name: Sesame HR
nav: Providers
network: true
overview: 'Sesame HR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Absences and Leave API, Departments and Org API, Employees API, and 4 more. Tagged areas include Human Resources, HRIS, Time Tracking, Workforce Management, and Employee Management.


  The Sesame HR catalog on APIs.io includes 1 Spectral governance ruleset.


  Sesame HR''s developer surface includes engineering blog, authentication, documentation, and 8 more developer resources.'
plans:
- name: Sesame HR Plans Pricing
  plan_count: 4
  slug: sesame-hr-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Sesame HR Rate Limits
  slug: sesame-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Sesame HR API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: sesame-hr-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 18.8
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 29.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sesame-hr/sesame-hr-2026-09-02T155017.png
security:
- kind: authentication
  name: Sesame HR Authentication
  slug: sesame-hr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sesame HR Domain Security
  slug: sesame-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sesame-hr
tags:
- Human Resources
- HRIS
- Time Tracking
- Workforce Management
- Employee Management
- Attendance
- Absence Management
- Scheduling
- Payroll
website: https://www.sesamehr.com
---
