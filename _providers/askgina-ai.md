---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ask Gina Agentic Access
  operation_count: 4
  slug: askgina-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: 'Read-only remote MCP server (Streamable HTTP) for market research and account visibility across spot tokens, Polymarket prediction markets and Hyperliquid perpetuals: prices, charts, market discovery,'
  name: Gina Read MCP
  slug: gina-read-mcp
- description: 'Write-access (Degen mode) remote MCP servers, one per venue, that place orders and move funds on behalf of a signed-in user: Spot swaps, transfers, liquidity operations and scheduling; Polymarket pred'
  name: Gina Execution MCP (Spot, Predictions, Perps)
  slug: execution-mcp
- baseURL: https://cyber.askgina.ai
  baseurl_source: declared
  description: The Archive.json API from Ask Gina, for archive.json.
  name: Ask Gina Archive.json API
  slug: askgina-ai-archive-json-api
- baseURL: https://cyber.askgina.ai
  baseurl_source: declared
  description: The Data Hot.json API from Ask Gina, for data hot.json.
  name: Ask Gina Data Hot.json API
  slug: askgina-ai-data-hot-json-api
- baseURL: https://cyber.askgina.ai
  baseurl_source: declared
  description: The Data.json API from Ask Gina, for data.json.
  name: Ask Gina Data.json API
  slug: askgina-ai-data-json-api
- baseURL: https://cyber.askgina.ai
  baseurl_source: declared
  description: The Search API from Ask Gina, for search.
  name: Ask Gina Search API
  slug: askgina-ai-search-api
artifact_total: 21
asyncapis:
- description: ''
  name: Askgina Ai Prediction Events Webhooks
  slug: askgina-ai-prediction-events-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/askgina-ai/agentic-access/askgina-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askgina-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/askgina-ai/rate-limits/askgina-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/askgina-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/askgina-ai/plans/askgina-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askgina-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/rules/askgina-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/askgina-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/json-ld/askgina-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/askgina-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/askgina-ai/vocabulary/askgina-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askgina-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/askgina-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/asyncapi/askgina-ai-prediction-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/askgina-ai-prediction-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/data-model/askgina-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askgina-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/askgina-ai/cli/askgina-ai-cli.yml
  title: ''
  type: CLI
  url: cli/askgina-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/conventions/askgina-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/askgina-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/conventions/askgina-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askgina-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/askgina-ai/authentication/askgina-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askgina-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/askgina-ai/scopes/askgina-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/askgina-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/lifecycle/askgina-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/askgina-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/errors/askgina-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askgina-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askgina-ai/conformance/askgina-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askgina-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/askgina-ai/llms/askgina-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askgina-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/askgina-ai/a2a/askgina-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/askgina-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/askgina-ai/mcp/askgina-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/askgina-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/askgina-ai/mcp/askgina-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askgina-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askgina-ai/well-known/askgina-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askgina-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/askgina-ai/hosts/askgina-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/askgina-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/askgina-ai/integrations/askgina-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/askgina-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/askgina-ai/vendors/askgina-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/askgina-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/askgina-ai/packages/askgina-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/askgina-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/askgina-ai/packages/askgina-ai-packages.yml
  title: ''
  type: Packages
  url: packages/askgina-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/askgina-ai/security/askgina-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askgina-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askgina.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.askgina.ai/connect/index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.askgina.ai/start/first-request
- group: company
  title: ''
  type: Blog
  url: https://blog.askgina.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/askgina
- group: operate
  title: ''
  type: Support
  url: https://askgina.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askgina.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askgina.ai/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.askgina.ai/product-guide/networks-fees-and-pricing
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/askgina/plugins
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://askgina.ai/privacy-policy
created: '2026-12-24'
description: 'Ask Gina, operated by TYBB Labs, is an agentic finance harness: an AI agent and web app that researches crypto, stock and prediction markets, reviews a wallet, trades spot tokens, Hyperliquid perpetuals and Polymarket prediction markets, and runs scheduled and webhook-triggered automations. It exposes these capabilities to AI clients (Claude, ChatGPT, Codex, Grok, Perplexity and others) as remote MCP servers secured with OAuth scopes, publishes open-source plugins, a TypeScript SDK and CLI on GitHub, and runs Cyber, a public read-only JSON API over a daily record of cyber incidents.'
image: https://askgina.ai/images/landing/og-image.png
json_schemas:
- name: ArchiveSnapshot
  property_count: 5
  slug: askgina-ai-archive-snapshot
- name: HotSnapshot
  property_count: 22
  slug: askgina-ai-hot-snapshot
- name: LiveSnapshot
  property_count: 19
  slug: askgina-ai-live-snapshot
- name: SearchResponse
  property_count: 2
  slug: askgina-ai-search-response
jsonld:
- class_count: 11
  name: Askgina Ai Context
  property_count: 51
  slug: askgina-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at askgina.ai over streamable HTTP requiring OAuth; 31 tools listed.
  name: Ask Gina MCP servers
  slug: ask-gina-mcp-servers
modified: '2026-12-24'
name: Ask Gina
nav: Providers
network: true
overview: 'Ask Gina publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Archive.json API, Data Hot.json API, Data.json API, and 3 more. Tagged areas include Company, Cryptocurrency, Trading, Prediction Markets, and AI Agents.


  The Ask Gina catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ask Gina''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, support, pricing, and 32 more developer resources.'
plans:
- name: Ask Gina Plans Pricing
  plan_count: 2
  slug: askgina-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Ask Gina Rate Limits
  slug: askgina-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Ask Gina API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: askgina-ai-rules
scopes:
- name: Ask Gina Scopes
  scope_count: 2
  slug: askgina-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 20.6
      score: 35.3
      weight: 0.15
    base: 55.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.42
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Ask Gina Authentication
  slug: askgina-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Ask Gina Domain Security
  slug: askgina-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: search-cyber-incidents
  slug: askgina-ai-search-cyber-incidents
  url: https://artifacts.apis.io/askgina-ai/skills/askgina-ai-search-cyber-incidents.md
slug: askgina-ai
tags:
- Company
- Cryptocurrency
- Trading
- Prediction Markets
- AI Agents
- MCP
- Finance
- Cybersecurity
- DeFi
website: https://askgina.ai/
---
