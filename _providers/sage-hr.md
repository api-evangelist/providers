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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: Sage HR Agentic Access
  operation_count: 53
  slug: sage-hr-agentic-access
  summary_line: 53 operations · 25 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Documents API from Sage HR — 2 operation(s) for documents.
  name: Sage HR Documents API
  phrasing_intents:
  - id: Documents_listCategories
    intent: List document categories
    question: What document categories exist for employees to file documents into?
  - id: Documents_createNewDocument
    intent: Upload an employee document
    question: How do I upload a file for an employee to store in their documents?
  phrasing_ops: 2
  slug: sage-hr-documents-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Employee API from Sage HR — 9 operation(s) for employee.
  name: Sage HR Employee API
  phrasing_intents:
  - id: Employee_listActiveEmployees
    intent: List active employees
    question: Who are the active employees in my company?
  - id: Employee_createNewEmployee
    intent: Add a new employee
    question: How do I add a new hire to Sage HR?
  - id: Employee_getById
    intent: Get an active employee
    question: What are the details of one active employee?
  - id: Employee_updateById
    intent: Update an active employee
    question: How do I change an employee's team or location?
  - id: Employee_getCustomFields
    intent: Get an employee's custom fields
    question: What custom fields are set on an employee?
  - id: Employee_updateCustomField
    intent: Update an employee custom field
    question: How do I change a custom field value on an employee?
  - id: Employee_terminateEmployee
    intent: Terminate an employee
    question: How do I record an employee's last working day?
  - id: Employee_listTerminatedEmployees
    intent: List terminated employees
    question: Who has been terminated from my company?
  phrasing_ops: 11
  slug: sage-hr-employee-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Integrations API from Sage HR — 12 operation(s) for integrations.
  name: Sage HR Integrations API
  phrasing_intents:
  - id: Integrations_transferJobPositionFromSageToVikarina
    intent: Push job positions to Vikarina
    question: How do I sync Sage HR job positions into Vikarina?
  - id: Integrations_transferOrganizationalStructureFromSageToVikarina
    intent: Push the org chart to Vikarina
    question: How do I sync the organizational structure into Vikarina?
  - id: Integrations_importNewStartersList
    intent: Push new starters to Vikarina
    question: How do I send new starters from Sage HR into Vikarina?
  - id: Integrations_transferContractInformationToVikarina
    intent: Push contract custom field data to Vikarina
    question: How do I sync contract custom field data into Vikarina?
  - id: Integrations_transferAppointmentInfo
    intent: Push appointment changes to Vikarina
    question: How do I sync position changes into Vikarina?
  - id: Integrations_transferSalaryInformation
    intent: Push salary data to Vikarina
    question: How do I sync salary information into Vikarina?
  - id: Integrations_transferBankAccountInfo
    intent: Push bank account data to Vikarina
    question: How do I sync bank account details into Vikarina?
  - id: Integrations_transferTerminationInfoToVikarina
    intent: Push terminated employees to Vikarina
    question: How do I sync terminated employees into Vikarina?
  phrasing_ops: 12
  slug: sage-hr-integrations-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The KIT days API from Sage HR — 3 operation(s) for kit days.
  name: Sage HR KIT days API
  phrasing_intents:
  - id: LeaveManagement_updateKitDaysConfiguration
    intent: Turn Kit days on or off for a policy
    question: Can I cap the number of Kit days an employee can take?
  - id: LeaveManagement_getKitDays
    intent: View an employee's Kit days under a policy
    question: How many Kit days has an employee used under a policy?
  - id: LeaveManagement_createKitDay
    intent: Add a Kit day for an employee
    question: How do I record a Kit day for an employee?
  - id: LeaveManagement_processKitDay
    intent: Approve, decline or cancel a Kit day
    question: How do I approve or decline a Kit day?
  phrasing_ops: 4
  slug: sage-hr-kit-days-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Leave management API from Sage HR — 8 operation(s) for leave management.
  name: Sage HR Leave management API
  phrasing_intents:
  - id: LeaveManagement_listTimeOffPolicies
    intent: List leave time-off policies
    question: Which leave time-off policies are configured in our account?
  - id: LeaveManagement_getTimeOffPolicyById
    intent: Get a leave time-off policy
    question: What are the details of one leave policy?
  - id: LeaveManagement_updateKitDaysConfiguration
    intent: Enable or change Kit days on a leave policy
    question: Can I turn Kit days on or off for a leave policy?
  - id: LeaveManagement_getKitDays
    intent: View Kit days for an employee
    question: How many Kit days has an employee used?
  - id: LeaveManagement_createKitDay
    intent: Record a Kit day for an employee
    question: How do I record a Kit day for an employee?
  - id: LeaveManagement_processKitDay
    intent: Approve, decline or cancel a Kit day
    question: How do I approve or decline a Kit day?
  - id: LeaveManagement_getIndividualAllowances
    intent: Report individual leave allowances
    question: How many leave days does each employee have left?
  - id: LeaveManagement_getTimeOffBalances
    intent: Get an employee's leave balances
    question: How many leave days does an employee have left?
  phrasing_ops: 11
  slug: sage-hr-leave-management-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Offboarding API from Sage HR — 2 operation(s) for offboarding.
  name: Sage HR Offboarding API
  phrasing_intents:
  - id: Offboarding_listCategories
    intent: List offboarding task categories
    question: What offboarding task categories exist?
  - id: Offboarding_createTask
    intent: Create an offboarding task
    question: How do I create an offboarding task for a departing employee?
  phrasing_ops: 2
  slug: sage-hr-offboarding-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Onboarding API from Sage HR — 2 operation(s) for onboarding.
  name: Sage HR Onboarding API
  phrasing_intents:
  - id: Onboarding_listTaskCategories
    intent: List onboarding task categories
    question: What categories can I group onboarding tasks into?
  - id: Onboarding_createNewTask
    intent: Create an onboarding task
    question: How do I create a task for a new hire's onboarding?
  phrasing_ops: 2
  slug: sage-hr-onboarding-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Performance API from Sage HR — 4 operation(s) for performance.
  name: Sage HR Performance API
  phrasing_intents:
  - id: Performance_overviewQuarterlyProgress
    intent: Get overall quarterly goal progress
    question: How far are we as a company toward our quarterly goals?
  - id: Performance_getQuarterlyCompanyGoals
    intent: List quarterly company goals
    question: What are the company's quarterly goals?
  - id: Performance_getQuarterlyTeamGoals
    intent: List quarterly team goals
    question: What goals has each team set for the quarter?
  - id: Performance_getQuarterlyIndividualGoals
    intent: List quarterly individual goals
    question: What goals has each employee set for the quarter?
  phrasing_ops: 4
  slug: sage-hr-performance-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Policies API from Sage HR — 2 operation(s) for policies.
  name: Sage HR Policies API
  phrasing_intents:
  - id: LeaveManagement_getKitDays
    intent: View an employee's KIT days
    question: How many KIT days has an employee used under a leave policy?
  - id: LeaveManagement_createKitDay
    intent: Add a KIT day to a leave
    question: How do I add a single KIT day to an employee's leave?
  - id: LeaveManagement_processKitDay
    intent: Approve, decline or cancel a KIT day
    question: How do I approve or decline a KIT day?
  phrasing_ops: 3
  slug: sage-hr-policies-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Positions API from Sage HR — 1 operation(s) for positions.
  name: Sage HR Positions API
  phrasing_intents:
  - id: Positions_listCompanyPositions
    intent: List positions in the company
    question: What positions are listed in our company?
  phrasing_ops: 1
  slug: sage-hr-positions-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Recruitment API from Sage HR — 5 operation(s) for recruitment.
  name: Sage HR Recruitment API
  phrasing_intents:
  - id: Recruitment_listPositions
    intent: List recruitment positions
    question: Which job openings are still open?
  - id: Recruitment_getPositionDetails
    intent: Get a recruitment position
    question: What are the details of a specific job opening?
  - id: Recruitment_listApplicants
    intent: List applicants to a position
    question: Who has applied to a particular job?
  - id: Recruitment_createApplicantWithReferral
    intent: Apply for a position as a referral
    question: Can I apply for a job and record who referred me?
  - id: Recruitment_getApplicantDetails
    intent: Get an applicant's details
    question: What information have I received from a candidate?
  - id: Recruitment_listApplicantActions
    intent: List an applicant's recruitment actions
    question: What has happened to a candidate's application so far?
  phrasing_ops: 6
  slug: sage-hr-recruitment-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Teams API from Sage HR — 1 operation(s) for teams.
  name: Sage HR Teams API
  phrasing_intents:
  - id: Teams_listInCompany
    intent: List teams in the company
    question: Which teams exist in our company?
  phrasing_ops: 1
  slug: sage-hr-teams-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Terminations reasons API from Sage HR — 1 operation(s) for terminations reasons.
  name: Sage HR Terminations reasons API
  phrasing_intents:
  - id: TerminationsReasons_listInCompany
    intent: List termination reasons
    question: What reasons can an employee be terminated for in Sage HR?
  phrasing_ops: 1
  slug: sage-hr-terminations-reasons-api
- baseURL: https://subdomain.sage.hr/api
  baseurl_source: spec
  description: The Timesheets API from Sage HR — 1 operation(s) for timesheets.
  name: Sage HR Timesheets API
  phrasing_intents:
  - id: Timesheets_clockInOut
    intent: Clock employees in and out on specific days
    question: Can I clock an employee in or out on a specific day through the API?
  phrasing_ops: 1
  slug: sage-hr-timesheets-api
artifact_total: 39
collections:
- collection_type: open
  name: Sage HR Documents API
  slug: open-sage-hr-documents-api
- collection_type: open
  name: Sage HR Documents Employee API
  slug: open-sage-hr-employee-api
- collection_type: open
  name: Sage HR Documents Integrations API
  slug: open-sage-hr-integrations-api
- collection_type: open
  name: Sage HR Documents KIT days API
  slug: open-sage-hr-kit-days-api
- collection_type: open
  name: Sage HR Documents Leave management API
  slug: open-sage-hr-leave-management-api
- collection_type: open
  name: Sage HR Documents Offboarding API
  slug: open-sage-hr-offboarding-api
- collection_type: open
  name: Sage HR Documents Onboarding API
  slug: open-sage-hr-onboarding-api
- collection_type: open
  name: Sage HR Documents Performance API
  slug: open-sage-hr-performance-api
- collection_type: open
  name: Sage HR Documents Policies API
  slug: open-sage-hr-policies-api
- collection_type: open
  name: Sage HR Documents Positions API
  slug: open-sage-hr-positions-api
- collection_type: open
  name: Sage HR Documents Recruitment API
  slug: open-sage-hr-recruitment-api
- collection_type: open
  name: Sage HR Documents Teams API
  slug: open-sage-hr-teams-api
- collection_type: open
  name: Sage HR Documents Terminations reasons API
  slug: open-sage-hr-terminations-reasons-api
- collection_type: open
  name: Sage HR Documents Timesheets API
  slug: open-sage-hr-timesheets-api
- collection_type: open
  name: Sage HR API
  slug: open-sage-hr
common:
- group: other
  href: https://artifacts.apis.io/sage-hr/capabilities/sage-hr-capability-edges.yml
  title: Sage HR Business Capability Map
  type: CapabilityMap
  url: capabilities/sage-hr-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://sage.hr
- group: agent
  href: https://artifacts.apis.io/sage-hr/agentic-access/sage-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sage-hr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sage-hr/security/sage-hr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sage-hr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sage-hr/security/sage-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sage-hr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sage-hr/authentication/sage-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sage-hr-authentication.yml
- group: start
  title: Sage HR Home
  type: Portal
  url: https://sage.hr/
- group: start
  title: Sage HR on Sage.com
  type: Portal
  url: https://www.sage.com/en-gb/sage-business-cloud/hr/
- group: docs
  title: Sage HR API Reference
  type: Documentation
  url: https://apidoc.sage.hr/
- group: docs
  title: How does Sage HR API work?
  type: Documentation
  url: https://support.sage.hr/en/articles/3246469-how-does-cakehr-api-work
- group: operate
  title: Sage HR Support
  type: Support
  url: https://support.sage.hr/
- group: commercial
  title: Sage HR Pricing
  type: Pricing
  url: https://sage.hr/pricing/
- group: build
  title: Sage HR Integrations
  type: Integrations
  url: https://sage.hr/integrations/
- group: company
  title: Sage HR on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/sage-hr/
- group: company
  title: Sage HR on X
  type: Twitter
  url: https://twitter.com/sagehr
- group: build
  title: Sage on GitHub
  type: GitHub
  url: https://github.com/Sage
- group: commercial
  href: https://artifacts.apis.io/sage-hr/plans/sage-hr-plans-pricing.yml
  title: Plans
  type: Plans
  url: plans/sage-hr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sage-hr/rate-limits/sage-hr-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/sage-hr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sage-hr/finops/sage-hr-finops.yml
  title: FinOps
  type: FinOps
  url: finops/sage-hr-finops.yml
created: '2026-05-25'
description: Sage HR (formerly CakeHR) is a cloud HRIS for small and mid-sized businesses, owned by Sage Group plc. It bundles core HR records, leave management, performance, recruitment (ATS), timesheets, shift scheduling, expenses, and onboarding/offboarding into a modular per-employee SaaS. The Sage HR REST API at apidoc.sage.hr exposes 53 operations across employees, leave, recruitment, performance, timesheets, documents, onboarding, offboarding, organization, and a Vikarina payroll integration bridge. Authentication is a tenant-scoped X-Auth-Token API key against the customer's own subdomain (https://{subdomain}.sage.hr/api).
finops:
- has_sources: true
  method: generated
  name: Sage HR Finops
  primary_unit: employee-month
  service_category: Business Applications - HR
  slug: sage-hr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sage-hr.png
json_schemas:
- name: Sage HR Employee
  property_count: 26
  slug: sage-hr-employee
jsonld:
- class_count: 0
  name: Sage Hr Context
  property_count: 7
  slug: sage-hr-context
layout: provider
modified: '2026-09-16'
name: Sage HR
nav: Providers
network: true
overview: 'Sage HR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Documents API, Employee API, Integrations API, and 11 more. Tagged areas include Human Resources, HRIS, People, Small Business, and Leave Management.


  The Sage HR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sage HR''s developer surface includes authentication, developer portal, documentation, support, pricing, GitHub presence, and 13 more developer resources.'
plans:
- name: Sage HR Plans Pricing
  plan_count: 6
  slug: sage-hr-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Sage HR Rate Limits
  slug: sage-hr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sage HR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sage-hr-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 18.8
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 34.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.7
    catalog_earned_first_party: 0.0
    catalog_gap: 64.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 57.1
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 19.0
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sage-hr/sage-hr-2026-06-20T193324.png
security:
- kind: authentication
  name: Sage HR Authentication
  slug: sage-hr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sage HR Domain Security
  slug: sage-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sage HR Vulnerability Disclosure
  slug: sage-hr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sage-hr
tags:
- Human Resources
- HRIS
- People
- Small Business
- Leave Management
- Recruiting
- Performance
- Timesheets
- Onboarding
website: https://sage.hr
---
