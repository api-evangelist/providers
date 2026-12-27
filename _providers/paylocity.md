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
    auth_clarity: negotiable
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Paylocity Agentic Access
  operation_count: 29
  slug: paylocity-agentic-access
  summary_line: 29 operations · 13 acting
api_count: 1
apis:
- description: REST API for managing employees, demographics, status, pay rates, direct deposit, deductions, earnings, taxes, custom fields, company codes, and onboarding via the Paylocity Integrations platform. Aut
  name: Paylocity Integrations REST API
  slug: rest-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Background Check API from Paylocity — 2 operation(s) for background check.
  name: Paylocity Background Check API
  phrasing_intents:
  - id: listScreeningPackages
    intent: List background check screening packages
    question: Which background check screening packages can I offer?
  - id: createBackgroundCheckSubscription
    intent: Subscribe to background check webhook events
    question: How do I get webhook notifications when a background check order is placed?
  - id: deleteBackgroundCheckSubscription
    intent: Unsubscribe from background check webhook events
    question: How do I stop receiving background check webhook notifications?
  phrasing_ops: 3
  slug: paylocity-background-check-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Company API from Paylocity — 2 operation(s) for company.
  name: Paylocity Company API
  phrasing_intents:
  - id: listCompanyCodes
    intent: List a company's codes
    question: What codes are defined for my company?
  - id: getCompanyOpenApi
    intent: Get a company's OpenAPI document
    question: Where do I get the OpenAPI document for my company?
  phrasing_ops: 2
  slug: paylocity-company-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Deductions API from Paylocity — 1 operation(s) for deductions.
  name: Paylocity Deductions API
  phrasing_intents:
  - id: listDeductions
    intent: List an employee's deductions
    question: What deductions are taken from an employee's paycheck?
  - id: upsertDeduction
    intent: Create or update an employee deduction
    question: How do I add a new deduction for an employee?
  phrasing_ops: 2
  slug: paylocity-deductions-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Earnings API from Paylocity — 2 operation(s) for earnings.
  name: Paylocity Earnings API
  phrasing_intents:
  - id: listEarnings
    intent: List an employee's earnings
    question: What earnings have been recorded for an employee?
  - id: upsertEarning
    intent: Record or update an employee earning
    question: How do I record a bonus or overtime payment for an employee?
  - id: getEarning
    intent: Get one earning entry
    question: What amount was paid for a specific earning code on a given date?
  - id: deleteEarning
    intent: Delete an earning entry
    question: How do I remove a mistaken earnings entry?
  phrasing_ops: 4
  slug: paylocity-earnings-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Employees API from Paylocity — 3 operation(s) for employees.
  name: Paylocity Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees in a company
    question: Which employees are on the books at my company?
  - id: addEmployee
    intent: Add a new employee
    question: How do I add a new hire to the company?
  - id: getEmployee
    intent: Get an employee's record
    question: What details are stored for one employee?
  - id: updateEmployee
    intent: Update an employee's record
    question: How do I correct an employee's address or phone number?
  - id: onboardEmployee
    intent: Onboard an employee
    question: How do I start the onboarding process for a new hire?
  phrasing_ops: 5
  slug: paylocity-employees-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The LMS API from Paylocity — 1 operation(s) for lms.
  name: Paylocity LMS API
  phrasing_intents:
  - id: listLmsContents
    intent: List learning management system content
    question: What learning content is available in our learning management system?
  - id: createLmsContent
    intent: Create learning management system content
    question: How do I add a new training module to the learning management system?
  phrasing_ops: 2
  slug: paylocity-lms-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Payroll API from Paylocity — 3 operation(s) for payroll.
  name: Paylocity Payroll API
  phrasing_intents:
  - id: createPayrollBatch
    intent: Import a payroll batch
    question: How do I import a batch of payroll entries?
  - id: getPayrollBatchStatus
    intent: Check a payroll batch's status
    question: Has my payroll batch finished processing?
  - id: listPayStatements
    intent: List an employee's pay statements
    question: Where can I see an employee's past pay statements?
  phrasing_ops: 3
  slug: paylocity-payroll-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Scheduling API from Paylocity — 3 operation(s) for scheduling.
  name: Paylocity Scheduling API
  phrasing_intents:
  - id: listShifts
    intent: List all shifts in a company
    question: What shifts are scheduled across my company?
  - id: listEmployeeShifts
    intent: List one employee's shifts
    question: What shifts is a specific employee scheduled for?
  - id: listOpenShifts
    intent: List open shifts
    question: Which shifts are still open to fill?
  phrasing_ops: 3
  slug: paylocity-scheduling-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Taxes API from Paylocity — 2 operation(s) for taxes.
  name: Paylocity Taxes API
  phrasing_intents:
  - id: listLocalTaxes
    intent: List an employee's local taxes
    question: What local taxes are on file for an employee?
  - id: addLocalTax
    intent: Add a local tax to an employee
    question: How do I add a city or county tax for an employee?
  - id: upsertPrimaryStateTax
    intent: Set or update an employee's primary state tax
    question: How do I set the primary state tax for an employee?
  phrasing_ops: 3
  slug: paylocity-taxes-api
- baseURL: https://api.paylocity.com/api
  baseurl_source: declared
  description: The Time API from Paylocity — 2 operation(s) for time.
  name: Paylocity Time API
  phrasing_intents:
  - id: createPunchDetails
    intent: Submit a batch of punch details
    question: How do I submit a batch of employee punches from my timekeeping system?
  - id: getEmployeePunchDetails
    intent: Get an employee's punch details
    question: What punches has a specific employee recorded?
  phrasing_ops: 2
  slug: paylocity-time-api
artifact_total: 29
collections:
- collection_type: open
  name: Paylocity Integrations REST Background Check API
  slug: open-paylocity-background-check-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Company API
  slug: open-paylocity-company-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Deductions API
  slug: open-paylocity-deductions-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Earnings API
  slug: open-paylocity-earnings-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Employees API
  slug: open-paylocity-employees-api
- collection_type: open
  name: Paylocity Integrations REST Background Check LMS API
  slug: open-paylocity-lms-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Payroll API
  slug: open-paylocity-payroll-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Scheduling API
  slug: open-paylocity-scheduling-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Taxes API
  slug: open-paylocity-taxes-api
- collection_type: open
  name: Paylocity Integrations REST Background Check Time API
  slug: open-paylocity-time-api
- collection_type: open
  name: Paylocity Integrations REST API
  slug: open-paylocity
common:
- group: other
  href: https://artifacts.apis.io/paylocity/capabilities/paylocity-capability-edges.yml
  title: Paylocity Business Capability Map
  type: CapabilityMap
  url: capabilities/paylocity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paylocity/agentic-access/paylocity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paylocity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paylocity/security/paylocity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paylocity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paylocity/security/paylocity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paylocity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paylocity/authentication/paylocity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paylocity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paylocity/scopes/paylocity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paylocity-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Paylocity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paylocity
- group: company
  title: ''
  type: Website
  url: https://www.paylocity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paylocity.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paylocity.com/integrations/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.paylocity.com/integrations/reference/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paylocity.com/our-products/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.paylocity.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://access.paylocity.com/
- group: operate
  title: ''
  type: Support
  url: https://www.paylocity.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.paylocity.com/resources/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.paylocity.com/llms.txt
created: '2026-05-11'
description: Paylocity is a cloud-based human capital management (HCM) and payroll software provider serving small and mid-sized US employers with payroll, benefits administration, talent management, time and labor tracking, and workforce analytics. The platform powers HR back-office operations along with employee self-service tools. The Paylocity API uses OAuth 2.0 client credentials over api.paylocity.com to expose employee, payroll, deduction, earning, and onboarding data for partner integrations and customer automations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paylocity.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.paylocity.com over HTTP; 5 tools listed.
  name: Paylocity MCP Server
  slug: paylocity
modified: '2026-05-11'
name: Paylocity
nav: Providers
network: true
overview: 'Paylocity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Background Check API, Company API, Deductions API, and 8 more. Tagged areas include Human Resources, Payroll, HCM, Benefits, and Workforce Management.


  The Paylocity catalog on APIs.io includes 1 Spectral governance ruleset.


  Paylocity''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Paylocity API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: paylocity-rules
scopes:
- name: Paylocity Scopes
  scope_count: 1
  slug: paylocity-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 18.8
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.9
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/paylocity/paylocity-2026-06-20T191505.png
security:
- kind: authentication
  name: Paylocity Authentication
  slug: paylocity-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Paylocity Domain Security
  slug: paylocity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paylocity Vulnerability Disclosure
  slug: paylocity-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: paylocity
tags:
- Human Resources
- Payroll
- HCM
- Benefits
- Workforce Management
- Time Tracking
- Employee Benefits
website: https://www.paylocity.com
---
