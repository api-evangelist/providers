---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Workday Advanced Compensation Agentic Access
  operation_count: 25
  slug: workday-advanced-compensation-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 3
apis:
- description: Workday Web Services for compensation, published as WSDL 1.1 on community.workday.com under the urn:com.workday/bsvc/Compensation namespace. The Compensation service carries 68 operations — compensati
  name: Workday Compensation SOAP Web Services (WWS v47.0)
  slug: workday-compensation-soap-wws
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage bonus and incentive plans
  name: Workday Advanced Compensation Bonus Plans API
  phrasing_intents:
  - id: listBonusPlans
    intent: List bonus and incentive plans
    question: What bonus plans are set up in Workday Advanced Compensation?
  phrasing_ops: 1
  slug: workday-advanced-compensation-bonus-plans-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage compensation budgets and allocations
  name: Workday Advanced Compensation Budgets API
  phrasing_intents:
  - id: listCompensationBudgets
    intent: List compensation budgets
    question: Which budgets have been allocated for a given year?
  phrasing_ops: 1
  slug: workday-advanced-compensation-compensation-budgets-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage compensation grade profiles and pay ranges
  name: Workday Advanced Compensation Grades API
  phrasing_intents:
  - id: listCompensationGrades
    intent: List compensation grades
    question: What pay ranges and midpoints exist for each compensation grade?
  - id: getCompensationGrade
    intent: Get a compensation grade
    question: What pay range and midpoint does a specific grade have?
  phrasing_ops: 2
  slug: workday-advanced-compensation-compensation-grades-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage compensation plans and eligibility rules
  name: Workday Advanced Compensation Plans API
  phrasing_intents:
  - id: listCompensationPlans
    intent: List compensation plans
    question: What compensation plans exist for merit and bonus cycles?
  - id: getCompensationPlan
    intent: Get a compensation plan
    question: What eligibility rules and budget pools does a compensation plan have?
  phrasing_ops: 2
  slug: workday-advanced-compensation-compensation-plans-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage compensation review processes and cycles
  name: Workday Advanced Compensation Reviews API
  phrasing_intents:
  - id: listCompensationReviews
    intent: List compensation review processes
    question: Which compensation review processes are open or in progress?
  phrasing_ops: 1
  slug: workday-advanced-compensation-compensation-reviews-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage individual employee compensation packages
  name: Workday Advanced Compensation Employee Compensation API
  phrasing_intents:
  - id: getEmployeeCompensation
    intent: Get an employee's compensation package
    question: What does a given employee currently earn in base pay, bonuses and equity?
  - id: submitCompensationChange
    intent: Submit a compensation change request
    question: How do I raise an employee's base pay or bonus through the API?
  phrasing_ops: 2
  slug: workday-advanced-compensation-employee-compensation-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage merit increase plans and cycles
  name: Workday Advanced Compensation Merit Plans API
  phrasing_intents:
  - id: listMeritPlans
    intent: List merit increase plans
    question: Which merit plans exist with their guidelines and matrices?
  phrasing_ops: 1
  slug: workday-advanced-compensation-merit-plans-api
- baseURL_template: https://{tenant}.workday.com/api/compensation/v1
  baseurl_source: spec_template
  description: Manage equity and stock compensation plans
  name: Workday Advanced Compensation Stock Plans API
  phrasing_intents:
  - id: listStockPlans
    intent: List stock and equity plans
    question: What stock and equity plans exist in Workday?
  phrasing_ops: 1
  slug: workday-advanced-compensation-stock-plans-api
- baseURL: https://<tenantHostname>/compensation/v3
  baseurl_source: declared
  description: Retrieves instances that can be used as values for other endpoint parameters in this service.
  name: Workday Advanced Compensation Prompt Values API
  phrasing_intents:
  - id: getValuesOneTimePaymentPlanGroupOneTimePaymentPlan
    intent: List one-time payment plan values
    question: Which one-time payment plans can I use as a value in other calls?
  phrasing_ops: 1
  slug: workday-advanced-compensation-prompt-values-api
- baseURL: https://<tenantHostname>/compensation/v3
  baseurl_source: declared
  description: Provides the ability to set up and retrieve Scores on Scorecard Results.
  name: Workday Advanced Compensation Scorecard Results API
  phrasing_intents:
  - id: getScorecardResults
    intent: List scorecard results
    question: Which scorecard results have been set up for merit and bonus?
  - id: postScorecardResults
    intent: Create a scorecard result
    question: How do I record a scorecard result for a bonus evaluation?
  - id: patchScorecardResultsByIDScoresBySubresourceID
    intent: Update a scorecard result's score
    question: How do I change the achievement percentage on a scorecard result?
  - id: getScorecardResultsByID
    intent: Get a scorecard result
    question: What scores are on a specific scorecard result?
  - id: deleteScorecardResultsByID
    intent: Delete a scorecard result
    question: How do I delete a scorecard result?
  phrasing_ops: 5
  slug: workday-advanced-compensation-scorecardresults-api
- baseURL: https://<tenantHostname>/compensation/v3
  baseurl_source: declared
  description: Provides the ability to set up and retrieve Scores on Scorecard Results.
  name: Workday Advanced Compensation Scorecards API
  phrasing_intents:
  - id: getScorecards
    intent: List compensation scorecards
    question: Which scorecards are set up for merit and bonus compensation?
  - id: postScorecards
    intent: Create a compensation scorecard
    question: How do I create a scorecard for merit and bonus reviews?
  - id: getScorecardsByID
    intent: Get a compensation scorecard
    question: What goals and profiles does a specific scorecard contain?
  - id: putScorecardsByID
    intent: Update a compensation scorecard
    question: How do I change the goals on an existing scorecard?
  - id: deleteScorecardsByID
    intent: Delete a compensation scorecard
    question: How do I delete a scorecard I no longer use?
  phrasing_ops: 5
  slug: workday-advanced-compensation-scorecards-api
- baseURL: https://<tenantHostname>/compensation/v3
  baseurl_source: declared
  description: The workers API from Workday Advanced Compensation — 3 operation(s) for workers.
  name: Workday Advanced Compensation Workers API
  phrasing_intents:
  - id: getWorkers
    intent: List workers
    question: How do I get a list of all workers in Workday?
  - id: postWorkersByIDRequestOneTimePayment
    intent: Request a one-time payment for a worker
    question: How do I request a one-time bonus payment for an employee?
  - id: getWorkersByID
    intent: Get a worker
    question: How do I look up one worker's record?
  phrasing_ops: 3
  slug: workday-advanced-compensation-workers-api
artifact_total: 62
collections:
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans API
  slug: open-workday-advanced-compensation-bonus-plans-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Compensation Budgets API
  slug: open-workday-advanced-compensation-compensation-budgets-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Compensation Grades API
  slug: open-workday-advanced-compensation-compensation-grades-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Compensation Plans API
  slug: open-workday-advanced-compensation-compensation-plans-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Employee Compensation API
  slug: open-workday-advanced-compensation-employee-compensation-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Merit Plans API
  slug: open-workday-advanced-compensation-merit-plans-api
- collection_type: open
  name: Workday Advanced Compensation Bonus Plans Stock Plans API
  slug: open-workday-advanced-compensation-stock-plans-api
- collection_type: open
  name: Workday Advanced Compensation API
  slug: open-workday-advanced-compensation
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-advanced-compensation/overview
- group: commercial
  href: https://artifacts.apis.io/workday-advanced-compensation/plans/workday-advanced-compensation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-advanced-compensation-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-advanced-compensation/finops/workday-advanced-compensation-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-advanced-compensation-finops.yml
- group: other
  href: https://artifacts.apis.io/workday-advanced-compensation/overlays/workday-advanced-compensation-compensation-rest-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workday-advanced-compensation-compensation-rest-v3-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/workday-advanced-compensation/security/workday-advanced-compensation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-advanced-compensation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-advanced-compensation/security/workday-advanced-compensation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-advanced-compensation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: agent
  href: https://artifacts.apis.io/workday-advanced-compensation/agentic-access/workday-advanced-compensation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-advanced-compensation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-advanced-compensation/authentication/workday-advanced-compensation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-advanced-compensation-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-advanced-compensation/scopes/workday-advanced-compensation-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-advanced-compensation-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.workday.com/
- group: operate
  title: ''
  type: API Status
  url: https://status.workday.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: auth
  title: ''
  type: Security
  url: https://www.workday.com/en-us/why-workday/trust/overview.html
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.workday.com/doc/dan1370797408285.md
- group: start
  href: https://artifacts.apis.io/workday-advanced-compensation/sandbox/workday-advanced-compensation-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workday-advanced-compensation-sandbox.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Workday
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/json-ld/workday-advanced-compensation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-advanced-compensation-context.jsonld
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/rules/workday-advanced-compensation-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-advanced-compensation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/vocabulary/workday-advanced-compensation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-advanced-compensation-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workday-advanced-compensation/llms/workday-advanced-compensation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workday-advanced-compensation-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://developer.workday.com/llms.txt
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/conventions/workday-advanced-compensation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workday-advanced-compensation-conventions.yml
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/errors/workday-advanced-compensation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workday-advanced-compensation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/lifecycle/workday-advanced-compensation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workday-advanced-compensation-lifecycle.yml
- group: operate
  title: Version retirement signal (archivedServices)
  type: Deprecation
  url: https://developer.workday.com/bundles/rest-directory-ui/public/static/services_oas3.json
- group: operate
  href: https://artifacts.apis.io/workday-advanced-compensation/changelog/workday-advanced-compensation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workday-advanced-compensation-changelog.yml
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/conformance/workday-advanced-compensation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workday-advanced-compensation-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.workday.com/en-us/why-workday/trust/compliance.html
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/data-model/workday-advanced-compensation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workday-advanced-compensation-data-model.yml
- group: build
  href: https://artifacts.apis.io/workday-advanced-compensation/packages/workday-advanced-compensation-packages.yml
  title: ''
  type: Packages
  url: packages/workday-advanced-compensation-packages.yml
- group: design
  href: https://artifacts.apis.io/workday-advanced-compensation/components/workday-advanced-compensation-components.yml
  title: ''
  type: Components
  url: components/workday-advanced-compensation-components.yml
- group: agent
  href: https://artifacts.apis.io/workday-advanced-compensation/mcp/workday-advanced-compensation-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workday-advanced-compensation-mcp.yml
- group: build
  href: https://artifacts.apis.io/workday-advanced-compensation/mcp/workday-advanced-compensation-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/workday-advanced-compensation-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/workday-advanced-compensation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: GraphQL schema (provider-hosted SDL)
  type: GraphQL
  url: https://developer.workday.com/bundles/graphql-changelog/public/static/schema/schema.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developer.workday.com/
- group: docs
  title: ''
  type: APIReference
  url: https://community.workday.com/sites/default/files/file-hosting/restapi/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/company/about-workday/contact-us.html
- group: auth
  title: Workday Trust Center
  type: TrustCenter
  url: https://security.workday.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.workday.com/doc/GUID-1293c9bb-ea02-48cd-a523-254b5060b3a6-enHYPHENus.md
- group: operate
  title: Agent-Ready MCP Tools Roadmap 2026
  type: Roadmap
  url: https://developer.workday.com/doc/GUID-7ac8632c-1c99-44cd-b939-44c675ea6198.md
- group: other
  href: https://artifacts.apis.io/workday-advanced-compensation/privacy/workday-advanced-compensation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-advanced-compensation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-advanced-compensation/compliance/workday-advanced-compensation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-advanced-compensation-compliance.yml
created: '2024-01-15'
description: 'Workday Advanced Compensation is the Workday HCM module for total-rewards administration — compensation plans and grades, merit and bonus cycles, stock and equity awards, compensation scorecards, budget pools and compensation review processes. Workday exposes it through three first-party machine-readable contracts published anonymously on its own hosts: a REST service (compensation v1-v3, OpenAPI 3.0.1) whose operation descriptions name the Advanced Compensation scope directly, the Compensation and Compensation_Review Workday Web Services SOAP contracts (89 operations across two WSDLs, v47.0), and a Compensation namespace inside Workday''s published GraphQL schema. The capability surface is overwhelmingly SOAP: 89 SOAP operations against 14 REST operations. Every surface runs against a customer''s own Workday tenant under OAuth 2.0 with Workday security domains; there is no public sandbox, no published pricing and no idempotency contract on any compensation write.'
examples:
- key_count: 8
  name: Workday Advanced Compensation Bonus Plan Example
  slug: workday-advanced-compensation-bonus-plan-example
- key_count: 9
  name: Workday Advanced Compensation Compensation Budget Example
  slug: workday-advanced-compensation-compensation-budget-example
- key_count: 8
  name: Workday Advanced Compensation Compensation Change Request Example
  slug: workday-advanced-compensation-compensation-change-request-example
- key_count: 9
  name: Workday Advanced Compensation Compensation Grade Example
  slug: workday-advanced-compensation-compensation-grade-example
- key_count: 8
  name: Workday Advanced Compensation Compensation Plan Example
  slug: workday-advanced-compensation-compensation-plan-example
- key_count: 8
  name: Workday Advanced Compensation Compensation Review Example
  slug: workday-advanced-compensation-compensation-review-example
- key_count: 9
  name: Workday Advanced Compensation Employee Compensation Example
  slug: workday-advanced-compensation-employee-compensation-example
- key_count: 8
  name: Workday Advanced Compensation Merit Plan Example
  slug: workday-advanced-compensation-merit-plan-example
- key_count: 8
  name: Workday Advanced Compensation Stock Plan Example
  slug: workday-advanced-compensation-stock-plan-example
finops:
- has_sources: true
  method: derived
  name: Workday Advanced Compensation Finops
  primary_unit: ''
  service_category: ''
  slug: workday-advanced-compensation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-advanced-compensation.png
json_schemas:
- name: Bonus Plan
  property_count: 8
  slug: workday-advanced-compensation-bonus-plan
- name: Compensation Budget
  property_count: 9
  slug: workday-advanced-compensation-compensation-budget
- name: Compensation Change Request
  property_count: 8
  slug: workday-advanced-compensation-compensation-change-request
- name: Compensation Grade
  property_count: 9
  slug: workday-advanced-compensation-compensation-grade
- name: Compensation Plan
  property_count: 8
  slug: workday-advanced-compensation-compensation-plan
- name: Compensation Review
  property_count: 8
  slug: workday-advanced-compensation-compensation-review
- name: Employee Compensation
  property_count: 9
  slug: workday-advanced-compensation-employee-compensation
- name: Merit Plan
  property_count: 8
  slug: workday-advanced-compensation-merit-plan
- name: Stock Plan
  property_count: 8
  slug: workday-advanced-compensation-stock-plan
json_structures:
- name: Workday Advanced Compensation Bonus Plan Structure
  property_count: 8
  slug: workday-advanced-compensation-bonus-plan-structure
- name: Workday Advanced Compensation Compensation Budget Structure
  property_count: 9
  slug: workday-advanced-compensation-compensation-budget-structure
- name: Workday Advanced Compensation Compensation Change Request Structure
  property_count: 8
  slug: workday-advanced-compensation-compensation-change-request-structure
- name: Workday Advanced Compensation Compensation Grade Structure
  property_count: 9
  slug: workday-advanced-compensation-compensation-grade-structure
- name: Workday Advanced Compensation Compensation Plan Structure
  property_count: 8
  slug: workday-advanced-compensation-compensation-plan-structure
- name: Workday Advanced Compensation Compensation Review Structure
  property_count: 8
  slug: workday-advanced-compensation-compensation-review-structure
- name: Workday Advanced Compensation Employee Compensation Structure
  property_count: 9
  slug: workday-advanced-compensation-employee-compensation-structure
- name: Workday Advanced Compensation Merit Plan Structure
  property_count: 8
  slug: workday-advanced-compensation-merit-plan-structure
- name: Workday Advanced Compensation Stock Plan Structure
  property_count: 8
  slug: workday-advanced-compensation-stock-plan-structure
jsonld:
- class_count: 31
  name: Workday Advanced Compensation Context
  property_count: 17
  slug: workday-advanced-compensation-context
layout: provider
mcp_servers:
- description: MCP server; 14 tools listed. A candidate, not confirmed as published by the provider.
  name: Workday Advanced Compensation MCP Server
  slug: workday-advanced-compensation-mcp-yml
modified: '2026-09-17'
name: Workday Advanced Compensation
nav: Providers
network: true
overview: 'Workday Advanced Compensation publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bonus Plans API, Budgets API, Grades API, and 10 more. Tagged areas include Compensation, Human Resources, Payroll, HCM, and Enterprise Software.


  The Workday Advanced Compensation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Advanced Compensation''s developer surface includes authentication, sandbox, changelog, documentation, API reference, engineering blog, support, and 40 more developer resources.'
plans:
- name: Workday Advanced Compensation Plans Pricing
  plan_count: 0
  slug: workday-advanced-compensation-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Workday Advanced Compensation Rate Limits
  slug: workday-advanced-compensation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Advanced Compensation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-advanced-compensation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Workday Advanced Compensation API Rules
  rule_count: 43
  severity_counts:
    error: 7
    hint: 0
    info: 11
    warn: 25
  slug: workday-advanced-compensation-spectral-rules
scopes:
- name: Workday Advanced Compensation Scopes
  scope_count: 3
  slug: workday-advanced-compensation-scopes
  summary_line: 3 scopes · implicit
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.07
      facet: regulatory
      mean: 18.8
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 45.5
    contract_quality: 33.5
    developer_ergonomics: 54.1
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 81.0
      derived: 17
      marker_coverage: 81.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-advanced-compensation/workday-advanced-compensation-2026-06-20T201555.png
security:
- kind: authentication
  name: Workday Advanced Compensation Authentication
  slug: workday-advanced-compensation-authentication
  summary_line: oauth2 · 4 schemes
- kind: domain-security
  name: Workday Advanced Compensation Domain Security
  slug: workday-advanced-compensation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Advanced Compensation Trust Center
  slug: workday-advanced-compensation-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
skill_count: 2
skills:
- name: Build and score a Workday compensation scorecard
  slug: workday-advanced-compensation-manage-compensation-scorecards
  url: https://artifacts.apis.io/workday-advanced-compensation/skills/workday-advanced-compensation-manage-compensation-scorecards.md
- name: Request a one-time payment for a Workday worker
  slug: workday-advanced-compensation-request-one-time-payment
  url: https://artifacts.apis.io/workday-advanced-compensation/skills/workday-advanced-compensation-request-one-time-payment.md
slug: workday-advanced-compensation
tags:
- Compensation
- Human Resources
- Payroll
- HCM
- Enterprise Software
- Total Rewards
- Bonus
- Merit
- Stock-Compensation
- SOAP
- Software-as-a-Service
website: https://www.workday.com/
---
