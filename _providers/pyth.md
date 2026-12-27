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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pyth Agentic Access
  operation_count: 23
  slug: pyth-agentic-access
  summary_line: 23 operations
api_count: 2
apis:
- baseURL: https://hermes.pyth.network
  baseurl_source: declared
  description: The Price Differences API from Pyth — 1 operation(s) for price differences.
  name: Pyth Price Differences API
  slug: pyth-price-differences-api
- baseURL: https://hermes.pyth.network
  baseurl_source: declared
  description: The Price Feeds API from Pyth — 2 operation(s) for price feeds.
  name: Pyth Price Feeds API
  slug: pyth-price-feeds-api
- baseURL: https://hermes.pyth.network
  baseurl_source: declared
  conformant_ops: 2
  description: The rest API from Pyth — 11 operation(s) for rest.
  name: Pyth Rest API
  slug: pyth-rest-api
- baseURL: https://hermes.pyth.network
  baseurl_source: declared
  description: Routes for TradingView Data Integration.
  name: Pyth TradingView API
  slug: pyth-tradingview-api
- baseURL: https://hermes.pyth.network
  baseurl_source: declared
  description: The Updates API from Pyth — 2 operation(s) for updates.
  name: Pyth Updates API
  slug: pyth-updates-api
artifact_total: 16
collections:
- collection_type: open
  name: Benchmarks Price Differences API
  slug: open-pyth-price-differences-api
- collection_type: open
  name: Benchmarks Price Differences Price Feeds API
  slug: open-pyth-price-feeds-api
- collection_type: open
  name: Benchmarks Price Differences rest API
  slug: open-pyth-rest-api
- collection_type: open
  name: Benchmarks Price Differences TradingView API
  slug: open-pyth-tradingview-api
- collection_type: open
  name: Benchmarks Price Differences Updates API
  slug: open-pyth-updates-api
common:
- group: other
  href: https://artifacts.apis.io/pyth/overlays/pyth-benchmarks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pyth-benchmarks-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://pyth.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pyth.network/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pyth.network
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pyth.network/price-feeds/core/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pyth.network/price-feeds/core/getting-started
- group: company
  title: ''
  type: Blog
  url: https://pyth.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pyth-network
- group: start
  title: ''
  type: SignUp
  url: https://pythdata.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pyth.network/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pyth.network/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pyth.network
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.pyth.network/price-feeds/changelog
- group: operate
  href: https://artifacts.apis.io/pyth/changelog/pyth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pyth-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pyth/authentication/pyth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pyth-authentication.yml
- group: build
  href: https://artifacts.apis.io/pyth/packages/pyth-packages.yml
  title: ''
  type: Packages
  url: packages/pyth-packages.yml
- group: build
  href: https://artifacts.apis.io/pyth/packages/pyth-packages.yml
  title: ''
  type: SDKs
  url: packages/pyth-packages.yml
- group: agent
  href: https://artifacts.apis.io/pyth/mcp/pyth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pyth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pyth/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pyth/llms/pyth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pyth-llms.txt
- group: design
  href: https://artifacts.apis.io/pyth/lifecycle/pyth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pyth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pyth/conventions/pyth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pyth-conventions.yml
- group: start
  href: https://artifacts.apis.io/pyth/sandbox/pyth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pyth-sandbox.yml
- group: design
  href: https://artifacts.apis.io/pyth/errors/pyth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pyth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pyth/conformance/pyth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pyth-conformance.yml
- group: design
  href: https://artifacts.apis.io/pyth/data-model/pyth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pyth-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pyth/agentic-access/pyth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pyth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pyth/security/pyth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pyth/terms/pyth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pyth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pyth/privacy/pyth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pyth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pyth/eligibility/pyth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pyth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pyth/ai-preferences/pyth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pyth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pyth/data-license/pyth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pyth-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pyth-network/pyth-plugin
created: '2026-07-17'
description: Pyth Network is a first-party financial oracle delivering real-time market data — 500+ price feeds spanning crypto, equities, FX, metals, rates, and commodities — to 100+ blockchains. Its pull-based Pyth Core oracle lets applications fetch signed prices from the Hermes service and verify them on-chain in a single transaction with 400ms updates, while Pyth Pro (Lazer) offers enterprise low-latency WebSocket streaming. Additional products include Entropy for on-chain randomness and Express Relay for MEV protection. Pyth exposes public REST/SSE APIs (Hermes, Benchmarks), first-party SDKs across TypeScript, Rust, Python and Solidity, a hosted MCP server, and a published agent-integration skill. Surfaced as a portfolio company of Multicoin Capital.
image: https://pyth.network/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pyth.network over HTTP; 5 tools listed.
  name: Pyth MCP Server
  slug: pyth
modified: '2026-07-20'
name: Pyth
nav: Providers
network: true
overview: 'Pyth publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Price Differences API, Price Feeds API, Rest API, and 2 more. Tagged areas include Company, Web3, Oracle, Price Feeds, and Market Data.


  The Pyth catalog on APIs.io includes 1 Spectral governance ruleset.


  Pyth''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, changelog, authentication, and 27 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Pyth API Rules
  rule_count: 43
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 9
  slug: pyth-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 50.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.39
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 20.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pyth/pyth-2026-08-17T081409.png
security:
- kind: authentication
  name: Pyth Authentication
  slug: pyth-authentication
  summary_line: none/http · 3 schemes
- kind: domain-security
  name: Pyth Domain Security
  slug: pyth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: pyth-dev
  slug: pyth-dev
  url: https://artifacts.apis.io/pyth/skills/pyth-dev.md
slug: pyth
tags:
- Company
- Web3
- Oracle
- Price Feeds
- Market Data
- DeFi
- Blockchain
- Financial Data
- Cryptocurrency
website: https://pyth.network
---
