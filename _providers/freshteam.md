---
access_model:
  confidence: medium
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
    consent_identity: signal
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
    openapi_examples: false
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Freshteam Agentic Access
  operation_count: 25
  slug: freshteam-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 1
apis:
- baseURL: https://{domain}.freshteam.com/api
  baseurl_source: declared
  description: Applicants (candidates) and candidate sources (ATS).
  name: Freshteam Applicants API
  phrasing_intents:
  - id: createApplicant
    intent: Add a candidate to a job posting
    question: How do I add a candidate to a job posting?
  - id: listCandidateSources
    intent: List candidate sources
    question: What candidate sources are set up in Freshteam?
  - id: createCandidateSource
    intent: Create a candidate source
    question: How do I add a new source for applicants?
  phrasing_ops: 3
  slug: freshteam-applicants-api
- baseURL: https://{domain}.freshteam.com/api
  baseurl_source: declared
  description: Employee records, custom fields, and organization structure (HRIS).
  name: Freshteam Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees in my account?
  - id: createEmployee
    intent: Add an employee
    question: How do I add a new employee to the account?
  - id: getEmployee
    intent: Get an employee
    question: What details are stored for one employee?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an employee's email or department?
  - id: listEmployeeFields
    intent: List employee record fields
    question: What fields are defined on employee records?
  - id: listBranches
    intent: List branches
    question: Which branches exist in the account?
  - id: listDepartments
    intent: List departments
    question: What departments are set up?
  - id: listSubDepartments
    intent: List sub-departments
    question: Which sub-departments belong to each department?
  phrasing_ops: 11
  slug: freshteam-employees-api
- baseURL: https://{domain}.freshteam.com/api
  baseurl_source: declared
  description: Job postings and their custom fields (recruiting).
  name: Freshteam Job Postings API
  phrasing_intents:
  - id: listJobPostings
    intent: List job postings
    question: Which job postings are open in our careers page?
  - id: getJobPosting
    intent: Get a job posting
    question: What are the details of a specific job posting?
  - id: listJobPostingFields
    intent: List fields used in job postings
    question: What fields are used when creating a job posting?
  phrasing_ops: 3
  slug: freshteam-job-postings-api
- baseURL: https://{domain}.freshteam.com/api
  baseurl_source: declared
  description: New-hire records for pre-boarding and onboarding.
  name: Freshteam Onboarding API
  phrasing_intents:
  - id: createNewHire
    intent: Onboard a new employee
    question: How do I start onboarding a new hire?
  - id: getNewHire
    intent: Get a new hire's onboarding record
    question: What details are on file for a new hire?
  phrasing_ops: 2
  slug: freshteam-onboarding-api
- baseURL: https://{domain}.freshteam.com/api
  baseurl_source: declared
  description: Time-off (leave) requests and types.
  name: Freshteam Time-off API
  phrasing_intents:
  - id: listTimeOffs
    intent: List time-off requests
    question: Which employees have taken time off this month?
  - id: createTimeOff
    intent: Request time off
    question: How do I request a vacation day?
  - id: getTimeOff
    intent: Get a time-off request
    question: What are the dates and status of one leave request?
  - id: approveTimeOff
    intent: Approve a time-off request
    question: How do I approve an employee's leave request?
  - id: cancelTimeOff
    intent: Cancel a time-off request
    question: Can I cancel a leave request before it starts?
  - id: listTimeOffTypes
    intent: List time-off types
    question: What leave types are configured for time off?
  phrasing_ops: 6
  slug: freshteam-time-off-api
artifact_total: 18
collections:
- collection_type: open
  name: Freshteam Applicants API
  slug: open-freshteam-applicants-api
- collection_type: open
  name: Freshteam Applicants Employees API
  slug: open-freshteam-employees-api
- collection_type: open
  name: Freshteam Applicants Job Postings API
  slug: open-freshteam-job-postings-api
- collection_type: open
  name: Freshteam Applicants Onboarding API
  slug: open-freshteam-onboarding-api
- collection_type: open
  name: Freshteam Applicants Time-off API
  slug: open-freshteam-time-off-api
- collection_type: open
  name: Freshteam API
  slug: open-freshteam
common:
- group: auth
  href: https://artifacts.apis.io/freshteam/security/freshteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshteam-domain-security.yml
- group: other
  href: https://artifacts.apis.io/freshteam/capabilities/freshteam-capability-edges.yml
  title: Freshteam Business Capability Map
  type: CapabilityMap
  url: capabilities/freshteam-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freshteam/agentic-access/freshteam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshteam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshteam/authentication/freshteam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshteam-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freshworks-inc
- group: company
  title: ''
  type: Website
  url: https://www.freshworks.com/hrms/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.freshteam.com/api/
- group: commercial
  href: https://artifacts.apis.io/freshteam/plans/freshteam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshteam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freshteam/rate-limits/freshteam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freshteam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freshteam/finops/freshteam-finops.yml
  title: ''
  type: FinOps
  url: finops/freshteam-finops.yml
created: '2026-07-11'
description: Freshteam is the HR and applicant tracking (ATS) product from Freshworks, covering recruiting, applicant tracking, employee information management (HRIS), onboarding, and time-off. It exposes a documented REST API on a per-domain base (https://{domain}.freshteam.com/api) with token auth over Employees, Job Postings, Applicants, Interviews, Time-off, and organization structure (Departments, Branches, Teams). IMPORTANT STATUS - Freshworks has announced the end-of-life of Freshteam - new subscriptions and renewals are halted starting March 7, 2026, and existing customers retain access only through the end of their term (reported through approximately April 2027). This entry documents the API honestly as an existing but sunsetting product; the API remains usable for current customers during the transition but is not available to new signups.
finops:
- has_sources: true
  method: generated
  name: Freshteam Finops
  primary_unit: ''
  service_category: Human Resources and Recruiting Software
  slug: freshteam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshteam.png
layout: provider
modified: '2026-07-11'
name: Freshteam
nav: Providers
network: true
overview: 'Freshteam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Applicants API, Employees API, Job Postings API, and 2 more. Tagged areas include Human Resources, HRIS, Applicant Tracking, Recruiting, and Employee Management.


  The Freshteam catalog on APIs.io includes 1 Spectral governance ruleset.


  Freshteam''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Freshteam Plans Pricing
  plan_count: 4
  slug: freshteam-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Freshteam Rate Limits
  slug: freshteam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Freshteam API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: freshteam-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshteam/freshteam-2026-07-25T215212.png
security:
- kind: authentication
  name: Freshteam Authentication
  slug: freshteam-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freshteam Domain Security
  slug: freshteam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshteam
tags:
- Human Resources
- HRIS
- Applicant Tracking
- Recruiting
- Employee Management
- Onboarding
- Time Off
- HR Software
- End of Life
website: https://www.freshworks.com/hrms/
---
