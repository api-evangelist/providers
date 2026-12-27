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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Public and private REST endpoints for market-data summaries, public trade history, positions, holdings, balances, reporting, and MFA. Private endpoints require an ES256 JWT access token. Versioned by '
  name: PowerTrade REST API
  slug: powertrade-rest-api
- description: Real-time WebSocket market-data feeds (reference data, top-of-book, order books, trades, index and settlement prices) and private position-summary feeds.
  name: PowerTrade WebSocket Feeds
  slug: powertrade-websocket-feeds
- description: FIX 4.4 order-entry and drop-copy gateway for order management, with Go example clients published on GitHub.
  name: PowerTrade FIX API
  slug: powertrade-fix-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://power.trade/blog/
- group: company
  title: ''
  type: Website
  url: https://power.trade/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.power.trade/api/api-overview.md
- group: docs
  title: ''
  type: Documentation
  url: https://power-trade.github.io/api-docs-source/
- group: docs
  title: ''
  type: APIReference
  url: https://power-trade.github.io/api-docs-source/rest_api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.power.trade/api/api-overview.md
- group: auth
  href: https://artifacts.apis.io/powertrade/authentication/powertrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powertrade-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Power-Trade
- group: operate
  title: ''
  type: Support
  url: https://support.power.trade/
- group: commercial
  title: ''
  type: Pricing
  url: https://support.power.trade/how-to-use-powertrade/fees.md
- group: start
  title: ''
  type: SignUp
  url: https://app.power.trade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.power.trade/legal/legal-and-privacy-policies/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.power.trade/legal/legal-and-privacy-policies/privacy-policy.md
- group: auth
  title: ''
  type: Security
  url: https://support.power.trade/legal/security/security-policy.md
- group: agent
  href: https://artifacts.apis.io/powertrade/llms/powertrade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powertrade-llms.txt
- group: build
  href: https://artifacts.apis.io/powertrade/packages/powertrade-packages.yml
  title: ''
  type: Packages
  url: packages/powertrade-packages.yml
- group: build
  href: https://artifacts.apis.io/powertrade/packages/powertrade-packages.yml
  title: ''
  type: SDKs
  url: packages/powertrade-packages.yml
- group: auth
  href: https://artifacts.apis.io/powertrade/authentication/powertrade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powertrade-authentication.yml
- group: design
  href: https://artifacts.apis.io/powertrade/conventions/powertrade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powertrade-conventions.yml
- group: design
  href: https://artifacts.apis.io/powertrade/errors/powertrade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powertrade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powertrade/conformance/powertrade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powertrade-conformance.yml
- group: design
  href: https://artifacts.apis.io/powertrade/lifecycle/powertrade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/powertrade-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/powertrade/sandbox/powertrade-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/powertrade-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/powertrade/mcp/powertrade-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/powertrade-mcp.yml
- group: agent
  href: https://artifacts.apis.io/powertrade/well-known/powertrade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/powertrade-well-known.yml
- group: auth
  href: https://artifacts.apis.io/powertrade/security/powertrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powertrade-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/powertrade/security/powertrade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/powertrade-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/powertrade/terms/powertrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/powertrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/powertrade/privacy/powertrade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/powertrade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/powertrade/eligibility/powertrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/powertrade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/powertrade/ai-preferences/powertrade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/powertrade-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/powertrade/data-license/powertrade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/powertrade-data-license.yml
created: '2026-07-17'
description: PowerTrade (power.trade) is a crypto derivatives exchange offering European-style, USDC-settled options on BTC, ETH and 80+ altcoins, plus perpetual futures, spot, and tokenized equity (xStocks) options. For programmatic traders it publishes a public REST API (market data, history, positions, balances), real-time WebSocket market-data and position feeds, and a FIX 4.4 order-entry / drop-copy gateway. Private endpoints authenticate with an ES256 JWT signed from an account API key and private key. The exchange runs production, test and dev environments and provides Go, Python and TypeScript example clients on GitHub. Backed by Pantera Capital.
image: https://power.trade/assets/power-trade-og.jpg
layout: provider
modified: '2026-10-06'
name: PowerTrade
nav: Providers
network: true
overview: 'PowerTrade is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Derivatives, Options, and Perpetual Futures.


  PowerTrade''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, pricing, and 25 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 20.6
      score: 35.1
      weight: 0.15
    base: 35.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 37.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powertrade/powertrade-2026-09-02T151845.png
security:
- kind: authentication
  name: PowerTrade Authentication
  slug: powertrade-authentication
  summary_line: jwt-bearer · 0 schemes
- kind: domain-security
  name: PowerTrade Domain Security
  slug: powertrade-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: PowerTrade Vulnerability Disclosure
  slug: powertrade-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: powertrade
tags:
- Company
- Cryptocurrency
- Derivatives
- Options
- Perpetual Futures
- Trading
- Exchange
- Financial Services
- WebSocket
- FIX
- Market Data
website: https://power.trade/
---
