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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Upbit Agentic Access
  operation_count: 44
  slug: upbit-agentic-access
  summary_line: 44 operations · 13 acting
api_count: 1
apis:
- description: The Upbit WebSocket API delivers real-time streaming data for market and account events. Public streams include live tickers, full orderbook updates, OHLCV candles, and trade feeds for any trading pai
  name: Upbit WebSocket API
  slug: websocket-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Account balance and portfolio endpoints — JWT required
  name: Upbit Exchange - Account API
  slug: upbit-exchange-account-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Deposit management endpoints — JWT required
  name: Upbit Exchange - Deposits API
  slug: upbit-exchange-deposits-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Order management endpoints — JWT required
  name: Upbit Exchange - Orders API
  slug: upbit-exchange-orders-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Service status and API key endpoints — JWT required
  name: Upbit Exchange - Service API
  slug: upbit-exchange-service-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Travel Rule compliance endpoints — JWT required
  name: Upbit Exchange - Travel Rule API
  slug: upbit-exchange-travel-rule-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  description: Withdrawal management endpoints — JWT required
  name: Upbit Exchange - Withdrawals API
  slug: upbit-exchange-withdrawals-api
- baseURL: https://api.upbit.com
  baseurl_source: declared
  conformant_ops: 1
  description: Public market data endpoints — no authentication required
  name: Upbit Quotation API
  slug: upbit-quotation-api
artifact_total: 24
collections:
- collection_type: open
  name: Upbit REST Exchange - Account API
  slug: open-upbit-exchange-account-api
- collection_type: open
  name: Upbit REST Exchange - Account Exchange - Deposits API
  slug: open-upbit-exchange-deposits-api
- collection_type: open
  name: Upbit REST Exchange - Account Exchange - Orders API
  slug: open-upbit-exchange-orders-api
- collection_type: open
  name: Upbit REST Exchange - Account Exchange - Service API
  slug: open-upbit-exchange-service-api
- collection_type: open
  name: Upbit REST Exchange - Account Exchange - Travel Rule API
  slug: open-upbit-exchange-travel-rule-api
- collection_type: open
  name: Upbit REST Exchange - Account Exchange - Withdrawals API
  slug: open-upbit-exchange-withdrawals-api
- collection_type: open
  name: Upbit REST Exchange - Account Quotation API
  slug: open-upbit-quotation-api
common:
- group: other
  href: https://artifacts.apis.io/upbit/capabilities/upbit-capability-edges.yml
  title: Upbit Business Capability Map
  type: CapabilityMap
  url: capabilities/upbit-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/upbit/plans/upbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upbit-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/upbit/finops/upbit-finops.yml
  title: ''
  type: FinOps
  url: finops/upbit-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.upbit.com/blog/
- group: agent
  href: https://artifacts.apis.io/upbit/agentic-access/upbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upbit/security/upbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/upbit/security/upbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upbit/authentication/upbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upbit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://upbit.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://global-docs.upbit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://global-docs.upbit.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://global-docs.upbit.com/docs/first-exchange-api-call
- group: auth
  title: ''
  type: Authentication
  url: https://global-docs.upbit.com/reference/auth
- group: operate
  title: ''
  type: RateLimits
  url: https://global-docs.upbit.com/reference/rate-limits
- group: build
  title: ''
  type: GitHub
  url: https://github.com/upbit-exchange
- group: build
  title: ''
  type: SDKs
  url: https://global-docs.upbit.com/docs/sdk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upbit.com/service_center/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upbit.com/service_center/privacy_policy
- group: operate
  title: ''
  type: Support
  url: https://global-docs.upbit.com/docs/support
- group: agent
  title: ''
  type: LlmsText
  url: https://global-docs.upbit.com/llms.txt
- group: other
  title: ''
  type: Announcements
  url: https://global-docs.upbit.com/docs/announcements
created: '2026-06-13'
description: Upbit is a leading South Korean cryptocurrency exchange operated by Dunamu Inc., offering REST and WebSocket APIs for market data retrieval, order management, account balances, and transaction history. Developers must register an Upbit account with security level 2 or higher to issue API keys. Authenticated requests use JWT bearer tokens (HS512) generated from an Access Key and Secret Key pair, while public quotation endpoints (market data, tickers, orderbooks, candles) require no authentication. Upbit supports KRW, BTC, and USDT trading markets and complies with travel-rule regulations for digital asset transfers. Regional API endpoints are available for Korea, Singapore, Indonesia, and Thailand.
finops:
- has_sources: true
  method: generated
  name: Upbit Finops
  primary_unit: ''
  service_category: Financial Services
  slug: upbit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upbit.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-10-06'
name: Upbit
nav: Providers
network: true
overview: 'Upbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Exchange - Account API, Exchange - Deposits API, Exchange - Orders API, and 5 more. Tagged areas include Cryptocurrency, Exchange, Market Data, Order, and Trading.


  The Upbit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Upbit''s developer surface includes engineering blog, authentication, documentation, getting-started guide, GitHub presence, support, and 15 more developer resources.'
plans:
- name: Upbit Plans Pricing
  plan_count: 2
  slug: upbit-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: Upbit Rate Limits
  slug: upbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Upbit API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: upbit-rules
score:
  band: thin
  composite: 38.0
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
    base: 37.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 58.1
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 38.0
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upbit/upbit-2026-06-20T200501.png
security:
- kind: authentication
  name: Upbit Authentication
  slug: upbit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Upbit Domain Security
  slug: upbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Upbit Vulnerability Disclosure
  slug: upbit-vulnerability-disclosure
  summary_line: no policy recorded
slug: upbit
tags:
- Cryptocurrency
- Exchange
- Market Data
- Order
- Trading
- WebSocket
website: https://upbit.com
---
