---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: CompanyEnrich Agentic Access
  operation_count: 60
  slug: companyenrich-agentic-access
  summary_line: 60 operations · 10 acting
api_count: 3
apis:
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: The Batches API from CompanyEnrich — 4 operation(s) for batches.
  name: CompanyEnrich Batches API
  slug: companyenrich-batches-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Create and manage asynchronous bulk enrichment jobs for large domain lists.
  name: CompanyEnrich Company / Bulk Enrichment API
  slug: companyenrich-company-bulk-enrichment-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Enrich company data by domain, properties, or in batch. Get company details by ID.
  name: CompanyEnrich Company / Enrichment API
  slug: companyenrich-company-enrichment-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Search companies by filters with pagination and cursor scrolling.
  name: CompanyEnrich Company / Search API
  slug: companyenrich-company-search-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: The Company / Search Export API from CompanyEnrich — 2 operation(s) for company / search export.
  name: CompanyEnrich Company / Search Export API
  slug: companyenrich-company-search-export-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for looking up geographic data including regions, countries, states, and cities.
  name: CompanyEnrich Geo API
  slug: companyenrich-geo-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for listing available industry classifications used in company search filters.
  name: CompanyEnrich Industries API
  slug: companyenrich-industries-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for looking up keywords used in company search filters.
  name: CompanyEnrich Keywords API
  slug: companyenrich-keywords-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Resolve work email addresses for individual people in realtime or background jobs.
  name: CompanyEnrich People / Enrichment API
  slug: companyenrich-people-enrichment-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Search people by various criteria with page-based or cursor-based pagination.
  name: CompanyEnrich People / Search API
  slug: companyenrich-people-search-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: The People / Search Export API from CompanyEnrich — 2 operation(s) for people / search export.
  name: CompanyEnrich People / Search Export API
  slug: companyenrich-people-search-export-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for looking up job positions and titles.
  name: CompanyEnrich Positions API
  slug: companyenrich-positions-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for looking up technologies used in company search filters.
  name: CompanyEnrich Technologies API
  slug: companyenrich-technologies-api
- baseURL: https://api.companyenrich.com
  baseurl_source: declared
  description: Endpoints for retrieving information about the authenticated user, including credit balance and account details.
  name: CompanyEnrich User API
  slug: companyenrich-user-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/companyenrich/capabilities/companyenrich-capability-edges.yml
  title: CompanyEnrich Business Capability Map
  type: CapabilityMap
  url: capabilities/companyenrich-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/companyenrich/mcp/companyenrich-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/companyenrich-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/companyenrich/agentic-access/companyenrich-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companyenrich-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/companyenrich/rules/companyenrich-rules.yml
  title: ''
  type: Spectral
  url: rules/companyenrich-rules.yml
- group: design
  href: https://artifacts.apis.io/companyenrich/json-ld/companyenrich-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/companyenrich-context.jsonld
- group: design
  href: https://artifacts.apis.io/companyenrich/vocabulary/companyenrich-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/companyenrich-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/companyenrich/data-model/companyenrich-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companyenrich-data-model.yml
- group: design
  href: https://artifacts.apis.io/companyenrich/errors/companyenrich-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companyenrich-problem-types.yml
- group: design
  href: https://artifacts.apis.io/companyenrich/conformance/companyenrich-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companyenrich-conformance.yml
- group: build
  href: https://artifacts.apis.io/companyenrich/packages/companyenrich-packages.yml
  title: ''
  type: SDKs
  url: packages/companyenrich-packages.yml
- group: build
  href: https://artifacts.apis.io/companyenrich/packages/companyenrich-packages.yml
  title: ''
  type: Packages
  url: packages/companyenrich-packages.yml
- group: commercial
  href: https://artifacts.apis.io/companyenrich/finops/companyenrich-finops.yml
  title: ''
  type: FinOps
  url: finops/companyenrich-finops.yml
- group: auth
  href: https://artifacts.apis.io/companyenrich/well-known/companyenrich-companyenrich-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/companyenrich-companyenrich-security.txt
- group: operate
  href: https://artifacts.apis.io/companyenrich/rate-limits/companyenrich-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companyenrich-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/companyenrich/plans/companyenrich-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companyenrich-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://companyenrich.com/trust
- group: auth
  href: https://artifacts.apis.io/companyenrich/authentication/companyenrich-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companyenrich-authentication.yml
- group: agent
  href: https://artifacts.apis.io/companyenrich/llms/companyenrich-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companyenrich-llms.txt
- group: other
  href: https://artifacts.apis.io/companyenrich/a2a/companyenrich-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/companyenrich-a2a.yml
- group: agent
  href: https://artifacts.apis.io/companyenrich/mcp/companyenrich-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/companyenrich-mcp.yml
- group: agent
  href: https://artifacts.apis.io/companyenrich/well-known/companyenrich-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/companyenrich-well-known.yml
- group: other
  href: https://artifacts.apis.io/companyenrich/hosts/companyenrich-hosts.yml
  title: ''
  type: Hosts
  url: hosts/companyenrich-hosts.yml
- group: other
  href: https://artifacts.apis.io/companyenrich/vendors/companyenrich-vendors.yml
  title: ''
  type: Vendors
  url: vendors/companyenrich-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companyenrich.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.companyenrich.com
- group: operate
  title: ''
  type: StatusPage
  url: https://companyenrich.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companyenrich.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://companyenrich.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/companyenrich
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.companyenrich.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://companyenrich.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.companyenrich.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/companyenrich/security/companyenrich-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/companyenrich-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/companyenrich/security/companyenrich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companyenrich-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://companyenrich.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.companyenrich.com
- group: start
  title: ''
  type: SignUp
  url: https://app.companyenrich.com
- group: start
  title: ''
  type: Login
  url: https://app.companyenrich.com
- group: build
  title: '@companyenrich/sdk (JavaScript/TypeScript)'
  type: SDK
  url: https://github.com/CompanyEnrich/companyenrich-js-sdk
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/CompanyEnrich/skill
- group: docs
  title: ''
  type: APIReference
  url: https://docs.companyenrich.com/reference
- group: commercial
  href: https://artifacts.apis.io/companyenrich/terms/companyenrich-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/companyenrich-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/companyenrich/privacy/companyenrich-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/companyenrich-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/companyenrich/eligibility/companyenrich-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/companyenrich-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/companyenrich/data-license/companyenrich-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/companyenrich-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/companyenrich/skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://companyenrich.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.companyenrich.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.companyenrich.com/.well-known/skills/index.json
created: '2026-10-05'
description: CompanyEnrich provides real-time B2B company and people data APIs for AI agents, GTM teams and platforms. Its v2 REST API at api.companyenrich.com covers company enrichment by domain or properties, company search with filters, semantic and lookalike search, people search and enrichment, reverse email lookup, work email finding, workforce and headcount data, bulk and batch jobs, and reference lookups for industries, geography, keywords, technologies and positions. The website also markets Jobs and Ad Intelligence APIs. Access is credit-based (Starter, Pro and Scale plans with a free trial), and a hosted MCP server at mcp.companyenrich.com plus a local npm MCP package expose the data to AI agents.
finops:
- has_sources: true
  method: derived
  name: CompanyEnrich Finops
  primary_unit: subscription
  service_category: ''
  slug: companyenrich-finops
  template: false
image: https://companyenrich.com/og/index-og.png
json_schemas:
- name: BatchStatusResponse
  property_count: 12
  slug: companyenrich-batch-status-response
- name: CompanyEnrichV2Request
  property_count: 8
  slug: companyenrich-company-enrich-v2-request
- name: CompanyResponse
  property_count: 22
  slug: companyenrich-company-response
- name: CompanyWorkforceResponse2
  property_count: 10
  slug: companyenrich-company-workforce-response2
- name: PersonResponse
  property_count: 13
  slug: companyenrich-person-response
- name: PersonSearchExportRequest
  property_count: 5
  slug: companyenrich-person-search-export-request
jsonld:
- class_count: 120
  name: Companyenrich Context
  property_count: 181
  slug: companyenrich-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.companyenrich.com requiring OAuth; 12 tools listed.
  name: CompanyEnrich MCP Server
  slug: companyenrich-mcp-server
modified: '2026-12-02'
name: CompanyEnrich
nav: Providers
network: true
overview: 'CompanyEnrich publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Batches API, Company / Bulk Enrichment API, Company / Enrichment API, and 11 more. Tagged areas include Company, B2B, Data, Data Enrichment, and Artificial Intelligence.


  The CompanyEnrich catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompanyEnrich''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 42 more developer resources.'
plans:
- name: CompanyEnrich Plans Pricing
  plan_count: 3
  slug: companyenrich-plans-pricing
- name: CompanyEnrich Price Estimates
  plan_count: 0
  slug: companyenrich-price-estimates
random_paper: 32
rate_limits:
- limit_count: 2
  name: CompanyEnrich Rate Limits
  slug: companyenrich-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: CompanyEnrich API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 7
  slug: companyenrich-rules
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.96
  coverage:
    artifact_dirs: 33
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 59.8
    discoverability: 90.0
    operational_transparency: 61.9
  previous_composite: 67.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/companyenrich/companyenrich-2026-11-03T124953.png
security:
- kind: authentication
  name: CompanyEnrich Authentication
  slug: companyenrich-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CompanyEnrich Domain Security
  slug: companyenrich-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CompanyEnrich Trust Center
  slug: companyenrich-trust-center
  summary_line: GDPR
slug: companyenrich
tags:
- Company
- B2B
- Data
- Data Enrichment
- Artificial Intelligence
website: https://companyenrich.com
---
