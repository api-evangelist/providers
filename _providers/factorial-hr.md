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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Factorial Agentic Access
  operation_count: 35
  slug: factorial-hr-agentic-access
  summary_line: 35 operations · 20 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Subscribe to lifecycle events fired by Factorial (employee created, employee terminated, attendance clock-in/out, ATS application created/updated, time-off leave created/approved, document created, et
  name: Factorial Webhooks API
  slug: factorial-webhooks-api
- description: Applicant Tracking surface — Candidates, Applications, Application Phases, Job Postings, Feedback, Evaluation Forms, Answers. Read, create, update, and delete candidates and applications, plus phase p
  name: Factorial ATS API
  slug: factorial-ats-api
- description: 'Manage attendance shifts, breaks, overtime requests, timesheet edits, and attendance reviews. v2026-04-01 introduces an api_source field on shift DTOs so integrations can identify themselves on clock '
  name: Factorial Attendance API
  slug: factorial-attendance-api
- description: 'Time-off leaves, leave types, and time-off allowances with enriched statistics. Trigger webhooks on leave creation, update, and approval. Combine with the Approvals API to programmatically approve or '
  name: Factorial Time Off API
  slug: factorial-time-off-api
- description: Manage contract versions and compensation records. v2026-04-01 is a breaking-change release that removes legacy job catalog fields (job_title, professional_category_id, professional_category_descripti
  name: Factorial Contracts and Compensations API
  slug: factorial-contracts-compensations-api
- description: Payroll supplements, payroll identifiers, family situations, and bookkeeper resources. Backs Factorial's integrations with country- specific payroll engines.
  name: Factorial Payroll API
  slug: factorial-payroll-api
- description: Bank accounts, transactions, ledger accounts, journal entries, tax rates and tax types, cost centers, cost center memberships, and budgets. Cost center memberships are bulk-updatable so percentage spl
  name: Factorial Finance and Banking API
  slug: factorial-finance-banking-api
- description: Submit, approve, and reconcile employee expenses, mileage claims, and per-diem requests.
  name: Factorial Expenses API
  slug: factorial-expenses-api
- description: Manage company- and employee-scoped documents and folders. Create, update, retrieve, and delete documents, request legal e-signatures, and fire document_created webhook events. Admin-only for document
  name: Factorial Documents API
  slug: factorial-documents-api
- description: Performance reviews, review processes, evaluations, and performance agreements. Configurable review cycles backed by the Job Catalog Tree introduced in v2026-01-01.
  name: Factorial Performance API
  slug: factorial-performance-api
- description: Manage training programs and training classes, expanded in v2026-04-01 with new class-level capabilities.
  name: Factorial Trainings API
  slug: factorial-trainings-api
- description: Job levels, roles, functions, and the hierarchical Job Catalog Tree introduced in v2026-01-01. Replaces the legacy free-text job_title on contracts via job_catalog_tree_node_uuid.
  name: Factorial Job Catalog API
  slug: factorial-job-catalog-api
- description: Projects, subprojects, tasks, project workers, planned and flexible time records, and budget strategies (full CRUD added in v2026-04-01).
  name: Factorial Project Management API
  slug: factorial-project-management-api
- description: IT asset and IT model endpoints (added in v2026-01-01) backing the SaaS, Inventory, MDM, and Cybersecurity modules.
  name: Factorial IT Management API
  slug: factorial-it-management-api
- description: Purchase orders, purchase requests, and purchase types. Added in v2026-01-01.
  name: Factorial Procurement API
  slug: factorial-procurement-api
- description: Programmatically approve or reject pending steps of a materialized approval flow, either by id or by resource_id+resource_type. Added in v2026-04-01.
  name: Factorial Approvals API
  slug: factorial-approvals-api
- description: Company locations, work areas, and company holidays.
  name: Factorial Locations and Holidays API
  slug: factorial-locations-holidays-api
- description: Groups, posts, and comments backing the Communities V2 feature. Requires Communities V2 to be enabled on the company.
  name: Factorial Posts and Communities API
  slug: factorial-posts-communities-api
- description: Integrations Framework and Marketplace endpoints used by partner integrations to register, surface, and operate within the Factorial app.
  name: Factorial Marketplace and Integrations API
  slug: factorial-marketplace-integrations-api
- description: 'Two authentication methods. OAuth2 (authorization code flow at /oauth/authorize and /oauth/token) is used to act on behalf of a user; Credentials/API Keys (x-api-key header) are used to act on behalf '
  name: Factorial Keys and OAuth API
  slug: factorial-keys-oauth-api
- baseURL: https://api.factorialhr.com/api
  baseurl_source: spec
  description: The Core::Employees::V2 API from Factorial — 2 operation(s) for core::employees::v2.
  name: Factorial Core::Employees::V2 API
  phrasing_intents:
  - id: listEmployees
    intent: List employees in the company
    question: How do I get the full list of employees in my company?
  - id: createEmployee
    intent: Add a new employee
    question: How do I add a new employee to the company?
  - id: getEmployee
    intent: Get an employee's profile
    question: How do I look up one employee's profile?
  - id: updateEmployee
    intent: Update an employee's profile
    question: How do I change an employee's role or manager?
  phrasing_ops: 4
  slug: factorial-hr-core-employees-v2-api
- baseURL: https://api.factorialhr.com/api
  baseurl_source: spec
  description: The Core::Me API from Factorial — 1 operation(s) for core::me.
  name: Factorial Core::Me API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get information about the current user
    question: Who is the user behind my current API token?
  phrasing_ops: 1
  slug: factorial-hr-core-me-api
- description: Versioned REST API for managing employees, contracts, leaves, attendance shifts, time off, documents, and other HR resources in Factorial. Supports API key (Bearer token) and OAuth 2.0 authentication,
  name: Factorial Developer API
  slug: developer-api
- baseURL: https://api.factorialhr.com
  baseurl_source: declared
  description: The Resources API from Factorial — 16 operation(s) for resources.
  name: Factorial Resources API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees on my team?
  - id: createEmployee
    intent: Add an employee
    question: How do I add a new hire to Factorial?
  - id: getEmployee
    intent: Get an employee
    question: What are the details of a specific employee?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an employee's job title or manager?
  - id: inviteEmployee
    intent: Invite an employee to Factorial
    question: How do I invite a new employee to join Factorial?
  - id: terminateEmployee
    intent: Terminate an employee
    question: How do I end an employee's contract?
  - id: listContractVersions
    intent: List contract versions
    question: What contract versions exist for an employee?
  - id: createContractVersion
    intent: Create a contract version
    question: How do I add a new contract version for an employee?
  phrasing_ops: 30
  slug: factorial-hr-resources-api
artifact_total: 69
asyncapis:
- description: ''
  name: Factorial Hr Webhooks
  slug: factorial-hr-webhooks
collections:
- collection_type: open
  name: Factorial Core::Employees::V2 API
  slug: open-factorial-hr-core-employees-v2-api
- collection_type: open
  name: Factorial Core::Employees::V2 Core::Me API
  slug: open-factorial-hr-core-me-api
- collection_type: open
  name: Factorial API
  slug: open-factorial
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factorial.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factorial.com/privacy
- group: commercial
  href: https://artifacts.apis.io/factorial-hr/plans/factorial-hr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factorial-hr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/rules/factorial-rules.yml
  title: ''
  type: Spectral
  url: rules/factorial-rules.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/rules/factorial-hr-rules.yml
  title: ''
  type: Spectral
  url: rules/factorial-hr-rules.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/rules/factorial-hr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/factorial-hr-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/factorial-hr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/asyncapi/factorial-hr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/factorial-hr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/data-model/factorial-hr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factorial-hr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/factorial-hr/changelog/factorial-hr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/factorial-hr-changelog.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/conventions/factorial-hr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/factorial-hr-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.factorial.co/
- group: operate
  title: ''
  type: Deprecation
  url: https://apidoc.factorialhr.com/docs/api-versioning.md
- group: design
  href: https://artifacts.apis.io/factorial-hr/lifecycle/factorial-hr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/factorial-hr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/errors/factorial-hr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factorial-hr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/conformance/factorial-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factorial-hr-conformance.yml
- group: other
  href: https://artifacts.apis.io/factorial-hr/overlays/factorial-hr-core-employees-v2-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/factorial-hr-core-employees-v2-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/factorial-hr/llms/factorial-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factorial-hr-llms.txt
- group: agent
  href: https://artifacts.apis.io/factorial-hr/mcp/factorial-hr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/factorial-hr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/factorial-hr/well-known/factorial-hr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factorial-hr-well-known.yml
- group: other
  href: https://artifacts.apis.io/factorial-hr/hosts/factorial-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factorial-hr-hosts.yml
- group: build
  href: https://artifacts.apis.io/factorial-hr/integrations/factorial-hr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/factorial-hr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/factorial-hr/vendors/factorial-hr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factorial-hr-vendors.yml
- group: build
  href: https://artifacts.apis.io/factorial-hr/packages/factorial-hr-packages.yml
  title: ''
  type: Packages
  url: packages/factorial-hr-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://factorial.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://factorial.com/press
- group: other
  href: https://artifacts.apis.io/factorial-hr/capabilities/factorial-hr-capability-edges.yml
  title: Factorial Business Capability Map
  type: CapabilityMap
  url: capabilities/factorial-hr-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.factorialhr.com/
- group: agent
  href: https://artifacts.apis.io/factorial-hr/agentic-access/factorial-hr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factorial-hr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/factorial-hr/security/factorial-hr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/factorial-hr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/factorial-hr/security/factorial-hr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/factorial-hr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/factorial-hr/security/factorial-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factorial-hr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/factorial-hr/authentication/factorial-hr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factorial-hr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/factorial-hr/scopes/factorial-hr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/factorial-hr-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://factorialhr.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.factorialhr.com/
- group: docs
  title: API Reference
  type: Documentation
  url: https://apidoc.factorialhr.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://apidoc.factorialhr.com/docs/getting-started
- group: docs
  title: First Steps
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/first-steps
- group: docs
  title: Authentication
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/authentication
- group: docs
  title: OAuth 2
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/oauth-2
- group: docs
  title: OAuth Scopes
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/oauth-scopes
- group: docs
  title: API Keys
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/api-keys
- group: docs
  title: API Versioning
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/api-versioning
- group: docs
  title: Production and Demo Environments
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/production-and-demo
- group: docs
  title: Pagination
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/pagination
- group: docs
  title: FAQs
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/faqs
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidoc.factorialhr.com/changelog
- group: design
  title: ''
  type: Webhooks
  url: https://apidoc.factorialhr.com/docs/manage-webhooks
- group: docs
  title: Webhooks Policies
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/webhooks-policies
- group: docs
  title: Integrations Framework
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/integrations-framework
- group: docs
  title: Payroll Integrations
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/payroll-integrations
- group: docs
  title: Finance Integrations
  type: Documentation
  url: https://apidoc.factorialhr.com/docs/finance-integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://factorialhr.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://factorialhr.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.factorialhr.com/users/sign_in
- group: operate
  title: ''
  type: StatusPage
  url: https://factorial.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://factorialhr.com/blog
- group: other
  title: ''
  type: Customers
  url: https://factorialhr.com/customers
- group: operate
  title: ''
  type: Support
  url: https://apidoc.factorialhr.com/docs/contact-page
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/factorialco
- group: build
  title: OpenAPI Schema Repository
  type: SDKs
  url: https://github.com/factorialco/oas
- group: build
  title: Ruby SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-ruby
- group: build
  title: Python SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-python
- group: build
  title: Java SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-java
- group: build
  title: PHP SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-php
- group: build
  title: TypeScript Axios SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-typescript-axios
- group: build
  title: Node.js Server SDK (generated)
  type: SDKs
  url: https://github.com/factorialco/oas/tree/main/sdk-nodejs-server
- group: build
  title: f0 Design System
  type: Tools
  url: https://github.com/factorialco/f0
- group: commercial
  href: https://artifacts.apis.io/factorial-hr/plans/factorial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factorial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/factorial-hr/rate-limits/factorial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factorial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/factorial-hr/finops/factorial-finops.yml
  title: ''
  type: FinOps
  url: finops/factorial-finops.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/rules/factorial-rules.yml
  title: ''
  type: SpectralRules
  url: rules/factorial-rules.yml
- group: design
  href: https://artifacts.apis.io/factorial-hr/vocabulary/factorial-hr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/factorial-hr-vocabulary.yml
coverage:
  checked: '2026-12-08'
  detail: API documentation at apidoc.factorialhr.com returns HTTP 429 for spec endpoints, preventing retrieval of a machine‑readable contract.
  evidence:
  - status: 200
    url: https://apidoc.factorialhr.com/docs/api-versioning
  - status: 429
    url: https://apidoc.factorialhr.com/docs/authentication
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Factorial is an all-in-one HR, payroll, time, talent, finance, and IT management platform headquartered in Barcelona, Spain, used by 16,000+ companies worldwide. The Factorial public API is a date-versioned REST API (current major 2026-04-01 "Legendre") covering employees, contracts, attendance, time off, payroll, ATS, performance, trainings, projects, finance, banking, procurement, IT assets, documents, webhooks, and an Approvals workflow surface. Authentication uses OAuth2 (on behalf of a user) or an x-api-key header (on behalf of the company), with 30+ scopes for granular partner access. Factorial publishes the OpenAPI schema and generated SDKs (Ruby, Python, Java, PHP, TypeScript, Node.js) at github.com/factorialco/oas and exposes an llms.txt index for AI agents.
examples:
- key_count: 2
  name: Factorial Create Employee Example
  slug: factorial-create-employee-example
- key_count: 8
  name: Factorial Get Current User Example
  slug: factorial-get-current-user-example
features:
- All-in-one HR, payroll, time, finance, talent, and IT modules
- Public REST API with dated, major-versioned releases (current 2026-04-01 "Legendre")
- Two auth schemes - OAuth2 authorization code on behalf of a user and x-api-key on behalf of the company
- 30+ OAuth scopes for fine-grained partner access
- Production and Demo environments (api.factorialhr.com vs api.demo.factorialhr.com)
- 681+ documented endpoints across 30+ resource domains
- Webhook subscriptions with documented event catalogue and retry policy
- Approvals API for programmatic approve/reject of pending workflows
- Job Catalog Tree replacing free-text job titles on contracts
- Bulk endpoints (e.g. cost-center memberships) to reduce roundtrips
- Integrations Framework, Payroll and Finance Integrations partner programs
- Marketplace surface for distributing partner integrations inside the Factorial app
- Officially generated SDKs for Ruby, Python, Java, PHP, TypeScript (axios), and Node.js server
- llms.txt endpoint for AI agents at https://apidoc.factorialhr.com/llms.txt
- 16,000+ companies on platform; HQ in Barcelona, Spain
finops:
- has_sources: true
  method: derived
  name: Factorial Finops
  primary_unit: user
  service_category: ''
  slug: factorial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/factorial-hr.png
json_schemas:
- name: Factorial Employee
  property_count: 22
  slug: factorial-employee
- name: Employee
  property_count: 9
  slug: factorial-hr-employee
- name: Leave
  property_count: 7
  slug: factorial-hr-leave
- name: Meta
  property_count: 3
  slug: factorial-hr-meta
- name: Shift
  property_count: 6
  slug: factorial-hr-shift
- name: Factorial Webhook Subscription
  property_count: 6
  slug: factorial-webhook-subscription
jsonld:
- class_count: 26
  name: Factorial Hr Context
  property_count: 0
  slug: factorial-hr-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.factorialhr.com over HTTP.
  name: Factorial MCP Server
  slug: factorial-hr
modified: '2026-05-25'
name: Factorial
nav: Providers
network: true
overview: 'Factorial publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Core::Employees::V2 API, Core::Me API, Resources API, and 21 more. Tagged areas include Human Resources, Payroll, Time Off, Time Tracking, and Applicant Tracking.


  The Factorial catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Factorial''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, signup flow, and 67 more developer resources.'
plans:
- name: Factorial Plans Pricing
  plan_count: 1
  slug: factorial-hr-plans-pricing
- name: Factorial Price Estimates
  plan_count: 0
  slug: factorial-hr-price-estimates
- name: Factorial Plans Pricing
  plan_count: 2
  slug: factorial-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Factorial Rate Limits
  slug: factorial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Factorial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: factorial-hr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Factorial API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: factorial-hr-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Factorial — factorial rules
  rule_count: 4
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 2
  slug: factorial-rules
scopes:
- name: Factorial Scopes
  scope_count: 2
  slug: factorial-hr-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 18.8
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.83
  coverage:
    artifact_dirs: 42
    catalog_earned: 69.0
    catalog_earned_first_party: 8.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 76.3
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/factorial-hr/factorial-hr-2026-06-20T181038.png
security:
- kind: authentication
  name: Factorial Authentication
  slug: factorial-hr-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Factorial Domain Security
  slug: factorial-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Factorial Vulnerability Disclosure
  slug: factorial-hr-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Factorial Trust Center
  slug: factorial-hr-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: factorial-hr-create-and-invite-employee
  slug: factorial-hr-create-and-invite-employee
  url: https://artifacts.apis.io/factorial-hr/skills/factorial-hr-create-and-invite-employee.md
- name: factorial-hr-list-employees
  slug: factorial-hr-list-employees
  url: https://artifacts.apis.io/factorial-hr/skills/factorial-hr-list-employees.md
slug: factorial-hr
tags:
- Human Resources
- Payroll
- Time Off
- Time Tracking
- Applicant Tracking
- Performance
- Finance
- Expenses
- Spain
- Barcelona
- All-in-One
website: https://www.factorialhr.com/
---
