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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 10
  name: LayerHop Agentic Access
  operation_count: 528
  slug: layerhop-com-agentic-access
  summary_line: 528 operations · 228 acting · 10 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Operator-only partner registry, fee ledger and business reports (D-020). Every admin route returns 404 unless the operator sets `ADMIN_TOKEN` or the owner sign-in (`ADMIN_EMAIL` + `ADMIN_PASSWORD_HASH
  name: LayerHop Admin API
  slug: layerhop-com-admin-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Telegram alerts from the web app (D-040): the app parks a price or followed-wallet alert as a short-lived draft and opens the LayerHop Telegram bot with `?start=d_<id>`; the bot reads the draft, asks '
  name: LayerHop Alerts API
  slug: layerhop-com-alerts-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Chains, tokens, USD prices and wallet balances: every chain and token LayerHop''s providers can route, for chain and token pickers and balance displays.'
  name: LayerHop Assets API
  slug: layerhop-com-assets-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Wallet sign-in (SIWE for EVM, the same message format for Solana) for the developer dashboard. Sets an HttpOnly `lh_session` cookie. These routes exist only when the operator runs the API with a datab
  name: LayerHop Auth API
  slug: layerhop-com-auth-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Pay with any token: a merchant creates a checkout session (an amount in USDC or USDT on one chain, paid to their address) and shares its hosted link. The payer pays with any token on any chain; LayerH'
  name: LayerHop Checkout API
  slug: layerhop-com-checkout-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Developer dashboard: API keys, usage, request logs, orders, webhooks and the partner profile. Every route needs the `lh_session` cookie (401 otherwise). Browser calls must come from the dashboard orig'
  name: LayerHop Dashboard API
  slug: layerhop-com-dashboard-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Swap or bridge by sending tokens to an address, without connecting a wallet (beta). Each deposit becomes an order (`quoteId` starting with `dep_`, `depositAddressId` set) with the usual `order.*` webh
  name: LayerHop Deposit addresses API
  slug: layerhop-com-deposit-addresses-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Public, read-only discovery data: the cross-chain price gap radar, the new chain radar and the unclaimed airdrop checker.'
  name: LayerHop Discovery API
  slug: layerhop-com-discovery-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Fund any app and the stablecoin yield router: where popular apps'' deposits land (`GET /v1/fund/targets`), a user''s Polymarket bridge address, current USDC / USDT supply rates across Aave v3, Compound '
  name: LayerHop Earn API
  slug: layerhop-com-earn-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: '"Built on LayerHop" (layerhop.com/ecosystem): projects submit themselves; an admin reviews each submission before it is listed. Public, no key.'
  name: LayerHop Ecosystem API
  slug: layerhop-com-ecosystem-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Refuel up to 10 chains with native gas from one transaction (source: Gas.zip). Off unless the deployment sets `GAS_STATION_ENABLED=1`; every route answers `FORBIDDEN` while off. LayerHop takes no fee '
  name: LayerHop Gas station API
  slug: layerhop-com-gas-station-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Used by layerhop.com itself, not part of the supported API: no SDK method, no Postman entry, and it may change without notice. Exists only when the operator runs the API with a database.'
  name: LayerHop Internal API
  slug: layerhop-com-internal-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Bill a customer by email: line items in a settlement stablecoin, a hosted invoice page (`https://layerhop.com/invoice/{id}`) where they pay with any token on any chain, an emailed receipt and a PDF. M'
  name: LayerHop Invoices API
  slug: layerhop-com-invoices-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'LayerHop Launch (D-039): metadata and images LayerHop hosts for Solana tokens created on app.layerhop.com. The Create page uploads the token''s name, symbol, links and image, then puts the returned `ur'
  name: LayerHop Launch API
  slug: layerhop-com-launch-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Limit orders (beta): sell a token once it reaches your price, with an optional expiry. On Solana through Jupiter Trigger (on-chain order, partial fills); on EVM chains (Ethereum, Arbitrum, Base, BNB C'
  name: LayerHop Limit orders API
  slug: layerhop-com-limit-orders-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Market data for **Berachain** and **Robinhood Chain** from LayerHop''s own indexer, read from the chain (Kodiak v2 / v3 and BEX on Berachain; Uniswap v2 / v3 / v4 on Robinhood Chain): token lists and s'
  name: LayerHop Market data API
  slug: layerhop-com-market-data-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Liveness.
  name: LayerHop Meta API
  slug: layerhop-com-meta-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Build, submit and track the transaction for a quote.
  name: LayerHop Orders API
  slug: layerhop-com-orders-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Apply to the LayerHop partner program (layerhop.com/partners): wallets, apps, bots and communities that want to send swaps through LayerHop. Public, no key. Self-serve partner profiles and fees live i'
  name: LayerHop Partner program API
  slug: layerhop-com-partner-program-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Personal pay links (`https://layerhop.com/to/<name>`): anyone pays a person from any chain and token; the person receives their preferred token on their preferred chain. `<name>` is an ENS name, a `.s'
  name: LayerHop Pay links API
  slug: layerhop-com-pay-links-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Bulk payouts: pay up to 100 people from one wallet and one token. The API checks and groups the rows and builds same-chain transfer batches; every transaction is signed by the payer''s wallet.'
  name: LayerHop Payouts API
  slug: layerhop-com-payouts-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Paid developer plans (Free, Pro, Scale; names, prices and limits are set by the operator). **Off unless the operator runs the API with `PLANS_LIVE=1`**: until then every route in this group returns 40'
  name: LayerHop Plans API
  slug: layerhop-com-plans-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Ask every provider for a price.
  name: LayerHop Quotes API
  slug: layerhop-com-quotes-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Stuck native-bridge withdrawals: Arbitrum One / Nova and OP Stack withdrawals to Ethereum whose second step (Arbitrum: claim; OP Stack: prove, then finalize) was never sent. Scan an address or look up'
  name: LayerHop Recover API
  slug: layerhop-com-recover-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Solana recurring buys through Jupiter Recurring (beta): deposit a budget once and Jupiter buys a token with it at a fixed interval (every day, every week, …). The order lives on chain in Jupiter''s pro'
  name: LayerHop Recurring orders API
  slug: layerhop-com-recurring-orders-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Referral attribution (D-038): a quote can name the wallet that referred the user (`referrer`), and the order built from it records that wallet. Referrals never change the fee or the price. Referral re'
  name: LayerHop Referrals API
  slug: layerhop-com-referrals-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Community safety tools: explain a transaction or signature request before signing it (`POST /v1/preview`, read-only simulation) and community scam reports (wallet-signed, one per wallet and target, no'
  name: LayerHop Safety API
  slug: layerhop-com-safety-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Copy trading and swap by reply (D-046): a public feed of swaps by wallets that opted in with a signed message, and the Farcaster bot''s webhook. Every swap is still signed by the user in their own wall'
  name: LayerHop Social API
  slug: layerhop-com-social-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Split the bill (`https://layerhop.com/split/<id>`): one person is owed a total in one token on one chain; each participant pays their share from any chain and token with a normal swap whose quote carr'
  name: LayerHop Splits API
  slug: layerhop-com-splits-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Public platform status, the data behind status.layerhop.com.
  name: LayerHop Status API
  slug: layerhop-com-status-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: Recurring billing in crypto. A wallet can't be charged automatically, so each period LayerHop issues an invoice for the subscription and emails its pay link; the customer pays it with any token on any
  name: LayerHop Subscriptions API
  slug: layerhop-com-subscriptions-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Tip jar counters for the embeddable "Tip me in crypto" card (`https://layerhop.com/tip/<name>`): how many wallets tipped an address through a tip jar. Public, read-only.'
  name: LayerHop Tip jars API
  slug: layerhop-com-tip-jars-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: '"Where''s my money?": look up any bridge or aggregator transfer by its source transaction (EVM hash or Solana signature), not only LayerHop orders. Detects the protocol from the transaction''s receipt a'
  name: LayerHop Track API
  slug: layerhop-com-track-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Public, aggregate-only data about how LayerHop''s routes perform: per provider, how fills compared with their quotes and how our quotes compared with each provider''s own price. No addresses, no order i'
  name: LayerHop Transparency API
  slug: layerhop-com-transparency-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Usage and errors of the API key''s own account and mode, per hour or day: request counts by endpoint group and status class, p50 / p95 latency, error-code counts and the most recent failed requests. Th'
  name: LayerHop Usage API
  slug: layerhop-com-usage-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'Developer tools for webhooks with an API key: stream your account''s events to your laptop (`layerhop listen`), trigger sample events in test mode (`layerhop trigger`) and resend an event (`layerhop ev'
  name: LayerHop Webhooks API
  slug: layerhop-com-webhooks-api
- baseURL: https://api.layerhop.com
  baseurl_source: declared
  description: 'HTTP 402 pay-per-request in USDC (Coinbase''s open x402 protocol, v1 and v2): payment requirements for your resources and a facilitator (`verify`, `settle`) for payments to your own fee-splitting depos'
  name: LayerHop X402 API
  slug: layerhop-com-x402-api
artifact_total: 57
asyncapis:
- description: ''
  name: Layerhop Com Webhooks
  slug: layerhop-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/layerhop-com/capabilities/layerhop-com-capability-edges.yml
  title: LayerHop Business Capability Map
  type: CapabilityMap
  url: capabilities/layerhop-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.layerhop.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.layerhop.com/api-reference
- group: agent
  href: https://artifacts.apis.io/layerhop-com/agentic-access/layerhop-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/layerhop-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/layerhop-com/rate-limits/layerhop-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/layerhop-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/layerhop-com/plans/layerhop-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layerhop-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/rules/layerhop-com-rules.yml
  title: ''
  type: Spectral
  url: rules/layerhop-com-rules.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/json-ld/layerhop-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/layerhop-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/layerhop-com/vocabulary/layerhop-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/layerhop-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/layerhop-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/asyncapi/layerhop-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/layerhop-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/data-model/layerhop-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/layerhop-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/layerhop-com/changelog/layerhop-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/layerhop-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/conventions/layerhop-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/layerhop-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/conventions/layerhop-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/layerhop-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/layerhop-com/authentication/layerhop-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layerhop-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/lifecycle/layerhop-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/layerhop-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/errors/layerhop-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/layerhop-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/layerhop-com/conformance/layerhop-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layerhop-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layerhop-com/llms/layerhop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layerhop-com-llms.txt
- group: other
  href: https://artifacts.apis.io/layerhop-com/hosts/layerhop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layerhop-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/layerhop-com/packages/layerhop-com-packages.yml
  title: ''
  type: SDKs
  url: packages/layerhop-com-packages.yml
- group: build
  href: https://artifacts.apis.io/layerhop-com/packages/layerhop-com-packages.yml
  title: ''
  type: Packages
  url: packages/layerhop-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.layerhop.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.layerhop.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://layerhop.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.layerhop.com`
- group: auth
  href: https://artifacts.apis.io/layerhop-com/security/layerhop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layerhop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layerhop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layerhop.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://layerhop.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layerhop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layerhop.com/privacy
created: '2026-11-15'
description: LayerHop is a non-custodial cross‑chain swapping platform that lets users move assets across 71 blockchain networks. It aggregates quotes from providers like Jupiter, Relay, deBridge and others, showing fees, routes and execution times. Users sign transactions directly from their wallets, and the service charges a small fee (0.10‑0.15%). The platform also offers a REST API and SDKs for developers to integrate swapping functionality.
image: https://layerhop.com/opengraph-image
json_schemas:
- name: AdminDevelopers
  property_count: 5
  slug: layerhop-com-admin-developers
- name: AdminRevenue
  property_count: 22
  slug: layerhop-com-admin-revenue
- name: FillerStats
  property_count: 8
  slug: layerhop-com-filler-stats
- name: QuoteRequestBody
  property_count: 26
  slug: layerhop-com-quote-request-body
- name: Subscription
  property_count: 28
  slug: layerhop-com-subscription
- name: TxPreview
  property_count: 13
  slug: layerhop-com-tx-preview
jsonld:
- class_count: 120
  name: Layerhop Com Context
  property_count: 344
  slug: layerhop-com-context
layout: provider
modified: '2026-11-15'
name: LayerHop
nav: Providers
network: true
overview: 'LayerHop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Admin API, Alerts API, Assets API, and 34 more. Tagged areas include Blockchain, Swapping, Cross-Chain, DeFi, and Non-custodial.


  The LayerHop catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LayerHop''s developer surface includes getting-started guide, API reference, changelog, authentication, engineering blog, documentation, pricing, and 26 more developer resources.'
plans:
- name: LayerHop Plans Pricing
  plan_count: 3
  slug: layerhop-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: LayerHop Rate Limits
  slug: layerhop-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LayerHop API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 18
  slug: layerhop-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/layerhop-com/layerhop-com-2026-12-08T224044.png
security:
- kind: authentication
  name: LayerHop Authentication
  slug: layerhop-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LayerHop Domain Security
  slug: layerhop-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: layerhop-com-alerts-create-and-retrieve-draft
  slug: layerhop-com-alerts-create-and-retrieve-draft
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-alerts-create-and-retrieve-draft.md
- name: layerhop-com-create-checkout-session
  slug: layerhop-com-create-checkout-session
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-create-checkout-session.md
- name: getting-started
  slug: layerhop-com-getting-started
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-getting-started.md
- name: layerhop-com-payouts-plan-and-build
  slug: layerhop-com-payouts-plan-and-build
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-payouts-plan-and-build.md
- name: layerhop-com-place-order
  slug: layerhop-com-place-order
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-place-order.md
- name: layerhop-com-webhook-trigger-and-stream
  slug: layerhop-com-webhook-trigger-and-stream
  url: https://artifacts.apis.io/layerhop-com/skills/layerhop-com-webhook-trigger-and-stream.md
slug: layerhop-com
tags:
- Blockchain
- Swapping
- Cross-Chain
- DeFi
- Non-custodial
website: https://layerhop.com/
---
