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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-style Chat/Research API. POST /responses with a surf-2.0 or surf-2.0-instant model and a natural-language crypto question; returns synthesized answers with inline citations drawn from live mark
  name: Surf Chat API
  slug: surf-chat-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: The DEX API from Surf — 1 operation(s) for dex.
  name: Surf DEX API
  slug: surf-dex-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Access real-time trading data from major exchanges including Binance, OKX, Bybit, and more. Query live ticker prices, order book depth, OHLCV candlestick charts, and perpetual contract data such as fu
  name: Surf Exchange API
  slug: surf-exchange-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Explore crypto venture capital. Look up fund profiles with team info and social links, browse their full investment portfolio with round details, and rank funds by tier or portfolio size.
  name: Surf Fund API
  slug: surf-fund-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: The Hyperliquid API from Surf — 9 operation(s) for hyperliquid.
  name: Surf Hyperliquid API
  slug: surf-hyperliquid-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Get a high-level view of the crypto market. Browse token rankings by market cap or volume, track derivatives across all exchanges, monitor spot ETF fund flows, view liquidation events, compute technic
  name: Surf Market API
  slug: surf-market-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Stay up to date with crypto news. Browse the latest articles from major crypto media outlets, read full article content, and search across all sources by keyword.
  name: Surf News API
  slug: surf-news-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Track prediction markets on Polymarket and Kalshi. Browse events and markets, view live prices and odds, analyze trading volume and open interest history, inspect individual trades, and discover top-r
  name: Surf Prediction Market API
  slug: surf-prediction-market-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Research crypto projects in depth. Retrieve aggregated project profiles covering overview, team, funding rounds, tokenomics, social links, and TGE status. Track DeFi protocol metrics like TVL, fees, r
  name: Surf Project API
  slug: surf-project-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Find anything across Surf's data universe. Search for crypto projects, X (Twitter) accounts and posts, news articles, wallet addresses, web pages, investment funds, airdrop opportunities, and predicti
  name: Surf Search API
  slug: surf-search-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Explore ranked project signal score snapshots, token-of-day/week highlights, and project-level signal cards with latest price, price-change, dimension scores, compact signals, and AI summaries.
  name: Surf Signal API
  slug: surf-signal-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Monitor crypto social activity on X (Twitter). Look up user profiles and their posts, track project sentiment scores and follower geography, discover smart followers, and analyze mindshare trends over
  name: Surf Social API
  slug: surf-social-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Analyze individual tokens on-chain. Look up top holders and their share of supply, track ERC-20/SPL token transfers, browse DEX swap history, and view upcoming token unlock schedules with allocation b
  name: Surf Token API
  slug: surf-token-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Inspect any wallet on Ethereum, Base, Solana, and other chains. View token balances, NFT holdings, entity labels, transfer history, full transaction logs, DeFi protocol positions (lending, staking, LP
  name: Surf Wallet API
  slug: surf-wallet-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Fetch and search web content. Retrieve any URL and convert it to clean, LLM-friendly markdown, or search the internet for crypto-related articles, reports, and resources.
  name: Surf Web API
  slug: surf-web-api
- baseURL: https://api.asksurf.ai/gateway/v1
  baseurl_source: declared
  description: Query blockchain data directly. Look up transaction details by hash, check gas prices, and run structured or raw SQL queries against indexed blockchain datasets spanning Ethereum, Base, Solana, and mo
  name: Surf On Chain API
  slug: surf-on-chain-api
artifact_total: 41
collections:
- collection_type: open
  name: Hermod DEX API
  slug: open-surf-dex-api
- collection_type: open
  name: Hermod DEX Exchange API
  slug: open-surf-exchange-api
- collection_type: open
  name: Hermod DEX Fund API
  slug: open-surf-fund-api
- collection_type: open
  name: Hermod DEX Hyperliquid API
  slug: open-surf-hyperliquid-api
- collection_type: open
  name: Hermod DEX Market API
  slug: open-surf-market-api
- collection_type: open
  name: Hermod DEX News API
  slug: open-surf-news-api
- collection_type: open
  name: Hermod DEX Onchain API
  slug: open-surf-onchain-api
- collection_type: open
  name: Hermod DEX Prediction Market API
  slug: open-surf-prediction-market-api
- collection_type: open
  name: Hermod DEX Project API
  slug: open-surf-project-api
- collection_type: open
  name: Hermod DEX Search API
  slug: open-surf-search-api
- collection_type: open
  name: Hermod DEX Signal API
  slug: open-surf-signal-api
- collection_type: open
  name: Hermod DEX Social API
  slug: open-surf-social-api
- collection_type: open
  name: Hermod DEX Token API
  slug: open-surf-token-api
- collection_type: open
  name: Hermod DEX Wallet API
  slug: open-surf-wallet-api
- collection_type: open
  name: Hermod DEX Web API
  slug: open-surf-web-api
common:
- group: commercial
  href: https://artifacts.apis.io/surf/plans/surf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/surf-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://asksurf.ai/blog
- group: other
  href: https://artifacts.apis.io/surf/overlays/surf-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/surf-data-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://asksurf.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agents.asksurf.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agents.asksurf.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agents.asksurf.ai/docs/data-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://agents.asksurf.ai/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://agents.asksurf.ai/docs/pricing
- group: start
  title: ''
  type: SignUp
  url: https://agents.asksurf.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asksurf-ai
- group: agent
  href: https://artifacts.apis.io/surf/llms/surf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surf-llms.txt
- group: auth
  href: https://artifacts.apis.io/surf/authentication/surf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surf-authentication.yml
- group: design
  href: https://artifacts.apis.io/surf/conventions/surf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/surf-conventions.yml
- group: design
  href: https://artifacts.apis.io/surf/errors/surf-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/surf-error-codes.yml
- group: design
  href: https://artifacts.apis.io/surf/data-model/surf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/surf-data-model.yml
- group: design
  href: https://artifacts.apis.io/surf/conformance/surf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surf-conformance.yml
- group: design
  href: https://artifacts.apis.io/surf/lifecycle/surf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/surf-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/surf/mcp/surf-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surf-mcp.yml
- group: agent
  href: https://artifacts.apis.io/surf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/surf/cli/surf-cli.yml
  title: ''
  type: CLI
  url: cli/surf-cli.yml
- group: build
  href: https://artifacts.apis.io/surf/packages/surf-packages.yml
  title: ''
  type: Packages
  url: packages/surf-packages.yml
- group: build
  href: https://artifacts.apis.io/surf/packages/surf-packages.yml
  title: ''
  type: SDKs
  url: packages/surf-packages.yml
- group: auth
  href: https://artifacts.apis.io/surf/security/surf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surf-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/asksurf-ai/surf-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://asksurf.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Surf (asksurf.ai) is a crypto-focused AI research and execution platform that exposes its intelligence as a developer API. The Surf Data API ("Hermod" gateway) provides 119 typed REST endpoints across 14 domains — exchange and market data, tokens, DeFi projects, wallets, on-chain SQL, social signals, news, funds, prediction markets (Polymarket/Kalshi), Hyperliquid perps, search, and web fetch — covering 40+ blockchains and 200+ data sources. A separate OpenAI-style Chat API (surf-2.0 / surf-2.0-instant models) answers natural-language crypto research questions with citations. Access is via a single Bearer API key with credit-based billing (30 free credits/day, no signup), and the platform ships a Go CLI, an MCP server, an Agent Skill, and a TypeScript SDK. Surf is backed by Pantera Capital.
finops:
- has_sources: true
  method: derived
  name: Surf Finops
  primary_unit: credit
  service_category: ''
  slug: surf-finops
  template: false
image: https://asksurf.ai/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 12 tools listed.
  name: Surf MCP Server
  slug: surf
modified: '2026-10-06'
name: Surf
nav: Providers
network: true
overview: 'Surf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including DEX API, Exchange API, Fund API, and 13 more. Tagged areas include Company, Cryptocurrency, Blockchain, Market Data, and On-Chain Analytics.


  The Surf catalog on APIs.io includes 1 Spectral governance ruleset.


  Surf''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, authentication, and 19 more developer resources.'
plans:
- name: Surf Plans Pricing
  plan_count: 15
  slug: surf-plans-pricing
- name: Surf Price Estimates
  plan_count: 0
  slug: surf-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Surf API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 8
  slug: surf-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 20.6
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.52
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 48.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/surf/surf-2026-09-02T161314.png
security:
- kind: authentication
  name: Surf Authentication
  slug: surf-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Surf Domain Security
  slug: surf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build a market snapshot for an asset
  slug: surf-market-snapshot
  url: https://artifacts.apis.io/surf/skills/surf-market-snapshot.md
- name: Query on-chain data with SQL
  slug: surf-onchain-sql
  url: https://artifacts.apis.io/surf/skills/surf-onchain-sql.md
- name: Analyze a crypto wallet
  slug: surf-wallet-intelligence
  url: https://artifacts.apis.io/surf/skills/surf-wallet-intelligence.md
slug: surf
tags:
- Company
- Cryptocurrency
- Blockchain
- Market Data
- On-Chain Analytics
- Wallet Intelligence
- Artificial Intelligence
- DeFi
- Prediction Markets
- Developer API
website: https://asksurf.ai/
---
