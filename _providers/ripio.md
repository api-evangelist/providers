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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Ripio Agentic Access
  operation_count: 47
  slug: ripio-agentic-access
  summary_line: 47 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Book API from Ripio — 2 operation(s) for book.
  name: Ripio Book API
  slug: ripio-book-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Cryptocurrency Deposits API from Ripio — 2 operation(s) for cryptocurrency deposits.
  name: Ripio Cryptocurrency Deposits API
  slug: ripio-cryptocurrency-deposits-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Cryptocurrency Withdrawals API from Ripio — 3 operation(s) for cryptocurrency withdrawals.
  name: Ripio Cryptocurrency Withdrawals API
  slug: ripio-cryptocurrency-withdrawals-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The General endpoints API from Ripio — 3 operation(s) for general endpoints.
  name: Ripio General endpoints API
  slug: ripio-general-endpoints-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Orders API from Ripio — 11 operation(s) for orders.
  name: Ripio Orders API
  slug: ripio-orders-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  conformant_ops: 5
  description: The public endpoints have a reduced requests limit and a 30 seconds cache. For increased limits, use the private endpoints.
  name: Ripio Public API
  slug: ripio-public-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Ticker API from Ripio — 2 operation(s) for ticker.
  name: Ripio Ticker API
  slug: ripio-ticker-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Ticket API from Ripio — 1 operation(s) for ticket.
  name: Ripio Ticket API
  slug: ripio-ticket-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The Transactions API from Ripio — 1 operation(s) for transactions.
  name: Ripio Transactions API
  slug: ripio-transactions-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The User API from Ripio — 6 operation(s) for user.
  name: Ripio User API
  slug: ripio-user-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: API to check addresses of wallets.
  name: Ripio Wallets API
  slug: ripio-wallets-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The WebSocket API API from Ripio — 0 operation(s) for websocket api.
  name: Ripio WebSocket API
  slug: ripio-websocket-api-api
- baseURL: https://api.ripiotrade.co/v4/
  baseurl_source: declared
  description: The WebSocket Stream API from Ripio — 0 operation(s) for websocket stream.
  name: Ripio WebSocket Stream API
  slug: ripio-websocket-stream-api
artifact_total: 45
asyncapis:
- description: ''
  name: Ripio Trade Webhooks
  slug: ripio-trade-webhooks
collections:
- collection_type: postman
  name: Ripio Trade - API Documentation Book API
  slug: postman-ripio-book-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Cryptocurrency Deposits API
  slug: postman-ripio-cryptocurrency-deposits-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Cryptocurrency Withdrawals API
  slug: postman-ripio-cryptocurrency-withdrawals-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book General endpoints API
  slug: postman-ripio-general-endpoints-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Orders API
  slug: postman-ripio-orders-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Public API
  slug: postman-ripio-public-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Ticker API
  slug: postman-ripio-ticker-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Ticket API
  slug: postman-ripio-ticket-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Transactions API
  slug: postman-ripio-transactions-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book User API
  slug: postman-ripio-user-api
- collection_type: postman
  name: Ripio Trade - API Documentation Book Wallets API
  slug: postman-ripio-wallets-api
- collection_type: open
  name: Ripio Trade - API Documentation Book API
  slug: open-ripio-book-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Cryptocurrency Deposits API
  slug: open-ripio-cryptocurrency-deposits-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Cryptocurrency Withdrawals API
  slug: open-ripio-cryptocurrency-withdrawals-api
- collection_type: open
  name: Ripio Trade - API Documentation Book General endpoints API
  slug: open-ripio-general-endpoints-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Orders API
  slug: open-ripio-orders-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Public API
  slug: open-ripio-public-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Ticker API
  slug: open-ripio-ticker-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Ticket API
  slug: open-ripio-ticket-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Transactions API
  slug: open-ripio-transactions-api
- collection_type: open
  name: Ripio Trade - API Documentation Book User API
  slug: open-ripio-user-api
- collection_type: open
  name: Ripio Trade - API Documentation Book Wallets API
  slug: open-ripio-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/ripio/capabilities/ripio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ripio-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ripio/overview
- group: company
  title: ''
  type: Website
  url: https://www.ripio.com/ar/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.ripiotrade.co/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.ripiotrade.co/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.ripiotrade.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://trade.ripio.com/market/api/token
- group: operate
  title: ''
  type: Support
  url: https://help-ar.ripio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ripio
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ripio.com/
- group: start
  title: ''
  type: SignUp
  url: https://auth.ripio.com/#/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.ripio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.ripio.com/
- group: auth
  href: https://artifacts.apis.io/ripio/authentication/ripio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ripio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ripio/agentic-access/ripio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ripio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ripio/lifecycle/ripio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ripio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.ripiotrade.co/#tag/V3-Endpoint-Migrations
- group: design
  href: https://artifacts.apis.io/ripio/conventions/ripio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ripio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripio/conventions/ripio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ripio-conventions.yml
- group: design
  href: https://artifacts.apis.io/ripio/errors/ripio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ripio-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/ripio/rate-limits/ripio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ripio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ripio/asyncapi/ripio-trade-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ripio-trade-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ripio/data-model/ripio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ripio/mcp/ripio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ripio-mcp.yml
- group: build
  href: https://artifacts.apis.io/ripio/packages/ripio-packages.yml
  title: ''
  type: Packages
  url: packages/ripio-packages.yml
- group: build
  href: https://artifacts.apis.io/ripio/packages/ripio-packages.yml
  title: ''
  type: SDKs
  url: packages/ripio-packages.yml
- group: design
  href: https://artifacts.apis.io/ripio/conformance/ripio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripio-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ripio.com/es/seguridad
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ripio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ripio/security
- group: auth
  href: https://artifacts.apis.io/ripio/security/ripio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ripio-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/ripio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ripio/llms/ripio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripio-llms.txt
- group: other
  href: https://artifacts.apis.io/ripio/overlays/ripio-trade-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ripio-trade-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/ripio/deprecation/ripio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/ripio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/ripio/compliance/ripio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ripio-compliance.yml
created: '2026-07-17'
description: Ripio is a Latin American cryptocurrency exchange founded in 2013, offering crypto trading, stablecoins, DeFi products, a Visa crypto card, and B2B infrastructure and liquidity across Brazil, Argentina, Chile, Uruguay, Colombia, Mexico, Peru and Spain. Its developer-facing product is the Ripio Trade API (v4) — a REST and WebSocket trading API covering market data, order management, balances, statements, cryptocurrency deposits and withdrawals, and real-time streaming. Authentication uses an API Token plus HMAC-SHA256 request signing. The platform is SOC 2 Type II certified with a HackerOne bug bounty. Backed by Pantera Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ripio.png
layout: provider
modified: '2026-07-21'
name: Ripio
nav: Providers
network: true
overview: 'Ripio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Book API, Cryptocurrency Deposits API, Cryptocurrency Withdrawals API, and 10 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Blockchain.


  The Ripio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ripio''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, and 31 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 4
  name: Ripio Rate Limits
  slug: ripio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Ripio API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 8
  slug: ripio-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 20.6
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.96
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 64.9
    discoverability: 73.2
    operational_transparency: 72.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/ripio/ripio-2026-08-17T081611.png
security:
- kind: authentication
  name: Ripio Authentication
  slug: ripio-authentication
  summary_line: apiToken · 1 scheme
- kind: domain-security
  name: Ripio Domain Security
  slug: ripio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ripio Vulnerability Disclosure
  slug: ripio-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Ripio Trust Center
  slug: ripio-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: Withdraw cryptocurrency from Ripio Trade
  slug: ripio-crypto-withdrawal
- name: Place and manage a Ripio Trade order
  slug: ripio-place-and-manage-order
slug: ripio
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Blockchain
- Latin America
- Bitcoin
- Stablecoins
website: https://www.ripio.com/ar/
---
