---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CoinBeacon Agentic Access
  operation_count: 53
  slug: coinbeacon-io-agentic-access
  summary_line: 53 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) at api.coinbeacon.io/mcp that gives AI apps live crypto market data (market overview, coin overview and trend, movers, pumps and dumps, funding, open interest, liqu
  name: CoinBeacon MCP Server
  slug: coinbeacon-mcp-server
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: The raw OHLCV series behind the charts, the instrument catalogue for each venue, and live quotes for up to 30 markets in one call.
  name: CoinBeacon Candles and quotes API
  slug: coinbeacon-io-candles-and-quotes-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Perpetual funding across eight venues, every rate normalized to a common 8-hour basis so venues settling at 1h, 4h and 8h are directly comparable.
  name: CoinBeacon Funding API
  slug: coinbeacon-io-funding-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: What price did after each indicator event, measured against each coin's own usual move rather than against zero.
  name: CoinBeacon Indicator History API
  slug: coinbeacon-io-indicator-history-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Forced closes as they print, aggregated, and clustered into cascades. Binance futures.
  name: CoinBeacon Liquidations API
  slug: coinbeacon-io-liquidations-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: 'The macro picture: what is moving, how the market is positioned, and how it feels.'
  name: CoinBeacon Market API
  slug: coinbeacon-io-market-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: The CoinMarketCap-sourced snapshot the site's own boards read from.
  name: CoinBeacon Market cap API
  slug: coinbeacon-io-market-cap-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Every coin's open interest summed across the futures exchanges we track, each exchange's line and the history, plus Binance's own series.
  name: CoinBeacon Open interest API
  slug: coinbeacon-io-open-interest-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Detector hits, distance from all-time high and low, and sharp recent moves.
  name: CoinBeacon Price action API
  slug: coinbeacon-io-price-action-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Instrument search, your key's usage, the plan limits and credit costs the enforcement code actually reads, and the product changelog.
  name: CoinBeacon Reference data API
  slug: coinbeacon-io-reference-data-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Seventeen ready-made screens, your own screens on any of the 135 metrics, and the metric list itself.
  name: CoinBeacon Screener API
  slug: coinbeacon-io-screener-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: The scored pattern-and-structure board, with a checklist and a written read per market.
  name: CoinBeacon Smart Setups API
  slug: coinbeacon-io-smart-setups-api
- baseURL: https://api.coinbeacon.io
  baseurl_source: declared
  description: Directional trend scores per timeframe, across a venue or per base asset.
  name: CoinBeacon Trend Scanner API
  slug: coinbeacon-io-trend-scanner-api
artifact_total: 26
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.coinbeacon.io</dd
- group: agent
  href: https://artifacts.apis.io/coinbeacon-io/agentic-access/coinbeacon-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinbeacon-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coinbeacon-io/rate-limits/coinbeacon-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinbeacon-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinbeacon-io/plans/coinbeacon-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinbeacon-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/rules/coinbeacon-io-rules.yml
  title: ''
  type: Spectral
  url: rules/coinbeacon-io-rules.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/json-ld/coinbeacon-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinbeacon-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/vocabulary/coinbeacon-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinbeacon-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coinbeacon-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/data-model/coinbeacon-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinbeacon-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coinbeacon-io/changelog/coinbeacon-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coinbeacon-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/conventions/coinbeacon-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinbeacon-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/security/coinbeacon-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coinbeacon-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/authentication/coinbeacon-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinbeacon-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/scopes/coinbeacon-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coinbeacon-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://coinbeacon.io/docs/api
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/lifecycle/coinbeacon-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinbeacon-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/errors/coinbeacon-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinbeacon-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinbeacon-io/conformance/coinbeacon-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinbeacon-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/coinbeacon-io/overlays/coinbeacon-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinbeacon-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coinbeacon-io/llms/coinbeacon-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinbeacon-io-llms.txt
- group: build
  href: https://artifacts.apis.io/coinbeacon-io/mcp/coinbeacon-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/coinbeacon-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coinbeacon-io/mcp/coinbeacon-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coinbeacon-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/well-known/coinbeacon-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinbeacon-io-security.txt
- group: agent
  href: https://artifacts.apis.io/coinbeacon-io/well-known/coinbeacon-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinbeacon-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinbeacon-io/hosts/coinbeacon-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coinbeacon-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/coinbeacon-io/integrations/coinbeacon-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coinbeacon-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/security/coinbeacon-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinbeacon-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinbeacon-io/security/coinbeacon-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinbeacon-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinbeacon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coinbeacon.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://coinbeacon.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://coinbeacon.io/academy/getting-started
- group: operate
  title: ''
  type: Support
  url: https://coinbeacon.io/contact
- group: company
  title: ''
  type: Blog
  url: https://coinbeacon.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinbeaconhq
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/coinbeaconhq/coinbeacon-api-examples
- group: commercial
  title: ''
  type: Pricing
  url: https://coinbeacon.io/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://coinbeacon.io/docs/api#pricing
- group: start
  title: ''
  type: Login
  url: https://coinbeacon.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.coinbeacon.io/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinbeacon.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinbeacon.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://coinbeacon.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://coinbeacon.io/status
- group: company
  title: ''
  type: Newsroom
  url: https://coinbeacon.io/features/news
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://coinbeacon.io/privacy
created: '2026-12-24'
description: 'CoinBeacon is a crypto market monitoring and alerting app: live prices, trends, perpetual funding rates, liquidations and open interest, screeners and chart-pattern detection, watchlists, and alerts delivered by push, Telegram, Discord, email, Slack, webhook, phone call or SMS, with prices read from dozens of exchanges. It publishes a read-only JSON market data API at api.coinbeacon.io, called with a free X-API-Key and metered in credits on free and paid plans, and a remote MCP server (Streamable HTTP, OAuth or API key) that lets ChatGPT, Claude, Grok and other AI apps read the same data and set, pause or resume price alerts. It is not an exchange or broker and places no trades.'
image: https://api.coinbeacon.io/logo-192.png
jsonld:
- class_count: 1
  name: Coinbeacon Io Context
  property_count: 5
  slug: coinbeacon-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.coinbeacon.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: CoinBeacon MCP Server
  slug: coinbeacon-mcp-server
modified: '2026-12-24'
name: CoinBeacon
nav: Providers
network: true
overview: 'CoinBeacon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Candles and quotes API, Funding API, Indicator History API, and 10 more. Tagged areas include Company, Cryptocurrency, Market Data, Funding Rates, and Liquidations.


  The CoinBeacon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoinBeacon''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: CoinBeacon Plans Pricing
  plan_count: 5
  slug: coinbeacon-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: CoinBeacon Rate Limits
  slug: coinbeacon-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: CoinBeacon API Rules
  rule_count: 75
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 4
  slug: coinbeacon-io-rules
scopes:
- name: CoinBeacon Scopes
  scope_count: 4
  slug: coinbeacon-io-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 20.6
      score: 46.8
      weight: 0.15
    base: 62.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CoinBeacon Authentication
  slug: coinbeacon-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CoinBeacon Domain Security
  slug: coinbeacon-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CoinBeacon Vulnerability Disclosure
  slug: coinbeacon-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: funding-rate-scan
  slug: coinbeacon-io-funding-rate-scan
  url: https://artifacts.apis.io/coinbeacon-io/skills/coinbeacon-io-funding-rate-scan.md
- name: liquidation-monitor
  slug: coinbeacon-io-liquidation-monitor
  url: https://artifacts.apis.io/coinbeacon-io/skills/coinbeacon-io-liquidation-monitor.md
- name: market-snapshot
  slug: coinbeacon-io-market-snapshot
  url: https://artifacts.apis.io/coinbeacon-io/skills/coinbeacon-io-market-snapshot.md
slug: coinbeacon-io
tags:
- Company
- Cryptocurrency
- Market Data
- Funding Rates
- Liquidations
- Open Interest
- Alerts
- MCP
- Trading Tools
website: https://coinbeacon.io/
---
