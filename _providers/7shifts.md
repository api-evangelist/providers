---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
    pagination_ratio: partial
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: 7shifts Agentic Access
  operation_count: 33
  slug: 7shifts-agentic-access
  summary_line: 33 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Employee availability records.
  name: 7shifts Availability API
  phrasing_intents:
  - id: listAvailabilities
    intent: List employee availability
    question: Which employees have set their availability for a week?
  phrasing_ops: 1
  slug: 7shifts-availability-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Company resources for 7shifts accounts.
  name: 7shifts Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies exist in my account?
  - id: retrieveCompany
    intent: Get a company
    question: How do I look up one company by ID?
  phrasing_ops: 2
  slug: 7shifts-companies-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Departments within a location.
  name: 7shifts Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List a company's departments
    question: Which departments exist in my restaurant company?
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to a location?
  phrasing_ops: 2
  slug: 7shifts-departments-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Identity introspection for the authenticated token.
  name: 7shifts Identity API
  phrasing_intents:
  - id: retrieveIdentity
    intent: Get the user behind my token
    question: Which user does my access token belong to?
  phrasing_ops: 1
  slug: 7shifts-identity-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Physical restaurant locations within a company.
  name: 7shifts Locations API
  phrasing_intents:
  - id: listLocations
    intent: List company locations
    question: Which locations does my company have in 7shifts?
  - id: createLocation
    intent: Add a company location
    question: How do I add a new restaurant location to my company?
  - id: retrieveLocation
    intent: Get one company location
    question: What are the details of a specific location?
  phrasing_ops: 3
  slug: 7shifts-locations-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Sales, labor, and worked-hours reporting.
  name: 7shifts Reporting API
  phrasing_intents:
  - id: retrieveDailySalesAndLabor
    intent: Get daily sales and labor for a date range
    question: How much did my restaurant make in sales versus labor each day last month?
  phrasing_ops: 1
  slug: 7shifts-reporting-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Job roles within a department.
  name: 7shifts Roles API
  phrasing_intents:
  - id: listRoles
    intent: List job roles
    question: What job roles exist in my company?
  - id: createRole
    intent: Create a job role
    question: How do I add a new job role like bartender or host?
  phrasing_ops: 2
  slug: 7shifts-roles-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Sales receipts and POS-integrated sales data.
  name: 7shifts Sales API
  phrasing_intents:
  - id: listReceipts
    intent: List sales receipts
    question: How do I pull the daily sales receipts from my POS?
  - id: createReceipt
    intent: Record a POS receipt
    question: How do I import a sale from my point of sale into 7shifts?
  phrasing_ops: 2
  slug: 7shifts-sales-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Scheduled shifts assigned to users.
  name: 7shifts Shifts API
  phrasing_intents:
  - id: listShifts
    intent: List a company's shifts
    question: Which shifts are scheduled at a restaurant location?
  - id: createShift
    intent: Create a shift
    question: How do I schedule a new shift for a staff member?
  - id: retrieveShift
    intent: Get a shift
    question: What are the start, end and attendance status of one shift?
  - id: deleteShift
    intent: Delete a shift
    question: How do I remove a shift from the schedule?
  phrasing_ops: 4
  slug: 7shifts-shifts-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Time off requests and approvals.
  name: 7shifts Time Off API
  phrasing_intents:
  - id: listTimeOff
    intent: List time-off requests
    question: Which employees have taken time off this week?
  - id: createTimeOff
    intent: Request time off
    question: How do I request a day off?
  - id: approveTimeOff
    intent: Approve a time-off request
    question: How do I approve an employee's time-off request?
  phrasing_ops: 3
  slug: 7shifts-time-off-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Clock-in and clock-out time tracking records.
  name: 7shifts Time Punches API
  phrasing_intents:
  - id: listTimePunches
    intent: List employee time punches
    question: How do I see when my team clocked in and out?
  - id: createTimePunch
    intent: Record a team member's time punch
    question: Can I clock a team member in and out manually?
  - id: retrieveTimePunch
    intent: Get a time punch
    question: What were the clock-in and clock-out times on one time punch?
  phrasing_ops: 3
  slug: 7shifts-time-punches-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Users (employees) scoped to a company.
  name: 7shifts Users API
  phrasing_intents:
  - id: listUsers
    intent: List employees
    question: Which employees are missing from our schedule?
  - id: createUser
    intent: Add an employee
    question: How do I add a new employee to the company?
  - id: retrieveUser
    intent: Get an employee
    question: What are the details of a specific employee?
  - id: updateUser
    intent: Update an employee
    question: How do I change an employee's hourly wage?
  phrasing_ops: 4
  slug: 7shifts-users-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Hourly and salary wage records for users.
  name: 7shifts Wages API
  phrasing_intents:
  - id: listUserWages
    intent: List an employee's wage history
    question: What hourly wage has a team member been paid over time?
  - id: createUserWage
    intent: Set a new wage for an employee
    question: How do I set a new hourly wage for a team member?
  phrasing_ops: 2
  slug: 7shifts-wages-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Company-level webhook subscriptions.
  name: 7shifts Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List a company's webhooks
    question: Which webhooks are configured for my company?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get notified when a shift is created?
  phrasing_ops: 2
  slug: 7shifts-webhooks-api
- baseURL: https://api.7shifts.com/v2
  baseurl_source: declared
  description: Token issuance for Partner OAuth applications.
  name: 7shifts O Auth API
  phrasing_intents:
  - id: createOAuthToken
    intent: Get an access token for the API
    question: How do I exchange a refresh token for a new access token?
  phrasing_ops: 1
  slug: 7shifts-oauth-api
artifact_total: 78
collections:
- collection_type: open
  name: 7shifts Availability API
  slug: open-7shifts-availability-api
- collection_type: open
  name: 7shifts Availability Companies API
  slug: open-7shifts-companies-api
- collection_type: open
  name: 7shifts Availability Departments API
  slug: open-7shifts-departments-api
- collection_type: open
  name: 7shifts Availability Identity API
  slug: open-7shifts-identity-api
- collection_type: open
  name: 7shifts Availability Locations API
  slug: open-7shifts-locations-api
- collection_type: open
  name: 7shifts Availability OAuth API
  slug: open-7shifts-oauth-api
- collection_type: open
  name: 7shifts Availability Reporting API
  slug: open-7shifts-reporting-api
- collection_type: open
  name: 7shifts Availability Roles API
  slug: open-7shifts-roles-api
- collection_type: open
  name: 7shifts Availability Sales API
  slug: open-7shifts-sales-api
- collection_type: open
  name: 7shifts Availability Shifts API
  slug: open-7shifts-shifts-api
- collection_type: open
  name: 7shifts Availability Time Off API
  slug: open-7shifts-time-off-api
- collection_type: open
  name: 7shifts Availability Time Punches API
  slug: open-7shifts-time-punches-api
- collection_type: open
  name: 7shifts Availability Users API
  slug: open-7shifts-users-api
- collection_type: open
  name: 7shifts Availability Wages API
  slug: open-7shifts-wages-api
- collection_type: open
  name: 7shifts Availability Webhooks API
  slug: open-7shifts-webhooks-api
- collection_type: open
  name: 7shifts API
  slug: open-7shifts
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/7shifts/overview
- group: company
  title: ''
  type: Blog
  url: https://www.7shifts.com/blog/
- group: other
  href: https://artifacts.apis.io/7shifts/capabilities/7shifts-capability-edges.yml
  title: 7shifts Business Capability Map
  type: CapabilityMap
  url: capabilities/7shifts-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/7shifts/agentic-access/7shifts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/7shifts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/7shifts/security/7shifts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/7shifts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/7shifts/security/7shifts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/7shifts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/7shifts/authentication/7shifts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/7shifts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/7shifts/scopes/7shifts-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/7shifts-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/7shifts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/7shifts
- group: company
  title: ''
  type: Website
  url: https://www.7shifts.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.7shifts.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.7shifts.com/reference/introduction
- group: commercial
  title: ''
  type: Pricing
  url: https://www.7shifts.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.7shifts.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.7shifts.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.7shifts.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.7shifts.com/llms.txt
- group: design
  href: https://artifacts.apis.io/7shifts/rules/7shifts-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/7shifts-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/7shifts/vocabulary/7shifts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/7shifts-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/7shifts/json-ld/7shifts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/7shifts-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/7shifts/plans/7shifts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/7shifts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/7shifts/rate-limits/7shifts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/7shifts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/7shifts/finops/7shifts-finops.yml
  title: ''
  type: FinOps
  url: finops/7shifts-finops.yml
created: '2026-05-11'
description: 7shifts is a restaurant employee scheduling, time-tracking, and team management platform that helps restaurant operators forecast labor, build schedules, manage shift trades, run payroll integrations, and communicate with hourly staff. The platform integrates with major POS systems for sales data and labor forecasting and supports multi-location operations across quick-service, full-service, and franchise concepts. The 7shifts API v2 is a REST API authenticated via long-lived access tokens (Bearer) for internal use or OAuth 2.0 client credentials for technology partners, exposing employees, schedules, shifts, time punches, departments, locations, and wages.
examples:
- key_count: 7
  name: 7shifts Availability Example
  slug: 7shifts-availability-example
- key_count: 7
  name: 7shifts Company Example
  slug: 7shifts-company-example
- key_count: 5
  name: 7shifts Department Example
  slug: 7shifts-department-example
- key_count: 11
  name: 7shifts Location Example
  slug: 7shifts-location-example
- key_count: 8
  name: 7shifts Receipt Example
  slug: 7shifts-receipt-example
- key_count: 8
  name: 7shifts Role Example
  slug: 7shifts-role-example
- key_count: 15
  name: 7shifts Shift Example
  slug: 7shifts-shift-example
- key_count: 10
  name: 7shifts Timeoff Example
  slug: 7shifts-timeoff-example
- key_count: 15
  name: 7shifts Timepunch Example
  slug: 7shifts-timepunch-example
- key_count: 13
  name: 7shifts User Example
  slug: 7shifts-user-example
- key_count: 8
  name: 7shifts Wage Example
  slug: 7shifts-wage-example
- key_count: 6
  name: 7shifts Webhook Example
  slug: 7shifts-webhook-example
finops:
- has_sources: true
  method: generated
  name: 7shifts Finops
  primary_unit: ''
  service_category: Workforce Management
  slug: 7shifts-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/7shifts.png
json_schemas:
- name: Availability
  property_count: 7
  slug: 7shifts-availability
- name: Company
  property_count: 7
  slug: 7shifts-company
- name: Department
  property_count: 5
  slug: 7shifts-department
- name: Location
  property_count: 11
  slug: 7shifts-location
- name: Receipt
  property_count: 8
  slug: 7shifts-receipt
- name: Role
  property_count: 8
  slug: 7shifts-role
- name: Shift
  property_count: 15
  slug: 7shifts-shift
- name: Time Off
  property_count: 10
  slug: 7shifts-timeoff
- name: Time Punch
  property_count: 15
  slug: 7shifts-timepunch
- name: User
  property_count: 13
  slug: 7shifts-user
- name: Wage
  property_count: 8
  slug: 7shifts-wage
- name: Webhook
  property_count: 6
  slug: 7shifts-webhook
json_structures:
- name: 7shifts Availability Structure
  property_count: 7
  slug: 7shifts-availability-structure
- name: 7shifts Company Structure
  property_count: 7
  slug: 7shifts-company-structure
- name: 7shifts Department Structure
  property_count: 5
  slug: 7shifts-department-structure
- name: 7shifts Location Structure
  property_count: 11
  slug: 7shifts-location-structure
- name: 7shifts Receipt Structure
  property_count: 8
  slug: 7shifts-receipt-structure
- name: 7shifts Role Structure
  property_count: 8
  slug: 7shifts-role-structure
- name: 7shifts Shift Structure
  property_count: 15
  slug: 7shifts-shift-structure
- name: 7shifts Timeoff Structure
  property_count: 10
  slug: 7shifts-timeoff-structure
- name: 7shifts Timepunch Structure
  property_count: 15
  slug: 7shifts-timepunch-structure
- name: 7shifts User Structure
  property_count: 13
  slug: 7shifts-user-structure
- name: 7shifts Wage Structure
  property_count: 8
  slug: 7shifts-wage-structure
- name: 7shifts Webhook Structure
  property_count: 6
  slug: 7shifts-webhook-structure
jsonld:
- class_count: 33
  name: 7Shifts Context
  property_count: 12
  slug: 7shifts-context
layout: provider
modified: '2026-10-06'
name: 7shifts
nav: Providers
network: true
overview: '7shifts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Availability API, Companies API, Departments API, and 12 more. Tagged areas include Restaurant, Scheduling, Workforce Management, Employee Scheduling, and Time Tracking.


  The 7shifts catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  7shifts'' developer surface includes engineering blog, authentication, documentation, API reference, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: 7shifts Plans Pricing
  plan_count: 4
  slug: 7shifts-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: 7shifts Rate Limits
  slug: 7shifts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 7shifts — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 7shifts-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: 7shifts API Rules
  rule_count: 41
  severity_counts:
    error: 10
    hint: 0
    info: 10
    warn: 21
  slug: 7shifts-spectral-rules
scopes:
- name: 7shifts Scopes
  scope_count: 18
  slug: 7shifts-scopes
  summary_line: 18 scopes · clientCredentials
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 18.8
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 27.3
    contract_quality: 53.1
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 36.9
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/7shifts/7shifts-2026-06-20T162818.png
security:
- kind: authentication
  name: 7shifts Authentication
  slug: 7shifts-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: 7shifts Domain Security
  slug: 7shifts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 7shifts Vulnerability Disclosure
  slug: 7shifts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 7shifts
tags:
- Restaurant
- Scheduling
- Workforce Management
- Employee Scheduling
- Time Tracking
- HRIS
- Labor
website: https://www.7shifts.com
---
