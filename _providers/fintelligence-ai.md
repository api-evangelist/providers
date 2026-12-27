---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Fintelligence Agentic Access
  operation_count: 5
  slug: fintelligence-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server (ai.fintelligence/screening) giving AI agents sanctions, PEP, criminal watchlist and adverse media screening, company due diligence from national registers, and ongoi
  name: Fintelligence Screening MCP Server
  slug: screening-mcp-server
- description: Remote Streamable HTTP MCP server (ai.fintelligence/docs) that searches and fetches the Fintelligence API, developer and product documentation, with no key required.
  name: Fintelligence Documentation MCP Server
  slug: docs-mcp-server
- baseURL: https://online.fintelligence.ai
  baseurl_source: declared
  description: Criminal watchlist search across FBI, Interpol, Europol and national police wanted lists.
  name: Fintelligence Criminal API
  slug: fintelligence-ai-criminal-api
- baseURL: https://online.fintelligence.ai
  baseurl_source: declared
  description: Politically Exposed Persons search across parliaments and Wikidata.
  name: Fintelligence PEPs API
  slug: fintelligence-ai-peps-api
- baseURL: https://online.fintelligence.ai
  baseurl_source: declared
  description: Asynchronous entity reputation analysis.
  name: Fintelligence Query API
  slug: fintelligence-ai-query-api
- baseURL: https://online.fintelligence.ai
  baseurl_source: declared
  description: Sanctions screening across OFAC, EU, UN, UK HMT, and 15+ other lists.
  name: Fintelligence Sanctions API
  slug: fintelligence-ai-sanctions-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/fintelligence-ai/agentic-access/fintelligence-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fintelligence-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fintelligence-ai/rate-limits/fintelligence-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fintelligence-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/rules/fintelligence-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fintelligence-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/json-ld/fintelligence-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintelligence-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/vocabulary/fintelligence-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintelligence-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fintelligence-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/data-model/fintelligence-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintelligence-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/conventions/fintelligence-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fintelligence-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/conventions/fintelligence-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fintelligence-ai-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://fintelligence.ai/api-docs#versioning
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/lifecycle/fintelligence-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fintelligence-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/errors/fintelligence-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintelligence-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/errors/fintelligence-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintelligence-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fintelligence-ai/conformance/fintelligence-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintelligence-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintelligence-ai/llms/fintelligence-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintelligence-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/fintelligence-ai/mcp/fintelligence-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fintelligence-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fintelligence-ai/mcp/fintelligence-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fintelligence-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fintelligence-ai/well-known/fintelligence-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintelligence-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fintelligence-ai/hosts/fintelligence-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fintelligence-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fintelligence-ai/scopes/fintelligence-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fintelligence-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fintelligence-ai/authentication/fintelligence-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintelligence-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fintelligence-ai/security/fintelligence-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintelligence-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintelligence.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fintelligence.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fintelligence.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://fintelligence.ai/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fintelligence.ai/developers#quickstart
- group: start
  title: ''
  type: Login
  url: https://online.fintelligence.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fintelligence.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://lv.linkedin.com/company/fintelligence-sia
- group: other
  title: ''
  type: APICatalog
  url: https://fintelligence.ai/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fintelligence.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://fintelligence.ai/privacy
created: '2026-12-24'
description: 'Fintelligence (SIA "Fintelligence", Riga, Latvia) screens people and companies for AML/KYC compliance: sanctions lists (OFAC, EU, UN, UK and others), politically exposed persons, criminal and law-enforcement watchlists, and AI adverse media screening that searches the web and news, reads and classifies each source and summarises it in a profile and PDF report. It is offered through a web app, a REST API with per-user API keys or OAuth 2.0 for AI agents, and remote Streamable HTTP MCP servers for screening and for its documentation.'
image: https://fintelligence.ai/images/og-image.jpg
json_schemas:
- name: QueryCreateRequest
  property_count: 29
  slug: fintelligence-ai-query-create-request
jsonld:
- class_count: 4
  name: Fintelligence Ai Context
  property_count: 31
  slug: fintelligence-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at online.fintelligence.ai requiring OAuth; 15 tools listed.
  name: Fintelligence MCP Server
  slug: ai-fintelligence-screening
modified: '2026-12-24'
name: Fintelligence
nav: Providers
network: true
overview: 'Fintelligence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Criminal API, PEPs API, Query API, and 3 more. Tagged areas include Company, AML, KYC, Sanctions Screening, and PEP Screening.


  The Fintelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fintelligence''s developer surface includes authentication, documentation, API reference, getting-started guide, and 29 more developer resources.'
plans:
- name: Fintelligence Plans Pricing
  plan_count: 0
  slug: fintelligence-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Fintelligence Rate Limits
  slug: fintelligence-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Fintelligence API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: fintelligence-ai-rules
scopes:
- name: Fintelligence Scopes
  scope_count: 1
  slug: fintelligence-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fintelligence Authentication
  slug: fintelligence-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Fintelligence Domain Security
  slug: fintelligence-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: adverse-media-screening
  slug: fintelligence-ai-adverse-media-screening
  url: https://artifacts.apis.io/fintelligence-ai/skills/fintelligence-ai-adverse-media-screening.md
- name: screen-entity
  slug: fintelligence-ai-screen-entity
  url: https://artifacts.apis.io/fintelligence-ai/skills/fintelligence-ai-screen-entity.md
slug: fintelligence-ai
tags:
- Company
- AML
- KYC
- Sanctions Screening
- PEP Screening
- Adverse Media
- Compliance
- RegTech
- MCP
website: https://fintelligence.ai/
---
