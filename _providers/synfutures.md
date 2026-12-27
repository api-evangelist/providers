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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: SynFutures Agentic Access
  operation_count: 43
  slug: synfutures-agentic-access
  summary_line: 43 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: Cash (USD) deposits and withdrawals
  name: SynFutures Cash API
  slug: synfutures-cash-api
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: On-chain market config, symbols, prices, and corporate actions
  name: SynFutures Market Data API
  slug: synfutures-market-data-api
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: One Click Trading (1CT) delegation lifecycle
  name: SynFutures One Click API
  slug: synfutures-one-click-api
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: Order list, calldata build, One Click send/cancel, and tx recording
  name: SynFutures Orders API
  slug: synfutures-orders-api
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: User info, balances, and positions
  name: SynFutures Portfolio API
  slug: synfutures-portfolio-api
- baseURL: https://base-api.synfutures.com/rwa/trading
  baseurl_source: declared
  description: Tokenized stock deposits and withdrawals
  name: SynFutures Stock API
  slug: synfutures-stock-api
artifact_total: 19
collections:
- collection_type: open
  name: SynFutures RWA Trading Cash API
  slug: open-synfutures-cash-api
- collection_type: open
  name: SynFutures RWA Trading Cash Market Data API
  slug: open-synfutures-market-data-api
- collection_type: open
  name: SynFutures RWA Trading Cash One Click API
  slug: open-synfutures-one-click-api
- collection_type: open
  name: SynFutures RWA Trading Cash Orders API
  slug: open-synfutures-orders-api
- collection_type: open
  name: SynFutures RWA Trading Cash Portfolio API
  slug: open-synfutures-portfolio-api
- collection_type: open
  name: SynFutures RWA Trading Cash Stock API
  slug: open-synfutures-stock-api
common:
- group: other
  href: https://artifacts.apis.io/synfutures/capabilities/synfutures-capability-edges.yml
  title: SynFutures Business Capability Map
  type: CapabilityMap
  url: capabilities/synfutures-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.synfutures.com/rss/
- group: agent
  href: https://artifacts.apis.io/synfutures/agentic-access/synfutures-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synfutures-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synfutures/security/synfutures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synfutures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synfutures.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.synfutures.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.synfutures.com/rwa-trading-apis/readme
- group: docs
  title: ''
  type: APIReference
  url: https://docs.synfutures.com/rwa-trading-apis/reference/endpoint-index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.synfutures.com/rwa-trading-apis/guides/quickstart-first-trade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SynFutures
- group: start
  title: ''
  type: SignUp
  url: https://app.synfutures.com
- group: docs
  href: https://artifacts.apis.io/synfutures/openapi/_original/synfutures-rwa-trading-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/synfutures-rwa-trading-openapi.yml
- group: auth
  href: https://artifacts.apis.io/synfutures/authentication/synfutures-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synfutures-authentication.yml
- group: agent
  href: https://artifacts.apis.io/synfutures/llms/synfutures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synfutures-llms.txt
- group: build
  href: https://artifacts.apis.io/synfutures/packages/synfutures-packages.yml
  title: ''
  type: Packages
  url: packages/synfutures-packages.yml
- group: build
  href: https://artifacts.apis.io/synfutures/packages/synfutures-packages.yml
  title: ''
  type: SDKs
  url: packages/synfutures-packages.yml
- group: design
  href: https://artifacts.apis.io/synfutures/conventions/synfutures-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synfutures-conventions.yml
- group: design
  href: https://artifacts.apis.io/synfutures/errors/synfutures-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synfutures-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/synfutures/rate-limits/synfutures-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synfutures-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/synfutures/lifecycle/synfutures-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synfutures-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/synfutures/mcp/synfutures-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/synfutures-mcp.yml
- group: design
  href: https://artifacts.apis.io/synfutures/conformance/synfutures-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synfutures-conformance.yml
- group: design
  href: https://artifacts.apis.io/synfutures/data-model/synfutures-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synfutures-data-model.yml
- group: agent
  href: https://artifacts.apis.io/synfutures/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: SynFutures is an on-chain derivatives and real-world-asset (RWA) trading protocol that brings crypto perpetuals, tokenized stocks, and ETFs on-chain across Base, Ethereum, and Monad. For developers it exposes a RESTful RWA Trading API (market data, portfolio, order placement, cash and stock operations, and One Click delegated trading) secured with HMAC-SHA256 signed, IP-whitelisted API keys, plus TypeScript SDKs (@synfutures/sdks-perp and oyster-sdk) and on-chain smart contracts for the Oyster (V3) protocol. Backed by Pantera Capital and Polychain.
image: https://www.synfutures.com/assets/trade_every_asset.png
layout: provider
modified: '2026-10-06'
name: SynFutures
nav: Providers
network: true
overview: 'SynFutures publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cash API, Market Data API, One Click API, and 3 more. Tagged areas include Company, Cryptocurrency, DeFi, Trading, and Derivatives.


  The SynFutures catalog on APIs.io includes 1 Spectral governance ruleset.


  SynFutures'' developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, and 19 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 1
  name: SynFutures Rate Limits
  slug: synfutures-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SynFutures API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: synfutures-rules
score:
  band: thin
  composite: 35.6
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
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/synfutures/synfutures-2026-09-02T161503.png
security:
- kind: authentication
  name: SynFutures Authentication
  slug: synfutures-authentication
  summary_line: apiKey/hmac · 6 schemes
- kind: domain-security
  name: SynFutures Domain Security
  slug: synfutures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Read SynFutures RWA market data
  slug: synfutures-market-data
  url: https://artifacts.apis.io/synfutures/skills/synfutures-market-data.md
- name: Place a SynFutures RWA order via One Click
  slug: synfutures-place-order-one-click
  url: https://artifacts.apis.io/synfutures/skills/synfutures-place-order-one-click.md
slug: synfutures
tags:
- Company
- Cryptocurrency
- DeFi
- Trading
- Derivatives
- Real World Assets
- Blockchain
website: https://www.synfutures.com/
---
