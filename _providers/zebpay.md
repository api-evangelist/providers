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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: ZebPay Agentic Access
  operation_count: 34
  slug: zebpay-agentic-access
  summary_line: 34 operations · 8 acting
api_count: 2
apis:
- description: Spot trading API on sapi.zebpay.com (market data, orders, balances), documented in markdown in the zebpay-api-references GitHub repository. No machine-readable contract is published for it.
  name: ZebPay Spot API v2
  slug: zebpay-spot-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures API from ZebPay — 1 operation(s) for futures.
  name: ZebPay Futures API
  slug: zebpay-futures-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures > Exchange API from ZebPay — 2 operation(s) for futures > exchange.
  name: ZebPay Futures > Exchange API
  slug: zebpay-futures-exchange-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures > Market API from ZebPay — 5 operation(s) for futures > market.
  name: ZebPay Futures > Market API
  slug: zebpay-futures-market-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures > Trade API from ZebPay — 9 operation(s) for futures > trade.
  name: ZebPay Futures > Trade API
  slug: zebpay-futures-trade-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures > User Leverage API from ZebPay — 2 operation(s) for futures > user leverage.
  name: ZebPay Futures > User Leverage API
  slug: zebpay-futures-user-leverage-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: The Futures > Wallet API from ZebPay — 1 operation(s) for futures > wallet.
  name: ZebPay Futures > Wallet API
  slug: zebpay-futures-wallet-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: <p>These APIs returns market details including ticker(s), book (pending orders), trades (executed orders) etc.</p>
  name: ZebPay Market API
  slug: zebpay-market-api
- baseURL: https://futuresbe.zebpay.com
  baseurl_source: declared
  description: <p>This endpoint allows users to read order data, create a new order, or cancel a previously placed order.</p> <h3 id="signature-generation-for-post-methods"><strong>Signature Generation for POST Meth
  name: ZebPay Trade API
  slug: zebpay-trade-api-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/zebpay/capabilities/zebpay-capability-edges.yml
  title: ZebPay Business Capability Map
  type: CapabilityMap
  url: capabilities/zebpay-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/zebpay/rate-limits/zebpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zebpay-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/zebpay/agentic-access/zebpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zebpay-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zebpay/rules/zebpay-rules.yml
  title: ''
  type: Spectral
  url: rules/zebpay-rules.yml
- group: design
  href: https://artifacts.apis.io/zebpay/vocabulary/zebpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zebpay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zebpay/conformance/zebpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zebpay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zebpay/llms/zebpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zebpay-llms.txt
- group: agent
  href: https://artifacts.apis.io/zebpay/mcp/zebpay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zebpay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zebpay/well-known/zebpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zebpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/zebpay/hosts/zebpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zebpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/zebpay/vendors/zebpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zebpay-vendors.yml
- group: build
  href: https://artifacts.apis.io/zebpay/packages/zebpay-packages.yml
  title: ''
  type: SDKs
  url: packages/zebpay-packages.yml
- group: build
  href: https://artifacts.apis.io/zebpay/packages/zebpay-packages.yml
  title: ''
  type: Packages
  url: packages/zebpay-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://zebpay.com/features/security
- group: auth
  href: https://artifacts.apis.io/zebpay/authentication/zebpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zebpay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zebpay/security/zebpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zebpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zebpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zebpay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.zebpay.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://zebpay.com/app/api-trading
- group: company
  title: ''
  type: Blog
  url: https://zebpay.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zebpay.com/features/pricing
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.zebpay.com/onboarding
- group: operate
  title: ''
  type: Support
  url: https://help.zebpay.com/support/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zebpay
- group: build
  title: ''
  type: Postman
  url: https://docs.zebpay.com/
created: '2026-10-13'
description: ZebPay is an Indian cryptocurrency exchange offering spot trading in INR and USDT pairs and crypto futures. It publishes REST APIs for spot (sapi.zebpay.com, documented on GitHub), a legacy spot API (www.zebapi.com) and futures (futuresbe.zebpay.com), public Postman documentation at docs.zebpay.com and apidocs.zebpay.com, WebSocket market streams, futures webhooks, and an MCP server for AI-assisted trading.
layout: provider
mcp_servers:
- description: 'ZebPay publishes an MCP server in its own GitHub organization (github.com/zebpay/zebpay-mcp-server, TypeScript, @modelcontextprotocol/sdk) exposing spot and futures market-data and trading tools over '
  name: ZebPay MCP Server
  slug: zebpay-mcp-yml
modified: '2026-10-13'
name: ZebPay
nav: Providers
network: true
overview: 'ZebPay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Futures API, Futures > Exchange API, Futures > Market API, and 6 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Futures.


  The ZebPay catalog on APIs.io includes 1 Spectral governance ruleset.


  ZebPay''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 19 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 3
  name: ZebPay Rate Limits
  slug: zebpay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ZebPay API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: zebpay-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.6
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 50.2
    developer_ergonomics: 58.1
    discoverability: 68.3
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zebpay/zebpay-2026-11-03T150432.png
security:
- kind: authentication
  name: ZebPay Authentication
  slug: zebpay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ZebPay Domain Security
  slug: zebpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zebpay
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Futures
- India
- Market Data
- MCP
website: https://zebpay.com
---
