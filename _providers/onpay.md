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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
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
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: OnPay Agentic Access
  operation_count: 58
  slug: onpay-agentic-access
  summary_line: 58 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The Company API from OnPay — 17 operation(s) for company.
  name: OnPay Company API
  phrasing_intents:
  - id: getCompany
    intent: Get company information
    question: What company information does OnPay hold for my business?
  - id: getCompanyPaySchedules
    intent: List company pay schedules
    question: What pay schedules are set up for my company?
  - id: getCompanyDeductions
    intent: List company deductions
    question: What deductions are set up for my company?
  - id: postCompanyDeductions
    intent: Create a company deduction
    question: How do I add a new 401(k) or FSA deduction for my company?
  - id: patchCompanyDeductionsByDeductionId
    intent: Update a company deduction
    question: Can I change the company match on an existing deduction?
  - id: deleteCompanyDeductionsByDeductionId
    intent: Delete a company deduction
    question: How do I remove a deduction I no longer offer?
  - id: getCompanyDeductionGroupings
    intent: List deduction groupings
    question: What deduction groupings exist for my company?
  - id: postCompanyDeductionGroupings
    intent: Create a deduction grouping
    question: How do I cap the nonelective contribution for a deduction grouping?
  phrasing_ops: 30
  slug: onpay-company-api
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The Deductions API from OnPay — 7 operation(s) for deductions.
  name: OnPay Deductions API
  phrasing_intents:
  - id: getEmployeesByEmployeeIdDeductions
    intent: List an employee's deduction batches
    question: What deduction batches are set up for a particular employee?
  - id: patchEmployeesByEmployeeIdDeductionsByDeductionId
    intent: Update an employee deduction batch
    question: Can I change the amount or active status of an existing employee deduction?
  - id: postEmployeesByEmployeeIdDeductionsByDeductionId
    intent: Insert a deduction batch for an employee
    question: How do I add a new deduction batch to an employee's payroll?
  - id: getEmployeesByEmployeeIdDeductionsByDeductionIdSchedule
    intent: List scheduled changes to an employee deduction
    question: When is a scheduled change to an employee deduction set to take effect?
  - id: postEmployeesByEmployeeIdDeductionsByDeductionIdSchedule
    intent: Schedule a change to an employee deduction
    question: How do I schedule a change to an employee's deduction, like a raise?
  - id: getCompanyDeductions
    intent: List the company's deduction types
    question: What deduction types are set up company-wide?
  - id: postCompanyDeductions
    intent: Create a company deduction type
    question: How do I add a new deduction type for the company?
  - id: patchCompanyDeductionsByDeductionId
    intent: Update a company deduction type
    question: Can I change the name or type of an existing company deduction?
  phrasing_ops: 12
  slug: onpay-deductions-api
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The Employees API from OnPay — 14 operation(s) for employees.
  name: OnPay Employees API
  phrasing_intents:
  - id: getEmployees
    intent: List employees
    question: Who are all the employees in my OnPay account?
  - id: postEmployees
    intent: Add an employee
    question: How do I add a new employee with their wages and deductions?
  - id: getEmployeesByEmployeeId
    intent: Get an employee
    question: What are the details of one employee?
  - id: patchEmployeesByEmployeeId
    intent: Update an employee
    question: How do I change an employee's address or phone number?
  - id: getEmployeesByEmployeeIdDeductions
    intent: List an employee's deductions
    question: What deductions are set up for a particular employee?
  - id: patchEmployeesByEmployeeIdDeductionsByDeductionId
    intent: Update an employee deduction batch
    question: How do I change the amount of an existing deduction batch?
  - id: postEmployeesByEmployeeIdDeductionsByDeductionId
    intent: Add a deduction batch to an employee
    question: How do I add a new deduction batch to an employee?
  - id: getEmployeesByEmployeeIdDeductionsByDeductionIdSchedule
    intent: List scheduled changes to an employee deduction
    question: When is a deduction batch on an employee scheduled to change?
  phrasing_ops: 23
  slug: onpay-employees-api
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The Pay-runs API from OnPay — 2 operation(s) for pay-runs.
  name: OnPay Pay Runs API
  phrasing_intents:
  - id: getReportsApprovedPayRuns
    intent: Get approved pay runs for a period
    question: Which pay runs were approved between two dates?
  - id: getReportsRetirementSummary
    intent: Summarize retirement contributions for a period
    question: How much did employees contribute to retirement plans in a period?
  phrasing_ops: 2
  slug: onpay-pay-runs-api
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The Reports API from OnPay — 2 operation(s) for reports.
  name: OnPay Reports API
  phrasing_intents:
  - id: getReportsListing
    intent: List payroll reports for a date range
    question: How do I get a list of payroll reports for a company between two dates?
  - id: getReportsPaginationListing
    intent: Paginate payroll reports for a date range
    question: Can I page through payroll reports for a company over a date range?
  phrasing_ops: 2
  slug: onpay-reports-api
- baseURL: https://api.onpay.com/v2
  baseurl_source: declared
  description: The User API from OnPay — 1 operation(s) for user.
  name: OnPay User API
  phrasing_intents:
  - id: getUser
    intent: Get the current user
    question: Which user is my bearer token authenticated as?
  phrasing_ops: 1
  slug: onpay-user-api
artifact_total: 24
collections:
- collection_type: open
  name: OnPay Company API
  slug: open-onpay-company-api
- collection_type: open
  name: OnPay Deductions API
  slug: open-onpay-deductions-api
- collection_type: open
  name: OnPay Employees API
  slug: open-onpay-employees-api
- collection_type: open
  name: OnPay Pay Runs API
  slug: open-onpay-pay-runs-api
- collection_type: open
  name: OnPay Reports API
  slug: open-onpay-reports-api
- collection_type: open
  name: OnPay User API
  slug: open-onpay-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/onpay/plans/onpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onpay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/onpay/capabilities/onpay-capability-edges.yml
  title: OnPay Business Capability Map
  type: CapabilityMap
  url: capabilities/onpay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onpay/mcp/onpay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onpay-mcp.yml
- group: other
  href: https://artifacts.apis.io/onpay/overlays/onpay-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onpay-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/onpay/security/onpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onpay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onpay/agentic-access/onpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onpay-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://onpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onpay.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://onpay.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://onpay.readme.io/reference/authorization
- group: start
  title: ''
  type: GettingStarted
  url: https://onpay.readme.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.onpay.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://onpay.com/insights/
- group: commercial
  title: ''
  type: Pricing
  url: https://onpay.com/payroll/software/costs-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://onpay.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.onpay.com/app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onpay.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onpay.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://onpay.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://onpay.com/security/
- group: build
  title: ''
  type: Integrations
  url: https://onpay.com/app-directory/
- group: agent
  href: https://artifacts.apis.io/onpay/llms/onpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onpay-llms.txt
- group: auth
  href: https://artifacts.apis.io/onpay/authentication/onpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onpay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onpay/scopes/onpay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onpay-scopes.yml
- group: design
  href: https://artifacts.apis.io/onpay/conventions/onpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/onpay/errors/onpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onpay/lifecycle/onpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onpay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onpay/conformance/onpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onpay-conformance.yml
- group: design
  href: https://artifacts.apis.io/onpay/data-model/onpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onpay-data-model.yml
- group: auth
  href: https://artifacts.apis.io/onpay/security/onpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onpay-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/onpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/onpay/terms/onpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onpay/privacy/onpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onpay/compliance/onpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onpay-compliance.yml
- group: other
  href: https://artifacts.apis.io/onpay/eligibility/onpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onpay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onpay/data-license/onpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onpay-data-license.yml
created: '2026-08-04'
description: OnPay is an Atlanta, Georgia based provider of full-service online payroll, HR, and employee benefits software for small and mid-size US businesses, founded in 2011 and funded by Carrick Capital Partners. The platform runs payroll and direct deposit, files federal, state, and local payroll taxes, and handles onboarding, PTO, org charts, health insurance, 401(k), and workers' compensation. For developers, OnPay publishes a partner-only REST API (v2) documented on a public ReadMe hub, covering employees, employee deductions, wages, leave, tax fields, bank accounts, terminations and rehires, company worksites, locations, departments and positions, pay schedules, and payroll reporting. Access is limited to approved partners, authorized with OAuth 2.0 authorization-code grants against app.onpay.com and role-scoped bearer tokens.
finops:
- has_sources: true
  method: derived
  name: OnPay Finops
  primary_unit: base + per worker
  service_category: ''
  slug: onpay-finops
  template: false
image: https://onpay.com/wp-content/uploads/2017/08/d9fo84j1zi.jpg
layout: provider
modified: '2026-08-04'
name: OnPay
nav: Providers
network: true
overview: 'OnPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Company API, Deductions API, Employees API, and 3 more. Tagged areas include Payroll, Human Resources, Employee Benefits, Payroll Tax, and Small Business.


  The OnPay catalog on APIs.io includes 1 Spectral governance ruleset.


  OnPay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: OnPay Plans Pricing
  plan_count: 9
  slug: onpay-plans-pricing
- name: OnPay Price Estimates
  plan_count: 0
  slug: onpay-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OnPay API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: onpay-rules
scopes:
- name: OnPay Scopes
  scope_count: 6
  slug: onpay-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.74
      facet: regulatory
      mean: 18.8
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.81
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onpay/onpay-2026-08-07T190403.png
security:
- kind: authentication
  name: OnPay Authentication
  slug: onpay-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: OnPay Domain Security
  slug: onpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OnPay Vulnerability Disclosure
  slug: onpay-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Change employee pay safely in OnPay
  slug: onpay-change-employee-pay-safely
  url: https://artifacts.apis.io/onpay/skills/onpay-change-employee-pay-safely.md
- name: Onboard an employee in OnPay
  slug: onpay-onboard-an-employee
  url: https://artifacts.apis.io/onpay/skills/onpay-onboard-an-employee.md
- name: Reconcile an OnPay pay run
  slug: onpay-reconcile-a-pay-run
  url: https://artifacts.apis.io/onpay/skills/onpay-reconcile-a-pay-run.md
slug: onpay
tags:
- Payroll
- Human Resources
- Employee Benefits
- Payroll Tax
- Small Business
- Workforce Management
- Fintech
- Time and Attendance
- Retirement 401k
website: https://onpay.com/
---
