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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Search API for performing queries and retrieving contextual data.
  name: Search API
  slug: search
- baseURL: https://api.kirha.com
  baseurl_source: declared
  description: 'Kirha API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kirha API
  slug: kirha-com-api
artifact_total: 14
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kirha.com/search-api/api-reference/post-search
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kirha.com/index.mdx
- group: design
  href: https://artifacts.apis.io/kirha-com/rules/kirha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kirha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kirha-com/json-ld/kirha-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kirha-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kirha-com/vocabulary/kirha-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kirha-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kirha-com/data-model/kirha-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kirha-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/kirha-com/cli/kirha-com-cli.yml
  title: ''
  type: CLI
  url: cli/kirha-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/kirha-com/authentication/kirha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kirha-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kirha-com/conformance/kirha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kirha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kirha-com/llms/kirha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kirha-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kirha-com/mcp/kirha-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kirha-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kirha-com/well-known/kirha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kirha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kirha-com/hosts/kirha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kirha-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://kirha.com/playground/opensas
- group: start
  title: ''
  type: Login
  url: https://app.kirha.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kirha-ai
- group: auth
  href: https://artifacts.apis.io/kirha-com/security/kirha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kirha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kirha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kirha.com/
- group: operate
  title: ''
  type: Support
  url: https://kirha.com/contact
- group: company
  title: ''
  type: Blog
  url: https://kirha.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kirha.com/terms-of-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kirha-ai/kirha-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kirha-ai/opensas
coverage:
  checked: '2026-11-13'
  detail: Documentation pages provide API reference but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.kirha.com/search-api/api-reference/post-search
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kirha provides AI agents with contextual data from over 800 tools and 50 trusted data sources. Their platform offers a unified API that enables agents to retrieve accurate information across domains such as research, healthcare, finance, and more. By aggregating and normalizing data, Kirha helps developers build smarter applications with reduced token usage and higher relevance.
image: https://kirha.com/og.png
json_schemas:
- name: GetAccountBalanceResponse
  property_count: 3
  slug: kirha-com-get-account-balance-response
- name: PostAccountTopupRequest
  property_count: 3
  slug: kirha-com-post-account-topup-request
- name: PostAccountTopupResponse
  property_count: 3
  slug: kirha-com-post-account-topup-response
- name: PostSearchV1PlanRequest
  property_count: 6
  slug: kirha-com-post-search-v1-plan-request
- name: PostSearchV1PlanResponse
  property_count: 6
  slug: kirha-com-post-search-v1-plan-response
- name: PostSearchV1PlanRunResponse
  property_count: 4
  slug: kirha-com-post-search-v1-plan-run-response
jsonld:
- class_count: 18
  name: Kirha Com Context
  property_count: 28
  slug: kirha-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kirha.com.
  name: Kirha MCP Server
  slug: kirha-com-mcp-yml
modified: '2026-11-13'
name: Kirha
nav: Providers
network: true
overview: 'Kirha is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Aggregation, Contextual Search, Developer Tools, and Platform.


  The Kirha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kirha''s developer surface includes API reference, getting-started guide, CLI, authentication, sandbox, documentation, support, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Kirha API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: kirha-com-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 34.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 69.1
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kirha-com/kirha-com-2026-12-08T223052.png
security:
- kind: authentication
  name: Kirha Authentication
  slug: kirha-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kirha Domain Security
  slug: kirha-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: kirha-com-skill
  slug: kirha-com-skill
  url: https://artifacts.apis.io/kirha-com/skills/kirha-com-skill.md
slug: kirha-com
tags:
- Artificial Intelligence
- Data Aggregation
- Contextual Search
- Developer Tools
- Platform
website: https://kirha.com/
---
