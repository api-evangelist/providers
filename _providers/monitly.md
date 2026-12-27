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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Monitly Agentic Access
  operation_count: 5
  slug: monitly-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://monit.ly/api
  baseurl_source: declared
  description: Unified JSON API for official statistics and economic indicators from Eurostat, World Bank, OECD, IMF, WHO and national statistical offices. Search the dataset catalog, read dataset metadata, pull tim
  name: Monitly API
  slug: monitly-api
- description: Remote Model Context Protocol server (Streamable HTTP) for AI agents to search the Monitly dataset catalog, inspect coverage, pull series and export data. The keyed endpoint is https://monit.ly/api/mc
  name: Monitly MCP Server
  slug: monitly-mcp-server
artifact_total: 23
common:
- group: operate
  href: https://artifacts.apis.io/monitly/rate-limits/monitly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monitly-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/monitly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monitly/conventions/monitly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/monitly-conventions.yml
- group: design
  href: https://artifacts.apis.io/monitly/conventions/monitly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monitly-conventions.yml
- group: design
  href: https://artifacts.apis.io/monitly/errors/monitly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monitly-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/monitly/agentic-access/monitly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monitly-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/monitly/finops/monitly-finops.yml
  title: ''
  type: FinOps
  url: finops/monitly-finops.yml
- group: build
  href: https://artifacts.apis.io/monitly/integrations/monitly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/monitly-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/monitly/authentication/monitly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monitly-authentication.yml
- group: other
  title: ''
  type: APICatalog
  url: https://monit.ly/.well-known/api-catalog
- group: agent
  title: ''
  type: AgentSkills
  url: https://monit.ly/.well-known/skills/index.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://monit.ly/llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://monit.ly/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/monitly/plans/monitly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monitly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/monitly/rules/monitly-rules.yml
  title: ''
  type: Spectral
  url: rules/monitly-rules.yml
- group: design
  href: https://artifacts.apis.io/monitly/json-ld/monitly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monitly-context.jsonld
- group: design
  href: https://artifacts.apis.io/monitly/vocabulary/monitly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monitly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monitly/data-model/monitly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monitly-data-model.yml
- group: design
  href: https://artifacts.apis.io/monitly/conformance/monitly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monitly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monitly/llms/monitly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monitly-llms.txt
- group: agent
  href: https://artifacts.apis.io/monitly/mcp/monitly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/monitly-mcp.yml
- group: auth
  href: https://artifacts.apis.io/monitly/well-known/monitly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/monitly-security.txt
- group: agent
  href: https://artifacts.apis.io/monitly/well-known/monitly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monitly-well-known.yml
- group: other
  href: https://artifacts.apis.io/monitly/hosts/monitly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monitly-hosts.yml
- group: other
  href: https://artifacts.apis.io/monitly/vendors/monitly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monitly-vendors.yml
- group: build
  href: https://artifacts.apis.io/monitly/packages/monitly-packages.yml
  title: ''
  type: SDKs
  url: packages/monitly-packages.yml
- group: build
  href: https://artifacts.apis.io/monitly/packages/monitly-packages.yml
  title: ''
  type: Packages
  url: packages/monitly-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://monit.ly/status
- group: auth
  href: https://artifacts.apis.io/monitly/security/monitly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/monitly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/monitly/security/monitly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monitly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monit.ly
- group: docs
  title: ''
  type: Documentation
  url: https://monit.ly/api-docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://monit.ly/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://monit.ly/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://monit.ly/mcp-docs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ContentWriterco/Monitly-MCP
- group: start
  title: ''
  type: GettingStarted
  url: https://monit.ly/researcher
- group: operate
  title: ''
  type: Support
  url: https://monit.ly/contact
- group: company
  title: ''
  type: Blog
  url: https://monit.ly/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://monit.ly/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monit.ly/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monit.ly/privacy
- group: commercial
  href: https://artifacts.apis.io/monitly/terms/monitly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monitly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monitly/privacy/monitly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monitly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monitly/eligibility/monitly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monitly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monitly/ai-preferences/monitly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monitly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monitly/data-license/monitly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monitly-data-license.yml
created: '2026-10-08'
description: Monitly, operated by Content Writer sp. z o.o., is a live data platform that aggregates official statistics and economic indicators from Eurostat, World Bank, OECD, IMF, WHO and national statistical offices across 150+ countries. It publishes one unified JSON REST API (OpenAPI 3.0.3 at monit.ly/openapi/v1.yaml), a remote MCP server for AI agents with a keyless public endpoint, an agent skill, llms.txt and an RFC 9727 API catalog, alongside dashboards, AI-assisted dataset selection and chart generation.
finops:
- has_sources: true
  method: derived
  name: Monitly Finops
  primary_unit: subscription
  service_category: ''
  slug: monitly-finops
  template: false
image: https://monit.ly/og.png
json_schemas:
- name: DatasetMeta
  property_count: 12
  slug: monitly-dataset-meta
- name: GetApiDatasetsIdResponse
  property_count: 2
  slug: monitly-get-api-datasets-id-response
- name: GetApiDatasetsResponse
  property_count: 2
  slug: monitly-get-api-datasets-response
- name: Pagination
  property_count: 4
  slug: monitly-pagination
- name: PostApiChartsGeneratePngRequest
  property_count: 9
  slug: monitly-post-api-charts-generate-png-request
- name: PostApiChartsGeneratePngResponse
  property_count: 2
  slug: monitly-post-api-charts-generate-png-response
- name: PostApiMcpRequest
  property_count: 3
  slug: monitly-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 2
  slug: monitly-post-api-mcp-response
- name: SeriesBlock
  property_count: 3
  slug: monitly-series-block
jsonld:
- class_count: 7
  name: Monitly Context
  property_count: 20
  slug: monitly-context
layout: provider
mcp_servers:
- description: Remote MCP server at monit.ly requiring an API key.
  name: Monitly MCP Server
  slug: monitly-mcp-yml
modified: '2026-12-03'
name: Monitly
nav: Providers
network: true
overview: 'Monitly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Data, Statistics, Dashboards, and Data Platform.


  The Monitly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Monitly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Monitly Plans Pricing
  plan_count: 3
  slug: monitly-plans-pricing
- name: Monitly Price Estimates
  plan_count: 0
  slug: monitly-price-estimates
random_paper: 20
rate_limits:
- limit_count: 3
  name: Monitly Rate Limits
  slug: monitly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Monitly API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: monitly-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.65
  coverage:
    artifact_dirs: 35
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.9
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 69.8
    discoverability: 91.7
    operational_transparency: 61.9
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monitly/monitly-2026-11-03T135836.png
security:
- kind: authentication
  name: Monitly Authentication
  slug: monitly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Monitly Domain Security
  slug: monitly-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Monitly Vulnerability Disclosure
  slug: monitly-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: monitly
  slug: monitly
  url: https://artifacts.apis.io/monitly/skills/monitly.md
slug: monitly
tags:
- Company
- Data
- Statistics
- Dashboards
- Data Platform
- Market Research
website: https://monit.ly
---
