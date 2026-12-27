---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://polyrama.io/api/v1
  baseurl_source: declared
  description: 'Versioned REST surface over Polymarket and Kalshi data: market list and detail by YES/NO token id, trader leaderboards and wallet detail, unusual-activity signals, configured bots and the full dashboa'
  name: Polyrama REST API
  slug: polyrama-rest-api
- description: Official Model Context Protocol server, distributed on npm as @polyrama/mcp and run locally over stdio with a Polyrama API token. Its polyrama_* tools wrap the /api/v1 REST surface for searching marke
  name: Polyrama MCP Server
  slug: polyrama-mcp-server
artifact_total: 20
asyncapis:
- description: ''
  name: Polyrama Io Signal Webhooks
  slug: polyrama-io-signal-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/polyrama-io/rate-limits/polyrama-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polyrama-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/rules/polyrama-io-rules.yml
  title: ''
  type: Spectral
  url: rules/polyrama-io-rules.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/json-ld/polyrama-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polyrama-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/polyrama-io/vocabulary/polyrama-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polyrama-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polyrama-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/asyncapi/polyrama-io-signal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/polyrama-io-signal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/data-model/polyrama-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polyrama-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/conventions/polyrama-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polyrama-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Polyrama/mcp/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/polyrama-io/security/polyrama-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polyrama-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polyrama-io/authentication/polyrama-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polyrama-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/lifecycle/polyrama-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polyrama-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polyrama-io/conformance/polyrama-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polyrama-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polyrama-io/llms/polyrama-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polyrama-io-llms.txt
- group: build
  href: https://artifacts.apis.io/polyrama-io/mcp/polyrama-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/polyrama-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/polyrama-io/mcp/polyrama-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polyrama-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/polyrama-io/hosts/polyrama-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polyrama-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/polyrama-io/integrations/polyrama-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polyrama-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polyrama-io/vendors/polyrama-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polyrama-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/polyrama-io/packages/polyrama-io-packages.yml
  title: ''
  type: SDKs
  url: packages/polyrama-io-packages.yml
- group: build
  href: https://artifacts.apis.io/polyrama-io/packages/polyrama-io-packages.yml
  title: ''
  type: Packages
  url: packages/polyrama-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://polyrama.io/
- group: docs
  title: ''
  type: Documentation
  url: https://polyrama.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://polyrama.io/api
- group: company
  title: ''
  type: Blog
  url: https://polyrama.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://polyrama.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Polyrama
- group: start
  title: ''
  type: Login
  url: https://polyrama.io/login?next=/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polyrama.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polyrama.io/privacy
- group: company
  title: ''
  type: About
  url: https://polyrama.io/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://polyrama.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/polyrama-io/security/polyrama-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyrama-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://polyrama.io/privacy
created: '2026-12-25'
description: 'Polyrama is a real-time analytics terminal for the Polymarket and Kalshi prediction markets: live odds, 24h movers, cross-venue arbitrage and yield scanners, on-chain trader leaderboards, whale and price-jolt signals, and probability, Kelly and arbitrage calculators. It exposes a versioned, token-authenticated REST API at /api/v1 that normalizes both venues into one schema, signal webhooks (Discord, Slack, Telegram, generic HTTPS), and an official MCP server published to npm as @polyrama/mcp. It is a data-only research service; trading and live execution are disabled.'
image: https://polyrama.io/static/og-image.png
json_schemas:
- name: GetApiWebhooksResponse
  property_count: 1
  slug: polyrama-io-get-api-webhooks-response
- name: PatchApiWebhooksIdRequest
  property_count: 3
  slug: polyrama-io-patch-api-webhooks-id-request
- name: PatchApiWebhooksIdResponse
  property_count: 1
  slug: polyrama-io-patch-api-webhooks-id-response
- name: PostApiWebhooksRequest
  property_count: 4
  slug: polyrama-io-post-api-webhooks-request
- name: PostApiWebhooksResponse
  property_count: 1
  slug: polyrama-io-post-api-webhooks-response
- name: PostBacktestsRequest
  property_count: 3
  slug: polyrama-io-post-backtests-request
jsonld:
- class_count: 6
  name: Polyrama Io Context
  property_count: 9
  slug: polyrama-io-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 10 tools listed.
  name: Polyrama MCP Server
  slug: io-github-polyrama-mcp
modified: '2026-12-25'
name: Polyrama
nav: Providers
network: true
overview: 'Polyrama is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Prediction Markets, Polymarket, Kalshi, and Market Data.


  The Polyrama catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Polyrama''s developer surface includes authentication, documentation, API reference, engineering blog, and 30 more developer resources.'
plans:
- name: Polyrama Plans Pricing
  plan_count: 0
  slug: polyrama-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Polyrama Rate Limits
  slug: polyrama-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Polyrama API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: polyrama-io-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 20.6
      score: 36.0
      weight: 0.15
    base: 36.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 39.0
    discoverability: 71.7
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 36.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Polyrama Authentication
  slug: polyrama-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Polyrama Domain Security
  slug: polyrama-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Polyrama Vulnerability Disclosure
  slug: polyrama-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: polyrama-io-inspect-trader
  slug: polyrama-io-inspect-trader
  url: https://artifacts.apis.io/polyrama-io/skills/polyrama-io-inspect-trader.md
- name: polyrama-io-monitor-signals
  slug: polyrama-io-monitor-signals
  url: https://artifacts.apis.io/polyrama-io/skills/polyrama-io-monitor-signals.md
- name: polyrama-io-research-market-movers
  slug: polyrama-io-research-market-movers
  url: https://artifacts.apis.io/polyrama-io/skills/polyrama-io-research-market-movers.md
slug: polyrama-io
tags:
- Company
- Prediction Markets
- Polymarket
- Kalshi
- Market Data
- Analytics
- MCP
- Trading Signals
website: https://polyrama.io/
---
