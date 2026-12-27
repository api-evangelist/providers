---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: Manage programmatic access keys for the authenticated user.
  name: Totalis API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I get a new API key to call the RFQ platform?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created for the RFQ platform?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I immediately disable an API key I no longer trust?
  phrasing_ops: 3
  slug: totalis-api-keys-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  conformant_ops: 1
  description: Cached Kalshi and Polymarket market data.
  name: Totalis Markets API
  phrasing_intents:
  - id: listMarkets
    intent: List active markets grouped by event
    question: Which active markets are open for a given event across Kalshi and Polymarket?
  - id: listMarketsFlat
    intent: List individual markets most-traded first
    question: Can I get every individual market without event grouping?
  - id: getMarket
    intent: Get a single Kalshi or Polymarket market
    question: How do I look up one Kalshi market by ticker?
  phrasing_ops: 3
  slug: totalis-markets-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: The Portfolio API from Totalis — 1 operation(s) for portfolio.
  name: Totalis Portfolio API
  phrasing_intents:
  - id: getPnlV1
    intent: Get daily P&L over a period
    question: How much have I made or lost each day?
  phrasing_ops: 1
  slug: totalis-portfolio-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: User profile, wallet, and devnet helpers.
  name: Totalis User API
  phrasing_intents:
  - id: getOrCreateUser
    intent: Get or create my profile
    question: How do I get my user profile?
  - id: updateUsername
    intent: Change my username
    question: How do I change my display name?
  - id: checkUsername
    intent: Check if a username is available
    question: Is this username still available?
  - id: getWallet
    intent: Get my embedded wallet and balances
    question: What's my Solana wallet address?
  - id: getBlockhash
    intent: Get the latest Solana blockhash
    question: What's the latest Solana blockhash for signing transactions?
  - id: submitTransaction
    intent: Submit a client-signed Solana transaction
    question: How do I send a transaction from my browser without RPC access?
  - id: getUserPortfolio
    intent: Get my consolidated portfolio
    question: What's my vault balance and trading stats combined?
  - id: getDelegationStatus
    intent: Check TEE wallet delegation status
    question: Is my embedded wallet delegated to the key quorum?
  phrasing_ops: 10
  slug: totalis-user-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: The Vault API from Totalis — 1 operation(s) for vault.
  name: Totalis Vault API
  phrasing_intents:
  - id: getUserVault
    intent: Get my vault balance and positions
    question: How much is in my vault and what positions do I have?
  phrasing_ops: 1
  slug: totalis-vault-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: The Webhooks API from Totalis — 4 operation(s) for webhooks.
  name: Totalis Webhooks API
  phrasing_intents:
  - id: getWebhookConfig
    intent: Get my webhook endpoint and events
    question: What URL and events are my webhook endpoint configured with?
  - id: setWebhookConfig
    intent: Set my webhook endpoint and events
    question: How do I point my webhook to a new HTTPS endpoint?
  - id: rotateWebhookSecret
    intent: Rotate my webhook signing secret
    question: How do I rotate the HMAC secret my webhook uses to sign payloads?
  - id: listWebhookDeliveries
    intent: List recent webhook deliveries
    question: Which webhook deliveries have failed recently?
  - id: redeliverWebhookDelivery
    intent: Replay a webhook delivery
    question: How do I resend a webhook delivery that already settled?
  phrasing_ops: 5
  slug: totalis-webhooks-api
- baseURL: https://api.totalis.trade
  baseurl_source: declared
  description: The RFQs API from Totalis — 2 operation(s) for rfqs.
  name: Totalis RF Qs API
  phrasing_intents:
  - id: listRfqsV1
    intent: List my parlays
    question: Which parlays have I posted?
  - id: getRfqV1
    intent: Get a parlay
    question: What are the outcomes of a parlay I posted?
  phrasing_ops: 2
  slug: totalis-rfqs-api
artifact_total: 26
asyncapis:
- description: Totalis pushes HMAC-signed webhook events when positions settle, get bought back, or funds move. Deliveries are at-least-once with exponential-backoff retries and dead-lettering, replayable via the AP
  name: Totalis Webhooks
  slug: totalis-webhooks-asyncapi
- description: Post-trade events in real time — quote acceptances and confirmations, position creation and settlement. Authenticate after connecting with {"type":"auth","api_key":"<key>"}, then subscribe with {"type
  name: Totalis WebSocket
  slug: totalis-websocket-asyncapi
collections:
- collection_type: open
  name: Totalis RFQ API Keys API
  slug: open-totalis-api-keys-api
- collection_type: open
  name: Totalis RFQ API Keys Markets API
  slug: open-totalis-markets-api
- collection_type: open
  name: Totalis RFQ API Keys Portfolio API
  slug: open-totalis-portfolio-api
- collection_type: open
  name: Totalis RFQ API Keys RFQs API
  slug: open-totalis-rfqs-api
- collection_type: open
  name: Totalis RFQ API Keys User API
  slug: open-totalis-user-api
- collection_type: open
  name: Totalis RFQ API Keys Vault API
  slug: open-totalis-vault-api
- collection_type: open
  name: Totalis RFQ API Keys Webhooks API
  slug: open-totalis-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/totalis/plans/totalis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/totalis-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.totalis.trade/blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://www.totalis.trade/blogs/rss.xml
- group: other
  href: https://artifacts.apis.io/totalis/capabilities/totalis-capability-edges.yml
  title: Totalis Business Capability Map
  type: CapabilityMap
  url: capabilities/totalis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/totalis/overlays/totalis-rfq-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/totalis-rfq-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.totalis.trade
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.totalis.trade
- group: docs
  title: ''
  type: Documentation
  url: https://docs.totalis.trade
- group: docs
  title: ''
  type: APIReference
  url: https://docs.totalis.trade/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.totalis.trade/guides/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.totalis.trade
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.totalis.trade/guides/faq
- group: operate
  title: ''
  type: FAQ
  url: https://docs.totalis.trade/guides/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.totalis.trade/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.totalis.trade/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/totalistrading
- group: agent
  href: https://artifacts.apis.io/totalis/llms/totalis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/totalis-llms.txt
- group: auth
  href: https://artifacts.apis.io/totalis/authentication/totalis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/totalis-authentication.yml
- group: agent
  href: https://artifacts.apis.io/totalis/mcp/totalis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/totalis-mcp.yml
- group: docs
  href: https://artifacts.apis.io/totalis/asyncapi/totalis-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/totalis-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/totalis/asyncapi/totalis-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/totalis-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/totalis/errors/totalis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/totalis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/totalis/conventions/totalis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/totalis-conventions.yml
- group: operate
  href: https://artifacts.apis.io/totalis/rate-limits/totalis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/totalis-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/totalis/lifecycle/totalis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/totalis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/totalis/conformance/totalis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/totalis-conformance.yml
- group: design
  href: https://artifacts.apis.io/totalis/data-model/totalis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/totalis-data-model.yml
- group: auth
  href: https://artifacts.apis.io/totalis/security/totalis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totalis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/totalis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/totalis/terms/totalis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/totalis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/totalis/privacy/totalis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/totalis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/totalis/eligibility/totalis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/totalis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/totalis/ai-preferences/totalis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/totalis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/totalis/data-license/totalis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/totalis-data-license.yml
created: '2026-07-17'
description: Totalis (totalis.trade), operated by UCALLEDIT, Inc., is a Y Combinator-backed (Spring 2026) derivatives layer for prediction markets. Users pick two to five outcomes across underlying venues like Kalshi and Polymarket and combine them into a single parlay; market makers compete to price the trade through a request-for-quote (RFQ) system, and positions settle in non-custodial Solana vaults with USDC collateral. The Totalis RFQ API is a documented REST + SSE surface with scoped API keys, a WebSocket for post-trade events, and HMAC-signed webhooks — covering markets, quote requests, parlays, portfolio, funds, and market-maker flows.
finops:
- has_sources: true
  method: derived
  name: Totalis Finops
  primary_unit: bet amount
  service_category: ''
  slug: totalis-finops
  template: false
image: https://www.totalis.trade/favicon.png
layout: provider
modified: '2026-10-06'
name: Totalis
nav: Providers
network: true
overview: 'Totalis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Keys API, Markets API, Portfolio API, and 4 more. Tagged areas include Company, Prediction Markets, Derivatives, Parlays, and Trading.


  The Totalis catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Totalis'' developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, FAQ, and 27 more developer resources.'
plans:
- name: Totalis Plans Pricing
  plan_count: 2
  slug: totalis-plans-pricing
- name: Totalis Price Estimates
  plan_count: 0
  slug: totalis-price-estimates
random_paper: 8
rate_limits:
- limit_count: 3
  name: Totalis Rate Limits
  slug: totalis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Totalis API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: totalis-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.45
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 56.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/totalis/totalis-2026-08-17T082410.png
security:
- kind: authentication
  name: Totalis Authentication
  slug: totalis-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Totalis Domain Security
  slug: totalis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse Totalis prediction markets
  slug: totalis-browse-markets
  url: https://artifacts.apis.io/totalis/skills/totalis-browse-markets.md
- name: Configure and operate Totalis webhooks
  slug: totalis-configure-webhooks
  url: https://artifacts.apis.io/totalis/skills/totalis-configure-webhooks.md
- name: Read a Totalis portfolio, parlays, and P&L
  slug: totalis-read-portfolio-and-pnl
  url: https://artifacts.apis.io/totalis/skills/totalis-read-portfolio-and-pnl.md
slug: totalis
tags:
- Company
- Prediction Markets
- Derivatives
- Parlays
- Trading
- RFQ
- Solana
- Web3
- Market Data
- Webhook
- Real-Time
- Cryptocurrency
website: https://www.totalis.trade
---
