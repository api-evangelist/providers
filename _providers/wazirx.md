---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: WazirX Agentic Access
  operation_count: 27
  slug: wazirx-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 1
apis:
- baseURL: wss://stream.wazirx.com/stream
  baseurl_source: declared
  description: The WazirX WebSocket API provides real-time streaming for market data including trades, 24hr tickers, candlestick (kline) data, and order book depth updates. Private streams for account balance change
  name: WazirX WebSocket API
  slug: wazirx-websocket-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for account information and balances
  name: WazirX Account API
  slug: wazirx-account-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  conformant_ops: 2
  description: General API endpoints for connectivity and system information
  name: WazirX General API
  slug: wazirx-general-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public market data endpoints for price, volume, and order book information
  name: WazirX Market Data API
  slug: wazirx-market-data-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for sub-account management and fund transfers
  name: WazirX Sub-Account API
  slug: wazirx-sub-account-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for order management and trade history
  name: WazirX Trading API
  slug: wazirx-trading-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Authenticated endpoints for coin and withdrawal/deposit management
  name: WazirX Wallet API
  slug: wazirx-wallet-api
- baseURL: https://api.wazirx.com
  baseurl_source: declared
  description: Endpoints for WebSocket authentication token generation
  name: WazirX WebSocket API
  slug: wazirx-websocket-api
artifact_total: 32
collections:
- collection_type: open
  name: WazirX REST Account API
  slug: open-wazirx-account-api
- collection_type: open
  name: WazirX REST Account General API
  slug: open-wazirx-general-api
- collection_type: open
  name: WazirX REST Account Market Data API
  slug: open-wazirx-market-data-api
- collection_type: open
  name: WazirX REST Account Sub-Account API
  slug: open-wazirx-sub-account-api
- collection_type: open
  name: WazirX REST Account Trading API
  slug: open-wazirx-trading-api
- collection_type: open
  name: WazirX REST Account Wallet API
  slug: open-wazirx-wallet-api
- collection_type: open
  name: WazirX REST Account WebSocket API
  slug: open-wazirx-websocket-api
common:
- group: other
  href: https://artifacts.apis.io/wazirx/capabilities/wazirx-capability-edges.yml
  title: WazirX Business Capability Map
  type: CapabilityMap
  url: capabilities/wazirx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wazirx/agentic-access/wazirx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wazirx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wazirx/security/wazirx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wazirx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wazirx/authentication/wazirx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wazirx-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wazirx.com/
- group: company
  title: ''
  type: Blog
  url: https://wazirx.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.wazirx.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/WazirX
- group: operate
  title: ''
  type: Status
  url: https://wazirx.statuspage.io/
- group: start
  title: ''
  type: Signup
  url: https://wazirx.com/register
- group: start
  title: ''
  type: Login
  url: https://wazirx.com/login
- group: auth
  title: ''
  type: ApiKeysSettings
  url: https://wazirx.com/settings/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wazirx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wazirx.com/privacy
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/wazirx/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/wazirx/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/wazirx/refs/heads/main/finops/finops.yml
- group: other
  href: https://artifacts.apis.io/wazirx/eligibility/wazirx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wazirx-eligibility.yml
created: '2026-06-13'
description: WazirX is an Indian cryptocurrency exchange (transitioning to Zettai) providing REST and WebSocket APIs for spot trading on INR and crypto markets, order management, market data, account management, and wallet operations. The exchange supports automated trading via HMAC SHA256-authenticated endpoints and real-time streaming through WebSocket connections.
examples:
- key_count: 3
  name: Exchange Info Response
  slug: exchange-info-response
- key_count: 3
  name: Order Book Response
  slug: order-book-response
- key_count: 9
  name: Order Create Request
  slug: order-create-request
- key_count: 12
  name: Order Response
  slug: order-response
- key_count: 0
  name: Ping Response
  slug: ping-response
- key_count: 11
  name: Ticker 24Hr Response
  slug: ticker-24hr-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wazirx.png
json_schemas:
- name: WazirX Order
  property_count: 12
  slug: order
- name: WazirX 24hr Ticker
  property_count: 11
  slug: ticker
- name: WazirX Trade
  property_count: 6
  slug: trade
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
layout: provider
modified: '2026-06-13'
name: WazirX
nav: Providers
network: true
overview: 'WazirX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including WebSocket API, Account API, General API, and 5 more. Tagged areas include Cryptocurrency, Exchange, Trading, INR, and India.


  The WazirX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WazirX''s developer surface includes authentication, engineering blog, support, GitHub presence, status page, signup flow, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 37
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: WazirX — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wazirx-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wazirx/wazirx-2026-06-20T201306.png
security:
- kind: authentication
  name: WazirX Authentication
  slug: wazirx-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: WazirX Domain Security
  slug: wazirx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wazirx
tags:
- Cryptocurrency
- Exchange
- Trading
- INR
- India
- Bitcoin
- WebSocket
- Market Data
website: https://wazirx.com/
---
