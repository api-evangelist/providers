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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Clear Street Agentic Access
  operation_count: 98
  slug: clear-street-agentic-access
  summary_line: 98 operations · 34 acting
api_count: 3
apis:
- description: Clear Street's official remote Model Context Protocol server, exposing the Clear Street Trading API to AI assistants such as Claude and Gemini. OAuth-protected per RFC 9728 — an anonymous request retu
  name: Clear Street MCP Server
  slug: mcp
- baseURL: https://api.clearstreet.io/v1
  baseurl_source: declared
  description: Clear Street's legacy post-trade API for booking and cancelling trades and for submitting bulk trade-file uploads. Published as a Swagger 2.0 document in the clear-street/docs GitHub repository alongs
  name: Clear Street API (Trades and Uploads)
  slug: legacy-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Accounts API from Clear Street — 6 operation(s) for accounts.
  name: Clear Street Accounts API
  slug: clear-street-accounts-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for API service metadata.
  name: Clear Street API version API
  slug: clear-street-api-version-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Access clocks and financial calendars for market sessions and events.
  name: Clear Street Calendar API
  slug: clear-street-calendar-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Entities API from Clear Street — 2 operation(s) for entities.
  name: Clear Street Entities API
  slug: clear-street-entities-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Holdings API from Clear Street — 1 operation(s) for holdings.
  name: Clear Street Holdings API
  slug: clear-street-holdings-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Retrieve instrument analytics, market data, news, and related reference data.
  name: Clear Street Instrument Data API
  slug: clear-street-instrument-data-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Instruments API from Clear Street — 6 operation(s) for instruments.
  name: Clear Street Instruments API
  slug: clear-street-instruments-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Inventories API from Clear Street — 1 operation(s) for inventories.
  name: Clear Street Inventories API
  slug: clear-street-inventories-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Locates API from Clear Street — 2 operation(s) for locates.
  name: Clear Street Locates API
  slug: clear-street-locates-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Margin API from Clear Street — 2 operation(s) for margin.
  name: Clear Street Margin API
  slug: clear-street-margin-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Margin Simulations API from Clear Street — 2 operation(s) for margin simulations.
  name: Clear Street Margin Simulations API
  slug: clear-street-margin-simulations-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Thread-centric AI assistant for conversational trading. Create threads to start conversations, poll response objects for in-progress output, and read finalized messages from thread history. Thread/mes
  name: Clear Street Omni AI API
  slug: clear-street-omni-ai-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Orders API from Clear Street — 6 operation(s) for orders.
  name: Clear Street Orders API
  slug: clear-street-orders-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Performance API from Clear Street — 1 operation(s) for performance.
  name: Clear Street Performance API
  slug: clear-street-performance-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The PNL API from Clear Street — 3 operation(s) for pnl.
  name: Clear Street PNL API
  slug: clear-street-pnl-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Positions API from Clear Street — 6 operation(s) for positions.
  name: Clear Street Positions API
  slug: clear-street-positions-api
- baseURL: https://api.clearstreet.io/studio/v2
  baseurl_source: contract
  description: The Rates API from Clear Street — 1 operation(s) for rates.
  name: Clear Street Rates API
  slug: clear-street-rates-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Search instruments and manage saved screeners.
  name: Clear Street Screener API
  slug: clear-street-screener-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Trade endpoints are used to insert or cancel trades into a our systems.
  name: Clear Street Trades API
  slug: clear-street-trades-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: 'Upload endpoints allow you to upload a `CSV` file that contain trades, in the same format as our <b>[trade-file specification](https://github.com/clear-street/docs/blob/master/trade_file.md)</b>. You '
  name: Clear Street Uploads API
  slug: clear-street-uploads-api
- baseURL: https://api.clearstreet.com
  baseurl_source: declared
  description: Create and manage watchlists.
  name: Clear Street Watchlist API
  slug: clear-street-watchlist-api
artifact_total: 58
asyncapis:
- description: ''
  name: Clear Street Studio Events
  slug: clear-street-studio-events
collections:
- collection_type: open
  name: Clear Street Accounts API
  slug: open-clear-street-accounts-api
- collection_type: open
  name: Clear Street Trading API version API
  slug: open-clear-street-api-version-api
- collection_type: open
  name: Clear Street Trading Calendar API
  slug: open-clear-street-calendar-api
- collection_type: open
  name: Common API Models Entities API
  slug: open-clear-street-entities-api
- collection_type: open
  name: Common API Models Holdings API
  slug: open-clear-street-holdings-api
- collection_type: open
  name: Clear Street Trading Instrument Data API
  slug: open-clear-street-instrument-data-api
- collection_type: open
  name: Clear Street Instruments API
  slug: open-clear-street-instruments-api
- collection_type: open
  name: Common API Models Inventories API
  slug: open-clear-street-inventories-api
- collection_type: open
  name: Common API Models Locates API
  slug: open-clear-street-locates-api
- collection_type: open
  name: Common API Models Margin API
  slug: open-clear-street-margin-api
- collection_type: open
  name: Common API Models Margin Simulations API
  slug: open-clear-street-margin-simulations-api
- collection_type: open
  name: Clear Street Trading Omni AI API
  slug: open-clear-street-omni-ai-api
- collection_type: open
  name: Clear Street Orders API
  slug: open-clear-street-orders-api
- collection_type: open
  name: Common API Models Performance API
  slug: open-clear-street-performance-api
- collection_type: open
  name: Common API Models PNL API
  slug: open-clear-street-pnl-api
- collection_type: open
  name: Clear Street Positions API
  slug: open-clear-street-positions-api
- collection_type: open
  name: Common API Models Rates API
  slug: open-clear-street-rates-api
- collection_type: open
  name: Clear Street Trading Screener API
  slug: open-clear-street-screener-api
- collection_type: open
  name: Clear Street Trades API
  slug: open-clear-street-trades-api
- collection_type: open
  name: Clear Street Uploads API
  slug: open-clear-street-uploads-api
- collection_type: open
  name: Clear Street Trading Watchlist API
  slug: open-clear-street-watchlist-api
common:
- group: other
  href: https://artifacts.apis.io/clear-street/capabilities/clear-street-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/clear-street-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/agentic-access/clear-street-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clear-street-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearstreet.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clearstreet.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clearstreet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clearstreet.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clearstreet.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.clearstreet.com/
- group: start
  title: ''
  type: Login
  url: https://auth.clearstreet.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearstreet.io/legal/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearstreet.io/legal/regulatory-disclosures
- group: operate
  title: ''
  type: Support
  url: https://www.clearstreet.io/contact
- group: company
  title: ''
  type: Blog
  url: https://www.clearstreet.io/news/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clear-street
- group: agent
  href: https://artifacts.apis.io/clear-street/llms/clear-street-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clear-street-llms.txt
- group: build
  href: https://artifacts.apis.io/clear-street/packages/clear-street-packages.yml
  title: ''
  type: Packages
  url: packages/clear-street-packages.yml
- group: build
  href: https://artifacts.apis.io/clear-street/packages/clear-street-packages.yml
  title: ''
  type: SDKs
  url: packages/clear-street-packages.yml
- group: build
  href: https://artifacts.apis.io/clear-street/cli/clear-street-cli.yml
  title: ''
  type: CLI
  url: cli/clear-street-cli.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/mcp/clear-street-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clear-street-mcp.yml
- group: build
  href: https://artifacts.apis.io/clear-street/mcp/clear-street-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clear-street-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clear-street/well-known/clear-street-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clear-street-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/authentication/clear-street-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clear-street-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/scopes/clear-street-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clear-street-scopes.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conventions/clear-street-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clear-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conventions/clear-street-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clear-street-conventions.yml
- group: design
  href: https://artifacts.apis.io/clear-street/errors/clear-street-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clear-street-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clear-street/lifecycle/clear-street-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clear-street-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.clearstreet.com/changelog/
- group: operate
  href: https://artifacts.apis.io/clear-street/changelog/clear-street-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clear-street-changelog.yml
- group: design
  href: https://artifacts.apis.io/clear-street/conformance/clear-street-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clear-street-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.clearstreet.io/legal/clear-street-trust-center
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clear-street-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.clearstreet.io/legal/security
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clear-street-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clear-street/security/clear-street-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clear-street-domain-security.yml
- group: start
  href: https://artifacts.apis.io/clear-street/sandbox/clear-street-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clear-street-sandbox.yml
- group: design
  href: https://artifacts.apis.io/clear-street/asyncapi/clear-street-studio-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/clear-street-studio-events.yml
- group: design
  href: https://artifacts.apis.io/clear-street/data-model/clear-street-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clear-street-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clear-street/deprecation/clear-street-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/clear-street-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/clear-street/compliance/clear-street-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clear-street-compliance.yml
created: '2026-08-02'
description: 'Clear Street is a New York–based financial technology firm building independent, cloud-native prime brokerage, clearing, and execution infrastructure for institutional and active individual traders. It is a FINRA/SIPC member broker-dealer, a CFTC-registered Futures Commission Merchant, and FCA-authorised in the UK. Clear Street ships three public API surfaces: the Clear Street Trading API (OpenAPI 3.1, api.clearstreet.com) covering accounts, orders, executions, positions, instruments, market data, screeners, watchlists and the Omni AI financial copilot; the Clear Street Studio API (OpenAPI 3.0, prime-brokerage holdings, locates, easy-borrows, P&L, and Reg-T/portfolio margin) with a companion WebSocket activity stream; and an OAuth-protected remote MCP server for AI agents. First-party SDKs ship for Python, TypeScript, Go and Kotlin/Java, alongside a Go CLI (clst) and a published set of open Agent Skills.'
image: https://clear-street.github.io/docs/assets/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.clearstreet.com over HTTP.
  name: Clear Street MCP
  slug: clear-street-mcp
modified: '2026-08-02'
name: Clear Street
nav: Providers
network: true
overview: 'Clear Street publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including API (Trades and Uploads), Accounts API, API version API, and 20 more. Tagged areas include Company, Financial Services, Capital Markets, Prime Brokerage, and Trading.


  The Clear Street catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Clear Street''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, CLI, and 34 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Clear Street API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 13
  slug: clear-street-rules
scopes:
- name: Clear Street Scopes
  scope_count: 5
  slug: clear-street-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 20.6
      score: 42.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 57.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.07
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 85.7
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 4.8
      total: 21
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 42.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/clear-street/clear-street-2026-08-07T163444.png
security:
- kind: authentication
  name: Clear Street Authentication
  slug: clear-street-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Clear Street Domain Security
  slug: clear-street-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clear Street Vulnerability Disclosure
  slug: clear-street-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Clear Street Trust Center
  slug: clear-street-trust-center
  summary_line: SOC 2 Type II
skill_count: 5
skills:
- name: clearstreet-borrow-check
  slug: clearstreet-borrow-check
- name: clearstreet-earnings-radar
  slug: clearstreet-earnings-radar
- name: clearstreet-fundamentals-deep-dive
  slug: clearstreet-fundamentals-deep-dive
- name: clearstreet-omni-research
  slug: clearstreet-omni-research
- name: clearstreet-screener
  slug: clearstreet-screener
slug: clear-street
tags:
- Company
- Financial Services
- Capital Markets
- Prime Brokerage
- Trading
- Brokerage
- Clearing
- Market Data
- Fintech
- Investing
website: https://www.clearstreet.io/
---
