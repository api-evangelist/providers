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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.luno.com
  baseurl_source: declared
  description: REST API for Luno market data, accounts, trading, transfers and withdrawals, plus a WebSocket market-data stream. Legacy API under /api/1/ and the newer Exchange API under /api/exchange/{1,2,3}/.
  name: Luno API
  slug: luno-api
artifact_total: 10
asyncapis:
- description: 'Real-time market data stream for the Luno Exchange. A client opens one WebSocket connection per trading pair, authenticates with its API key pair, receives an initial full order book snapshot, then a '
  name: Luno Streaming API
  slug: luno-streaming-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.luno.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.luno.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.luno.com/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.luno.com/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.luno.com/developers/api
- group: company
  title: ''
  type: Blog
  url: https://www.luno.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/luno
- group: start
  title: ''
  type: SignUp
  url: https://www.luno.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.luno.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.luno.com/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.luno.com/legal/compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.luno.com
- group: auth
  href: https://artifacts.apis.io/luno/security/luno-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/luno-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.luno.com/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/luno/packages/luno-packages.yml
  title: ''
  type: Packages
  url: packages/luno-packages.yml
- group: build
  href: https://artifacts.apis.io/luno/packages/luno-packages.yml
  title: ''
  type: SDKs
  url: packages/luno-packages.yml
- group: agent
  href: https://artifacts.apis.io/luno/mcp/luno-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luno-mcp.yml
- group: agent
  href: https://artifacts.apis.io/luno/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/luno/llms/luno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luno-llms.txt
- group: agent
  href: https://artifacts.apis.io/luno/well-known/luno-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luno-well-known.yml
- group: auth
  href: https://artifacts.apis.io/luno/well-known/luno-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luno-security.txt
- group: auth
  href: https://artifacts.apis.io/luno/authentication/luno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luno-authentication.yml
- group: design
  href: https://artifacts.apis.io/luno/conventions/luno-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luno-conventions.yml
- group: design
  href: https://artifacts.apis.io/luno/errors/luno-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/luno-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/luno/rate-limits/luno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/luno-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/luno/lifecycle/luno-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/luno-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/luno/conformance/luno-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luno-conformance.yml
- group: auth
  href: https://artifacts.apis.io/luno/security/luno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/luno/security/luno-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luno-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/luno/terms/luno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luno/privacy/luno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luno/eligibility/luno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luno-eligibility.yml
created: '2026-07-17'
description: Luno is a cryptocurrency exchange founded in 2013 and operating across South Africa, Nigeria, Europe, Malaysia, Indonesia and other markets, providing wallets and the ability to buy, sell, store and trade Bitcoin, Ethereum and other digital assets. The Luno API is a REST API (with an accompanying WebSocket market-data stream) covering market data, account balances, order placement and trading, transfers, sends and withdrawals. It authenticates with an API key pair over HTTP Basic and is used by Luno's official Go, Python, PHP and Java SDKs and by the official Luno MCP server.
image: https://github.com/luno.png
layout: provider
mcp_servers:
- description: Official MCP server for the Luno Cryptocurrency API.
  name: Luno MCP Server
  slug: luno-mcp
modified: '2026-07-20'
name: Luno
nav: Providers
network: true
overview: 'Luno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Exchange, Bitcoin, and Ethereum.


  The Luno catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Luno''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 26 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 1
  name: Luno Rate Limits
  slug: luno-rate-limits
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 19.5
      score: 34.6
      weight: 0.15
    base: 47.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 35.4
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 49.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luno/luno-2026-07-25T225732.png
security:
- kind: authentication
  name: Luno Authentication
  slug: luno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Luno Domain Security
  slug: luno-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Luno Vulnerability Disclosure
  slug: luno-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Luno Trust Center
  slug: luno-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Review Luno balances and account transactions
  slug: luno-check-balances-and-transactions
  url: https://artifacts.apis.io/luno/skills/luno-check-balances-and-transactions.md
- name: Check the market and place a trade on Luno
  slug: luno-check-market-and-trade
  url: https://artifacts.apis.io/luno/skills/luno-check-market-and-trade.md
slug: luno
tags:
- Company
- Cryptocurrency
- Exchange
- Bitcoin
- Ethereum
- Trading
- Fintech
- Wallets
- Blockchain
- Financial Services
- Real-Time
website: https://www.luno.com/
---
