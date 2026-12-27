---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: HiBob Agentic Access
  operation_count: 28
  slug: bob-agentic-access
  summary_line: 28 operations · 15 acting
api_count: 8
apis:
- description: REST API for managing employee data, time off, tasks, documents, and lifecycle events in HiBob. Authentication uses HTTP Basic with an API service user ID and token (Base64-encoded).
  name: Bob Public API
  slug: public-api
- description: Webhooks for receiving real-time notifications of employee lifecycle and data change events from HiBob to drive downstream automation.
  name: Bob Webhooks
  slug: webhooks
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Attendance API from HiBob — 4 operation(s) for attendance.
  name: HiBob Attendance API
  phrasing_intents:
  - id: postAttendanceEntriesSearch
    intent: Search attendance entries
    question: How do I pull attendance entries for a date range?
  - id: postAttendanceEntries
    intent: Create attendance entries in bulk
    question: How do I bulk import attendance entries?
  - id: patchAttendanceEmployeesByEmployeeIdEntries
    intent: Record an employee's attendance
    question: How do I log an employee's hours worked for a day?
  - id: postAttendanceEntriesByEntryId
    intent: Delete an attendance entry
    question: How do I remove a mistaken attendance entry?
  phrasing_ops: 4
  slug: bob-attendance-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Documents API from HiBob — 3 operation(s) for documents.
  name: HiBob Documents API
  phrasing_intents:
  - id: postDocsPeopleByIdConfidential
    intent: Upload a file to an employee's confidential folder
    question: How do I upload a sensitive document to an employee's confidential folder?
  - id: deleteDocsPeopleByIdConfidentialByDocid
    intent: Delete a document from an employee's confidential folder
    question: How do I remove a document from an employee's confidential folder?
  - id: getDocsPeopleById
    intent: List an employee's documents
    question: What documents are on file for an employee?
  phrasing_ops: 3
  slug: bob-documents-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Employee Tables API from HiBob — 4 operation(s) for employee tables.
  name: HiBob Employee Tables API
  phrasing_intents:
  - id: getPeopleByIdEmployment
    intent: List a person's employment history
    question: What jobs has a given employee held over time?
  - id: getPeopleByIdSalaries
    intent: List a person's salary history
    question: What has a given employee been paid over time?
  - id: getPeopleByIdWork
    intent: List a person's work history
    question: What work history does a given employee have?
  - id: postPeopleByIdBankAccounts
    intent: Add a bank account for an employee
    question: How do I add a bank account for an employee?
  phrasing_ops: 4
  slug: bob-employee-tables-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Goals API from HiBob — 3 operation(s) for goals.
  name: HiBob Goals API
  phrasing_intents:
  - id: postGoalsGoalsSearch
    intent: Search goals
    question: How do I find goals by title or owner?
  - id: postGoalsGoals
    intent: Create a goal
    question: How do I create a new goal for an employee?
  - id: patchGoalsGoalsByGoalId
    intent: Update a goal
    question: How do I change the status of an existing goal?
  phrasing_ops: 3
  slug: bob-goals-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Hiring API from HiBob — 4 operation(s) for hiring.
  name: HiBob Hiring API
  phrasing_intents:
  - id: postHiringApplicationsSearch
    intent: Search hiring applications
    question: How do I find the applications submitted for a job opening?
  - id: postHiringCandidatesSearch
    intent: Search hiring candidates
    question: How do I find the candidates who applied to a job?
  - id: postHiringJobOpeningsSearch
    intent: Search job openings
    question: Which job openings are currently active?
  - id: postHiringJobAdsSearch
    intent: Find active career page job ads
    question: Which job ads are currently live on the career page?
  phrasing_ops: 4
  slug: bob-hiring-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Learning API from HiBob — 2 operation(s) for learning.
  name: HiBob Learning API
  phrasing_intents:
  - id: postLearningLmsIntegrations
    intent: Connect an LMS to learning
    question: How do I connect a learning management system to Bob?
  - id: postLearningLmsIntegrationsByProviderIdentifierTrainingContent
    intent: Add training content from an LMS
    question: How do I import training content from a learning platform?
  phrasing_ops: 2
  slug: bob-learning-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The People API from HiBob — 4 operation(s) for people.
  name: HiBob People API
  phrasing_intents:
  - id: postPeopleSearch
    intent: Search employees
    question: How do I find an employee by name or email?
  - id: postPeople
    intent: Create an employee
    question: How do I add a new employee to HiBob?
  - id: putPeopleByIdentifier
    intent: Update an employee
    question: How do I change an existing employee's email or name?
  - id: postPeopleByIdentifier
    intent: Read an employee
    question: How do I look up one employee's profile by identifier?
  - id: getProfiles
    intent: List active employee public profiles
    question: What public profile fields are available for all active employees?
  phrasing_ops: 5
  slug: bob-people-api
- baseURL: https://api.hibob.com/v1
  baseurl_source: declared
  description: The Projects API from HiBob — 3 operation(s) for projects.
  name: HiBob Projects API
  phrasing_intents:
  - id: postAttendanceProjectsSearch
    intent: Search attendance projects
    question: Which attendance projects exist in Bob?
  - id: postAttendanceProjects
    intent: Create attendance projects
    question: How do I create a new attendance project?
  - id: postAttendanceProjectTasks
    intent: Create attendance project tasks
    question: How do I create a task for an attendance project?
  phrasing_ops: 3
  slug: bob-projects-api
artifact_total: 27
asyncapis:
- description: ''
  name: Bob Webhooks
  slug: bob-webhooks
common:
- group: design
  href: https://artifacts.apis.io/bob/asyncapi/bob-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bob-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bob/mcp/bob-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bob-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bob/agentic-access/bob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bob-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bob/rules/bob-rules.yml
  title: ''
  type: Spectral
  url: rules/bob-rules.yml
- group: design
  href: https://artifacts.apis.io/bob/json-ld/bob-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bob-context.jsonld
- group: design
  href: https://artifacts.apis.io/bob/vocabulary/bob-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bob-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bob/data-model/bob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bob-data-model.yml
- group: design
  href: https://artifacts.apis.io/bob/conformance/bob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bob-conformance.yml
- group: other
  href: https://artifacts.apis.io/bob/overlays/bob-attendance-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bob-attendance-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bob/llms/bob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bob-llms.txt
- group: agent
  href: https://artifacts.apis.io/bob/well-known/bob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bob-well-known.yml
- group: other
  href: https://artifacts.apis.io/bob/hosts/bob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bob-hosts.yml
- group: build
  href: https://artifacts.apis.io/bob/integrations/bob-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bob-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bob/vendors/bob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bob-vendors.yml
- group: build
  href: https://artifacts.apis.io/bob/packages/bob-packages.yml
  title: ''
  type: SDKs
  url: packages/bob-packages.yml
- group: build
  href: https://artifacts.apis.io/bob/packages/bob-packages.yml
  title: ''
  type: Packages
  url: packages/bob-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.hibob.com/hc/en-us/
- group: auth
  title: ''
  type: Security
  url: https://www.hibob.com/privacy/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.hibob.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.hibob.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.hibob.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.hibob.com/marketplace/getting-started/llms.txt
- group: auth
  href: https://artifacts.apis.io/bob/authentication/bob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bob-authentication.yml
- group: other
  href: https://artifacts.apis.io/bob/capabilities/bob-capability-edges.yml
  title: HiBob Business Capability Map
  type: CapabilityMap
  url: capabilities/bob-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bob/security/bob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hibob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.hibob.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/speakeasy-sdks/hibob
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hibob
- group: company
  title: ''
  type: Blog
  url: https://www.hibob.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hibob.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hibob.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/HiBob_HR
- group: commercial
  href: https://artifacts.apis.io/bob/plans/bob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bob/rate-limits/bob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bob-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bob/finops/bob-finops.yml
  title: ''
  type: FinOps
  url: finops/bob-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hibob.com/privacy/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hibob.com/privacy/terms-and-conditions/
created: '2026-06-13'
description: HiBob provides an all‑in‑one human resources platform that helps companies manage employee data, onboarding, time‑off, attendance, payroll integration, goals, documents, workforce planning, and company culture. Its public REST API enables developers to integrate HR workflows, retrieve and update employee records, automate onboarding, manage time‑off requests, and receive webhook notifications for lifecycle events, supporting secure service‑user authentication.
finops:
- has_sources: false
  method: generated
  name: HiBob Finops
  primary_unit: ''
  service_category: ''
  slug: bob-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bob.png
json_schemas:
- name: AttendanceEntry
  property_count: 4
  slug: bob-attendance-entry
- name: Employee
  property_count: 5
  slug: bob-employee
- name: Goal
  property_count: 6
  slug: bob-goal
jsonld:
- class_count: 3
  name: Bob Context
  property_count: 14
  slug: bob-context
layout: provider
mcp_servers:
- description: Remote MCP server at apidocs.hibob.com.
  name: HiBob MCP Server
  slug: bob-mcp-yml
modified: '2026-06-13'
name: HiBob
nav: Providers
network: true
overview: 'HiBob publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Attendance API, Documents API, Employee Tables API, and 7 more. Tagged areas include Human Resources, HRIS, Employee Management, Time Off, and Attendance.


  The HiBob catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HiBob''s developer surface includes support, changelog, API reference, getting-started guide, authentication, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: HiBob Plans Pricing
  plan_count: 5
  slug: bob-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: HiBob Rate Limits
  slug: bob-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: HiBob API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: bob-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.53
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 50.6
    discoverability: 81.7
    operational_transparency: 54.8
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bob/bob-2026-06-20T173550.png
security:
- kind: authentication
  name: HiBob Authentication
  slug: bob-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HiBob Domain Security
  slug: bob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bob-create-and-read-employee
  slug: bob-create-and-read-employee
  url: https://artifacts.apis.io/bob/skills/bob-create-and-read-employee.md
- name: bob-get-employee-data
  slug: bob-get-employee-data
  url: https://artifacts.apis.io/bob/skills/bob-get-employee-data.md
- name: bob-manage-confidential-documents
  slug: bob-manage-confidential-documents
  url: https://artifacts.apis.io/bob/skills/bob-manage-confidential-documents.md
- name: bob-projects-workflow
  slug: bob-projects-workflow
  url: https://artifacts.apis.io/bob/skills/bob-projects-workflow.md
slug: bob
tags:
- Human Resources
- HRIS
- Employee Management
- Time Off
- Attendance
- Payroll
- Workforce Planning
- Onboarding
- Goals
- OKRs
website: https://www.hibob.com/
---
