---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 7
  name: Parse Agentic Access
  operation_count: 22
  slug: parse-bot-agentic-access
  summary_line: 22 operations · 10 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, JSON-RPC 2.0) exposing platform tools to find, build, call and manage Parse APIs; authenticated with OAuth 2.1 + PKCE or an X-API-Key header.
  name: Parse MCP Server
  slug: parse-mcp-server
- baseURL: https://api.parse.bot
  baseurl_source: declared
  description: Create and manage scraping APIs
  name: Parse Dispatch API
  slug: parse-bot-dispatch-api
- baseURL: https://api.parse.bot
  baseurl_source: declared
  description: Call the endpoints of an API you've built — the most common operation
  name: Parse Execute API
  slug: parse-bot-execute-api
- baseURL: https://api.parse.bot
  baseurl_source: declared
  description: Export API specs in standard formats
  name: Parse Export API
  slug: parse-bot-export-api
- baseURL: https://api.parse.bot
  baseurl_source: declared
  description: Browse and search the public marketplace of pre-built APIs (no auth required)
  name: Parse Marketplace API
  slug: parse-bot-marketplace-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/parse-bot/agentic-access/parse-bot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parse-bot-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/parse-bot/rate-limits/parse-bot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parse-bot-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/rules/parse-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/parse-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/json-ld/parse-bot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parse-bot-context.jsonld
- group: design
  href: https://artifacts.apis.io/parse-bot/vocabulary/parse-bot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parse-bot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parse-bot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/data-model/parse-bot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parse-bot-data-model.yml
- group: build
  href: https://artifacts.apis.io/parse-bot/cli/parse-bot-cli.yml
  title: ''
  type: CLI
  url: cli/parse-bot-cli.yml
- group: operate
  href: https://artifacts.apis.io/parse-bot/changelog/parse-bot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parse-bot-changelog.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/conventions/parse-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parse-bot-conventions.yml
- group: auth
  href: https://artifacts.apis.io/parse-bot/authentication/parse-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parse-bot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parse-bot/scopes/parse-bot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parse-bot-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://parse.bot/
- group: design
  href: https://artifacts.apis.io/parse-bot/lifecycle/parse-bot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parse-bot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/errors/parse-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parse-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parse-bot/conformance/parse-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parse-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parse-bot/llms/parse-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parse-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/parse-bot/a2a/parse-bot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parse-bot-a2a.yml
- group: build
  href: https://artifacts.apis.io/parse-bot/mcp/parse-bot-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parse-bot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parse-bot/mcp/parse-bot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parse-bot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parse-bot/well-known/parse-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parse-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/parse-bot/hosts/parse-bot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parse-bot-hosts.yml
- group: build
  href: https://artifacts.apis.io/parse-bot/integrations/parse-bot-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parse-bot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parse-bot/vendors/parse-bot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parse-bot-vendors.yml
- group: build
  href: https://artifacts.apis.io/parse-bot/packages/parse-bot-packages.yml
  title: ''
  type: SDKs
  url: packages/parse-bot-packages.yml
- group: build
  href: https://artifacts.apis.io/parse-bot/packages/parse-bot-packages.yml
  title: ''
  type: Packages
  url: packages/parse-bot-packages.yml
- group: company
  title: ''
  type: Website
  url: https://parse.bot
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parse.bot/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parse.bot/api-reference/dispatch/create-a-new-api-from-a-url
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parse.bot/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://docs.parse.bot/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://parse.bot/pricing
- group: start
  title: ''
  type: Login
  url: https://parse.bot/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parse.bot/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parse.bot/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parse.bot/
- group: operate
  title: ''
  type: ChangeLog
  url: https://parse.bot/changelog
- group: build
  title: ''
  type: SDK
  url: https://docs.parse.bot/sdk
- group: auth
  href: https://artifacts.apis.io/parse-bot/security/parse-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parse-bot-domain-security.yml
created: '2026-12-23'
description: 'Parse (Parse Internet Inc., parse.bot, a Y Combinator-backed company) turns any website into a structured, callable API: submit a URL and an agent builds typed scraper endpoints, which can then be revised in natural language, kept current with upstream updates, exported as OpenAPI or MCP tools, and called over REST, a hosted MCP server, or a generated Python SDK. A public marketplace of pre-built site APIs can be searched, subscribed to or forked. Parse announced it is shutting down on December 14, 2026 and the platform stays online until January 15, 2027.'
image: https://parse.bot/opengraph-image?d1ae37565a68ba91
json_schemas:
- name: DispatchRequest
  property_count: 5
  slug: parse-bot-dispatch-request
- name: DispatchResponse
  property_count: 4
  slug: parse-bot-dispatch-response
- name: MarketplaceDetail
  property_count: 14
  slug: parse-bot-marketplace-detail
- name: RevisionRequest
  property_count: 2
  slug: parse-bot-revision-request
- name: ScraperRunResponse
  property_count: 3
  slug: parse-bot-scraper-run-response
- name: TaskDetail
  property_count: 22
  slug: parse-bot-task-detail
jsonld:
- class_count: 19
  name: Parse Bot Context
  property_count: 66
  slug: parse-bot-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.parse.bot over streamable HTTP requiring OAuth; 13 tools listed.
  name: Parse MCP Server
  slug: parse-mcp-server
modified: '2026-12-23'
name: Parse
nav: Providers
network: true
overview: 'Parse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Dispatch API, Execute API, Export API, and 2 more. Tagged areas include Company, Web Scraping, Data Extraction, API Generation, and MCP.


  The Parse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parse''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: Parse Plans Pricing
  plan_count: 0
  slug: parse-bot-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Parse Rate Limits
  slug: parse-bot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Parse API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: parse-bot-rules
scopes:
- name: Parse Scopes
  scope_count: 1
  slug: parse-bot-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 64.3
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
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parse Authentication
  slug: parse-bot-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Parse Domain Security
  slug: parse-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: build-an-api-from-a-url
  slug: parse-bot-build-an-api-from-a-url
  url: https://artifacts.apis.io/parse-bot/skills/parse-bot-build-an-api-from-a-url.md
- name: call-a-generated-endpoint
  slug: parse-bot-call-a-generated-endpoint
  url: https://artifacts.apis.io/parse-bot/skills/parse-bot-call-a-generated-endpoint.md
- name: keep-an-api-current
  slug: parse-bot-keep-an-api-current
  url: https://artifacts.apis.io/parse-bot/skills/parse-bot-keep-an-api-current.md
- name: reuse-a-marketplace-api
  slug: parse-bot-reuse-a-marketplace-api
  url: https://artifacts.apis.io/parse-bot/skills/parse-bot-reuse-a-marketplace-api.md
slug: parse-bot
tags:
- Company
- Web Scraping
- Data Extraction
- API Generation
- MCP
- AI Agents
- Marketplace
website: https://parse.bot
---
