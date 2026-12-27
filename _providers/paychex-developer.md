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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Paychex Agentic Access
  operation_count: 5
  slug: paychex-developer-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 4
apis:
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: Companies available to the registered application.
  name: Paychex Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List payroll-bearing companies
    question: Which companies does my app have access to for Workers and Time calls?
  - id: getCompany
    intent: Get a payroll company
    question: How do I look up one company's configuration by its ID?
  phrasing_ops: 2
  slug: paychex-developer-companies-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: Time entry, punch, and time-worked submissions.
  name: Paychex Time Entries API
  phrasing_intents:
  - id: createTimeEntries
    intent: Submit time entries for a company
    question: How do I send worked hours and earnings categories for employees into Paychex Payroll?
  phrasing_ops: 1
  slug: paychex-developer-time-entries-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: Employees and contractors for a Paychex Flex company.
  name: Paychex Workers API
  phrasing_intents:
  - id: listCompanyWorkers
    intent: List employees and contractors
    question: Who are the employees and contractors in my company?
  - id: getCompanyWorker
    intent: Get one employee or contractor
    question: What are the details of a specific worker?
  phrasing_ops: 2
  slug: paychex-developer-workers-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Authentication API from Paychex, for authentication.
  name: Paychex Authentication API
  slug: paychex-developer-authentication-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Company API from Paychex, for company.
  name: Paychex Company API
  slug: paychex-developer-company-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Management API from Paychex, for management.
  name: Paychex Management API
  slug: paychex-developer-management-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Payroll API from Paychex, for payroll.
  name: Paychex Payroll API
  slug: paychex-developer-payroll-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Webhooks API from Paychex, for webhooks.
  name: Paychex Webhooks API
  slug: paychex-developer-webhooks-api
- baseURL: https://api.paychex.com
  baseurl_source: declared
  description: The Worker API from Paychex, for worker.
  name: Paychex Worker API
  slug: paychex-developer-worker-api
artifact_total: 59
asyncapis:
- description: ''
  name: Paychex Developer Webhooks
  slug: paychex-developer-webhooks
collections:
- collection_type: open
  name: Paychex Payroll Companies API
  slug: open-paychex-developer-companies-api
- collection_type: open
  name: Paychex Payroll Companies Time Entries API
  slug: open-paychex-developer-time-entries-api
- collection_type: open
  name: Paychex Payroll Companies Workers API
  slug: open-paychex-developer-workers-api
- collection_type: open
  name: Paychex Payroll Companies API
  slug: open-paychex-payroll-companies
- collection_type: open
  name: Paychex Time API
  slug: open-paychex-time
- collection_type: open
  name: Paychex Workers API
  slug: open-paychex-workers
common:
- group: agent
  href: https://artifacts.apis.io/paychex-developer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/asyncapi/paychex-developer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paychex-developer-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/conventions/paychex-developer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paychex-developer-conventions.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/rules/paychex-developer-rules.yml
  title: ''
  type: Spectral
  url: rules/paychex-developer-rules.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/rules/paychex-developer-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paychex-developer-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/data-model/paychex-developer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paychex-developer-data-model.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/errors/paychex-developer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paychex-developer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/conformance/paychex-developer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paychex-developer-conformance.yml
- group: other
  href: https://artifacts.apis.io/paychex-developer/overlays/paychex-developer-companies-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paychex-developer-companies-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paychex-developer/llms/paychex-developer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paychex-developer-llms.txt
- group: agent
  href: https://artifacts.apis.io/paychex-developer/well-known/paychex-developer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paychex-developer-well-known.yml
- group: other
  href: https://artifacts.apis.io/paychex-developer/hosts/paychex-developer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paychex-developer-hosts.yml
- group: build
  href: https://artifacts.apis.io/paychex-developer/integrations/paychex-developer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paychex-developer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paychex-developer/vendors/paychex-developer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paychex-developer-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paychex.com/corporate/terms
- group: operate
  title: ''
  type: Support
  url: https://help.paychex.com/esc_itsupport
- group: auth
  title: ''
  type: Security
  url: https://www.paychex.com/corporate/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paychex.com/corporate/security/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paychex.com/partnerships/financial-advisors/plans
- group: start
  title: ''
  type: Login
  url: https://www.paychex.com/login
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paychex/overview
- group: other
  href: https://artifacts.apis.io/paychex-developer/capabilities/paychex-developer-capability-edges.yml
  title: Paychex Business Capability Map
  type: CapabilityMap
  url: capabilities/paychex-developer-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.paychex.com/
- group: agent
  href: https://artifacts.apis.io/paychex-developer/agentic-access/paychex-developer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paychex-developer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paychex-developer/security/paychex-developer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paychex-developer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paychex-developer/authentication/paychex-developer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paychex-developer-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.paychex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paychex.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.paychex.com/getting-started/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developer.paychex.com/getting-started/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paychex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paychex
- group: other
  title: ''
  type: X
  url: https://x.com/Paychex
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Paychex
- group: company
  title: ''
  type: Blog
  url: https://www.paychex.com/articles
- group: company
  title: ''
  type: Newsroom
  url: https://www.paychex.com/newsroom
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.paychex.com/
- group: operate
  title: ''
  type: SupportContact
  url: https://developer.paychex.com/support
- group: docs
  href: https://artifacts.apis.io/paychex-developer/openapi/_original/paychex-payroll-companies-openapi.yml
  title: Paychex Payroll Companies OpenAPI
  type: OpenAPI
  url: openapi/_original/paychex-payroll-companies-openapi.yml
- group: docs
  href: https://artifacts.apis.io/paychex-developer/openapi/_original/paychex-workers-openapi.yml
  title: Paychex Workers OpenAPI
  type: OpenAPI
  url: openapi/_original/paychex-workers-openapi.yml
- group: docs
  href: https://artifacts.apis.io/paychex-developer/openapi/_original/paychex-time-openapi.yml
  title: Paychex Time OpenAPI
  type: OpenAPI
  url: openapi/_original/paychex-time-openapi.yml
- group: docs
  href: https://artifacts.apis.io/paychex-developer/json-schema/paychex-companies-company-schema.json
  title: Paychex Company JSON Schema
  type: JSONSchema
  url: json-schema/paychex-companies-company-schema.json
- group: docs
  href: https://artifacts.apis.io/paychex-developer/json-schema/paychex-workers-worker-schema.json
  title: Paychex Worker JSON Schema
  type: JSONSchema
  url: json-schema/paychex-workers-worker-schema.json
- group: design
  href: https://artifacts.apis.io/paychex-developer/json-ld/paychex-developer-context.jsonld
  title: Paychex JSON-LD Context
  type: JSONLD
  url: json-ld/paychex-developer-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/paychex-developer/plans/paychex-developer-plans-pricing.yml
  title: Paychex Plans and Pricing
  type: Plans
  url: plans/paychex-developer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paychex-developer/rate-limits/paychex-developer-rate-limits.yml
  title: Paychex Rate Limits
  type: RateLimits
  url: rate-limits/paychex-developer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paychex-developer/finops/paychex-developer-finops.yml
  title: Paychex FinOps Profile
  type: FinOps
  url: finops/paychex-developer-finops.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/vocabulary/paychex-developer-vocabulary.yml
  title: Paychex Vocabulary
  type: Vocabulary
  url: vocabulary/paychex-developer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paychex-developer/rules/paychex-developer-rules.yml
  title: Paychex Spectral Rules
  type: SpectralRules
  url: rules/paychex-developer-rules.yml
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec fetched does not identify Paychex, so ownership cannot be verified.
  evidence:
  - status: 200
    url: https://developer.paychex.com/sites/default/files/apidocument/openapi-merge-develop.213-public.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: 'Paychex, Inc. (NASDAQ: PAYX) is a Rochester, New York-based provider of integrated payroll, human resources, retirement, insurance, and benefits outsourcing services for small- and medium-sized businesses, with developer APIs exposed through the Paychex Flex platform.'
examples:
- key_count: 1
  name: Paychex Companies Getcompany Example
  slug: paychex-companies-getcompany-example
- key_count: 2
  name: Paychex Companies Listcompanies Example
  slug: paychex-companies-listcompanies-example
- key_count: 2
  name: Paychex Time Createtimeentries Request Example
  slug: paychex-time-createtimeentries-request-example
- key_count: 3
  name: Paychex Time Createtimeentries Response Example
  slug: paychex-time-createtimeentries-response-example
- key_count: 1
  name: Paychex Workers Getcompanyworker Example
  slug: paychex-workers-getcompanyworker-example
- key_count: 2
  name: Paychex Workers Listcompanyworkers Example
  slug: paychex-workers-listcompanyworkers-example
features:
- description: Every API call is scoped to a company resource that the registered application has been granted explicit access to, enforcing tenant isolation across Paychex Flex clients.
  name: Company-Scoped Access
- description: List, retrieve, and update worker records — including personal information, work assignments, and pay rates — for hire-to-retire HR workflows.
  name: Worker Lifecycle Management
- description: Submit time entries, punches, and time-worked records from third-party time and attendance systems so they flow into Paychex Payroll processing.
  name: Time Data Ingest
- description: All APIs are protected by an OAuth 2.0 client_credentials flow tied to a registered Paychex partner or client application; there is no end-user OAuth dance.
  name: OAuth 2.0 Client Credentials
- description: Production access is gated behind partner registration and Paychex approval; sandbox credentials are issued during integration review rather than via self-serve signup.
  name: Partner-Approved Integrations
- description: APIs read and write against the same Paychex Flex platform used by ~800,000 payroll clients, so changes flow through the same payroll, HR, and benefits engines.
  name: Paychex Flex Native
finops:
- has_sources: true
  method: generated
  name: Paychex Finops
  primary_unit: ''
  service_category: Human Capital Management
  slug: paychex-developer-finops
  template: false
image: https://www.paychex.com/sites/default/files/image/2022-10/paychex-logo.png
integrations:
- description: Native integration with Paychex Flex — the cloud HR, payroll, time, and benefits platform that the developer APIs sit on top of.
  name: Paychex Flex
- description: Native time and attendance product whose data model is exposed (and writable) via the Paychex Time API for third-party time vendors.
  name: Paychex Time
- description: Professional Employer Organization (PEO) co-employment services that share the same underlying worker and company records exposed via the developer APIs.
  name: Paychex HR PEO
- description: Partner marketplace where vetted ISVs publish integrations built on the Paychex developer APIs.
  name: Paychex Marketplace
- description: Paychex completed its $4.1B acquisition of Paycor in 2025, expanding the HCM surface area covered by the broader Paychex platform.
  name: Paycor (Acquired 2025)
json_schemas:
- name: Paychex Company
  property_count: 7
  slug: paychex-companies-company
- name: Paychex Time Entry
  property_count: 7
  slug: paychex-time-timeentry
- name: Paychex Worker
  property_count: 7
  slug: paychex-workers-worker
json_structures:
- name: Paychex Companies Company Structure
  property_count: 7
  slug: paychex-companies-company-structure
- name: Paychex Workers Worker Structure
  property_count: 6
  slug: paychex-workers-worker-structure
jsonld:
- class_count: 8
  name: Paychex Companies Context
  property_count: 0
  slug: paychex-companies-context
- class_count: 23
  name: Paychex Developer Context
  property_count: 0
  slug: paychex-developer-context
- class_count: 19
  name: Paychex Workers Context
  property_count: 0
  slug: paychex-workers-context
layout: provider
modified: '2026-05-25'
name: Paychex
nav: Providers
network: true
overview: 'Paychex publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Companies API, Time Entries API, Workers API, and 6 more. Tagged areas include Benefits, HCM, Human Resources, Paychex Flex, and Payroll.


  The Paychex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  Paychex''s developer surface includes support, pricing, authentication, developer portal, documentation, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: Paychex Plans Pricing
  plan_count: 2
  slug: paychex-developer-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Paychex Rate Limits
  slug: paychex-developer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paychex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: paychex-developer-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Paychex API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: paychex-developer-rules
scopes:
- name: Paychex Scopes
  scope_count: 0
  slug: paychex-developer-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 18.8
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 69.7
    developer_ergonomics: 51.7
    discoverability: 80.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paychex-developer/paychex-developer-2026-06-20T191450.png
security:
- kind: authentication
  name: Paychex Authentication
  slug: paychex-developer-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Paychex Domain Security
  slug: paychex-developer-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 4
skills:
- name: paychex-developer-create-and-retrieve-company-custom-field
  slug: paychex-developer-create-and-retrieve-company-custom-field
  url: https://artifacts.apis.io/paychex-developer/skills/paychex-developer-create-and-retrieve-company-custom-field.md
- name: paychex-developer-create-worker-check
  slug: paychex-developer-create-worker-check
  url: https://artifacts.apis.io/paychex-developer/skills/paychex-developer-create-worker-check.md
- name: paychex-developer-create-worker-communication
  slug: paychex-developer-create-worker-communication
  url: https://artifacts.apis.io/paychex-developer/skills/paychex-developer-create-worker-communication.md
- name: paychex-developer-management-client-access
  slug: paychex-developer-management-client-access
  url: https://artifacts.apis.io/paychex-developer/skills/paychex-developer-management-client-access.md
slug: paychex-developer
tags:
- Benefits
- HCM
- Human Resources
- Paychex Flex
- Payroll
- Time and Attendance
- Workforce
- Fortune 1000
- Employee Benefits
use_cases:
- description: Keep an external HRIS or workforce-management system in sync with Paychex Flex by listing companies, mirroring workers, and reconciling pay and assignment changes.
  name: HRIS and Payroll Sync
- description: Push punches, time entries, and time-worked totals from third-party time tracking tools into Paychex Payroll so labor data drives paychecks automatically.
  name: Time and Attendance Integration
- description: Trigger downstream onboarding workflows — provisioning, benefits, equipment — when a new worker is created or activated in Paychex Flex.
  name: Onboarding Automation
- description: ISVs and vertical SaaS platforms surface Paychex payroll inside their own product, using the developer APIs to read companies and workers and feed payroll inputs.
  name: Embedded Payroll for Partners
- description: Pull worker, company, and time data into BI and people-analytics stacks for headcount, labor cost, and compliance reporting.
  name: Analytics and Workforce Reporting
website: https://www.paychex.com/
---
