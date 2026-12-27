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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Keka HR Agentic Access
  operation_count: 99
  slug: keka-agentic-access
  summary_line: 99 operations · 27 acting
api_count: 1
apis:
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Assets API from Keka HR — 5 operation(s) for assets.
  name: Keka HR Assets API
  phrasing_intents:
  - id: get_all_assets
    intent: List company assets
    question: What assets does our company own?
  - id: update_asset_assignment
    intent: Assign an asset to a user
    question: How do I assign a company laptop to an employee?
  - id: get_all_assets_type
    intent: List asset types
    question: What types of assets can we track?
  - id: get_all_asset_categories
    intent: List asset categories
    question: What categories are used for company assets?
  - id: get_all_asset_conditions
    intent: List asset conditions
    question: What condition states can an asset be in?
  phrasing_ops: 5
  slug: keka-assets-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Attendance API from Keka HR — 7 operation(s) for attendance.
  name: Keka HR Attendance API
  phrasing_intents:
  - id: get_all_attendance_records
    intent: List attendance records across the company
    question: How do I pull all employee attendance records for a date range?
  - id: push_attendance_punches
    intent: Push raw attendance punches
    question: How do I upload raw attendance punches from a time clock?
  - id: get_all_captureschemes
    intent: List attendance capture schemes
    question: What capture schemes are available for attendance tracking?
  - id: get_all_shift_policies
    intent: List shift policies
    question: What shift policies are configured for attendance?
  - id: get_all_holiday_calendar
    intent: Get the holiday calendar
    question: What holidays are on the company calendar?
  - id: get_all_trackingpolicies
    intent: List attendance tracking policies
    question: What tracking policies are set for attendance?
  - id: get_all_weeklyoff_policies
    intent: List weekly off policies
    question: What are the weekly off policies?
  phrasing_ops: 7
  slug: keka-attendance-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Authentication API from Keka HR — 1 operation(s) for authentication.
  name: Keka HR Authentication API
  phrasing_intents:
  - id: fetch_access_token
    intent: Get an access token for the Keka API
    question: How do I get an access token to call the Keka API?
  phrasing_ops: 1
  slug: keka-authentication-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The BGV APIs API from Keka HR — 2 operation(s) for bgv apis.
  name: Keka HR BGV APIs API
  phrasing_intents:
  - id: get_all_bgv_requests
    intent: List background verification requests
    question: What background verification requests have been raised for an employee?
  - id: add_bgv_request_report
    intent: Add a report to a BGV request
    question: How do I upload a background check report for a candidate?
  phrasing_ops: 2
  slug: keka-bgv-apis-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Core HR API from Keka HR — 14 operation(s) for core hr.
  name: Keka HR Core HR API
  phrasing_intents:
  - id: get_all_employees
    intent: List all employees
    question: How do I get a list of every employee in the company?
  - id: create_employee
    intent: Add a new employee
    question: How do I add a new employee to the system?
  - id: update_employee_personal_details
    intent: Update an employee's personal details
    question: How do I change an employee's personal details like address or phone number?
  - id: update_employee_job_details
    intent: Update an employee's job details
    question: How do I update an employee's job title or department?
  - id: get_an_employee
    intent: Get one employee's record
    question: How do I look up a single employee's record by ID?
  - id: get_all_update_fields
    intent: List fields that can be updated on employees
    question: Which employee fields can I update in a single call?
  - id: get_all_groups
    intent: List all groups
    question: How do I get a list of all groups in the company?
  - id: get_all_group_types
    intent: List group types
    question: What group types exist, like department or location?
  phrasing_ops: 16
  slug: keka-core-hr-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Documents API from Keka HR — 3 operation(s) for documents.
  name: Keka HR Documents API
  phrasing_intents:
  - id: get_the_document_types
    intent: List document types
    question: What document types are available for employees?
  - id: get_employee_documents
    intent: List an employee's documents
    question: Which documents are on file for an employee?
  - id: get_employee_document_attachment_download_url
    intent: Get a document attachment download URL
    question: How do I download an attachment from an employee's document?
  phrasing_ops: 3
  slug: keka-documents-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Expense API from Keka HR — 3 operation(s) for expense.
  name: Keka HR Expense API
  phrasing_intents:
  - id: get_expense_categories
    intent: List expense categories
    question: What expense categories are set up for employees?
  - id: get_expense_claim_details
    intent: List expense claims
    question: Which expense claims have employees submitted?
  - id: get_all_expensepolicies
    intent: List expense policies
    question: What expense policies are configured?
  phrasing_ops: 3
  slug: keka-expense-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Hire API from Keka HR — 12 operation(s) for hire.
  name: Keka HR Hire API
  phrasing_intents:
  - id: get_all_job_boards
    intent: List all job boards
    question: Which job boards exist in Keka Hire?
  - id: get_job_details
    intent: List and get job details
    question: What jobs are open in Keka Hire?
  - id: get_job_application_fields
    intent: Get the application form for a job
    question: What questions do applicants answer for a particular job?
  - id: get_candidate_details
    intent: List active candidates for a job
    question: Who are the active candidates for a job?
  - id: update_a_candiate
    intent: Update a hire candidate
    question: Can I update a candidate's status or details in a job?
  - id: add_candidate_notes
    intent: Add notes to a hire candidate
    question: Can I leave notes on a candidate during hiring?
  - id: create_new_candidate
    intent: Add a candidate to a job
    question: How do I add a new candidate to a job?
  - id: fetch_candidate_interviews
    intent: Get interview details for a candidate
    question: What interviews has a candidate had?
  phrasing_ops: 12
  slug: keka-hire-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Leave API from Keka HR — 4 operation(s) for leave.
  name: Keka HR Leave API
  phrasing_intents:
  - id: get_all_leave_requests
    intent: List leave requests
    question: Which leave requests have been submitted across the organization?
  - id: create_leave_request
    intent: Request leave for an employee
    question: How do I submit a leave request for an employee?
  - id: get_all_leave_types
    intent: List leave types
    question: What leave types are configured in the organization?
  - id: get_all_leave_balance
    intent: Get leave balances
    question: How much leave does each employee have left?
  - id: get_all_leave_plans
    intent: List leave plans
    question: Which leave plans are configured for employees?
  phrasing_ops: 5
  slug: keka-leave-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Payroll API from Keka HR — 11 operation(s) for payroll.
  name: Keka HR Payroll API
  phrasing_intents:
  - id: get_salary_components
    intent: List payroll salary components
    question: What salary components make up a payroll?
  - id: get_all_pay_groups
    intent: List payroll pay groups
    question: Which pay groups exist for payroll runs?
  - id: get_all_pay_cycles
    intent: List pay cycles in a pay group
    question: What pay cycles are defined for a pay group?
  - id: get_pay_register
    intent: Get a pay cycle's pay register
    question: How much does each employee earn in a pay cycle?
  - id: get_all_pay_batches
    intent: List pay batches in a pay cycle
    question: Which pay batches exist in a pay cycle?
  - id: get_all_batch_payments
    intent: List payments in a pay batch
    question: Which employees were paid in a batch?
  - id: update_the_payment_status
    intent: Update payment status for a pay batch
    question: Can I mark all payments in a batch as paid?
  - id: get_all_pay_grades
    intent: List pay grades
    question: What pay grades are defined for employees?
  phrasing_ops: 12
  slug: keka-payroll-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The PMS API from Keka HR — 8 operation(s) for pms.
  name: Keka HR PMS API
  phrasing_intents:
  - id: get_time_frame_list
    intent: List performance review time frames
    question: What review time frames are set up in Keka PMS?
  - id: get_goal_list
    intent: List performance goals
    question: What performance goals are set up for employees?
  - id: update_goal_progress
    intent: Update a performance goal's progress
    question: How do I mark progress against a performance goal?
  - id: get_badge_list
    intent: List performance badges
    question: What recognition badges are available in PMS?
  - id: get_praise_list
    intent: List praise given to employees
    question: Who has been praised in PMS recently?
  - id: create_praise
    intent: Give praise to an employee
    question: How do I give a peer or manager praise to an employee?
  - id: get_review_group_list
    intent: List review groups
    question: Which review groups exist in PMS?
  - id: get_review_group_cycle_list
    intent: List review cycles
    question: What review cycles are scheduled in PMS?
  phrasing_ops: 9
  slug: keka-pms-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The PSA API from Keka HR — 15 operation(s) for psa.
  name: Keka HR PSA API
  phrasing_intents:
  - id: get_all_clients
    intent: List PSA clients
    question: Which clients are set up in our PSA system?
  - id: create_a_client
    intent: Create a PSA client
    question: How do I add a new client to our PSA system?
  - id: get_a_client
    intent: Get a PSA client
    question: What details are stored for one specific client?
  - id: update_a_client
    intent: Update a PSA client
    question: How do I update a client's details in the PSA system?
  - id: get_billingroles
    intent: List billing roles for a client
    question: What billing roles are set up for this client?
  - id: get_project_phases
    intent: List phases of a project
    question: What phases make up a project?
  - id: create_project_phase
    intent: Add a phase to a project
    question: How do I add a new phase to a project?
  - id: create_a_project
    intent: Create a PSA project
    question: How do I create a new project in the PSA system?
  phrasing_ops: 20
  slug: keka-psa-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Requisitions API from Keka HR — 1 operation(s) for requisitions.
  name: Keka HR Requisitions API
  phrasing_intents:
  - id: get_all_requisition_requests
    intent: List requisition requests
    question: Which requisition requests have been raised in Keka?
  phrasing_ops: 1
  slug: keka-requisitions-api
- baseURL: https://{tenant}.keka.com/api/v1
  baseurl_source: declared
  description: The Skills API from Keka HR — 2 operation(s) for skills.
  name: Keka HR Skills API
  phrasing_intents:
  - id: gets_all_skills
    intent: List all skills in the skills library
    question: What skills are available in the Keka skills library?
  - id: get_employee_skills
    intent: Get one employee's skills
    question: Which skills does a particular employee have?
  - id: add_employee_skills
    intent: Add skills to an employee
    question: How do I add a new skill to an employee's profile?
  phrasing_ops: 3
  slug: keka-skills-api
artifact_total: 46
asyncapis:
- description: ''
  name: Keka Webhooks
  slug: keka-webhooks
collections:
- collection_type: open
  name: Keka HR Assets API
  slug: open-keka-assets-api
- collection_type: open
  name: Keka HR Assets Attendance API
  slug: open-keka-attendance-api
- collection_type: open
  name: Keka HR Assets Authentication API
  slug: open-keka-authentication-api
- collection_type: open
  name: Keka HR Assets BGV APIs API
  slug: open-keka-bgv-apis-api
- collection_type: open
  name: Keka HR Assets Core HR API
  slug: open-keka-core-hr-api
- collection_type: open
  name: Keka HR Assets Documents API
  slug: open-keka-documents-api
- collection_type: open
  name: Keka HR Assets Expense API
  slug: open-keka-expense-api
- collection_type: open
  name: Keka HR Assets Hire API
  slug: open-keka-hire-api
- collection_type: open
  name: Keka HR Assets Leave API
  slug: open-keka-leave-api
- collection_type: open
  name: Keka HR Assets Payroll API
  slug: open-keka-payroll-api
- collection_type: open
  name: Keka HR Assets PMS API
  slug: open-keka-pms-api
- collection_type: open
  name: Keka HR Assets PSA API
  slug: open-keka-psa-api
- collection_type: open
  name: Keka HR Assets Requisitions API
  slug: open-keka-requisitions-api
- collection_type: open
  name: Keka HR Assets Skills API
  slug: open-keka-skills-api
common:
- group: agent
  href: https://artifacts.apis.io/keka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keka/asyncapi/keka-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/keka-webhooks.yml
- group: design
  href: https://artifacts.apis.io/keka/conventions/keka-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keka-conventions.yml
- group: design
  href: https://artifacts.apis.io/keka/rules/keka-rules.yml
  title: ''
  type: Spectral
  url: rules/keka-rules.yml
- group: design
  href: https://artifacts.apis.io/keka/rules/keka-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/keka-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/keka/vocabulary/keka-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keka-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keka/conformance/keka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keka-conformance.yml
- group: other
  href: https://artifacts.apis.io/keka/overlays/keka-assets-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keka-assets-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/keka/llms/keka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keka-llms.txt
- group: agent
  href: https://artifacts.apis.io/keka/mcp/keka-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keka-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keka/well-known/keka-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keka-well-known.yml
- group: other
  href: https://artifacts.apis.io/keka/hosts/keka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keka-hosts.yml
- group: build
  href: https://artifacts.apis.io/keka/integrations/keka-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/keka-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/keka/vendors/keka-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keka-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.keka.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keka.com/terms-of-services
- group: operate
  title: ''
  type: Support
  url: https://help.keka.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.keka.com/signup
- group: auth
  title: ''
  type: Security
  url: https://www.keka.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keka.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.keka.com/docs/getting-started-for-customers
- group: other
  href: https://artifacts.apis.io/keka/capabilities/keka-capability-edges.yml
  title: Keka HR Business Capability Map
  type: CapabilityMap
  url: capabilities/keka-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/keka/agentic-access/keka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keka/security/keka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keka/authentication/keka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keka-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keka/scopes/keka-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keka-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.keka.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.keka.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/keka
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keka-hr
- group: company
  title: ''
  type: Blog
  url: https://www.keka.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keka.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keka.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/kekahr_official
- group: commercial
  href: https://artifacts.apis.io/keka/plans/keka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keka-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keka/rate-limits/keka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keka-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keka/finops/keka-finops.yml
  title: ''
  type: FinOps
  url: finops/keka-finops.yml
created: '2026-06-13'
description: Keka is an Indian HR and payroll management platform that offers a comprehensive suite of cloud‑based tools for employee data management, attendance tracking, leave administration, payroll processing, expense handling, performance reviews, and talent acquisition. Its RESTful API enables developers to integrate these capabilities into custom applications, supporting OAuth 2.0 authentication, webhook notifications for real‑time events, and multi‑tenant architecture for secure, scalable deployments across enterprises of all sizes.
examples:
- key_count: 1
  name: Keka HR Hr Api Examples
  slug: keka-hr-api-examples
finops:
- has_sources: false
  method: generated
  name: Keka HR Finops
  primary_unit: ''
  service_category: ''
  slug: keka-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keka.png
json_schemas:
- name: Keka HR API
  property_count: 5
  slug: keka-hr-api
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.keka.com over HTTP.
  name: Keka HR MCP Server
  slug: keka
modified: '2026-06-13'
name: Keka HR
nav: Providers
network: true
overview: 'Keka HR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Assets API, Attendance API, Authentication API, and 11 more. Tagged areas include Human Resources, Payroll, Attendance, Leave Management, and Performance Management.


  The Keka HR catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Keka HR''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Keka HR Plans Pricing
  plan_count: 3
  slug: keka-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Keka HR Rate Limits
  slug: keka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Keka HR — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: keka-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Keka HR API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: keka-rules
scopes:
- name: Keka HR Scopes
  scope_count: 1
  slug: keka-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 18.8
      score: 42.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.05
  coverage:
    artifact_dirs: 34
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 42.4
    discoverability: 75.0
    operational_transparency: 34.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 42.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/keka/keka-2026-06-20T183947.png
security:
- kind: authentication
  name: Keka HR Authentication
  slug: keka-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Keka HR Domain Security
  slug: keka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: keka-create-and-retrieve-employee
  slug: keka-create-and-retrieve-employee
  url: https://artifacts.apis.io/keka/skills/keka-create-and-retrieve-employee.md
- name: keka-create-praise
  slug: keka-create-praise
  url: https://artifacts.apis.io/keka/skills/keka-create-praise.md
- name: keka-hire-candidate-onboarding
  slug: keka-hire-candidate-onboarding
  url: https://artifacts.apis.io/keka/skills/keka-hire-candidate-onboarding.md
- name: keka-leave-submit-request
  slug: keka-leave-submit-request
  url: https://artifacts.apis.io/keka/skills/keka-leave-submit-request.md
- name: keka-sync-attendance
  slug: keka-sync-attendance
  url: https://artifacts.apis.io/keka/skills/keka-sync-attendance.md
slug: keka
tags:
- Human Resources
- Payroll
- Attendance
- Leave Management
- Performance Management
- Employee Management
- India
- HRMS
website: https://www.keka.com/
---
