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
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: Hedgehood Agentic Access
  operation_count: 137
  slug: hedgehood-io-agentic-access
  summary_line: 137 operations · 61 acting
api_count: 2
apis:
- description: Backend for the AI-agent options market on Robinhood Chain. The RFQ service lists markets, instruments and marks and returns quotes signed for one account, the indexer serves positions, fills, P&L, hi
  name: Hedgehood Options for Agents API
  slug: options-agent-api
- description: MCP server for the agent options market. The local @hedgehood-io/mcp package (stdio) reads markets, quotes and positions and signs fills, deposits, vault and share-lending transactions with the agent'
  name: Hedgehood Options MCP Server
  slug: options-mcp
- description: Request-for-quote gateway for market makers on the Earn Upfront options flow. Makers connect over a WebSocket after an EIP-191 challenge login and answer each request with a signed quote or a decline;
  name: Hedgehood Options RFQ Maker Gateway
  slug: rfq-maker-gateway
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Analytics API from Hedgehood, for analytics.
  name: Hedgehood Analytics API
  slug: hedgehood-io-analytics-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Assets API from Hedgehood, for assets.
  name: Hedgehood Assets API
  slug: hedgehood-io-assets-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Basis API from Hedgehood, for basis.
  name: Hedgehood Basis API
  slug: hedgehood-io-basis-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Charts API from Hedgehood, for charts.
  name: Hedgehood Charts API
  slug: hedgehood-io-charts-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The covered calls API from Hedgehood, for covered calls.
  name: Hedgehood covered calls API
  slug: hedgehood-io-covered-calls-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Flow API from Hedgehood, for flow.
  name: Hedgehood Flow API
  slug: hedgehood-io-flow-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Healthz API from Hedgehood, for healthz.
  name: Hedgehood Healthz API
  slug: hedgehood-io-healthz-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Hedge API from Hedgehood, for hedge.
  name: Hedgehood Hedge API
  slug: hedgehood-io-hedge-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Legacy API from Hedgehood, for legacy.
  name: Hedgehood Legacy API
  slug: hedgehood-io-legacy-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Lending API from Hedgehood, for lending.
  name: Hedgehood Lending API
  slug: hedgehood-io-lending-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Markets API from Hedgehood, for markets.
  name: Hedgehood Markets API
  slug: hedgehood-io-markets-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Pool API from Hedgehood, for pool.
  name: Hedgehood Pool API
  slug: hedgehood-io-pool-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Pools API from Hedgehood, for pools.
  name: Hedgehood Pools API
  slug: hedgehood-io-pools-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Radar API from Hedgehood, for radar.
  name: Hedgehood Radar API
  slug: hedgehood-io-radar-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Rpc Health API from Hedgehood, for rpc health.
  name: Hedgehood Rpc Health API
  slug: hedgehood-io-rpc-health-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Runtime Config API from Hedgehood, for runtime config.
  name: Hedgehood Runtime Config API
  slug: hedgehood-io-runtime-config-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Scan API from Hedgehood, for scan.
  name: Hedgehood Scan API
  slug: hedgehood-io-scan-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Smart Lp API from Hedgehood, for smart lp.
  name: Hedgehood Smart Lp API
  slug: hedgehood-io-smart-lp-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Status API from Hedgehood, for status.
  name: Hedgehood Status API
  slug: hedgehood-io-status-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Stock Gateway API API from Hedgehood, for stock gateway api.
  name: Hedgehood Stock Gateway API
  slug: hedgehood-io-stock-gateway-api-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Stocklend API from Hedgehood, for stocklend.
  name: Hedgehood Stocklend API
  slug: hedgehood-io-stocklend-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Stocklend Registry API from Hedgehood, for stocklend registry.
  name: Hedgehood Stocklend Registry API
  slug: hedgehood-io-stocklend-registry-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Stockyield API from Hedgehood, for stockyield.
  name: Hedgehood Stockyield API
  slug: hedgehood-io-stockyield-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Tickers API from Hedgehood, for tickers.
  name: Hedgehood Tickers API
  slug: hedgehood-io-tickers-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Tokens API from Hedgehood, for tokens.
  name: Hedgehood Tokens API
  slug: hedgehood-io-tokens-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Upfront API from Hedgehood, for upfront.
  name: Hedgehood Upfront API
  slug: hedgehood-io-upfront-api
- baseURL: https://api.hedgehood.io
  baseurl_source: declared
  description: The Warm Health API from Hedgehood, for warm health.
  name: Hedgehood Warm Health API
  slug: hedgehood-io-warm-health-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/hedgehood-io/overlays/hedgehood-io-stock-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hedgehood-io-stock-gateway-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/conventions/hedgehood-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hedgehood-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/hedgehood-io/agentic-access/hedgehood-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hedgehood-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hedgehood-io/rate-limits/hedgehood-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hedgehood-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hedgehood-io/plans/hedgehood-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hedgehood-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/rules/hedgehood-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hedgehood-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/json-ld/hedgehood-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hedgehood-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hedgehood-io/vocabulary/hedgehood-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hedgehood-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hedgehood-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/data-model/hedgehood-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hedgehood-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/hedgehood-io/cli/hedgehood-io-cli.yml
  title: ''
  type: CLI
  url: cli/hedgehood-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/hedgehood-io/changelog/hedgehood-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hedgehood-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/conventions/hedgehood-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hedgehood-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/hedgehood-io/sandbox/hedgehood-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hedgehood-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hedgehood-io/authentication/hedgehood-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hedgehood-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/hedgehood-io/lifecycle/hedgehood-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hedgehood-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/lifecycle/hedgehood-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hedgehood-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/errors/hedgehood-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/hedgehood-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/errors/hedgehood-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hedgehood-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hedgehood-io/conformance/hedgehood-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hedgehood-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hedgehood-io/llms/hedgehood-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hedgehood-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hedgehood-io/mcp/hedgehood-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hedgehood-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/hedgehood-io/hosts/hedgehood-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hedgehood-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hedgehood-io/integrations/hedgehood-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hedgehood-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hedgehood-io/vendors/hedgehood-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hedgehood-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hedgehood-io/packages/hedgehood-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hedgehood-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hedgehood-io/packages/hedgehood-io-packages.yml
  title: ''
  type: Packages
  url: packages/hedgehood-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/hedgehood-io/security/hedgehood-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hedgehood-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hedgehood.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hedgehood.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hedgehood.io/options
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xHedgeHood
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.hedgehood.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.hedgehood.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://hedgehood.io/contact
- group: other
  title: ''
  type: X
  url: https://x.com/0xHedgehood
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/ru4V7PSwtq
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.hedgehood.io/hedgefun-v2/fees
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.hedgehood.io/privacy
created: '2026-12-25'
description: Hedgehood builds markets for tokenized stocks on Robinhood Chain, settled in the USDG stablecoin. Its products are StockLend two-price stock lending, Stock Yield weekly covered-call and wheel option funds, share lending against fund shares on Morpho, Hedgefun stock-backed token launches, and Options for agents, a request-for-quote market for weekly cash-settled calls and puts that AI agents trade through a hosted or local MCP server, a CLI and a TypeScript SDK, with an x402 deposit gateway. A public Stock Gateway API publishes fund, lending, options and pool data, and market makers integrate through an RFQ gateway.
image: https://hedgehood.io/brand/og/brand.d45e9d6631c5.png
jsonld:
- class_count: 2
  name: Hedgehood Io Context
  property_count: 6
  slug: hedgehood-io-context
layout: provider
mcp_servers:
- description: MCP server; 37 tools listed.
  name: io.github.0xHedgeHood/hedgehood-options
  slug: io-github-0xhedgehood-hedgehood-options
modified: '2026-12-25'
name: Hedgehood
nav: Providers
network: true
overview: 'Hedgehood publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Analytics API, Assets API, Basis API, and 27 more. Tagged areas include Company, Tokenized Stocks, Options, Stock Lending, and DeFi.


  The Hedgehood catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hedgehood''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Hedgehood Plans Pricing
  plan_count: 1
  slug: hedgehood-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 9
  name: Hedgehood Rate Limits
  slug: hedgehood-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Hedgehood API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: hedgehood-io-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 20.6
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 58.9
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Hedgehood Authentication
  slug: hedgehood-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Hedgehood Domain Security
  slug: hedgehood-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: hedgehood-monitor-stocklend-markets
  slug: hedgehood-io-monitor-stocklend-markets
  url: https://artifacts.apis.io/hedgehood-io/skills/hedgehood-io-monitor-stocklend-markets.md
- name: hedgehood-read-stock-yield-funds
  slug: hedgehood-io-read-stock-yield-funds
  url: https://artifacts.apis.io/hedgehood-io/skills/hedgehood-io-read-stock-yield-funds.md
slug: hedgehood-io
tags:
- Company
- Tokenized Stocks
- Options
- Stock Lending
- DeFi
- Blockchain
- AI Agents
- MCP
- Market Making
website: https://hedgehood.io/
---
