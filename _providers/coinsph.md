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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 52
  human_in_the_loop: 0
  name: Coins.ph Agentic Access
  operation_count: 113
  slug: coinsph-agentic-access
  summary_line: 113 operations · 52 acting
api_count: 11
apis:
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Account management APIs.
  name: Coins.ph Account API
  slug: coinsph-account-api
- baseURL: https://api.coins.ph
  baseurl_source: contract
  description: The Account Validation API from Coins.ph — 2 operation(s) for account validation.
  name: Coins.ph Account Validation API
  slug: coinsph-account-validation-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Checkout creation and management
  name: Coins.ph Checkout API
  slug: coinsph-checkout-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Checkout refund operations
  name: Coins.ph Checkout Refund API
  slug: coinsph-checkout-refund-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Crypto deposit address
  name: Coins.ph Collections - Crypto API
  slug: coinsph-collections-crypto-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: QRPH code generation and management
  name: Coins.ph Collections - QRPH API
  slug: coinsph-collections-qrph-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert quote and acceptance operations.
  name: Coins.ph Convert API
  slug: coinsph-convert-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Cash-out and disbursement operations
  name: Coins.ph Disbursements API
  slug: coinsph-disbursements-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 2
  description: General endpoints for connectivity, server time, system status, and user IP.
  name: Coins.ph General API
  slug: coinsph-general-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Manage user data stream listenKeys for WebSocket connections. A listenKey is required to establish a private WebSocket connection for receiving real-time account updates (orders, balances, positions).
  name: Coins.ph Listens API
  slug: coinsph-listens-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 4
  description: Market data APIs.
  name: Coins.ph Markets API
  slug: coinsph-markets-api
- baseURL: https://ramp.pro.coins.ph
  baseurl_source: contract
  description: Fiat-to-crypto and crypto-to-fiat ramp operations
  name: Coins.ph ON/OFF Ramp API
  slug: coinsph-on-off-ramp-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Order history and details
  name: Coins.ph Order History API
  slug: coinsph-order-history-api
- baseURL: https://ramp.pro.coins.ph
  baseurl_source: contract
  description: Webhook callbacks sent to the merchant's configured callback URL when order status changes
  name: Coins.ph Ramp Callback API
  slug: coinsph-ramp-callback-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Reconciliation report
  name: Coins.ph Reconciliation API
  slug: coinsph-reconciliation-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Refund operations
  name: Coins.ph Refund API
  slug: coinsph-refund-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: QR code scan-to-pay payment operations
  name: Coins.ph Scan to Pay API
  slug: coinsph-scan-to-pay-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Spot trading operations including order placement, querying, cancellation, and trade history.
  name: Coins.ph Spot API
  slug: coinsph-spot-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Sub Account deposit, withdrawal, and transfer operations.
  name: Coins.ph Sub Account API
  slug: coinsph-sub-account-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Password-free (auto-debit) checkout
  name: Coins.ph Tokenized Checkout API
  slug: coinsph-tokenized-checkout-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert trading operations
  name: Coins.ph Trading - Convert API
  slug: coinsph-trading-convert-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: OTC trading for Business Account
  name: Coins.ph Trading - OTC API
  slug: coinsph-trading-otc-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: The Transfers API from Coins.ph — 2 operation(s) for transfers.
  name: Coins.ph Transfers API
  slug: coinsph-transfers-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  conformant_ops: 1
  description: Account balance, transfers, and utility endpoints
  name: Coins.ph Utility API
  slug: coinsph-utility-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Virtual account creation and management
  name: Coins.ph Virtual Account API
  slug: coinsph-virtual-account-api
- baseURL: https://api.pro.coins.ph
  baseurl_source: declared
  description: Convert, Deposit, Withdraw, Transfers, and Sub Account Transfer operations.
  name: Coins.ph Wallet API
  slug: coinsph-wallet-api
artifact_total: 62
asyncapis:
- description: ''
  name: Coinsph Webhooks
  slug: coinsph-webhooks
collections:
- collection_type: open
  name: TRADING Account API
  slug: open-coinsph-account-api
- collection_type: open
  name: TRADING Account Account Validation API
  slug: open-coinsph-account-validation-api
- collection_type: open
  name: TRADING Account Checkout API
  slug: open-coinsph-checkout-api
- collection_type: open
  name: TRADING Account Checkout Refund API
  slug: open-coinsph-checkout-refund-api
- collection_type: open
  name: TRADING Account Collections - Crypto API
  slug: open-coinsph-collections-crypto-api
- collection_type: open
  name: TRADING Account Collections - QRPH API
  slug: open-coinsph-collections-qrph-api
- collection_type: open
  name: TRADING Account Convert API
  slug: open-coinsph-convert-api
- collection_type: open
  name: TRADING Account Disbursements API
  slug: open-coinsph-disbursements-api
- collection_type: open
  name: TRADING Account General API
  slug: open-coinsph-general-api
- collection_type: open
  name: TRADING Account Listens API
  slug: open-coinsph-listens-api
- collection_type: open
  name: TRADING Account Markets API
  slug: open-coinsph-markets-api
- collection_type: open
  name: TRADING Account ON/OFF Ramp API
  slug: open-coinsph-on-off-ramp-api
- collection_type: open
  name: TRADING Account Order History API
  slug: open-coinsph-order-history-api
- collection_type: open
  name: TRADING Account Ramp Callback API
  slug: open-coinsph-ramp-callback-api
- collection_type: open
  name: TRADING Account Reconciliation API
  slug: open-coinsph-reconciliation-api
- collection_type: open
  name: TRADING Account Refund API
  slug: open-coinsph-refund-api
- collection_type: open
  name: TRADING Account Scan to Pay API
  slug: open-coinsph-scan-to-pay-api
- collection_type: open
  name: TRADING Account Spot API
  slug: open-coinsph-spot-api
- collection_type: open
  name: TRADING Account Sub Account API
  slug: open-coinsph-sub-account-api
- collection_type: open
  name: TRADING Account Tokenized Checkout API
  slug: open-coinsph-tokenized-checkout-api
- collection_type: open
  name: TRADING Account Trading - Convert API
  slug: open-coinsph-trading-convert-api
- collection_type: open
  name: TRADING Account Trading - OTC API
  slug: open-coinsph-trading-otc-api
- collection_type: open
  name: TRADING Account Transfers API
  slug: open-coinsph-transfers-api
- collection_type: open
  name: TRADING Account Utility API
  slug: open-coinsph-utility-api
- collection_type: open
  name: TRADING Account Virtual Account API
  slug: open-coinsph-virtual-account-api
- collection_type: open
  name: TRADING Account Wallet API
  slug: open-coinsph-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/coinsph/capabilities/coinsph-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/coinsph-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.docs.coins.ph
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.coins.ph
- group: docs
  title: ''
  type: APIReference
  url: https://api.docs.coins.ph
- group: start
  title: ''
  type: GettingStarted
  url: https://api.docs.coins.ph
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.docs.coins.ph/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.coins.ph/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://coins.ph/en-ph/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinsph
- group: commercial
  title: ''
  type: Pricing
  url: https://coins.ph/en-ph/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coins.ph/en-ph/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coins.ph/en-ph/legal#privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coins.ph
- group: auth
  title: ''
  type: Security
  url: https://coins.ph/en-ph/bug-bounty
- group: company
  title: ''
  type: Website
  url: https://coins.ph/
- group: auth
  href: https://artifacts.apis.io/coinsph/authentication/coinsph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinsph-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coinsph/agentic-access/coinsph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinsph-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/coinsph/packages/coinsph-packages.yml
  title: ''
  type: Packages
  url: packages/coinsph-packages.yml
- group: build
  href: https://artifacts.apis.io/coinsph/packages/coinsph-packages.yml
  title: ''
  type: SDKs
  url: packages/coinsph-packages.yml
- group: design
  href: https://artifacts.apis.io/coinsph/components/coinsph-components.yml
  title: ''
  type: Components
  url: components/coinsph-components.yml
- group: start
  href: https://artifacts.apis.io/coinsph/sandbox/coinsph-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coinsph-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conventions/coinsph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinsph-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conventions/coinsph-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coinsph-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinsph/lifecycle/coinsph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinsph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinsph/conformance/coinsph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinsph-conformance.yml
- group: design
  href: https://artifacts.apis.io/coinsph/errors/coinsph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinsph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinsph/data-model/coinsph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinsph-data-model.yml
- group: agent
  href: https://artifacts.apis.io/coinsph/mcp/coinsph-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinsph-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coinsph/security/coinsph-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinsph-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinsph/security/coinsph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinsph-domain-security.yml
- group: design
  href: https://artifacts.apis.io/coinsph/asyncapi/coinsph-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinsph-webhooks.yml
- group: other
  href: https://artifacts.apis.io/coinsph/overlays/coinsph-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinsph-payment-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coinsph/llms/coinsph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinsph-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinsph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coinsph/terms/coinsph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinsph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinsph/privacy/coinsph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinsph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinsph/eligibility/coinsph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinsph-eligibility.yml
created: '2026-07-17'
description: Coins.ph is a BSP-regulated Philippine fintech super app combining a licensed crypto exchange (Coins Pro), an e-wallet for pesos and 170+ cryptocurrencies, and a merchant/partner payments platform. Its public developer platform exposes a Partner Integration / Payment API (QRPH collections, checkout, disbursements, refunds, virtual accounts, reconciliation) and the Coins Pro exchange API (spot trading, wallets, market data, convert, sub-accounts, and a WebSocket user-data stream), plus an on/off ramp API. All requests are authenticated with an API key and HMAC-SHA256 request signing (X-COINS-APIKEY, Timestamp, Signature). Backed by Pantera Capital and Ribbit Capital.
image: https://coins.ph/favicon.ico
layout: provider
modified: '2026-07-18'
name: Coins.ph
nav: Providers
network: true
overview: 'Coins.ph publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Account API, Account Validation API, Checkout API, and 23 more. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Payments, and Fintech.


  The Coins.ph catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coins.ph''s developer surface includes documentation, API reference, getting-started guide, changelog, support, engineering blog, pricing, and 30 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Coins.ph API Rules
  rule_count: 59
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 14
  slug: coinsph-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 19.5
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.56
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 58.9
    developer_ergonomics: 73.2
    discoverability: 78.6
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.2
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/coinsph/coinsph-2026-07-25T210033.png
security:
- kind: authentication
  name: Coins.ph Authentication
  slug: coinsph-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Coins.ph Domain Security
  slug: coinsph-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Coins.ph Vulnerability Disclosure
  slug: coinsph-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: Convert one crypto to another via quote-and-accept
  slug: coinsph-convert-quote
- name: Collect a payment with a dynamic QR PH code
  slug: coinsph-qrph-collection
- name: Place and manage a spot order on Coins Pro
  slug: coinsph-spot-trading
- name: Deposit and withdraw crypto on Coins Pro
  slug: coinsph-wallet-deposit-withdraw
slug: coinsph
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Payments
- Fintech
- Wallets
- Philippines
- Trading
website: https://coins.ph/
---
