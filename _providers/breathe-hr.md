---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Breathe HR Agentic Access
  operation_count: 15
  slug: breathe-hr-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- description: JSON REST API for managing employees, absences, holidays, sick leaves, accounts, and related HR records inside Breathe. Calls require an X-API-KEY header containing the account-level token generated f
  name: Breathe HR REST API
  slug: rest-api
- baseURL: https://api.breathehr.com/v1
  baseurl_source: declared
  description: The Absences API from Breathe HR — 2 operation(s) for absences.
  name: Breathe HR Absences API
  phrasing_intents:
  - id: listAbsences
    intent: List absences
    question: Which absences have been recorded for an employee?
  - id: getAbsence
    intent: Get an absence
    question: How do I look up one absence by ID?
  phrasing_ops: 2
  slug: breathe-hr-absences-api
- baseURL: https://api.breathehr.com/v1
  baseurl_source: declared
  description: The Account API from Breathe HR — 1 operation(s) for account.
  name: Breathe HR Account API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which accounts exist in my Breathe HR instance?
  phrasing_ops: 1
  slug: breathe-hr-account-api
- baseURL: https://api.breathehr.com/v1
  baseurl_source: declared
  description: The Employees API from Breathe HR — 2 operation(s) for employees.
  name: Breathe HR Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees on my Breathe HR account?
  - id: createEmployee
    intent: Add an employee
    question: How do I add a new employee to Breathe HR?
  - id: getEmployee
    intent: Get an employee
    question: What job title and department does a particular employee have?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an existing employee's job title or department?
  - id: deleteEmployee
    intent: Delete an employee
    question: How do I remove an employee who left?
  phrasing_ops: 5
  slug: breathe-hr-employees-api
- baseURL: https://api.breathehr.com/v1
  baseurl_source: declared
  description: The Holidays API from Breathe HR — 2 operation(s) for holidays.
  name: Breathe HR Holidays API
  phrasing_intents:
  - id: listHolidays
    intent: List holiday requests
    question: Which employees have taken holiday this year?
  - id: createHoliday
    intent: Request holiday leave
    question: How do I book a holiday for an employee?
  - id: getHoliday
    intent: Get a holiday request
    question: What are the dates on a specific holiday request?
  - id: updateHoliday
    intent: Change a holiday request
    question: Can I change the dates on a holiday request?
  phrasing_ops: 4
  slug: breathe-hr-holidays-api
- baseURL: https://api.breathehr.com/v1
  baseurl_source: declared
  description: The Sicknesses API from Breathe HR — 2 operation(s) for sicknesses.
  name: Breathe HR Sicknesses API
  phrasing_intents:
  - id: listSicknesses
    intent: List sickness records
    question: Which employees have been off sick this month?
  - id: createSickness
    intent: Record a sickness absence
    question: How do I record that an employee is off sick?
  - id: getSickness
    intent: Get a sickness record
    question: What are the dates and reason on a sickness record?
  phrasing_ops: 3
  slug: breathe-hr-sicknesses-api
artifact_total: 16
collections:
- collection_type: open
  name: Breathe HR REST Absences API
  slug: open-breathe-hr-absences-api
- collection_type: open
  name: Breathe HR REST Absences Account API
  slug: open-breathe-hr-account-api
- collection_type: open
  name: Breathe HR REST Absences Employees API
  slug: open-breathe-hr-employees-api
- collection_type: open
  name: Breathe HR REST Absences Holidays API
  slug: open-breathe-hr-holidays-api
- collection_type: open
  name: Breathe HR REST Absences Sicknesses API
  slug: open-breathe-hr-sicknesses-api
- collection_type: open
  name: Breathe HR REST API
  slug: open-breathe-hr
common:
- group: company
  title: ''
  type: Blog
  url: https://www.breathehr.com/en-gb/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.breathehr.com/en-gb/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/breathe-hr/capabilities/breathe-hr-capability-edges.yml
  title: Breathe HR Business Capability Map
  type: CapabilityMap
  url: capabilities/breathe-hr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/breathe-hr/agentic-access/breathe-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/breathe-hr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/breathe-hr/security/breathe-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breathe-hr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/breathe-hr/authentication/breathe-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/breathe-hr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.breathehr.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.breathehr.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.breathehr.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.breathehr.com/en-gb/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.breathehr.com/en-gb/free-trial
- group: other
  title: ''
  type: Knowledge Base
  url: https://intercom.help/breathehr/en
- group: operate
  title: ''
  type: Support
  url: mailto:support@breathehr.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/breathehr
created: '2026-05-11'
description: Breathe is a UK-headquartered cloud HRIS designed for small and midsize businesses, covering employee records, holiday and sickness tracking, performance, documents, expenses, and rota scheduling. The Breathe API is a REST/JSON service that exposes employee, absence, account, and related HR resources for integration with payroll, identity, and analytics tools. Authentication uses a per-account API key passed in the X-API-KEY header against a production base URL of https://api.breathehr.com/v1 with a sandbox available at https://api.sandbox.breathehr.com/v1.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/breathe-hr.png
layout: provider
modified: '2026-10-06'
name: Breathe HR
nav: Providers
network: true
overview: 'Breathe HR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Absences API, Account API, Employees API, and 3 more. Tagged areas include Human Resources, HRIS, Employee Management, Absence Management, and Holiday Tracking.


  The Breathe HR catalog on APIs.io includes 1 Spectral governance ruleset.


  Breathe HR''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, support, and 8 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Breathe HR API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: breathe-hr-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.4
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
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/breathe-hr/breathe-hr-2026-06-20T173649.png
security:
- kind: authentication
  name: Breathe HR Authentication
  slug: breathe-hr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Breathe HR Domain Security
  slug: breathe-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: breathe-hr
tags:
- Human Resources
- HRIS
- Employee Management
- Absence Management
- Holiday Tracking
- Small Business
- United Kingdom
website: https://www.breathehr.com
---
