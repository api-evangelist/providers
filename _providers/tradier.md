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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: quarter
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: documented
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Tradier Agentic Access
  operation_count: 28
  slug: tradier-agentic-access
  summary_line: 28 operations · 8 acting
api_count: 1
apis:
- description: The Tradier Brokerage API provides REST endpoints for placing equity, option, and multileg orders, retrieving account balances, positions, orders, and history, and accessing market data including quot
  name: Tradier Brokerage API
  slug: brokerage-api
- baseURL: https://stream.tradier.com/v1
  baseurl_source: declared
  description: The Tradier Streaming API delivers real-time market and account events over HTTP and WebSocket. Quote, trade, summary, timesale, and order events are streamed; client first creates a session via the b
  name: Tradier Streaming API
  slug: streaming-api
- description: Tradier's official hosted MCP server (launched July 2026) connects AI assistants like ChatGPT, Claude, Gemini CLI, and Cursor directly to a Tradier brokerage account over Streamable HTTP. It exposes 2
  name: Tradier MCP Server
  slug: mcp-server
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Accounts API from Tradier — 4 operation(s) for accounts.
  name: Tradier Accounts API
  slug: tradier-accounts-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Market Data API from Tradier — 7 operation(s) for market data.
  name: Tradier Market Data API
  slug: tradier-market-data-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Options API from Tradier — 3 operation(s) for options.
  name: Tradier Options API
  slug: tradier-options-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Streaming API from Tradier — 2 operation(s) for streaming.
  name: Tradier Streaming API
  slug: tradier-streaming-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Trading API from Tradier — 2 operation(s) for trading.
  name: Tradier Trading API
  slug: tradier-trading-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The User API from Tradier — 1 operation(s) for user.
  name: Tradier User API
  slug: tradier-user-api
- baseURL: https://api.tradier.com/v1
  baseurl_source: declared
  description: The Watchlists API from Tradier — 2 operation(s) for watchlists.
  name: Tradier Watchlists API
  slug: tradier-watchlists-api
artifact_total: 25
asyncapis:
- description: AsyncAPI 2.6 description of Tradier's WebSocket streaming for market events and account events. A streaming session must first be created via the brokerage REST endpoints (POST /v1/markets/events/sess
  name: Tradier Streaming WebSocket API
  slug: tradier-asyncapi
collections:
- collection_type: open
  name: Tradier Brokerage API
  slug: open-tradier
common:
- group: other
  href: https://artifacts.apis.io/tradier/capabilities/tradier-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tradier-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradier.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tradier/overview
- group: agent
  href: https://artifacts.apis.io/tradier/agentic-access/tradier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradier-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tradier/authentication/tradier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradier/security/tradier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradier-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradier/security/tradier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradier-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradier
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradier
- group: start
  title: ''
  type: Portal
  url: https://tradier.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tradier.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tradier.com/individuals/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tradier.com/
- group: commercial
  href: https://artifacts.apis.io/tradier/plans/tradier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradier/rate-limits/tradier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradier-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradier/finops/tradier-finops.yml
  title: ''
  type: FinOps
  url: finops/tradier-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tradier.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.tradier.com/blog/rss.xml
- group: auth
  title: ''
  type: Security
  url: https://tradier.com/legal/vulnerability-disclosure-policy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tradier.com/reference/brokerage-api-user-get-profile
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tradier.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.tradier.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradier.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradier.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://dash.tradier.com/sign-up
- group: agent
  href: https://artifacts.apis.io/tradier/mcp/tradier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradier-mcp.yml
- group: build
  href: https://artifacts.apis.io/tradier/mcp/tradier-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tradier-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tradier/llms/tradier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradier-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradier/well-known/tradier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradier-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tradier/well-known/tradier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tradier-security.txt
- group: build
  href: https://artifacts.apis.io/tradier/packages/tradier-packages.yml
  title: ''
  type: Packages
  url: packages/tradier-packages.yml
- group: build
  href: https://artifacts.apis.io/tradier/packages/tradier-packages.yml
  title: ''
  type: SDKs
  url: packages/tradier-packages.yml
- group: auth
  href: https://artifacts.apis.io/tradier/scopes/tradier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tradier-scopes.yml
- group: design
  href: https://artifacts.apis.io/tradier/conformance/tradier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradier-conformance.yml
- group: design
  href: https://artifacts.apis.io/tradier/errors/tradier-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradier-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tradier/errors/tradier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradier/lifecycle/tradier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tradier-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tradier/sandbox/tradier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tradier-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tradier/conventions/tradier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tradier-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tradier/changelog/tradier-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tradier-changelog.yml
- group: design
  href: https://artifacts.apis.io/tradier/data-model/tradier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradier-data-model.yml
- group: other
  href: https://artifacts.apis.io/tradier/overlays/tradier-brokerage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tradier-brokerage-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tradier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tradier/privacy/tradier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradier-privacy-policy.yml
created: '2026-05-08'
description: Tradier is a brokerage platform offering REST and WebSocket APIs for trading US equities, options, and futures, plus market data and account-opening services. The Tradier Brokerage API exposes account, trading, market data, fundamentals, watchlist, and streaming endpoints under a single base URL.
finops:
- has_sources: true
  method: generated
  name: Tradier Finops
  primary_unit: ''
  service_category: Fintech
  slug: tradier-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradier.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tradier.com over HTTP; 21 tools listed.
  name: Tradier MCP Server
  slug: tradier
modified: '2026-07-22'
name: Tradier
nav: Providers
network: true
overview: 'Tradier publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Streaming API, Accounts API, Market Data API, and 7 more. Tagged areas include Fintech, Trading, Stocks, Options, and Brokerage.


  The Tradier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tradier''s developer surface includes authentication, developer portal, documentation, pricing, engineering blog, API reference, getting-started guide, and 37 more developer resources.'
plans:
- name: Tradier Plans Pricing
  plan_count: 3
  slug: tradier-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Tradier Rate Limits
  slug: tradier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Tradier — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: tradier-asyncapi-spectral-rules
scopes:
- name: Tradier Scopes
  scope_count: 5
  slug: tradier-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 20.6
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.38
  coverage:
    artifact_dirs: 34
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 15.9
    contract_quality: 56.0
    developer_ergonomics: 37.5
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tradier/tradier-2026-06-20T195526.png
security:
- kind: authentication
  name: Tradier Authentication
  slug: tradier-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tradier Domain Security
  slug: tradier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tradier Vulnerability Disclosure
  slug: tradier-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Place and track an equity order
  slug: tradier-place-and-track-equity-order
- name: Look up quotes and option chains
  slug: tradier-quote-and-option-chain
- name: Stream real-time market data
  slug: tradier-stream-market-data
slug: tradier
tags:
- Fintech
- Trading
- Stocks
- Options
- Brokerage
- Streaming
- Real-Time
- Investing
- Financial Services
website: https://www.tradier.com/
---
