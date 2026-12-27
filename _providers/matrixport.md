---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Matrixport Agentic Access
  operation_count: 39
  slug: matrixport-agentic-access
  summary_line: 39 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The Account API from Matrixport — 9 operation(s) for account.
  name: Matrixport Account API
  slug: matrixport-account-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The Batch Orders API from Matrixport — 2 operation(s) for batch orders.
  name: Matrixport Batch Orders API
  slug: matrixport-batch-orders-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The Block Trade API from Matrixport — 2 operation(s) for block trade.
  name: Matrixport Block Trade API
  slug: matrixport-block-trade-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The Market API from Matrixport — 11 operation(s) for market.
  name: Matrixport Market API
  slug: matrixport-market-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The Order API from Matrixport — 8 operation(s) for order.
  name: Matrixport Order API
  slug: matrixport-order-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The System API from Matrixport — 3 operation(s) for system.
  name: Matrixport System API
  slug: matrixport-system-api
- baseURL: https://api.bit.com
  baseurl_source: declared
  description: The WebSocket API from Matrixport — 1 operation(s) for websocket.
  name: Matrixport WebSocket API
  slug: matrixport-websocket-api
artifact_total: 21
asyncapis:
- description: 'Public and private WebSocket streaming for the bit.com exchange. Channel names are taken verbatim from the official bitcom-python-umapi SDK (bit_ws_public.py / bit_ws_private.py). Clients connect and '
  name: bit.com (Matrixport) WebSocket streaming API
  slug: matrixport-websocket
collections:
- collection_type: open
  name: bit.com v1 API (Matrixport) Account API
  slug: open-matrixport-account-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account Batch Orders API
  slug: open-matrixport-batch-orders-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account Block Trade API
  slug: open-matrixport-block-trade-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account Market API
  slug: open-matrixport-market-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account Order API
  slug: open-matrixport-order-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account System API
  slug: open-matrixport-system-api
- collection_type: open
  name: bit.com v1 API (Matrixport) Account WebSocket API
  slug: open-matrixport-websocket-api
common:
- group: other
  href: https://artifacts.apis.io/matrixport/capabilities/matrixport-capability-edges.yml
  title: Matrixport Business Capability Map
  type: CapabilityMap
  url: capabilities/matrixport-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bit.com/news/
- group: agent
  href: https://artifacts.apis.io/matrixport/agentic-access/matrixport-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matrixport-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.bit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.bit.com/docs/en-us/spot.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.bit.com/docs/en-us/futures.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitcom-exchange
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bit.com/docs/en-us/change_log.html
- group: build
  href: https://artifacts.apis.io/matrixport/packages/matrixport-packages.yml
  title: ''
  type: Packages
  url: packages/matrixport-packages.yml
- group: build
  href: https://artifacts.apis.io/matrixport/packages/matrixport-packages.yml
  title: ''
  type: SDKs
  url: packages/matrixport-packages.yml
- group: auth
  href: https://artifacts.apis.io/matrixport/authentication/matrixport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matrixport-authentication.yml
- group: design
  href: https://artifacts.apis.io/matrixport/conventions/matrixport-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matrixport-conventions.yml
- group: design
  href: https://artifacts.apis.io/matrixport/lifecycle/matrixport-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matrixport-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matrixport/conformance/matrixport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matrixport-conformance.yml
- group: agent
  href: https://artifacts.apis.io/matrixport/well-known/matrixport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matrixport-well-known.yml
- group: auth
  href: https://artifacts.apis.io/matrixport/security/matrixport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matrixport-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/matrixport/mcp/matrixport-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/matrixport-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matrixport/llms/matrixport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matrixport-llms.txt
- group: design
  href: https://artifacts.apis.io/matrixport/asyncapi/matrixport-websocket.yml
  title: ''
  type: Webhooks
  url: asyncapi/matrixport-websocket.yml
- group: docs
  href: https://artifacts.apis.io/matrixport/asyncapi/matrixport-websocket.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/matrixport-websocket.yml
- group: agent
  href: https://artifacts.apis.io/matrixport/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/matrixport/errors/matrixport-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matrixport-problem-types.yml
- group: design
  href: https://artifacts.apis.io/matrixport/data-model/matrixport-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matrixport-data-model.yml
created: '2026-07-17'
description: Matrixport is a digital-asset financial services firm whose trading and derivatives venue, bit.com, exposes a public v1 REST and WebSocket API for spot, USD-margined (USD-M) and coin-margined (COIN-M) futures, perpetual swaps, and options, plus Paradigm-style block trades. The API authenticates with an access key and HMAC-SHA256 request signing, and covers market data (index, instruments, tickers, orderbooks, klines, funding), account, position, and full order-management (new/amend/cancel/close, batch orders, stop orders, MMP). First-party SDKs are published for Go, Python, and Java. Added to the API Evangelist network as a crypto-finance provider and enriched from its public developer surface and official SDK repositories.
image: https://www.bit.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Matrixport
nav: Providers
network: true
overview: 'Matrixport publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Batch Orders API, Block Trade API, and 4 more. Tagged areas include Company, Crypto Finance, Cryptocurrency Exchange, Trading, and Derivatives.


  The Matrixport catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Matrixport''s developer surface includes engineering blog, documentation, API reference, changelog, authentication, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Matrixport API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: matrixport-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.98
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/matrixport/matrixport-2026-07-25T230424.png
security:
- kind: authentication
  name: Matrixport Authentication
  slug: matrixport-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Matrixport Domain Security
  slug: matrixport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Place and manage an order on bit.com
  slug: matrixport-place-and-manage-order
  url: https://artifacts.apis.io/matrixport/skills/matrixport-place-and-manage-order.md
- name: Stream bit.com market data and account events
  slug: matrixport-stream-market-data
  url: https://artifacts.apis.io/matrixport/skills/matrixport-stream-market-data.md
slug: matrixport
tags:
- Company
- Crypto Finance
- Cryptocurrency Exchange
- Trading
- Derivatives
- Options
- Futures
- Perpetuals
- WebSocket
- REST API
- Real-Time
- Fintech
- Digital Assets
- Cryptocurrency
- Institutional
website: https://www.bit.com
---
