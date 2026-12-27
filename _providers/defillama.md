---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DefiLlama Agentic Access
  operation_count: 31
  slug: defillama-agentic-access
  summary_line: 31 operations
api_count: 3
apis:
- description: Free, no-auth REST API exposing 31+ endpoints for protocol TVL, chain TVL, coin prices, stablecoin metrics, yield pools, DEX volumes, and fees. Underpins thousands of dashboards and integrations.
  name: DefiLlama Public API
  slug: public-api
- description: Paid REST API ($300/month) with higher rate limits and 38 exclusive endpoints covering token unlocks, cross-chain bridges, digital-asset treasury data, and other advanced datasets. Authenticated via A
  name: DefiLlama Pro API
  slug: pro-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: The Coins API from DefiLlama — 7 operation(s) for coins.
  name: DefiLlama Coins API
  phrasing_intents:
  - id: getPricesCurrentByCoins
    intent: Get current token prices by contract
    question: What is the current price of a token by its contract address?
  - id: getPricesHistoricalByTimestampByCoins
    intent: Get token prices at a past timestamp
    question: What was the price of a token at a specific past moment?
  - id: getBatchHistorical
    intent: Batch historical token prices
    question: Can I fetch historical prices for many coins across timestamps in one call?
  - id: getChartByCoins
    intent: Get a token price chart over time
    question: Can I see a price chart for a token over time?
  - id: getPercentageByCoins
    intent: Get price percent change for coins
    question: What is the percent change in price for a token?
  - id: getPricesFirstByCoins
    intent: Get the first recorded price for coins
    question: What was the very first price recorded for a token?
  - id: getBlockByChainByTimestamp
    intent: Find the block closest to a timestamp
    question: Which block on a chain was closest to a given timestamp?
  phrasing_ops: 7
  slug: defillama-coins-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: The Stablecoins API from DefiLlama — 6 operation(s) for stablecoins.
  name: DefiLlama Stablecoins API
  phrasing_intents:
  - id: getStablecoins
    intent: List stablecoins by circulation
    question: Which stablecoins have the most circulating supply?
  - id: getStablecoinchartsAll
    intent: Show all stablecoin market cap history
    question: How has the total market cap of stablecoins changed over time?
  - id: getStablecoinchartsByChain
    intent: Show a chain's stablecoin market cap history
    question: What is the stablecoin market cap on a single chain?
  - id: getStablecoinByAsset
    intent: Get historical data for a stablecoin
    question: What has been the price and supply history of a specific stablecoin?
  - id: getStablecoinchains
    intent: Show stablecoin market cap by chain
    question: Which chains hold the most stablecoin supply?
  - id: getStablecoinprices
    intent: Get historical stablecoin prices
    question: What has been the price history of stablecoins?
  phrasing_ops: 6
  slug: defillama-stablecoins-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  conformant_ops: 0
  description: The TVL API from DefiLlama — 6 operation(s) for tvl.
  name: DefiLlama TVL API
  phrasing_intents:
  - id: getProtocols
    intent: List DeFi protocols by TVL
    question: Which DeFi protocols have the highest TVL?
  - id: getProtocolByProtocol
    intent: Get a protocol's historical TVL
    question: How has a protocol's TVL changed over time?
  - id: getV2HistoricalChainTvl
    intent: Get historical TVL across all chains
    question: How has total TVL across all chains moved over time?
  - id: getV2HistoricalChainTvlByChain
    intent: Get a chain's historical TVL
    question: How has the total value locked on a single chain changed over time?
  - id: getTvlByProtocol
    intent: Get a protocol's current TVL
    question: What is a protocol's TVL right now?
  - id: getV2Chains
    intent: List chains by current TVL
    question: Which chains have the most TVL right now?
  phrasing_ops: 6
  slug: defillama-tvl-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  conformant_ops: 0
  description: The Volumes API from DefiLlama — 7 operation(s) for volumes.
  name: DefiLlama Volumes API
  phrasing_intents:
  - id: getOverviewDexs
    intent: Get daily DEX volume summaries
    question: Which DEXs have the highest daily volume?
  - id: getOverviewDexsByChain
    intent: Get DEX volume summaries for one chain
    question: What is the daily DEX volume on Ethereum?
  - id: getSummaryDexsByProtocol
    intent: Get DEX volume for a protocol
    question: How much volume has a DEX protocol seen?
  - id: getOverviewOptions
    intent: List options DEX volume overview
    question: How is options volume distributed across DEXs?
  - id: getOverviewOptionsByChain
    intent: List options DEX volume by chain
    question: Which options DEXs lead on Ethereum?
  - id: getSummaryOptionsByProtocol
    intent: Get options DEX volume for a protocol
    question: How has one options protocol performed?
  phrasing_ops: 6
  slug: defillama-volumes-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: The Yields API from DefiLlama — 2 operation(s) for yields.
  name: DefiLlama Yields API
  phrasing_intents:
  - id: getPools
    intent: List yield pools with APY and TVL
    question: Which DeFi yield pools offer the highest APY?
  - id: getChartByPool
    intent: Get a pool's APY and TVL history
    question: How has a pool's APY changed over time?
  phrasing_ops: 2
  slug: defillama-yields-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Digital Asset Treasury
  name: DefiLlama DAT API
  slug: defillama-dat-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Unified dimension endpoints for fees, liquidations, DEX volumes, derivatives, options, aggregators, bridge aggregators, bridges, open interest, and normalized volume. Use `metric=bridges` for bridge t
  name: DefiLlama Dimensions API
  slug: defillama-dimensions-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Stock market data for publicly traded companies. Data provided by [Twelve Data](https://twelvedata.com/)
  name: DefiLlama Equities API
  slug: defillama-equities-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Tradfi ETFs
  name: DefiLlama ETFs API
  slug: defillama-etfs-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: Data from our fees and revenue dashboard
  name: DefiLlama fees and revenue API
  slug: defillama-fees-and-revenue-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Protocol income statement and financial reporting data
  name: DefiLlama Financial Statements API
  slug: defillama-financial-statements-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Fork TVL data and breakdowns by protocol
  name: DefiLlama Forks API
  slug: defillama-forks-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Data from dashboards on our side menu
  name: DefiLlama main page API
  slug: defillama-main-page-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Get information about your API Key
  name: DefiLlama Meta API
  slug: defillama-meta-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Track performance of narratives
  name: DefiLlama Narratives API
  slug: defillama-narratives-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Oracle TVL data and breakdowns by chain and protocol
  name: DefiLlama Oracles API
  slug: defillama-oracles-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: The perps API from DefiLlama — 4 operation(s) for perps.
  name: DefiLlama Perps API
  slug: defillama-perps-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Valuation history, funding rounds, and live tradeable markets for private, pre-IPO companies. Valuations are DefiLlama estimates reconciled from secondary marketplaces and disclosed funding rounds, no
  name: DefiLlama Pre IPO API
  slug: defillama-pre-ipo-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Real World Asset assets, aggregate stats, and chain breakdowns
  name: DefiLlama RWA API
  slug: defillama-rwa-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Provides the available liquidity for swapping from one token to another on a specific chain
  name: DefiLlama token liquidity API
  slug: defillama-token-liquidity-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Retrieve protocol treasury data
  name: DefiLlama Treasury API
  slug: defillama-treasury-api
- baseURL: https://pro-api.llama.fi
  baseurl_source: declared
  description: Data about token unlocks from our Unlocks dashboard
  name: DefiLlama Unlocks API
  slug: defillama-unlocks-api
- baseURL: https://api.llama.fi
  baseurl_source: declared
  description: The Fees API from DefiLlama, for fees.
  name: DefiLlama Fees API
  phrasing_intents:
  - id: feesOverview
    intent: Get protocol fees and revenue overview
    question: Which DeFi protocols generate the most fees and revenue?
  - id: feesOverviewByChain
    intent: Get fees and revenue by chain
    question: How much has each chain earned in fees?
  - id: feesSummaryProtocol
    intent: Get a protocol's fee history
    question: How have a protocol's fees changed over time?
  phrasing_ops: 3
  slug: defillama-fees-api
artifact_total: 40
collections:
- collection_type: open
  name: DefiLlama Public Coins API
  slug: open-defillama-coins-api
- collection_type: open
  name: DefiLlama Public Coins Fees API
  slug: open-defillama-fees-api
- collection_type: open
  name: DefiLlama Public Coins Stablecoins API
  slug: open-defillama-stablecoins-api
- collection_type: open
  name: DefiLlama Public Coins TVL API
  slug: open-defillama-tvl-api
- collection_type: open
  name: DefiLlama Public Coins Volumes API
  slug: open-defillama-volumes-api
- collection_type: open
  name: DefiLlama Public Coins Yields API
  slug: open-defillama-yields-api
- collection_type: open
  name: DefiLlama Public API
  slug: open-defillama
common:
- group: design
  href: https://artifacts.apis.io/defillama/rules/defillama-rules.yml
  title: ''
  type: Spectral
  url: rules/defillama-rules.yml
- group: design
  href: https://artifacts.apis.io/defillama/vocabulary/defillama-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/defillama-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/defillama/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/defillama/errors/defillama-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/defillama-problem-types.yml
- group: design
  href: https://artifacts.apis.io/defillama/conformance/defillama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defillama-conformance.yml
- group: other
  href: https://artifacts.apis.io/defillama/overlays/defillama-coins-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/defillama-coins-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/defillama/llms/defillama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defillama-llms.txt
- group: agent
  href: https://artifacts.apis.io/defillama/mcp/defillama-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/defillama-mcp.yml
- group: agent
  href: https://artifacts.apis.io/defillama/well-known/defillama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/defillama-well-known.yml
- group: other
  href: https://artifacts.apis.io/defillama/hosts/defillama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/defillama-hosts.yml
- group: other
  href: https://artifacts.apis.io/defillama/vendors/defillama-vendors.yml
  title: ''
  type: Vendors
  url: vendors/defillama-vendors.yml
- group: build
  href: https://artifacts.apis.io/defillama/packages/defillama-packages.yml
  title: ''
  type: SDKs
  url: packages/defillama-packages.yml
- group: build
  href: https://artifacts.apis.io/defillama/packages/defillama-packages.yml
  title: ''
  type: Packages
  url: packages/defillama-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://defillama.com/protocols/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.defillama.com/llms.txt
- group: other
  href: https://artifacts.apis.io/defillama/capabilities/defillama-capability-edges.yml
  title: DefiLlama Business Capability Map
  type: CapabilityMap
  url: capabilities/defillama-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://defillama.com/press
- group: company
  title: ''
  type: Website
  url: https://www.defillama.com/
- group: agent
  href: https://artifacts.apis.io/defillama/agentic-access/defillama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/defillama-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/defillama/security/defillama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defillama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/defillama/authentication/defillama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defillama-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defillama
- group: start
  title: ''
  type: Portal
  url: https://defillama.com/
- group: docs
  title: ''
  type: Documentation
  url: https://defillama.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://defillama.com/pro-api
- group: build
  title: ''
  type: GitHub
  url: https://github.com/DefiLlama
- group: operate
  title: ''
  type: Support
  url: https://defillama.com/support
- group: commercial
  href: https://artifacts.apis.io/defillama/plans/defillama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defillama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defillama/rate-limits/defillama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defillama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defillama/finops/defillama-finops.yml
  title: ''
  type: FinOps
  url: finops/defillama-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/defillama/defillama-skills
created: '2026-05-08'
description: DefiLlama is the largest open-source DeFi TVL and yield aggregator. It publishes a free public REST API (api.llama.fi) and a Pro API (pro-api.llama.fi) that adds higher rate limits and exclusive endpoints for token unlocks, bridges, digital-asset treasuries, and other advanced datasets. Free API requires no authentication; Pro is $300/month.
finops:
- has_sources: true
  method: generated
  name: DefiLlama Finops
  primary_unit: ''
  service_category: Crypto Analytics
  slug: defillama-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defillama.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.defillama.com over HTTP.
  name: DefiLlama MCP Server
  slug: defillama
modified: '2026-10-06'
name: DefiLlama
nav: Providers
network: true
overview: 'DefiLlama publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Coins API, Stablecoins API, TVL API, and 22 more. Tagged areas include Web3, DeFi, TVL, Cryptocurrency, and Stablecoins.


  The DefiLlama catalog on APIs.io includes 1 Spectral governance ruleset.


  DefiLlama''s developer surface includes API reference, engineering blog, authentication, developer portal, documentation, pricing, GitHub presence, and 24 more developer resources.'
plans:
- name: DefiLlama Plans Pricing
  plan_count: 2
  slug: defillama-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: DefiLlama Rate Limits
  slug: defillama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: DefiLlama API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 8
  slug: defillama-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.4
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 57.4
    discoverability: 80.0
    operational_transparency: 9.5
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.6
      total: 23
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/defillama/defillama-2026-06-20T175849.png
security:
- kind: authentication
  name: DefiLlama Authentication
  slug: defillama-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DefiLlama Domain Security
  slug: defillama-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: defillama
tags:
- Web3
- DeFi
- TVL
- Cryptocurrency
- Stablecoins
- Yield
- Bridge
- Aggregator
- Open Source
website: https://www.defillama.com/
---
