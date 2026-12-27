---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Safello Agentic Access
  operation_count: 52
  slug: safello-agentic-access
  summary_line: 52 operations · 21 acting
api_count: 2
apis:
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Account management
  name: Safello Account API
  phrasing_intents:
  - id: acceptTerms
    intent: Accept the Terms and Conditions
    question: How do I accept the Terms and Conditions so I can trade?
  - id: sendVerificationEmail
    intent: Send a verification email
    question: How do I get a code sent to my email to verify it?
  - id: verifyEmail
    intent: Verify an email address
    question: How do I verify my email address with the code I received?
  - id: requireKyc
    intent: Check whether KYC is required
    question: Do I need to complete the KYC questionnaire before trading?
  - id: kycQuestions
    intent: Get the KYC questionnaire questions
    question: What questions do I need to answer for KYC?
  - id: answerKYC
    intent: Answer the KYC questionnaire
    question: How do I complete the Know Your Customer questionnaire?
  - id: getUser
    intent: Get the logged-in user's profile
    question: What information is stored about the user who is logged in?
  - id: putV2AccountTerms
    intent: Accept the Terms and Conditions (v2)
    question: How do I accept the Terms and Conditions using the v2 endpoint?
  phrasing_ops: 15
  slug: safello-account-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Authentication flow
  name: Safello Auth API
  phrasing_intents:
  - id: startAuth
    intent: Start a BankID authentication request
    question: How do I start a BankID login for a user?
  - id: checkAuthStatus
    intent: Check a BankID authentication request
    question: Has the user finished authenticating with BankID yet?
  - id: getUser
    intent: Get the logged-in user
    question: Who is the user currently logged in to the app?
  - id: postOauth2Bankid
    intent: Start a BankID authorization request
    question: How do I start a BankID authorization request from my app?
  - id: obtainToken
    intent: Request an access token
    question: How do I exchange a BankID request ID for an access token?
  phrasing_ops: 5
  slug: safello-auth-api
- baseURL: https://api.safello.com
  baseurl_source: declared
  description: User's compliance information/status
  name: Safello Compliance API
  phrasing_intents:
  - id: verifySellOrderCompliance
    intent: Check compliance for a sell order
    question: Is a sell order compliant before I create it?
  - id: verifyBuyOrderCompliance
    intent: Check compliance for a buy order
    question: Is a buy order compliant before I create it?
  phrasing_ops: 2
  slug: safello-compliance-api
- baseURL: https://api.safello.com
  baseurl_source: declared
  description: Market endpoints
  name: Safello Market API
  phrasing_intents:
  - id: listCryptoSymbols
    intent: List supported cryptocurrencies
    question: Which cryptocurrencies can I trade on Safello?
  - id: listFiatSymbols
    intent: List supported fiat currencies
    question: Which fiat currencies are supported for trading?
  - id: listTradingPairs
    intent: List supported trading pairs
    question: What trading pairs are available on Safello?
  - id: getMarketChart
    intent: Get a market chart for a pair
    question: Can I get a price chart for BTC/SEK over a time interval?
  - id: getPrice
    intent: Get the price of one cryptocurrency
    question: How much is one Bitcoin worth in US dollars?
  - id: getPrices
    intent: Get prices for all supported cryptocurrencies
    question: What are the current prices of all supported cryptocurrencies?
  - id: getTradePairTicker
    intent: Get the current price of a trading pair
    question: What is the current price of BTC/SEK?
  - id: getTradePairTickers
    intent: Get current prices for all trading pairs
    question: What are the latest prices for every trading pair?
  phrasing_ops: 13
  slug: safello-market-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Buy and sell crypto
  name: Safello Orders API
  phrasing_intents:
  - id: createBuyOrder
    intent: Buy crypto with fiat money
    question: How do I buy Bitcoin with Swedish krona?
  - id: checkOrderStatus
    intent: Check a buy or sell order's status
    question: Has my buy order been completed yet?
  - id: createSellOrder
    intent: Sell crypto for fiat money
    question: How do I sell my Ethereum for euros?
  - id: listOrders
    intent: List my order history
    question: What buy and sell orders have I placed?
  - id: postV2OrdersBuy
    intent: Buy crypto with fiat via v2
    question: How do I buy Bitcoin with SEPA bank transfer through the v2 endpoint?
  - id: createTradeOrder
    intent: Trade crypto for crypto
    question: How do I exchange Bitcoin for Ethereum at a set price?
  - id: cancelTradeOrder
    intent: Cancel a limit trade order
    question: Can I cancel a limit order before it fills?
  - id: editTradeOrder
    intent: Change a trade order's price or amount
    question: Can I raise the price of an open limit order?
  phrasing_ops: 11
  slug: safello-orders-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: Price endpoints
  name: Safello Prices API
  phrasing_intents:
  - id: getPriceHistory
    intent: Get historical price history for a crypto
    question: Can I get the price history for Bitcoin over the last day?
  - id: getPrice
    intent: Get the current price of a crypto
    question: What is the current price of Bitcoin in Swedish krona?
  phrasing_ops: 2
  slug: safello-prices-api
- baseURL: https://app.safello.com
  baseurl_source: contract
  description: User's wallet
  name: Safello Wallet API
  phrasing_intents:
  - id: getWallet
    intent: Get the user's wallet balance
    question: What is the current balance in my Safello wallet?
  - id: getV2Wallet
    intent: Get the v2 wallet balance
    question: Is there a v2 wallet endpoint that returns my balance?
  - id: getWalletPerformance
    intent: Get current wallet performance
    question: What is my wallet's performance right now?
  - id: getWalletPerformanceHistory
    intent: Get wallet performance history
    question: How has my wallet performed over time?
  phrasing_ops: 4
  slug: safello-wallet-api
arazzos:
- description: Verify buy compliance, quote fees, create a buy order, and poll it to completion.
  name: Safello — buy cryptocurrency
  slug: safello-buy-crypto
- description: BankID auth, email verification, terms acceptance, and KYC to reach a trade-ready customer.
  name: Safello — onboard a customer with BankID
  slug: safello-onboard-customer
artifact_total: 26
collections:
- collection_type: open
  name: Safello account API
  slug: open-safello-account-api
- collection_type: open
  name: Safello account auth API
  slug: open-safello-auth-api
- collection_type: open
  name: Safello account compliance API
  slug: open-safello-compliance-api
- collection_type: open
  name: Safello account market API
  slug: open-safello-market-api
- collection_type: open
  name: Safello account orders API
  slug: open-safello-orders-api
- collection_type: open
  name: Safello account prices API
  slug: open-safello-prices-api
- collection_type: open
  name: Safello account wallet API
  slug: open-safello-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/safello/capabilities/safello-capability-edges.yml
  title: Safello Business Capability Map
  type: CapabilityMap
  url: capabilities/safello-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/safello/overlays/safello-institutional-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/safello-institutional-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://safello.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://safello.github.io/safello-api/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://safello.github.io/safello-api/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://safello.github.io/safello-api/api
- group: start
  title: ''
  type: GettingStarted
  url: https://safello.github.io/safello-api/docs/getting-started/getting-started-intro
- group: operate
  title: ''
  type: Support
  url: https://help.safello.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/safello
- group: commercial
  title: ''
  type: Pricing
  url: https://help.safello.com/en/articles/166728-what-are-safello-s-fees
- group: start
  title: ''
  type: SignUp
  url: https://app.safello.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safello.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safello.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/safello/authentication/safello-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safello-authentication.yml
- group: auth
  href: https://artifacts.apis.io/safello/scopes/safello-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/safello-scopes.yml
- group: design
  href: https://artifacts.apis.io/safello/conventions/safello-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safello-conventions.yml
- group: design
  href: https://artifacts.apis.io/safello/errors/safello-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/safello-error-codes.yml
- group: design
  href: https://artifacts.apis.io/safello/errors/safello-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safello-problem-types.yml
- group: design
  href: https://artifacts.apis.io/safello/data-model/safello-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safello-data-model.yml
- group: design
  href: https://artifacts.apis.io/safello/lifecycle/safello-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safello-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/safello/sandbox/safello-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/safello-sandbox.yml
- group: design
  href: https://artifacts.apis.io/safello/conformance/safello-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safello-conformance.yml
- group: agent
  href: https://artifacts.apis.io/safello/well-known/safello-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safello-well-known.yml
- group: agent
  href: https://artifacts.apis.io/safello/mcp/safello-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/safello-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safello/llms/safello-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safello-llms.txt
- group: agent
  href: https://artifacts.apis.io/safello/agentic-access/safello-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safello-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/safello/security/safello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safello-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/safello/security/safello-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safello-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://safello.com/security-bug-bounty
- group: agent
  href: https://artifacts.apis.io/safello/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/safello/arazzo/safello-onboard-customer.yml
  title: Onboard a customer with BankID
  type: Arazzo
  url: arazzo/safello-onboard-customer.yml
- group: design
  href: https://artifacts.apis.io/safello/arazzo/safello-buy-crypto.yml
  title: Buy cryptocurrency
  type: Arazzo
  url: arazzo/safello-buy-crypto.yml
- group: other
  href: https://artifacts.apis.io/safello/privacy/safello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safello-privacy-policy.yml
created: '2026-07-17'
description: Safello is a Swedish cryptocurrency brokerage founded in 2013, registered with the Swedish Financial Supervisory Authority (Finansinspektionen) and listed on Nasdaq First North Growth Market since 2021. It lets people buy, sell, trade, and store digital assets, and exposes a "Cryptocurrency as a Service" (CaaS) Institutional API so third-party organisations can embed crypto buying/selling, BankID customer onboarding, KYC and compliance verification, market data, order management, and wallet balances. The v2 Institutional API (base https://api.safello.com) uses OAuth2 with client-credentials, authorization-code, and a custom Swedish BankID grant, plus a staging environment at api.s4f3.io for testing.
image: https://framerusercontent.com/images/vWXBsKx9A6eh2AJFSk6wXzmHYNo.png
layout: provider
modified: '2026-07-21'
name: Safello
nav: Providers
network: true
overview: 'Safello publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Auth API, Compliance API, and 4 more. Tagged areas include Company, Fintech, Cryptocurrency, Bitcoin, and Brokerage.


  The Safello catalog on APIs.io includes 1 Spectral governance ruleset.


  Safello''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 26 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Safello API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 14
  slug: safello-rules
scopes:
- name: Safello Scopes
  scope_count: 8
  slug: safello-scopes
  summary_line: 8 scopes · urn:safello:params:oauth:grant-type:bankid/clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 19.5
      score: 36.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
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
    regime: Payments
    regime_id: payments
    score: 36.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/safello/safello-2026-08-17T081705.png
security:
- kind: authentication
  name: Safello Authentication
  slug: safello-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Safello Domain Security
  slug: safello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Safello Vulnerability Disclosure
  slug: safello-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: Place a Safello buy order
  slug: safello-buy-crypto
  url: https://artifacts.apis.io/safello/skills/safello-buy-crypto.md
- name: Read Safello market data
  slug: safello-market-data
  url: https://artifacts.apis.io/safello/skills/safello-market-data.md
- name: Onboard a Safello customer with BankID
  slug: safello-onboard-customer-bankid
  url: https://artifacts.apis.io/safello/skills/safello-onboard-customer-bankid.md
- name: Place a Safello sell order
  slug: safello-sell-crypto
  url: https://artifacts.apis.io/safello/skills/safello-sell-crypto.md
slug: safello
tags:
- Company
- Fintech
- Cryptocurrency
- Bitcoin
- Brokerage
- Payments
- Sweden
- Trading
- KYC
- BankID
- Financial Services
website: https://safello.com
---
