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
    agentic_access: false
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
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Applicants represent people who have applied for positions within your company.
  name: Workstream Applicants API
  phrasing_intents:
  - id: GetApplicant
    intent: Get one applicant's application
    question: How do I look up a single applicant's application by UUID?
  - id: GetApplicantForm
    intent: Get an applicant's custom forms
    question: What questions and answers did an applicant fill in on their custom forms?
  - id: GetApplicants
    intent: List applicants to a position
    question: Which applicants have been hired for a position?
  phrasing_ops: 3
  slug: workstream-applicants-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: The Workstream API uses OAuth 2.0 Bearer access tokens to authenticate requests. You can view and manage your access tokens in the [Workstream Dashboard](https://hr.workstream.us/#/company?currentPane
  name: Workstream Authorization API
  phrasing_intents:
  - id: CreateAnAccessToken
    intent: Create an access token
    question: How do I get an access token for my application?
  - id: RefreshAnAccessToken
    intent: Refresh an access token
    question: How do I renew an expiring access token?
  - id: RevokeAnAccessToken
    intent: Revoke an access token
    question: How do I invalidate an access token?
  phrasing_ops: 3
  slug: workstream-authorization-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Company Roles represent roles within your company.
  name: Workstream Company Roles API
  phrasing_intents:
  - id: GetCompanyRoles
    intent: List company roles
    question: What company roles exist in Workstream?
  phrasing_ops: 1
  slug: workstream-company-roles-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Company Users represent people who are system users within your company.
  name: Workstream Company Users API
  phrasing_intents:
  - id: GetCompanyUsers
    intent: List company users
    question: Which company users are active?
  - id: CreateCompanyStaff
    intent: Add a company user
    question: How do I add a new company user?
  - id: updateCompanyStaff
    intent: Change a company user's role or permissions
    question: Can I change an existing company user's role?
  - id: disableCompanyStaff
    intent: Deactivate a company user
    question: How do I deactivate an active company user?
  phrasing_ops: 4
  slug: workstream-company-users-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Custom field config for location, department, job posting and employee within your company.
  name: Workstream Custom Field API
  phrasing_intents:
  - id: ListCustomFields
    intent: List custom fields
    question: What custom fields exist in Workstream?
  - id: CreateCustomField
    intent: Create a custom field
    question: How do I add a new custom field to a record type?
  - id: UpdateCustomField
    intent: Update a custom field
    question: How do I change an existing custom field?
  - id: CreateOrUpdateCustomFieldValues
    intent: Set custom field values on an entity
    question: How do I set custom field values on a record?
  phrasing_ops: 4
  slug: workstream-custom-field-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Departments represent departments within your company.
  name: Workstream Departments API
  phrasing_intents:
  - id: GetDepartment
    intent: Get a department
    question: How do I look up one department by its ID?
  - id: GetDepartments
    intent: List departments
    question: Which departments exist in our Workstream account?
  phrasing_ops: 2
  slug: workstream-departments-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Employee Documents represent documents that are associated with employees within your company.
  name: Workstream Employee Documents API
  phrasing_intents:
  - id: GetEmployeeDocument
    intent: Download an employee document
    question: How do I download a single employee document by its ID?
  - id: GetEmployeeDocuments
    intent: List employee documents
    question: Which documents have been submitted by an employee with a given first and last name?
  phrasing_ops: 2
  slug: workstream-employee-documents-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Employees represent applicants who have been accepted into a new position, or people who are already working for your company.
  name: Workstream Employees API
  phrasing_intents:
  - id: GetEmployee
    intent: Get an employee record
    question: How do I look up one employee's record by UUID?
  - id: GetEmployees
    intent: List employees
    question: Which employees started in a given date range?
  phrasing_ops: 2
  slug: workstream-employees-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Imported Employee Infos represent imported employee information that is associated with employees within your company.
  name: Workstream Imported Employee Infos API
  phrasing_intents:
  - id: ListImportedEmployeeInfos
    intent: List imported employee information records
    question: Which imported employee info records have been uploaded?
  phrasing_ops: 1
  slug: workstream-imported-employee-infos-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Locations represent store locations within your company.
  name: Workstream Locations API
  phrasing_intents:
  - id: GetLocation
    intent: Look up a location
    question: How do I get the details of one location?
  - id: GetLocations
    intent: List locations
    question: Which locations exist in Workstream?
  phrasing_ops: 2
  slug: workstream-locations-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Positions represent open job requisitions within your company that are looking to be filled.
  name: Workstream Positions API
  phrasing_intents:
  - id: GetPosition
    intent: Get a position
    question: How do I look up a single job position by its ID?
  - id: GetPositions
    intent: List job positions
    question: Which open positions are available in a given location?
  phrasing_ops: 2
  slug: workstream-positions-api
- baseURL: https://public-api.workstream.us
  baseurl_source: declared
  description: Team Members represent team members that are managed within your company.
  name: Workstream Team Members API
  phrasing_intents:
  - id: GetTeamMember
    intent: Look up a team member
    question: How do I see one person's profile and status in Workstream?
  - id: UpdateTeamMemberStatus
    intent: Change a team member's status
    question: How do I mark someone as offboarded?
  - id: GetTeamMembers
    intent: List team members
    question: Who works in a particular location?
  - id: CreateTeamMember
    intent: Add a new team member
    question: How do I add a new person to the team?
  phrasing_ops: 4
  slug: workstream-team-members-api
artifact_total: 30
collections:
- collection_type: open
  name: Workstream Public Applicants API
  slug: open-workstream-applicants-api
- collection_type: open
  name: Workstream Public Applicants Authorization API
  slug: open-workstream-authorization-api
- collection_type: open
  name: Workstream Public Applicants Company Roles API
  slug: open-workstream-company-roles-api
- collection_type: open
  name: Workstream Public Applicants Company Users API
  slug: open-workstream-company-users-api
- collection_type: open
  name: Workstream Public Applicants Custom Field API
  slug: open-workstream-custom-field-api
- collection_type: open
  name: Workstream Public Applicants Departments API
  slug: open-workstream-departments-api
- collection_type: open
  name: Workstream Public Applicants Employee Documents API
  slug: open-workstream-employee-documents-api
- collection_type: open
  name: Workstream Public Applicants Employees API
  slug: open-workstream-employees-api
- collection_type: open
  name: Workstream Public Applicants Imported Employee Infos API
  slug: open-workstream-imported-employee-infos-api
- collection_type: open
  name: Workstream Public Applicants Locations API
  slug: open-workstream-locations-api
- collection_type: open
  name: Workstream Public Applicants Positions API
  slug: open-workstream-positions-api
- collection_type: open
  name: Workstream Public Applicants Team Members API
  slug: open-workstream-team-members-api
common:
- group: commercial
  href: https://artifacts.apis.io/workstream/plans/workstream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workstream-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/workstream/capabilities/workstream-capability-edges.yml
  title: Workstream Business Capability Map
  type: CapabilityMap
  url: capabilities/workstream-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/workstream/security/workstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workstream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workstream/authentication/workstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workstream-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workstream/scopes/workstream-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workstream-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://workstream.us
- group: docs
  title: ''
  type: Documentation
  url: https://docs.workstream.us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.workstream.us/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.workstream.us/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.workstream.us/en/articles/12278786-set-up-workstream-apis
- group: operate
  title: ''
  type: Support
  url: https://help.workstream.us/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.workstream.us/en/
- group: company
  title: ''
  type: Blog
  url: https://www.workstream.us/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workstream.us/pricing
- group: start
  title: ''
  type: Login
  url: https://hr.workstream.us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workstream.us/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workstream.us/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://workstream-status.statuspage.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.workstream.us/product/integrations
- group: commercial
  href: https://artifacts.apis.io/workstream/terms/workstream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workstream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workstream/privacy/workstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workstream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workstream/eligibility/workstream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workstream-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workstream/ai-preferences/workstream-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workstream-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workstream/data-license/workstream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workstream-data-license.yml
created: '2026-07-17'
description: Workstream is an all-in-one HR, hiring, and payroll platform built for hourly businesses, particularly multi-location restaurants, serving 46 of the top 50 restaurant brands including Taco Bell, Jimmy John's, and Culver's. The platform covers applicant tracking and sourcing, Voice AI screening, onboarding, team management, time and scheduling, compliance, and full-service payroll. Workstream publishes a public REST API (OAuth 2.0 access tokens scoped to positions, applicants, employees, locations, departments, and custom fields) documented at docs.workstream.us.
finops:
- has_sources: true
  method: derived
  name: Workstream Finops
  primary_unit: ''
  service_category: ''
  slug: workstream-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workstream.png
layout: provider
modified: '2026-07-21'
name: Workstream
nav: Providers
network: true
overview: 'Workstream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Applicants API, Authorization API, Company Roles API, and 9 more. Tagged areas include Company, Human Resources, Hiring, Payroll, and Onboarding.


  The Workstream catalog on APIs.io includes 1 Spectral governance ruleset.


  Workstream''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Workstream Plans Pricing
  plan_count: 7
  slug: workstream-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Workstream API Rules
  rule_count: 76
  severity_counts:
    error: 58
    hint: 0
    info: 7
    warn: 11
  slug: workstream-rules
scopes:
- name: Workstream Scopes
  scope_count: 10
  slug: workstream-scopes
  summary_line: 10 scopes · implicit
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 18.8
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.46
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 13.6
    contract_quality: 54.3
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 54.5
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/workstream/workstream-2026-08-17T082948.png
security:
- kind: authentication
  name: Workstream Authentication
  slug: workstream-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Workstream Domain Security
  slug: workstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workstream
tags:
- Company
- Human Resources
- Hiring
- Payroll
- Onboarding
- Applicant Tracking
- Hourly Workforce
- Restaurant
website: https://workstream.us
---
