---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JetForge Agentic Access
  operation_count: 5
  slug: jetforge-io-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no API key) exposing list_markets, get_quote, prepare_trade and get_wallet so AI agents can read JetForge markets and build unsigned trades; no t
  name: JetForge MCP Server
  slug: jetforge-mcp-server
- description: Read-only DEX data feed in the CoinGecko exchange-integration format, listing JetForge trading pairs, 24-hour tickers, an AMM order book and historical trades per token paired with SOL, for market-dat
  name: JetForge CoinGecko-Compatible DEX API
  slug: jetforge-coingecko-dex-api
- baseURL: https://jetforge.io/api/v1
  baseurl_source: declared
  description: The Health API from JetForge, for health.
  name: JetForge Health API
  slug: jetforge-io-health-api
- baseURL: https://jetforge.io/api/v1
  baseurl_source: declared
  description: The Markets API from JetForge, for markets.
  name: JetForge Markets API
  slug: jetforge-io-markets-api
- baseURL: https://jetforge.io/api/v1
  baseurl_source: declared
  description: The Quote API from JetForge, for quote.
  name: JetForge Quote API
  slug: jetforge-io-quote-api
- baseURL: https://jetforge.io/api/v1
  baseurl_source: declared
  description: The Trade API from JetForge, for trade.
  name: JetForge Trade API
  slug: jetforge-io-trade-api
- baseURL: https://jetforge.io/api/v1
  baseurl_source: declared
  description: The Wallet API from JetForge, for wallet.
  name: JetForge Wallet API
  slug: jetforge-io-wallet-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/jetforge-io/agentic-access/jetforge-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jetforge-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jetforge-io/rate-limits/jetforge-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jetforge-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jetforge-io/plans/jetforge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetforge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/rules/jetforge-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jetforge-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/json-ld/jetforge-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jetforge-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jetforge-io/vocabulary/jetforge-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jetforge-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jetforge-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/data-model/jetforge-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jetforge-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/conventions/jetforge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jetforge-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jetforge-io/authentication/jetforge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetforge-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/lifecycle/jetforge-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jetforge-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/errors/jetforge-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jetforge-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/errors/jetforge-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jetforge-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jetforge-io/conformance/jetforge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jetforge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jetforge-io/llms/jetforge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jetforge-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jetforge-io/mcp/jetforge-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jetforge-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jetforge-io/mcp/jetforge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jetforge-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/jetforge-io/hosts/jetforge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jetforge-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jetforge-io/integrations/jetforge-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jetforge-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/jetforge-io/security/jetforge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetforge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetforge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jetforge.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://jetforge.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://jetforge.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jetforgedev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/jetforgedev/jetforge-program
- group: operate
  title: ''
  type: Support
  url: https://jetforge.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://jetforge.io/faq
- group: company
  title: ''
  type: Newsroom
  url: https://jetforge.io/press
- group: company
  title: ''
  type: About
  url: https://jetforge.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jetforge.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jetforge.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/jetforgeDev
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jetforge.io/privacy
created: '2026-12-25'
description: 'JetForge is a fair-launch bonding-curve token launchpad on Solana: anyone can create an SPL token with no presale or team allocation, trade it against an on-chain constant-product curve for a 1% fee, and see it graduate automatically to a Raydium pool once the curve fills. It publishes a keyless public REST API and a remote Streamable HTTP MCP server for market data, live quotes and unsigned trade transactions (it never receives private keys), plus a CoinGecko-compatible DEX data feed for aggregators.'
image: https://jetforge.io/og-image.jpg
json_schemas:
- name: Health
  property_count: 6
  slug: jetforge-io-health
- name: MarketList
  property_count: 3
  slug: jetforge-io-market-list
- name: PreparedTrade
  property_count: 4
  slug: jetforge-io-prepared-trade
- name: QuoteResponse
  property_count: 1
  slug: jetforge-io-quote-response
- name: Wallet
  property_count: 5
  slug: jetforge-io-wallet
jsonld:
- class_count: 7
  name: Jetforge Io Context
  property_count: 36
  slug: jetforge-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at jetforge.io over streamable HTTP; 4 tools listed.
  name: JetForge MCP Server
  slug: jetforge
modified: '2026-12-25'
name: JetForge
nav: Providers
network: true
overview: 'JetForge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Markets API, Quote API, and 4 more. Tagged areas include Company, Solana, Blockchain, Cryptocurrency, and Token Launchpad.


  The JetForge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JetForge''s developer surface includes authentication, documentation, API reference, engineering blog, support, FAQ, and 28 more developer resources.'
plans:
- name: JetForge Plans Pricing
  plan_count: 1
  slug: jetforge-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: JetForge Rate Limits
  slug: jetforge-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: JetForge API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: jetforge-io-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: JetForge Authentication
  slug: jetforge-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JetForge Domain Security
  slug: jetforge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: jetforge-quote-and-prepare-trade
  slug: jetforge-io-quote-and-prepare-trade
  url: https://artifacts.apis.io/jetforge-io/skills/jetforge-io-quote-and-prepare-trade.md
- name: jetforge-screen-markets
  slug: jetforge-io-screen-markets
  url: https://artifacts.apis.io/jetforge-io/skills/jetforge-io-screen-markets.md
slug: jetforge-io
tags:
- Company
- Solana
- Blockchain
- Cryptocurrency
- Token Launchpad
- Decentralized Finance
- Market Data
- Trading
- MCP
website: https://jetforge.io/
---
