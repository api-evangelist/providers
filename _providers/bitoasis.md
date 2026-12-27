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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: BitOasis Agentic Access
  operation_count: 47
  slug: bitoasis-agentic-access
  summary_line: 47 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.bitoasis.net/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Public market data endpoints (no authentication required).
  name: BitOasis Market Data API
  slug: bitoasis-market-data-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  description: The Accounts API from BitOasis — 1 operation(s) for accounts.
  name: BitOasis Accounts API
  slug: bitoasis-accounts-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  description: The Banks API from BitOasis — 1 operation(s) for banks.
  name: BitOasis Banks API
  slug: bitoasis-banks-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  description: The Deposit API from BitOasis — 5 operation(s) for deposit.
  name: BitOasis Deposit API
  slug: bitoasis-deposit-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  description: All API calls can generate those error responses bellow.
  name: BitOasis Error responses API
  slug: bitoasis-error-responses-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  description: The Order API from BitOasis — 4 operation(s) for order.
  name: BitOasis Order API
  slug: bitoasis-order-api
- baseURL: https://api.bitoasis.net/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: The Withdrawal API from BitOasis — 7 operation(s) for withdrawal.
  name: BitOasis Withdrawal API
  slug: bitoasis-withdrawal-api
artifact_total: 21
collections:
- collection_type: open
  name: BitOasis Exchange Account API
  slug: open-bitoasis-account-api
- collection_type: open
  name: BitOasis Exchange Account Coin Deposits API
  slug: open-bitoasis-coin-deposits-api
- collection_type: open
  name: BitOasis Exchange Account Coin Withdrawals API
  slug: open-bitoasis-coin-withdrawals-api
- collection_type: open
  name: BitOasis Exchange Account Fiat Deposits API
  slug: open-bitoasis-fiat-deposits-api
- collection_type: open
  name: BitOasis Exchange Account Fiat Withdrawals API
  slug: open-bitoasis-fiat-withdrawals-api
- collection_type: open
  name: BitOasis Exchange Account Market Data API
  slug: open-bitoasis-market-data-api
- collection_type: open
  name: BitOasis Exchange Account Orders API
  slug: open-bitoasis-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://bitoasis.net/blog/
- group: other
  href: https://artifacts.apis.io/bitoasis/overlays/bitoasis-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitoasis-exchange-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bitoasis.net/en/home
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.bitoasis.net/doc/
- group: docs
  title: ''
  type: Documentation
  url: https://api.bitoasis.net/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://api.bitoasis.net/doc/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.bitoasis.net/en/support/solutions/articles/29000035643-api-documentation
- group: operate
  title: ''
  type: Support
  url: https://support.bitoasis.net/
- group: company
  title: ''
  type: Blog
  url: https://blog.bitoasis.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bit-oasis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitoasis.net/en/page/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitoasis.net/en/page/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://bitoasis.net/en/page/legal-and-compliance
- group: agent
  href: https://artifacts.apis.io/bitoasis/mcp/bitoasis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitoasis-mcp.yml
- group: build
  href: https://artifacts.apis.io/bitoasis/packages/bitoasis-packages.yml
  title: ''
  type: Packages
  url: packages/bitoasis-packages.yml
- group: build
  href: https://artifacts.apis.io/bitoasis/packages/bitoasis-packages.yml
  title: ''
  type: SDKs
  url: packages/bitoasis-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitoasis/authentication/bitoasis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitoasis-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitoasis/conventions/bitoasis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitoasis-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitoasis/errors/bitoasis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitoasis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitoasis/lifecycle/bitoasis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitoasis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitoasis/data-model/bitoasis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitoasis-data-model.yml
- group: start
  href: https://artifacts.apis.io/bitoasis/sandbox/bitoasis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bitoasis-sandbox.yml
- group: design
  href: https://artifacts.apis.io/bitoasis/conformance/bitoasis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitoasis-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitoasis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bitoasis/llms/bitoasis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitoasis-llms.txt
- group: auth
  href: https://artifacts.apis.io/bitoasis/security/bitoasis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitoasis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitoasis/agentic-access/bitoasis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitoasis-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bitoasis/terms/bitoasis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitoasis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitoasis/privacy/bitoasis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitoasis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitoasis/compliance/bitoasis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitoasis-compliance.yml
- group: other
  href: https://artifacts.apis.io/bitoasis/eligibility/bitoasis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitoasis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitoasis/ai-preferences/bitoasis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitoasis-ai-preferences.yml
created: '2026-07-17'
description: BitOasis is a Middle East and North Africa (MENA) cryptocurrency exchange, licensed as a Virtual Asset Service Provider by Dubai's Virtual Assets Regulatory Authority (VARA). It lets customers buy, sell, and trade Bitcoin, Ether, XRP, and other digital assets against the UAE Dirham (AED) and other fiat currencies. BitOasis exposes a public v1 Exchange REST API (https://api.bitoasis.net/v1) covering market data (markets, tickers, order books, trades) and authenticated account operations (balances, banks, Pro order placement and cancellation, and crypto and fiat deposits and withdrawals), authenticated with a Bearer API token. BitOasis also publishes an official open-source MCP server (bitoasis-mcp) that exposes the exchange as 23 tools for AI agents, over stdio or a hosted SSE endpoint. Originally added to the API Evangelist network as a pantera-capital portfolio lead, this profile has been enriched from BitOasis' first-party public developer surface.
image: https://bitoasis.net/favicon.ico
layout: provider
mcp_servers:
- description: Official first-party MCP server that exposes the BitOasis cryptocurrency exchange API as tools for AI assistants. Published by BitOasis Technologies on PyPI as bitoasis-mcp (MIT). Runs locally over st
  name: BitOasis MCP Server
  slug: bitoasis
modified: '2026-10-06'
name: BitOasis
nav: Providers
network: true
overview: 'BitOasis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Market Data API, Accounts API, Banks API, and 4 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Digital Assets.


  The BitOasis catalog on APIs.io includes 1 Spectral governance ruleset.


  BitOasis'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 25 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: BitOasis API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 4
  slug: bitoasis-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.95
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitoasis/bitoasis-2026-07-25T203200.png
security:
- kind: authentication
  name: BitOasis Authentication
  slug: bitoasis-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BitOasis Domain Security
  slug: bitoasis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Place and manage a BitOasis order
  slug: bitoasis-place-and-manage-order
  url: https://artifacts.apis.io/bitoasis/skills/bitoasis-place-and-manage-order.md
- name: Withdraw funds from BitOasis
  slug: bitoasis-withdraw-funds
  url: https://artifacts.apis.io/bitoasis/skills/bitoasis-withdraw-funds.md
slug: bitoasis
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Digital Assets
- Bitcoin
- MENA
- Fintech
- MCP
website: https://bitoasis.net/en/home
---
