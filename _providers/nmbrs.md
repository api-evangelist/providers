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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nmbrs Agentic Access
  operation_count: 10
  slug: nmbrs-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: Legacy SOAP v3 EmployeeService (300+ operations, e.g. Employee_GetCurrent, Contract_GetAll, Salary_GetCurrent, Absence2_Insert, WageComponentFixed_Insert) authenticated with a username + API token. De
  name: Nmbrs SOAP EmployeeService (Legacy)
  slug: nmbrs-soap-employee-service
- description: Legacy SOAP v3 CompanyService (120+ operations, e.g. Company_GetCurrentPeriod, Run_GetList, RunRequest_Insert, SalaryDocuments_GetAllPayslipsPDFByRunCompany, Journals_GetByRunCompany, WageTax_GetList)
  name: Nmbrs SOAP CompanyService (Legacy)
  slug: nmbrs-soap-company-service
- description: Legacy SOAP v3 DebtorService for the accountant/debtor tier that owns companies (e.g. AccountantContact_GetList, Debtor_GetList). Deprecated - retiring 1 March 2027 in favor of the REST API.
  name: Nmbrs SOAP DebtorService (Legacy)
  slug: nmbrs-soap-debtor-service
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Employee absence, leave, and sickness registrations.
  name: Nmbrs Absences API
  phrasing_intents:
  - id: listAbsences
    intent: List an employee's absences
    question: Which sick leaves and holidays has an employee taken?
  - id: createAbsence
    intent: Register a leave or sickness absence
    question: How do I record a sick leave for an employee?
  phrasing_ops: 2
  slug: nmbrs-absences-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Company (employer) records within a Nmbrs environment.
  name: Nmbrs Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List employers accessible to my subscription
    question: Which employers can my subscription access?
  phrasing_ops: 1
  slug: nmbrs-companies-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Employee records and their personal / HR information.
  name: Nmbrs Employees API
  phrasing_intents:
  - id: listCompanyEmployees
    intent: List a company's employees
    question: Which employees work for a given company?
  - id: getEmployee
    intent: Get one employee
    question: How do I look up a single employee by ID?
  phrasing_ops: 2
  slug: nmbrs-employees-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Employment contracts and employment history for an employee.
  name: Nmbrs Employments API
  phrasing_intents:
  - id: listEmployments
    intent: List an employee's employment contracts
    question: What employment contracts and history does an employee have?
  phrasing_ops: 1
  slug: nmbrs-employments-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Salary and wage information for an employee.
  name: Nmbrs Salaries API
  phrasing_intents:
  - id: listSalaries
    intent: List an employee's salary records
    question: What salary records exist for an employee?
  phrasing_ops: 1
  slug: nmbrs-salaries-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Fixed and variable wage components used in payroll.
  name: Nmbrs Wage Components API
  phrasing_intents:
  - id: listWageComponents
    intent: List an employee's wage components
    question: What fixed and variable wage components does an employee have?
  - id: createWageComponent
    intent: Add a wage component to an employee
    question: How do I add a fixed or variable pay component to an employee?
  phrasing_ops: 2
  slug: nmbrs-wage-components-api
- baseURL: https://api.nmbrsapp.com
  baseurl_source: declared
  description: Payroll runs (payruns) and their results for a company.
  name: Nmbrs Pay Runs API
  phrasing_intents:
  - id: listPayruns
    intent: List a company's payroll runs
    question: Which payroll runs have been processed for my company?
  phrasing_ops: 1
  slug: nmbrs-pay-runs-api
artifact_total: 34
collections:
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences API
  slug: open-nmbrs-absences-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Companies API
  slug: open-nmbrs-companies-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Employees API
  slug: open-nmbrs-employees-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Employments API
  slug: open-nmbrs-employments-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Payruns API
  slug: open-nmbrs-payruns-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Salaries API
  slug: open-nmbrs-salaries-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll) Absences Wage Components API
  slug: open-nmbrs-wage-components-api
- collection_type: open
  name: Nmbrs Public REST API (HR & Payroll)
  slug: open-nmbrs
common:
- group: agent
  href: https://artifacts.apis.io/nmbrs/well-known/nmbrs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nmbrs-well-known.yml
- group: design
  href: https://artifacts.apis.io/nmbrs/rules/nmbrs-rules.yml
  title: ''
  type: Spectral
  url: rules/nmbrs-rules.yml
- group: design
  href: https://artifacts.apis.io/nmbrs/json-ld/nmbrs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nmbrs-context.jsonld
- group: design
  href: https://artifacts.apis.io/nmbrs/vocabulary/nmbrs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nmbrs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nmbrs/data-model/nmbrs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nmbrs-data-model.yml
- group: design
  href: https://artifacts.apis.io/nmbrs/errors/nmbrs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nmbrs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nmbrs/conformance/nmbrs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nmbrs-conformance.yml
- group: other
  href: https://artifacts.apis.io/nmbrs/overlays/nmbrs-absences-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nmbrs-absences-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nmbrs/llms/nmbrs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nmbrs-llms.txt
- group: other
  href: https://artifacts.apis.io/nmbrs/hosts/nmbrs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nmbrs-hosts.yml
- group: other
  href: https://artifacts.apis.io/nmbrs/vendors/nmbrs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nmbrs-vendors.yml
- group: build
  href: https://artifacts.apis.io/nmbrs/packages/nmbrs-packages.yml
  title: ''
  type: SDKs
  url: packages/nmbrs-packages.yml
- group: build
  href: https://artifacts.apis.io/nmbrs/packages/nmbrs-packages.yml
  title: ''
  type: Packages
  url: packages/nmbrs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nmbrs.com/nl/terms
- group: operate
  title: ''
  type: Support
  url: https://support.invoicing.nmbrs.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payroll.nmbrs.com/
- group: auth
  title: ''
  type: Security
  url: https://www.nmbrs.com/nl/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nmbrs.com/nl/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.payroll.nmbrs.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.payroll.nmbrs.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nmbrs
- group: auth
  href: https://artifacts.apis.io/nmbrs/scopes/nmbrs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nmbrs-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.nmbrs.com/nl/
- group: other
  href: https://artifacts.apis.io/nmbrs/capabilities/nmbrs-capability-edges.yml
  title: Nmbrs Business Capability Map
  type: CapabilityMap
  url: capabilities/nmbrs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nmbrs/agentic-access/nmbrs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nmbrs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nmbrs/authentication/nmbrs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nmbrs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nmbrs/security/nmbrs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nmbrs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nmbrs
- group: company
  title: ''
  type: Website
  url: https://www.nmbrs.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nmbrs.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://developer.nmbrs.com
- group: commercial
  href: https://artifacts.apis.io/nmbrs/plans/nmbrs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nmbrs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nmbrs/rate-limits/nmbrs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nmbrs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nmbrs/finops/nmbrs-finops.yml
  title: ''
  type: FinOps
  url: finops/nmbrs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nmbrs.com/blog
created: '2026-07-11'
description: Nmbrs (Visma Nmbrs) is cloud HR and payroll software for the Netherlands and Sweden, widely used by employers, accountants, and payroll service providers. Nmbrs exposes its HRIS and payroll data through a public API in two generations. The current, forward-looking interface is a REST API served from https://api.nmbrsapp.com, authenticated with OAuth 2.0 (Authorization Code flow via identityservice.nmbrs.com) plus a per-product subscription key, with granular scopes over companies, employees, employments, salaries, wage components, payruns, and absences. The older SOAP API (api.nmbrs.nl/soap/v3 - EmployeeService, CompanyService, DebtorService) remains available for existing integrations but is deprecated and scheduled to be retired on 1 March 2027, after which REST is the only supported API.
finops:
- has_sources: true
  method: generated
  name: Nmbrs Finops
  primary_unit: ''
  service_category: HR and Payroll Software
  slug: nmbrs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nmbrs.png
json_schemas:
- name: Absence
  property_count: 5
  slug: nmbrs-absence
- name: Company
  property_count: 4
  slug: nmbrs-company
- name: Employee
  property_count: 2
  slug: nmbrs-employee
- name: Employment
  property_count: 4
  slug: nmbrs-employment
- name: Payrun
  property_count: 5
  slug: nmbrs-payrun
- name: Salary
  property_count: 3
  slug: nmbrs-salary
- name: WageComponent
  property_count: 5
  slug: nmbrs-wage-component
jsonld:
- class_count: 8
  name: Nmbrs Context
  property_count: 25
  slug: nmbrs-context
layout: provider
modified: '2026-07-11'
name: Nmbrs
nav: Providers
network: true
overview: 'Nmbrs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Absences API, Companies API, Employees API, and 7 more. Tagged areas include Human Resources, HRIS, Payroll, Employee Management, and Absence Management.


  The Nmbrs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nmbrs'' developer surface includes support, getting-started guide, authentication, documentation, signup flow, engineering blog, and 29 more developer resources.'
plans:
- name: Nmbrs Plans Pricing
  plan_count: 4
  slug: nmbrs-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Nmbrs Rate Limits
  slug: nmbrs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nmbrs API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: nmbrs-rules
scopes:
- name: Nmbrs Scopes
  scope_count: 5
  slug: nmbrs-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 18.8
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 12.1
    developer_ergonomics: 64.0
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
    - nordics
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nmbrs/nmbrs-2026-08-07T185352.png
security:
- kind: authentication
  name: Nmbrs Authentication
  slug: nmbrs-authentication
  summary_line: oauth2/apiKey/soap-token · 3 schemes
- kind: domain-security
  name: Nmbrs Domain Security
  slug: nmbrs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nmbrs
tags:
- Human Resources
- HRIS
- Payroll
- Employee Management
- Absence Management
- Netherlands
- Sweden
- SOAP
- REST
website: https://www.nmbrs.com/nl/
---
