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
  - sandbox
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Hibachi Agentic Access
  operation_count: 27
  slug: hibachi-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.hibachi.xyz
  baseurl_source: declared
  description: 'Authenticated capital movement: balance, deposit info, withdraw, transfer'
  name: Hibachi Capital API
  slug: hibachi-capital-api
- baseURL: https://api.hibachi.xyz
  baseurl_source: declared
  description: 'Public market data: contracts, prices, stats, trades, klines, orderbook, funding rates'
  name: Hibachi Market API
  slug: hibachi-market-api
- baseURL: https://api.hibachi.xyz
  baseurl_source: declared
  description: 'Authenticated trading: orders, positions, account info, settlements, leverage'
  name: Hibachi Trade API
  slug: hibachi-trade-api
artifact_total: 15
asyncapis:
- description: Hibachi exposes a WebSocket API alongside its REST API for lower-latency access to real-time trading and market data. Public market streams (/ws/market) require no API key; account and trading streams
  name: Hibachi WebSocket API
  slug: hibachi-ws-asyncapi
collections:
- collection_type: open
  name: Hibachi Capital API
  slug: open-hibachi-capital-api
- collection_type: open
  name: Hibachi Capital Market API
  slug: open-hibachi-market-api
- collection_type: open
  name: Hibachi Capital Trade API
  slug: open-hibachi-trade-api
common:
- group: company
  title: ''
  type: Website
  url: https://hibachi.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hibachi.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hibachi.xyz/hibachi-docs/api-and-developer-tools.md
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.hibachi.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hibachi.xyz/hibachi-docs/getting-started.md
- group: company
  title: ''
  type: Blog
  url: https://blog.hibachi.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hibachi-xyz
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.hibachi.xyz/hibachi-docs/trading/fees.md
- group: start
  title: ''
  type: SignUp
  url: https://hibachi.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hibachi.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hibachi.xyz/privacy
- group: build
  title: ''
  type: Postman
  url: https://api-doc.hibachi.xyz/
- group: docs
  href: https://artifacts.apis.io/hibachi/openapi/_original/hibachi-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/hibachi-openapi.yml
- group: docs
  href: https://artifacts.apis.io/hibachi/asyncapi/hibachi-ws-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/hibachi-ws-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/hibachi/authentication/hibachi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hibachi-authentication.yml
- group: build
  href: https://artifacts.apis.io/hibachi/packages/hibachi-packages.yml
  title: ''
  type: Packages
  url: packages/hibachi-packages.yml
- group: build
  href: https://artifacts.apis.io/hibachi/packages/hibachi-packages.yml
  title: ''
  type: SDKs
  url: packages/hibachi-packages.yml
- group: agent
  href: https://artifacts.apis.io/hibachi/mcp/hibachi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hibachi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hibachi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hibachi/llms/hibachi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hibachi-llms.txt
- group: other
  href: https://artifacts.apis.io/hibachi/overlays/hibachi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hibachi-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hibachi/conformance/hibachi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hibachi-conformance.yml
- group: design
  href: https://artifacts.apis.io/hibachi/errors/hibachi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hibachi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hibachi/lifecycle/hibachi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hibachi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hibachi/conventions/hibachi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hibachi-conventions.yml
- group: start
  href: https://artifacts.apis.io/hibachi/sandbox/hibachi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hibachi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hibachi/data-model/hibachi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hibachi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hibachi/agentic-access/hibachi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hibachi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hibachi/security/hibachi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hibachi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hibachi/terms/hibachi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hibachi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hibachi/privacy/hibachi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hibachi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hibachi/eligibility/hibachi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hibachi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hibachi/ai-preferences/hibachi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hibachi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hibachi/data-license/hibachi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hibachi-data-license.yml
created: '2026-07-17'
description: Hibachi is a stablecoin-native, privacy-first decentralized exchange for perpetual futures and FX trading. Built by contributors from Citadel, Tower Research, IMC, Meta, Google and Amazon, it pairs a low-latency central-limit-orderbook trading engine with a zk-verified settlement layer, so collateral only moves on-chain when validated by a zero-knowledge proof. Hibachi exposes a public REST and WebSocket API across two hosts (api.hibachi.xyz for account, trading and capital operations; data-api.hibachi.xyz for market data), an official Python SDK, a TypeScript example integration, and a CCXT integration. Authentication uses an API key in the Authorization header, and order, withdraw and transfer operations additionally require an ECDSA or HMAC request signature. It is backed by Electric Capital.
image: https://hibachi.xyz/favicon.ico
layout: provider
modified: '2026-07-19'
name: Hibachi
nav: Providers
network: true
overview: 'Hibachi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capital API, Market API, and Trade API. Tagged areas include Company, DeFi, Cryptocurrency, Exchange, and Perpetual Futures.


  The Hibachi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hibachi''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Hibachi API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: hibachi-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 25.1
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hibachi/hibachi-2026-07-25T221135.png
security:
- kind: authentication
  name: Hibachi Authentication
  slug: hibachi-authentication
  summary_line: apiKey/signature · 1 scheme
- kind: domain-security
  name: Hibachi Domain Security
  slug: hibachi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: Cancel Hibachi orders
  slug: hibachi-cancel-orders
  url: https://artifacts.apis.io/hibachi/skills/hibachi-cancel-orders.md
- name: Read Hibachi market data
  slug: hibachi-market-data
  url: https://artifacts.apis.io/hibachi/skills/hibachi-market-data.md
- name: Place a perpetual futures order on Hibachi
  slug: hibachi-place-order
  url: https://artifacts.apis.io/hibachi/skills/hibachi-place-order.md
- name: Withdraw funds from Hibachi
  slug: hibachi-withdraw
  url: https://artifacts.apis.io/hibachi/skills/hibachi-withdraw.md
slug: hibachi
tags:
- Company
- DeFi
- Cryptocurrency
- Exchange
- Perpetual Futures
- Trading
- Derivatives
- Stablecoins
- WebSocket
- Blockchain
- Real-Time
website: https://hibachi.xyz/
---
