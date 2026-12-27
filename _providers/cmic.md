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
    operation_distinctiveness: distinct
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CMiC Agentic Access
  operation_count: 11
  slug: cmic-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: CMiC's Power BI Connector allows users to connect Microsoft Power BI directly to CMiC ERP data through the CMiC API, enabling business intelligence dashboards and reports for construction project fina
  name: CMiC API Power BI Connector
  slug: cmic-power-bi-connector
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Job cost codes, budgets, and committed costs
  name: CMiC Cost Tracking API
  phrasing_intents:
  - id: listCostCodes
    intent: List cost codes for job costing
    question: What cost codes are set up for a job?
  phrasing_ops: 1
  slug: cmic-cost-tracking-api
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Document management and approvals
  name: CMiC Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List project documents
    question: Which RFIs, submittals and change orders are on a project?
  phrasing_ops: 1
  slug: cmic-documents-api
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Equipment tracking and usage
  name: CMiC Equipment API
  phrasing_intents:
  - id: listEquipment
    intent: List tracked equipment
    question: What equipment is tracked in CMiC?
  phrasing_ops: 1
  slug: cmic-equipment-api
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Job and cost code tracking
  name: CMiC Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List construction jobs
    question: Which construction jobs do I have access to?
  - id: getJob
    intent: Get a construction job's details
    question: What is the cost summary for a construction job?
  phrasing_ops: 2
  slug: cmic-jobs-api
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Construction project management
  name: CMiC Projects API
  phrasing_intents:
  - id: listProjects
    intent: List construction projects
    question: Which construction projects do I have access to?
  - id: createProject
    intent: Create a construction project
    question: How do I create a new construction project?
  - id: getProject
    intent: Get a construction project
    question: What are the details of a construction project?
  - id: updateProject
    intent: Update a construction project
    question: How do I change a construction project's end date?
  phrasing_ops: 4
  slug: cmic-projects-api
- baseURL: https://api.cmic.ca
  baseurl_source: declared
  description: Subcontractor and vendor management
  name: CMiC Subcontractors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors and subcontractors
    question: Which subcontractors are set up in CMiC?
  - id: getVendor
    intent: Get a vendor or subcontractor
    question: What are the details of a subcontractor?
  phrasing_ops: 2
  slug: cmic-subcontractors-api
artifact_total: 25
collections:
- collection_type: open
  name: CMiC Construction ERP API
  slug: open-cmic-construction-erp
- collection_type: open
  name: CMiC Construction ERP Cost Tracking API
  slug: open-cmic-cost-tracking-api
- collection_type: open
  name: CMiC Construction ERP Cost Tracking Documents API
  slug: open-cmic-documents-api
- collection_type: open
  name: CMiC Construction ERP Cost Tracking Equipment API
  slug: open-cmic-equipment-api
- collection_type: open
  name: CMiC Construction ERP Cost Tracking Jobs API
  slug: open-cmic-jobs-api
- collection_type: open
  name: CMiC Construction ERP Cost Tracking Projects API
  slug: open-cmic-projects-api
- collection_type: open
  name: CMiC Construction ERP Cost Tracking Subcontractors API
  slug: open-cmic-subcontractors-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cmic/overview
- group: commercial
  href: https://artifacts.apis.io/cmic/plans/cmic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cmic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cmic/rate-limits/cmic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cmic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cmic/finops/cmic-finops.yml
  title: ''
  type: FinOps
  url: finops/cmic-finops.yml
- group: other
  href: https://artifacts.apis.io/cmic/capabilities/cmic-capability-edges.yml
  title: CMiC Business Capability Map
  type: CapabilityMap
  url: capabilities/cmic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cmic/agentic-access/cmic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cmic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cmic/security/cmic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cmic/authentication/cmic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cmic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cmic/scopes/cmic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cmic-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cmic
- group: company
  title: ''
  type: Website
  url: https://cmicglobal.com/
- group: docs
  href: https://artifacts.apis.io/cmic/openapi/_original/cmic-construction-erp-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/cmic-construction-erp-openapi.yml
- group: docs
  href: https://artifacts.apis.io/cmic/json-schema/cmic-project-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cmic-project-schema.json
- group: design
  href: https://artifacts.apis.io/cmic/json-ld/cmic-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cmic-context.jsonld
- group: design
  href: https://artifacts.apis.io/cmic/rules/cmic-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/cmic-rules.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.cmicglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cmicglobal.com/portal/Content/Home.htm
- group: auth
  title: ''
  type: Authentication
  url: https://developers.cmicglobal.com/v1/docs/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cmicglobal.com/docs/developer-api-account
- group: build
  title: ''
  type: Integrations
  url: https://cmicglobal.com/integrations/api-bundles/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cmicglobal.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://cmicglobal.com/resources/
- group: other
  href: https://artifacts.apis.io/cmic/privacy/cmic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cmic-privacy-policy.yml
created: '2026-03-18'
description: CMiC is a unified construction-industry ERP and project management platform used by general contractors, civil contractors, and heavy/highway builders. CMiC exposes an OAuth 2.0 secured REST API (api.cmic.ca) along with a Power BI connector for accessing project financials, job costing, subcontractor and vendor management, equipment tracking, and document management with application-level security applied across company, job, project, and employee scopes.
finops:
- has_sources: false
  method: generated
  name: CMiC Finops
  primary_unit: request
  service_category: API
  slug: cmic-finops
  template: true
json_schemas:
- name: CMiC Construction Project
  property_count: 14
  slug: cmic-project
jsonld:
- class_count: 9
  name: Cmic Context
  property_count: 21
  slug: cmic-context
layout: provider
modified: '2026-05-19'
name: CMiC
nav: Providers
network: true
overview: 'CMiC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cost Tracking API, Documents API, Equipment API, and 4 more. Tagged areas include Construction, ERP, Finance, and Project Management.


  The CMiC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CMiC''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: CMiC Plans Pricing
  plan_count: 3
  slug: cmic-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: CMiC Rate Limits
  slug: cmic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CMiC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cmic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CMiC API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: cmic-rules
scopes:
- name: CMiC Scopes
  scope_count: 1
  slug: cmic-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.9
    catalog_earned_first_party: 0.0
    catalog_gap: 58.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 65.4
    developer_ergonomics: 52.3
    discoverability: 53.6
    operational_transparency: 7.1
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cmic/cmic-2026-06-20T174629.png
security:
- kind: authentication
  name: CMiC Authentication
  slug: cmic-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CMiC Domain Security
  slug: cmic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cmic
tags:
- Construction
- ERP
- Finance
- Project Management
website: https://cmicglobal.com/
---
