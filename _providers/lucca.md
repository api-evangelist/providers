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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Lucca Agentic Access
  operation_count: 78
  slug: lucca-agentic-access
  summary_line: 78 operations · 34 acting
api_count: 2
apis:
- baseURL: https://{host}
  baseurl_source: declared
  description: Employee-Attributes.
  name: Lucca Employee Attributes API
  phrasing_intents:
  - id: get-employee-attribute-definitions
    intent: List employee attribute definitions
    question: What custom employee attribute definitions exist in Lucca?
  - id: post-employee-attribute-definition
    intent: Create an employee attribute definition
    question: How do I add a new custom employee attribute like T-shirt size?
  - id: get-employee-attribute-definition
    intent: Get an employee attribute definition
    question: What schema does a particular employee attribute definition use?
  - id: put-employee-attribute-definition
    intent: Replace an employee attribute definition
    question: How do I rename an existing employee attribute definition?
  - id: patch-employee-attribute-definition
    intent: Update an employee attribute definition
    question: Can I change the multiple value handling on an existing employee attribute definition?
  - id: delete-employee-attribute-definition
    intent: Archive an employee attribute definition
    question: How do I archive a custom employee attribute definition?
  - id: get-employee-attributes
    intent: List employee attribute values
    question: What values are stored for a given employee attribute?
  - id: post-employee-attribute
    intent: Create an employee attribute value
    question: How do I record an employee's T-shirt size as an attribute value?
  phrasing_ops: 11
  slug: lucca-employee-attributes-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Job qualifications & professions.
  name: Lucca Employee Job Qualifications API
  phrasing_intents:
  - id: get-professions
    intent: List job professions
    question: What job professions are available for employees?
  - id: get-profession
    intent: Get a job profession
    question: What are the details of one job profession?
  - id: get-job-qualifications
    intent: List job qualifications
    question: Which job qualifications exist for a given profession?
  - id: get-job-qualification
    intent: Get a job qualification
    question: What does one job qualification include?
  phrasing_ops: 4
  slug: lucca-employee-job-qualifications-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Employee occupations categories.
  name: Lucca Employee Occupation Categories API
  phrasing_intents:
  - id: get-occupation-categories
    intent: List occupation categories
    question: What occupation categories exist for job titles?
  - id: get-occupation-category
    intent: Get an occupation category
    question: How do I look up one occupation category by ID?
  phrasing_ops: 2
  slug: lucca-employee-occupation-categories-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Employees.
  name: Lucca Employees API
  phrasing_intents:
  - id: get-employees
    intent: List employees
    question: How do I find employees by name or email?
  - id: post-employees
    intent: Create an employee with first employment and job-position
    question: How do I create a new employee and assign them a first employment?
  - id: get-employee
    intent: Retrieve an employee
    question: How do I look up one employee by ID?
  - id: patch-employee
    intent: Update an employee's details
    question: How do I change an employee's email or phone number?
  - id: get-portrait
    intent: Download an employee portrait
    question: How do I download an employee's photo as an image file?
  - id: get-employee-personal-records
    intent: List employee personal records
    question: How do I list personal records for employees of a certain gender?
  - id: get-employee-personal-record
    intent: Retrieve an employee personal record
    question: How do I fetch one employee personal record?
  phrasing_ops: 7
  slug: lucca-employees-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Employments & job-positions.
  name: Lucca Employments API
  phrasing_intents:
  - id: get-employments
    intent: List employment contracts
    question: Which employment contracts exist for a given employee?
  - id: post-employments
    intent: Create an employment contract
    question: How do I create an employment contract for an employee?
  - id: get-employment
    intent: Retrieve an employment contract
    question: What are the details of one employment contract?
  - id: patch-employment
    intent: Update an employment contract
    question: How do I change the end date of an existing employment?
  - id: delete-employment
    intent: Delete an employment contract
    question: Can I delete an employment contract?
  - id: get-employment-templates
    intent: List employment templates
    question: What employment templates are available?
  - id: get-employment-template
    intent: Retrieve an employment template by ID
    question: How do I look up the details of a single employment template?
  - id: get-job-positions
    intent: List job-positions
    question: Which job-positions exist for an employee?
  phrasing_ops: 17
  slug: lucca-employments-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Major resources of the Lucca API are subject to events, which means every time their state changes (creation, update, deletion), an event is fired. These events are stored for a limited time (c.f. doc
  name: Lucca Events API
  phrasing_intents:
  - id: get-events
    intent: List events
    question: Which events have failed to deliver?
  - id: get-event
    intent: Retrieve an event
    question: How do I fetch one event by its ID?
  phrasing_ops: 2
  slug: lucca-events-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Files.
  name: Lucca Files API
  phrasing_intents:
  - id: post-files
    intent: Upload a file to reference as an attachment
    question: How do I upload a file so I can attach it to a portrait or other resource?
  - id: get-file
    intent: Download a file by its token
    question: How do I download a file using the token I was given?
  - id: post-upload
    intent: Upload a file to the files API
    question: How do I upload a file to the files API with an application token?
  phrasing_ops: 3
  slug: lucca-files-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Organization.
  name: Lucca Organization API
  phrasing_intents:
  - id: get-legal-entities
    intent: List legal entities
    question: Which legal entities exist in our organization?
  - id: get-legal-entity
    intent: Get a legal entity
    question: What are the details of one legal entity?
  - id: list-business-establishments
    intent: List business establishments
    question: What business establishments exist in our organization?
  - id: get-business-establishment
    intent: Get a business establishment
    question: What are the details of one business establishment?
  - id: get-departments
    intent: List departments
    question: Which departments exist in our organization?
  - id: post-departments
    intent: Create a department
    question: How do I create a new department in Lucca for a team?
  - id: get-department
    intent: Get a department
    question: What are the details of one department?
  - id: patch-department
    intent: Update a department
    question: How do I rename a department?
  phrasing_ops: 8
  slug: lucca-organization-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Taxonomies & taxonomy-labels.
  name: Lucca Taxonomies API
  phrasing_intents:
  - id: get-taxonomies
    intent: List taxonomies
    question: What taxonomies exist in Lucca?
  - id: post-taxonomy
    intent: Create a taxonomy
    question: How do I create a new taxonomy?
  - id: get-taxonomy
    intent: Retrieve a taxonomy
    question: How do I look up one taxonomy by its ID?
  - id: put-taxonomy
    intent: Replace a taxonomy
    question: How do I overwrite a taxonomy's name and sort order?
  - id: patch-taxonomy
    intent: Update a taxonomy
    question: How do I rename a taxonomy?
  - id: delete-taxonomy
    intent: Delete a taxonomy and its labels
    question: How do I delete a taxonomy and all its labels?
  - id: get-taxonomy-labels
    intent: List taxonomy labels
    question: What labels exist in a taxonomy?
  - id: post-taxonomy-label
    intent: Create a taxonomy label
    question: How do I add a new label to a taxonomy?
  phrasing_ops: 12
  slug: lucca-taxonomies-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Webhooks.
  name: Lucca Webhooks API
  phrasing_intents:
  - id: get-webhook-endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: post-webhook-endpoints
    intent: Create a webhook endpoint
    question: How do I register a new webhook endpoint in Lucca?
  - id: get-webhook-endpoint
    intent: Retrieve a webhook endpoint
    question: What URL and topics does one of my webhook endpoints use?
  - id: patch-webhook-endpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: delete-webhook-endpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: get-webhook-deliveries
    intent: List event deliveries to a webhook
    question: What events has Lucca delivered to my webhook endpoint?
  - id: post-webhook-deliveries
    intent: Send a test delivery to a webhook endpoint
    question: How do I test that my webhook endpoint receives events?
  - id: get-webhook-delivery
    intent: Retrieve a webhook delivery
    question: What did a specific webhook delivery contain?
  phrasing_ops: 10
  slug: lucca-webhooks-api
- baseURL: https://{host}
  baseurl_source: declared
  description: working-time-arrangements
  name: Lucca Working Time Arrangements API
  phrasing_intents:
  - id: get-working-time-arrangements
    intent: List working-time arrangements
    question: What working-time arrangements are set up for employees?
  - id: get-working-time-arrangement
    intent: Get a working-time arrangement
    question: How do I look up one employee's working-time arrangement?
  phrasing_ops: 2
  slug: lucca-working-time-arrangements-api
artifact_total: 51
common:
- group: other
  href: https://artifacts.apis.io/lucca/capabilities/lucca-capability-edges.yml
  title: Lucca Business Capability Map
  type: CapabilityMap
  url: capabilities/lucca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lucca/agentic-access/lucca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lucca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lucca/rules/lucca-rules.yml
  title: ''
  type: Spectral
  url: rules/lucca-rules.yml
- group: design
  href: https://artifacts.apis.io/lucca/json-ld/lucca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lucca-context.jsonld
- group: design
  href: https://artifacts.apis.io/lucca/vocabulary/lucca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lucca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lucca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lucca/data-model/lucca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucca-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lucca/changelog/lucca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lucca-changelog.yml
- group: design
  href: https://artifacts.apis.io/lucca/conventions/lucca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucca-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lucca/authentication/lucca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucca-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lucca/lifecycle/lucca-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lucca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lucca/lifecycle/lucca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lucca/errors/lucca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lucca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lucca/conformance/lucca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lucca/llms/lucca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucca-llms.txt
- group: other
  href: https://artifacts.apis.io/lucca/a2a/lucca-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lucca-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lucca/well-known/lucca-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lucca-status-security.txt
- group: agent
  href: https://artifacts.apis.io/lucca/well-known/lucca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucca-well-known.yml
- group: other
  href: https://artifacts.apis.io/lucca/hosts/lucca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucca-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucca/vendors/lucca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucca-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lucca.fr/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.lucca.fr/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.lucca.fr/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.luccasoftware.com/documentation/get-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lucca.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.luccasoftware.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://developers.luccasoftware.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/lucca/scopes/lucca-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lucca-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lucca/security/lucca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lucca.fr
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.lucca.fr/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.lucca.fr/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://status.lucca.fr/mcp
  - status: 200
    url: https://www.lucca.fr
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Lucca provides cloud‑based human resources (HR) and administrative software solutions, offering modules for payroll, talent management, time tracking, expense management, and employee benefits. Their platform integrates with over 300 third‑party tools, supports AI‑driven HR insights, and serves enterprises across Europe and beyond. Lucca’s mission is to simplify HR processes, improve compliance, and enhance employee experience through a unified, user‑friendly SaaS suite.
image: https://www.datocms-assets.com/159754/1752164039-og-default.png
json_schemas:
- name: department
  property_count: 8
  slug: lucca-department-update
- name: employee-attribute-definition
  property_count: 7
  slug: lucca-employee-attribute-definition-create
- name: employee.create
  property_count: 8
  slug: lucca-employee-create
- name: employment
  property_count: 8
  slug: lucca-employment-create
- name: event.read
  property_count: 12
  slug: lucca-event-read
- name: events.read
  property_count: 6
  slug: lucca-events-read
- name: File
  property_count: 8
  slug: lucca-file
- name: job-position
  property_count: 13
  slug: lucca-job-position-create
- name: job-position
  property_count: 12
  slug: lucca-job-position-update
- name: job-qualification.read
  property_count: 11
  slug: lucca-job-qualification-read
- name: job-qualifications.read
  property_count: 6
  slug: lucca-job-qualifications-read
- name: occupation-categories.read
  property_count: 6
  slug: lucca-occupation-categories-read
- name: occupation-category.read
  property_count: 8
  slug: lucca-occupation-category-read
- name: profession.read
  property_count: 8
  slug: lucca-profession-read
- name: professions.read
  property_count: 6
  slug: lucca-professions-read
- name: taxonomy
  property_count: 3
  slug: lucca-taxonomy-create
- name: taxonomy-label
  property_count: 4
  slug: lucca-taxonomy-label-create
- name: taxonomy-label.read
  property_count: 14
  slug: lucca-taxonomy-label-read
- name: taxonomy-label
  property_count: 4
  slug: lucca-taxonomy-label-update
- name: taxonomy-labels.read
  property_count: 6
  slug: lucca-taxonomy-labels-read
- name: taxonomy
  property_count: 3
  slug: lucca-taxonomy-update
- name: webhook-deliveries.read
  property_count: 6
  slug: lucca-webhook-deliveries-read
- name: webhook-delivery-attempt.read
  property_count: 11
  slug: lucca-webhook-delivery-attempt-read
- name: webhook-delivery-attempts.read
  property_count: 6
  slug: lucca-webhook-delivery-attempts-read
- name: webhook-endpoint.create
  property_count: 6
  slug: lucca-webhook-endpoint-create
- name: webhook-endpoint
  property_count: 6
  slug: lucca-webhook-endpoint-update
- name: webhook-endpoints.read
  property_count: 6
  slug: lucca-webhook-endpoints-read
- name: working-time-arrangement.read
  property_count: 8
  slug: lucca-working-time-arrangement-read
- name: working-time-arrangements.read
  property_count: 6
  slug: lucca-working-time-arrangements-read
jsonld:
- class_count: 97
  name: Lucca Context
  property_count: 114
  slug: lucca-context
layout: provider
modified: '2026-10-14'
name: Lucca
nav: Providers
network: true
overview: 'Lucca publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Employee Attributes API, Employee Job Qualifications API, Employee Occupation Categories API, and 8 more. Tagged areas include Company, Human Resources, Software-as-a-Service, Payroll, and Talent Management.


  The Lucca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lucca''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 27 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Lucca API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: lucca-rules
scopes:
- name: Lucca Scopes
  scope_count: 36
  slug: lucca-scopes
  summary_line: 36 scopes · clientCredentials
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 18.8
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.19
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lucca/lucca-2026-11-03T135110.png
security:
- kind: authentication
  name: Lucca Authentication
  slug: lucca-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lucca Domain Security
  slug: lucca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: lucca-create-and-retrieve-employee
  slug: lucca-create-and-retrieve-employee
  url: https://artifacts.apis.io/lucca/skills/lucca-create-and-retrieve-employee.md
- name: lucca-create-and-retrieve-employment
  slug: lucca-create-and-retrieve-employment
  url: https://artifacts.apis.io/lucca/skills/lucca-create-and-retrieve-employment.md
- name: lucca-create-and-test-webhook
  slug: lucca-create-and-test-webhook
  url: https://artifacts.apis.io/lucca/skills/lucca-create-and-test-webhook.md
- name: lucca-create-update-department
  slug: lucca-create-update-department
  url: https://artifacts.apis.io/lucca/skills/lucca-create-update-department.md
- name: lucca-files-upload-and-retrieve
  slug: lucca-files-upload-and-retrieve
  url: https://artifacts.apis.io/lucca/skills/lucca-files-upload-and-retrieve.md
slug: lucca
tags:
- Company
- Human Resources
- Software-as-a-Service
- Payroll
- Talent Management
website: https://www.lucca.fr
---
