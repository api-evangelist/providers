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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aperiodic Agentic Access
  operation_count: 23
  slug: aperiodic-io-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: wss://stream.aperiodic.io/v1/stream
  baseurl_source: declared
  description: WebSocket stream of every metric a plan covers, pushed as each bar closes, on the same API key as the REST API, with channel subscriptions per dataset, exchange and interval and short-term replay.
  name: Aperiodic Live Feed
  slug: aperiodic-live-feed
- description: Remote Streamable HTTP MCP server that lets AI agents list and describe datasets, find symbols, get signed Parquet handles, compute summary statistics and get live-feed connection details; free previe
  name: Aperiodic MCP Server
  slug: aperiodic-mcp-server
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Perpetual swap analytics for funding, OI, and price dynamics.
  name: Aperiodic Derivatives API
  slug: aperiodic-io-derivatives-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: 'Five of the eight Aperiodic Indices: Flow and Positioning, each read the same on any contract.'
  name: Aperiodic Indices API
  slug: aperiodic-io-indices-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Millisecond-resolution best bid/ask analytics.
  name: Aperiodic L1 (Top of Book) API
  slug: aperiodic-io-l1-top-of-book-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Multi-level order book depth, liquidity, and imbalance.
  name: Aperiodic L2 (Order Book) API
  slug: aperiodic-io-l2-order-book-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Precise candlestick and VWAP/TWAP data for every instrument and interval.
  name: Aperiodic Market Data API
  slug: aperiodic-io-market-data-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Exchange and symbol metadata endpoints
  name: Aperiodic Metadata API
  slug: aperiodic-io-metadata-api
- baseURL: https://aperiodic.io/api/v1
  baseurl_source: declared
  description: Deep microstructure signals from every raw trade.
  name: Aperiodic Trades API
  slug: aperiodic-io-trades-api
artifact_total: 26
asyncapis:
- description: Every metric your plan covers, streamed as each bar closes, on the same API key as the REST API. Open a WebSocket to wss://stream.aperiodic.io/v1/stream with your key in the X-API-KEY header (never in
  name: Aperiodic Live Feed
  slug: aperiodic-io-live-feed-asyncapi
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://aperiodic.io/markets/TRUST
- group: agent
  href: https://artifacts.apis.io/aperiodic-io/agentic-access/aperiodic-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aperiodic-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aperiodic-io/rate-limits/aperiodic-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aperiodic-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aperiodic-io/plans/aperiodic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aperiodic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/rules/aperiodic-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aperiodic-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/json-ld/aperiodic-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aperiodic-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aperiodic-io/vocabulary/aperiodic-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aperiodic-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aperiodic-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/data-model/aperiodic-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aperiodic-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/aperiodic-io/cli/aperiodic-io-cli.yml
  title: ''
  type: CLI
  url: cli/aperiodic-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/aperiodic-io/changelog/aperiodic-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aperiodic-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/conventions/aperiodic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aperiodic-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/aperiodic-io/sandbox/aperiodic-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aperiodic-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/security/aperiodic-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aperiodic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/authentication/aperiodic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aperiodic-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/scopes/aperiodic-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aperiodic-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/lifecycle/aperiodic-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aperiodic-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/errors/aperiodic-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aperiodic-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aperiodic-io/conformance/aperiodic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aperiodic-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aperiodic-io/llms/aperiodic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aperiodic-io-llms.txt
- group: other
  href: https://artifacts.apis.io/aperiodic-io/a2a/aperiodic-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aperiodic-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/aperiodic-io/mcp/aperiodic-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aperiodic-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aperiodic-io/mcp/aperiodic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aperiodic-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/well-known/aperiodic-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aperiodic-io-security.txt
- group: agent
  href: https://artifacts.apis.io/aperiodic-io/well-known/aperiodic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aperiodic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aperiodic-io/hosts/aperiodic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aperiodic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aperiodic-io/integrations/aperiodic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aperiodic-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aperiodic-io/vendors/aperiodic-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aperiodic-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aperiodic-io/packages/aperiodic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aperiodic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aperiodic-io/packages/aperiodic-io-packages.yml
  title: ''
  type: Packages
  url: packages/aperiodic-io-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://aperiodic.io/team
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/security/aperiodic-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aperiodic-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aperiodic-io/security/aperiodic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aperiodic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aperiodic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aperiodic.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aperiodic.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aperiodic.io/agents
- group: operate
  title: ''
  type: ChangeLog
  url: https://aperiodic.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.aperiodic.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aperiodic-io
- group: operate
  title: ''
  type: Roadmap
  url: https://aperiodic.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://aperiodic.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aperiodic.io/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aperiodic.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aperiodic.io/privacy-policy
- group: other
  title: ''
  type: Licensing
  url: https://aperiodic.io/licensing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aperiodic.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://aperiodic.io/privacy-policy
created: '2026-12-24'
description: Aperiodic (Aperiodic Limited, Dublin, Ireland) sells point-in-time market microstructure, liquidity and order-flow metrics for real-world asset perpetuals (tokenized stocks, ETFs, indices, gold, oil and FX, including Hyperliquid HIP-3 markets) and crypto perpetuals on Binance, OKX, Hyperliquid and Lighter. Data is delivered as Parquet through a REST API that returns presigned file URLs, a real-time WebSocket feed, a Python SDK, a Go CLI and a remote MCP server for AI agents.
image: https://aperiodic.io/api/og?title=Tokenized%20markets%2C%20in%20high%20resolution.
json_schemas:
- name: AggregateDataResponse
  property_count: 8
  slug: aperiodic-io-aggregate-data-response
- name: CatalogResponse
  property_count: 1
  slug: aperiodic-io-catalog-response
- name: SymbolsResponse
  property_count: 3
  slug: aperiodic-io-symbols-response
jsonld:
- class_count: 8
  name: Aperiodic Io Context
  property_count: 30
  slug: aperiodic-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at aperiodic.io over streamable HTTP requiring OAuth; 8 tools listed.
  name: Aperiodic MCP server
  slug: aperiodic-mcp-server
modified: '2026-12-24'
name: Aperiodic
nav: Providers
network: true
overview: 'Aperiodic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Live Feed, Derivatives API, Indices API, and 6 more. Tagged areas include Company, Market Data, Cryptocurrency, Tokenized Assets, and Derivatives.


  The Aperiodic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Aperiodic''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Aperiodic Plans Pricing
  plan_count: 4
  slug: aperiodic-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 7
  name: Aperiodic Rate Limits
  slug: aperiodic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Aperiodic API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: aperiodic-io-rules
scopes:
- name: Aperiodic Scopes
  scope_count: 2
  slug: aperiodic-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.97
      facet: regulatory
      mean: 20.6
      score: 53.7
      weight: 0.15
    base: 65.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.05
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 66.9
    discoverability: 86.7
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 53.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Aperiodic Authentication
  slug: aperiodic-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Aperiodic Domain Security
  slug: aperiodic-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aperiodic Vulnerability Disclosure
  slug: aperiodic-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: derivatives-positioning
  slug: aperiodic-io-derivatives-positioning
  url: https://artifacts.apis.io/aperiodic-io/skills/aperiodic-io-derivatives-positioning.md
- name: download-dataset-slice
  slug: aperiodic-io-download-dataset-slice
  url: https://artifacts.apis.io/aperiodic-io/skills/aperiodic-io-download-dataset-slice.md
- name: liquidity-and-cost
  slug: aperiodic-io-liquidity-and-cost
  url: https://artifacts.apis.io/aperiodic-io/skills/aperiodic-io-liquidity-and-cost.md
slug: aperiodic-io
tags:
- Company
- Market Data
- Cryptocurrency
- Tokenized Assets
- Derivatives
- Market Microstructure
- Financial Data
- MCP
website: https://aperiodic.io/
---
