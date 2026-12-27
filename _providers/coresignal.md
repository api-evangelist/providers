---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Coresignal Agentic Access
  operation_count: 4
  slug: coresignal-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 3
apis:
- description: 'The Agentic Search API enables natural language search across Coresignal''s company, employee, and jobs datasets, returning relevant records based on conversational queries. Designed for AI agents and '
  name: Coresignal Agentic Search API
  slug: agentic-search-api
- description: 'The Company Enrichment API takes a company domain or name and returns a fully-enriched company record. Designed for sales and marketing systems that need to enrich CRM records or web form submissions '
  name: Coresignal Company Enrichment API
  slug: company-enrichment-api
- baseURL: https://api.coresignal.com/cdapi/v2/multi_source_company
  baseurl_source: declared
  description: Retrieve full company records by ID.
  name: Coresignal Collect API
  phrasing_intents:
  - id: collectCompany
    intent: Get the full record for one company
    question: How do I pull the complete enriched profile for a single company once I have its Coresignal ID?
  - id: bulkCollectCompanies
    intent: Get full records for many companies at once
    question: Can I retrieve full records for a whole batch of company IDs in one request?
  phrasing_ops: 2
  slug: coresignal-collect-api
- baseURL: https://api.coresignal.com/cdapi/v2/multi_source_company
  baseurl_source: declared
  description: Search and filter company records.
  name: Coresignal Search API
  phrasing_intents:
  - id: searchCompaniesByFilter
    intent: Find companies matching simple filters
    question: How do I find companies in a given industry and country without writing an Elasticsearch query?
  - id: searchCompaniesByEsDsl
    intent: Search companies with an Elasticsearch DSL query
    question: Can I send my own Elasticsearch DSL query to search Coresignal's company data?
  phrasing_ops: 2
  slug: coresignal-search-api
arazzos:
- description: Run an Elasticsearch DSL company query, then bulk collect the full records for every matching ID.
  name: Coresignal Company Elasticsearch Search and Bulk Collect
  slug: coresignal-company-esdsl-bulk-collect-workflow
- description: Filter companies and branch between single-record collect and multi-record bulk collect based on how many matched.
  name: Coresignal Company Search with Branching Collect
  slug: coresignal-company-search-branch-collect-workflow
- description: Search the Multi-source Company API by filters, then collect the full top-matching company record.
  name: Coresignal Company Search and Collect
  slug: coresignal-company-search-collect-workflow
- description: Find a company, then find and collect a key employee currently working at that company.
  name: Coresignal Company to Employees Enrichment
  slug: coresignal-company-to-employees-workflow
- description: Find a company, then find and collect an active job posting published by that company.
  name: Coresignal Company to Job Postings Enrichment
  slug: coresignal-company-to-jobs-workflow
- description: Run an Elasticsearch DSL employee query, then bulk collect the full profiles for every matching ID.
  name: Coresignal Employee Elasticsearch Search and Bulk Collect
  slug: coresignal-employee-esdsl-bulk-collect-workflow
- description: Search the Multi-source Employee API by filters, then collect the full top-matching employee profile.
  name: Coresignal Employee Search and Collect
  slug: coresignal-employee-search-collect-workflow
- description: Run an Elasticsearch DSL job query, then collect the full record for the first matching posting.
  name: Coresignal Job Elasticsearch Search and Collect
  slug: coresignal-job-esdsl-search-collect-workflow
- description: Search the Multi-source Jobs API by filters, then collect the full top-matching job posting.
  name: Coresignal Job Search and Collect
  slug: coresignal-job-search-collect-workflow
artifact_total: 48
asyncapis:
- description: ''
  name: Coresignal Webhooks
  slug: coresignal-webhooks
collections:
- collection_type: postman
  name: Coresignal Multi-source Company API
  slug: postman-coresignal-multi-source-company-api
- collection_type: postman
  name: Coresignal Multi-source Employee API
  slug: postman-coresignal-multi-source-employee-api
- collection_type: postman
  name: Coresignal Multi-source Jobs API
  slug: postman-coresignal-multi-source-jobs-api
- collection_type: open
  name: Coresignal Multi-source Company Collect API
  slug: open-coresignal-collect-api
- collection_type: open
  name: Coresignal Multi-source Company API
  slug: open-coresignal-multi-source-company-api
- collection_type: open
  name: Coresignal Multi-source Employee API
  slug: open-coresignal-multi-source-employee-api
- collection_type: open
  name: Coresignal Multi-source Jobs API
  slug: open-coresignal-multi-source-jobs-api
- collection_type: open
  name: Coresignal Multi-source Company Collect Search API
  slug: open-coresignal-search-api
common:
- group: other
  href: https://artifacts.apis.io/coresignal/capabilities/coresignal-capability-edges.yml
  title: Coresignal Business Capability Map
  type: CapabilityMap
  url: capabilities/coresignal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coresignal/agentic-access/coresignal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coresignal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coresignal/security/coresignal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coresignal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coresignal/authentication/coresignal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coresignal-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coresignal/overview
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-company-esdsl-bulk-collect-workflow.yml
  title: Coresignal Company Elasticsearch Search and Bulk Collect
  type: Arazzo
  url: arazzo/coresignal-company-esdsl-bulk-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-company-search-branch-collect-workflow.yml
  title: Coresignal Company Search with Branching Collect
  type: Arazzo
  url: arazzo/coresignal-company-search-branch-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-company-search-collect-workflow.yml
  title: Coresignal Company Search and Collect
  type: Arazzo
  url: arazzo/coresignal-company-search-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-company-to-employees-workflow.yml
  title: Coresignal Company to Employees Enrichment
  type: Arazzo
  url: arazzo/coresignal-company-to-employees-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-company-to-jobs-workflow.yml
  title: Coresignal Company to Job Postings Enrichment
  type: Arazzo
  url: arazzo/coresignal-company-to-jobs-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-employee-esdsl-bulk-collect-workflow.yml
  title: Coresignal Employee Elasticsearch Search and Bulk Collect
  type: Arazzo
  url: arazzo/coresignal-employee-esdsl-bulk-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-employee-search-collect-workflow.yml
  title: Coresignal Employee Search and Collect
  type: Arazzo
  url: arazzo/coresignal-employee-search-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-job-esdsl-search-collect-workflow.yml
  title: Coresignal Job Elasticsearch Search and Collect
  type: Arazzo
  url: arazzo/coresignal-job-esdsl-search-collect-workflow.yml
- group: design
  href: https://artifacts.apis.io/coresignal/arazzo/coresignal-job-search-collect-workflow.yml
  title: Coresignal Job Search and Collect
  type: Arazzo
  url: arazzo/coresignal-job-search-collect-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Coresignal-com
- group: company
  title: ''
  type: Website
  url: https://coresignal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coresignal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coresignal.com/
- group: other
  title: ''
  type: APIsOverview
  url: https://docs.coresignal.com/api-introduction/apis-overview
- group: auth
  title: ''
  type: Authorization
  url: https://docs.coresignal.com/api-introduction/authorization
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coresignal.com/api-introduction/getting-started
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.coresignal.com/api-introduction/rate-limits
- group: build
  title: ''
  type: ResponseCodes
  url: https://docs.coresignal.com/api-introduction/response-codes
- group: other
  title: ''
  type: Credits
  url: https://docs.coresignal.com/api-introduction/credits
- group: design
  title: ''
  type: Webhooks
  url: https://docs.coresignal.com/api-introduction/webhooks
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.coresignal.com/sign-in
- group: start
  title: ''
  type: Signup
  url: https://dashboard.coresignal.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://coresignal.com/pricing/
- group: other
  title: ''
  type: Solutions
  url: https://coresignal.com/solutions/
- group: other
  title: ''
  type: UseCases
  url: https://coresignal.com/use-cases/
- group: company
  title: ''
  type: Blog
  url: https://coresignal.com/blog/
- group: design
  href: https://artifacts.apis.io/coresignal/vocabulary/coresignal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coresignal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coresignal/json-ld/coresignal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coresignal-context.jsonld
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coresignal.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coresignal.com/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coresignal.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coresignal
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/coresignal
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.coresignal.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/coresignal/llms/coresignal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coresignal-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coresignal.com/api-introduction/apis-overview
- group: operate
  title: ''
  type: Support
  url: https://coresignal.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.coresignal.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.coresignal.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coresignal.com/release-notes/release-notes
- group: operate
  href: https://artifacts.apis.io/coresignal/changelog/coresignal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coresignal-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://coresignal.com/data-transparency
- group: agent
  href: https://artifacts.apis.io/coresignal/mcp/coresignal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coresignal-mcp.yml
- group: build
  href: https://artifacts.apis.io/coresignal/mcp/coresignal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coresignal-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coresignal/well-known/coresignal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coresignal-well-known.yml
- group: build
  href: https://artifacts.apis.io/coresignal/packages/coresignal-packages.yml
  title: ''
  type: Packages
  url: packages/coresignal-packages.yml
- group: design
  href: https://artifacts.apis.io/coresignal/conformance/coresignal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coresignal-conformance.yml
- group: design
  href: https://artifacts.apis.io/coresignal/errors/coresignal-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coresignal-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coresignal/lifecycle/coresignal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coresignal-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/coresignal/scopes/coresignal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coresignal-scopes.yml
- group: start
  href: https://artifacts.apis.io/coresignal/sandbox/coresignal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coresignal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coresignal/conventions/coresignal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coresignal-conventions.yml
- group: design
  href: https://artifacts.apis.io/coresignal/data-model/coresignal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coresignal-data-model.yml
- group: design
  href: https://artifacts.apis.io/coresignal/asyncapi/coresignal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coresignal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coresignal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coresignal/plans/coresignal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coresignal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coresignal/rate-limits/coresignal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coresignal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coresignal/finops/coresignal-finops.yml
  title: ''
  type: FinOps
  url: finops/coresignal-finops.yml
- group: other
  href: https://artifacts.apis.io/coresignal/overlays/coresignal-search-api-overlay.yaml
  title: Coresignal Search API enhancements
  type: Overlay
  url: overlays/coresignal-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/coresignal/overlays/coresignal-collect-api-overlay.yaml
  title: Coresignal Collect API enhancements
  type: Overlay
  url: overlays/coresignal-collect-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-company-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-company-schema.json
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-companyfilter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-companyfilter-schema.json
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-employee-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-employee-schema.json
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-employeefilter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-employeefilter-schema.json
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-job-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-job-schema.json
- group: docs
  href: https://artifacts.apis.io/coresignal/json-schema/coresignal-jobfilter-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coresignal-jobfilter-schema.json
- group: design
  href: https://artifacts.apis.io/coresignal/json-structure/coresignal-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/coresignal-structure.json
- group: commercial
  href: https://artifacts.apis.io/coresignal/terms/coresignal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coresignal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coresignal/privacy/coresignal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coresignal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coresignal/compliance/coresignal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coresignal-compliance.yml
- group: other
  href: https://artifacts.apis.io/coresignal/eligibility/coresignal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coresignal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coresignal/ai-preferences/coresignal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coresignal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coresignal/data-license/coresignal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coresignal-data-license.yml
created: '2025-02-12'
description: Coresignal is a data-as-a-service company providing access to public web data on companies, employees, and jobs through a suite of REST APIs. The platform aggregates and refines more than 4.5 billion data records covering 75M+ companies (with 500+ data fields), 865M+ employee profiles (300+ fields), and 461M+ job postings (85+ fields). Coresignal offers Multi-source, Clean, and Base data tiers across Company, Employee, and Jobs APIs, plus specialized real-time, employee posts, agentic search, and company enrichment endpoints. Authentication uses a single apikey HTTP header.
finops:
- has_sources: true
  method: derived
  name: Coresignal Finops
  primary_unit: credits
  service_category: ''
  slug: coresignal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coresignal.png
json_schemas:
- name: Company
  property_count: 24
  slug: coresignal-company
- name: CompanyFilter
  property_count: 10
  slug: coresignal-companyfilter
- name: Employee
  property_count: 18
  slug: coresignal-employee
- name: EmployeeFilter
  property_count: 8
  slug: coresignal-employeefilter
- name: Job
  property_count: 18
  slug: coresignal-job
- name: JobFilter
  property_count: 9
  slug: coresignal-jobfilter
json_structures:
- name: Coresignal Structure
  property_count: 0
  slug: coresignal-structure
jsonld:
- class_count: 42
  name: Coresignal Context
  property_count: 0
  slug: coresignal-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coresignal.com over streamable HTTP requiring OAuth; 5 tools listed.
  name: Coresignal MCP Server
  slug: com-coresignal-mcp
modified: '2026-08-13'
name: Coresignal
nav: Providers
network: true
overview: 'Coresignal publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Collect API, Search API, and 2 more. Tagged areas include Agentic Search, B2B Data, Companies, Company Data, and Data as a Service.


  The Coresignal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Coresignal''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, engineering blog, API reference, and 71 more developer resources.'
plans:
- name: Coresignal Plans Pricing
  plan_count: 15
  slug: coresignal-plans-pricing
- name: Coresignal Price Estimates
  plan_count: 0
  slug: coresignal-price-estimates
random_paper: 23
rate_limits:
- limit_count: 9
  name: Coresignal Rate Limits
  slug: coresignal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Coresignal — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: coresignal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Coresignal — multi source company api rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: coresignal-multi-source-company-api-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Coresignal — multi source employee api rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: coresignal-multi-source-employee-api-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Coresignal — multi source jobs api rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: coresignal-multi-source-jobs-api-rules
scopes:
- name: Coresignal Scopes
  scope_count: 4
  slug: coresignal-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: exemplar
  composite: 69.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.67
  coverage:
    artifact_dirs: 49
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 45.5
    contract_quality: 63.0
    developer_ergonomics: 54.1
    discoverability: 80.0
    operational_transparency: 66.7
  previous_composite: 69.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coresignal/coresignal-2026-06-20T175026.png
security:
- kind: authentication
  name: Coresignal Authentication
  slug: coresignal-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Coresignal Domain Security
  slug: coresignal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Bulk collect Coresignal records at scale
  slug: coresignal-bulk-collect-at-scale
  url: https://artifacts.apis.io/coresignal/skills/coresignal-bulk-collect-at-scale.md
- name: Map a company to its workforce and open roles
  slug: coresignal-company-to-workforce
  url: https://artifacts.apis.io/coresignal/skills/coresignal-company-to-workforce.md
- name: Pull Coresignal data from an agent over MCP
  slug: coresignal-mcp-agent-pulls
  url: https://artifacts.apis.io/coresignal/skills/coresignal-mcp-agent-pulls.md
- name: Search and collect Coresignal company records
  slug: coresignal-search-and-collect-companies
  url: https://artifacts.apis.io/coresignal/skills/coresignal-search-and-collect-companies.md
- name: Track employee profile changes with Coresignal webhooks
  slug: coresignal-track-employee-changes
  url: https://artifacts.apis.io/coresignal/skills/coresignal-track-employee-changes.md
slug: coresignal
tags:
- Agentic Search
- B2B Data
- Companies
- Company Data
- Data as a Service
- Elasticsearch
- Employee Data
- Employees
- Data Enrichment
- Firmographics
- Job Postings
- Job
- Lead Generation
- People Data
- Sales Intelligence
- Talent Intelligence
- Web Data
website: https://coresignal.com
---
