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
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  conformant_ops: 1
  description: DAO trading pairs, pricing, and volume
  name: MetaDAO Tickers API
  slug: metadao-tickers-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: Aggregate trading volume
  name: MetaDAO Volume API
  slug: metadao-volume-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: CoinGecko DEX integration (strings for numeric values).
  name: MetaDAO Coin Gecko API
  slug: metadao-coingecko-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: CoinMarketCap DEX integration [Section C] (JSON numbers). Also served under `/cmc/v1`.
  name: MetaDAO Coin Market Cap API
  slug: metadao-coinmarketcap-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: DexScreener HTTP adapter v1.1. Block numbers are Solana slots.
  name: MetaDAO Dex Screener API
  slug: metadao-dexscreener-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: Health checks, container probes and Prometheus metrics.
  name: MetaDAO Health API
  slug: metadao-health-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: Launchpad raises currently accepting commitments.
  name: MetaDAO Launches API
  slug: metadao-launches-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: Daily volume and fee history from the served ETL.
  name: MetaDAO Market Data API
  slug: metadao-market-data-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  conformant_ops: 1
  description: API index and documentation.
  name: MetaDAO Meta API
  slug: metadao-meta-api
- baseURL: https://market-api.metadao.fi
  baseurl_source: declared
  description: Token total and circulating supply, including launchpad allocations.
  name: MetaDAO Supply API
  slug: metadao-supply-api
artifact_total: 20
collections:
- collection_type: open
  name: MetaDAO Futarchy DEX Meta API
  slug: open-metadao-meta-api
- collection_type: open
  name: MetaDAO Futarchy DEX Meta Supply API
  slug: open-metadao-supply-api
- collection_type: open
  name: MetaDAO Futarchy DEX Meta Tickers API
  slug: open-metadao-tickers-api
- collection_type: open
  name: MetaDAO Futarchy DEX Meta Volume API
  slug: open-metadao-volume-api
common:
- group: other
  href: https://artifacts.apis.io/metadao/capabilities/metadao-capability-edges.yml
  title: MetaDAO Business Capability Map
  type: CapabilityMap
  url: capabilities/metadao-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://metadao.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.metadao.fi/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.metadao.fi/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.metadao.fi/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.metadao.fi/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metaDAOproject
- group: auth
  href: https://artifacts.apis.io/metadao/authentication/metadao-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metadao-authentication.yml
- group: design
  href: https://artifacts.apis.io/metadao/errors/metadao-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/metadao-error-codes.yml
- group: design
  href: https://artifacts.apis.io/metadao/lifecycle/metadao-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metadao-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/metadao/conventions/metadao-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metadao-conventions.yml
- group: design
  href: https://artifacts.apis.io/metadao/conformance/metadao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metadao-conformance.yml
- group: auth
  href: https://artifacts.apis.io/metadao/security/metadao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metadao-domain-security.yml
- group: design
  href: https://artifacts.apis.io/metadao/data-model/metadao-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metadao-data-model.yml
- group: operate
  href: https://artifacts.apis.io/metadao/rate-limits/metadao-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metadao-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/metadao/mcp/metadao-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metadao-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metadao/skills/metadao-market-data.md
  title: ''
  type: AgentSkill
  url: skills/metadao-market-data.md
- group: agent
  href: https://artifacts.apis.io/metadao/skills/metadao-token-supply.md
  title: ''
  type: AgentSkill
  url: skills/metadao-token-supply.md
- group: agent
  href: https://artifacts.apis.io/metadao/llms/metadao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metadao-llms.txt
created: '2026-07-17'
description: MetaDAO is a fundraising and governance platform for high-quality founders and their communities, built on the Solana Futarchy protocol. It runs early fair token launches (high-float ICOs) and market-driven ("futarchy") governance where decision markets control treasury and intellectual property, with performance-aligned insider token unlocks. For developers, MetaDAO operates the public Futarchy DEX API — a CoinGecko-compatible, read-only market-data API at market-api.metadao.fi that automatically discovers every DAO on the protocol and exposes real-time pricing, trading volume, liquidity, and token supply. Surfaced as a Paradigm portfolio company and enriched by the API Evangelist pipeline from MetaDAO's own published documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metadao.png
layout: provider
modified: '2026-07-20'
name: MetaDAO
nav: Providers
network: true
overview: 'MetaDAO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Tickers API, Volume API, Coin Gecko API, and 7 more. Tagged areas include Company, Crypto Tools, DeFi, Solana, and Decentralized Exchange.


  The MetaDAO catalog on APIs.io includes 1 Spectral governance ruleset.


  MetaDAO''s developer surface includes documentation, API reference, getting-started guide, authentication, and 15 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 1
  name: MetaDAO Rate Limits
  slug: metadao-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: MetaDAO API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 5
  slug: metadao-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 38.1
  provenance:
    conformance: first-party
    contracts:
      callable: 45.5
      derived: 0
      marker_coverage: 81.8
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/metadao/metadao-2026-08-07T172641.png
security:
- kind: authentication
  name: MetaDAO Authentication
  slug: metadao-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: MetaDAO Domain Security
  slug: metadao-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Pull MetaDAO Futarchy market data
  slug: metadao-market-data
  url: https://artifacts.apis.io/metadao/skills/metadao-market-data.md
- name: Look up MetaDAO token supply
  slug: metadao-token-supply
  url: https://artifacts.apis.io/metadao/skills/metadao-token-supply.md
slug: metadao
tags:
- Company
- Crypto Tools
- DeFi
- Solana
- Decentralized Exchange
- Governance
- Market Data
- Futarchy
website: https://metadao.fi
---
