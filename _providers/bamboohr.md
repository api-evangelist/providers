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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
- acting_count: 5
  human_in_the_loop: 0
  name: BambooHR Agentic Access
  operation_count: 14
  slug: bamboohr-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- description: RESTful HTTPS API for accessing and manipulating employee data, directories, time-off, reports, and other BambooHR HRIS resources. Supports OAuth 2.0 for multi-customer apps and API key (HTTP Basic) f
  name: BambooHR REST API
  slug: rest-api
- description: Event-driven webhook surface for BambooHR. Webhooks fire when monitored fields change on Employee records (and when employee records are created or deleted). Subscribers register an HTTPS URL per moni
  name: BambooHR Webhooks
  slug: webhooks
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Employee directory
  name: BambooHR Directory API
  phrasing_intents:
  - id: getEmployeeDirectory
    intent: Get the employee directory
    question: How do I get a list of all employees in my company?
  phrasing_ops: 1
  slug: bamboohr-directory-api
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Employee records
  name: BambooHR Employees API
  phrasing_intents:
  - id: getEmployee
    intent: Get an employee's profile
    question: How do I look up an employee's personal and job details by ID?
  - id: updateEmployee
    intent: Update an employee's profile
    question: How do I change an employee's address or phone number?
  - id: addEmployee
    intent: Add a new employee
    question: How do I add a new hire to BambooHR?
  - id: getEmployeeTable
    intent: Get rows of a tabular field for an employee
    question: How do I read the job history or pay history of one employee?
  - id: addEmployeeTableRow
    intent: Add a row to a tabular field
    question: How do I add a new job title or pay change to an employee?
  phrasing_ops: 5
  slug: bamboohr-employees-api
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Employee files
  name: BambooHR Files API
  phrasing_intents:
  - id: listEmployeeFiles
    intent: List files attached to an employee
    question: What documents are on file for an employee?
  - id: getEmployeeFile
    intent: Get one employee file
    question: How do I download a single document from an employee's file?
  phrasing_ops: 2
  slug: bamboohr-files-api
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Field metadata
  name: BambooHR Meta API
  phrasing_intents:
  - id: listFields
    intent: List all field names available in BambooHR
    question: Which field names can I use when pulling employee data?
  - id: listTables
    intent: List the tabular data tables in BambooHR
    question: What tables can I pull tabular data from, like employees or time-off?
  phrasing_ops: 2
  slug: bamboohr-meta-api
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Custom and standard reports
  name: BambooHR Reports API
  phrasing_intents:
  - id: runReport
    intent: Run a saved report
    question: How do I export a saved report as CSV?
  - id: runCustomReport
    intent: Run a custom report
    question: Can I build a report on the fly with my own fields and filters?
  phrasing_ops: 2
  slug: bamboohr-reports-api
- baseURL: https://api.bamboohr.com/api/gateway.php
  baseurl_source: declared
  description: Time-off requests and balances
  name: BambooHR Time Off API
  phrasing_intents:
  - id: listTimeOffRequests
    intent: List time off requests
    question: Which employees have taken time off this month?
  - id: addTimeOffRequest
    intent: Request time off for an employee
    question: How do I request vacation for an employee?
  phrasing_ops: 2
  slug: bamboohr-time-off-api
artifact_total: 23
collections:
- collection_type: open
  name: BambooHR Webhooks
  slug: open-bamboohr-asyncapi
- collection_type: open
  name: BambooHR REST Directory API
  slug: open-bamboohr-directory-api
- collection_type: open
  name: BambooHR REST Directory Employees API
  slug: open-bamboohr-employees-api
- collection_type: open
  name: BambooHR REST Directory Files API
  slug: open-bamboohr-files-api
- collection_type: open
  name: BambooHR REST Directory Meta API
  slug: open-bamboohr-meta-api
- collection_type: open
  name: BambooHR REST Directory Reports API
  slug: open-bamboohr-reports-api
- collection_type: open
  name: BambooHR REST Directory Time Off API
  slug: open-bamboohr-time-off-api
- collection_type: open
  name: BambooHR REST API
  slug: open-bamboohr
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bamboohr.com/blog/
- group: other
  href: https://artifacts.apis.io/bamboohr/capabilities/bamboohr-capability-edges.yml
  title: BambooHR Business Capability Map
  type: CapabilityMap
  url: capabilities/bamboohr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bamboohr/agentic-access/bamboohr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bamboohr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bamboohr/security/bamboohr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bamboohr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bamboohr/security/bamboohr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bamboohr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bamboohr/security/bamboohr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bamboohr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bamboohr/authentication/bamboohr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bamboohr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bamboohr/scopes/bamboohr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bamboohr-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BambooHR
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bamboohr
- group: company
  title: ''
  type: Website
  url: https://www.bamboohr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.bamboohr.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bamboohr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.bamboohr.com/reference
- group: start
  title: ''
  type: Signup
  url: https://www.bamboohr.com/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bamboohr.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.bamboohr.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.bamboohr.com/llms.txt
- group: other
  href: https://artifacts.apis.io/bamboohr/compliance/bamboohr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bamboohr-compliance.yml
created: '2026-05-11'
description: BambooHR is a cloud-based human resources software platform for small and medium-sized businesses, providing core HR, applicant tracking, onboarding, time tracking, payroll, performance management, and employee self-service. The BambooHR REST API allows developers to read and update employee data, generate reports, manage time-off, and integrate with the HRIS using either OAuth 2.0 or per-customer API keys over HTTPS Basic Auth.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bamboohr.png
layout: provider
modified: '2026-10-06'
name: BambooHR
nav: Providers
network: true
overview: 'BambooHR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Webhooks, Directory API, Employees API, and 5 more. Tagged areas include Human Resources, HRIS, Payroll, Time Tracking, and Applicant Tracking.


  The BambooHR catalog on APIs.io includes 1 Spectral governance ruleset.


  BambooHR''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, pricing, support, and 12 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: BambooHR API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: bamboohr-rules
scopes:
- name: BambooHR Scopes
  scope_count: 1
  slug: bamboohr-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 41.1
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
    base: 39.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 51.8
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/bamboohr/bamboohr-2026-06-20T172934.png
security:
- kind: authentication
  name: BambooHR Authentication
  slug: bamboohr-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: BambooHR Domain Security
  slug: bamboohr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BambooHR Vulnerability Disclosure
  slug: bamboohr-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BambooHR Trust Center
  slug: bamboohr-trust-center
  summary_line: SOC 2, PCI DSS
slug: bamboohr
tags:
- Human Resources
- HRIS
- Payroll
- Time Tracking
- Applicant Tracking
- Performance Management
website: https://www.bamboohr.com/
---
