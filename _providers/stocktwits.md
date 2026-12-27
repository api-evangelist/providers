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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: StockTwits Agentic Access
  operation_count: 31
  slug: stocktwits-agentic-access
  summary_line: 31 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Account management endpoints for verifying and updating user profiles.
  name: StockTwits Account API
  slug: stocktwits-account-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Deletion tracking endpoints for finding messages and users that have been removed.
  name: StockTwits Deletions API
  slug: stocktwits-deletions-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Friendship management endpoints for following and unfollowing users.
  name: StockTwits Friendships API
  slug: stocktwits-friendships-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Social graph endpoints for viewing followers and following lists.
  name: StockTwits Graph (Social) API
  slug: stocktwits-graph-social-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  conformant_ops: 1
  description: Message endpoints for creating, viewing, liking, and managing individual messages (twits).
  name: StockTwits Messages API
  slug: stocktwits-messages-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Search endpoints for finding symbols and users on StockTwits.
  name: StockTwits Search API
  slug: stocktwits-search-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  conformant_ops: 0
  description: Stream endpoints return collections of messages (twits). Streams can be filtered by symbol, user, trending, etc.
  name: StockTwits Streams API
  slug: stocktwits-streams-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  conformant_ops: 2
  description: Trending endpoints return currently popular symbols based on message volume.
  name: StockTwits Trending API
  slug: stocktwits-trending-api
- baseURL: https://api.stocktwits.com/api/2
  baseurl_source: declared
  description: Watchlist management endpoints for creating and managing symbol watchlists.
  name: StockTwits Watchlists API
  slug: stocktwits-watchlists-api
artifact_total: 26
collections:
- collection_type: open
  name: StockTwits Account API
  slug: open-stocktwits-account-api
- collection_type: open
  name: StockTwits Account Deletions API
  slug: open-stocktwits-deletions-api
- collection_type: open
  name: StockTwits Account Friendships API
  slug: open-stocktwits-friendships-api
- collection_type: open
  name: StockTwits Account Graph (Social) API
  slug: open-stocktwits-graph-social-api
- collection_type: open
  name: StockTwits Account Messages API
  slug: open-stocktwits-messages-api
- collection_type: open
  name: StockTwits Account Search API
  slug: open-stocktwits-search-api
- collection_type: open
  name: StockTwits Account Streams API
  slug: open-stocktwits-streams-api
- collection_type: open
  name: StockTwits Account Trending API
  slug: open-stocktwits-trending-api
- collection_type: open
  name: StockTwits Account Watchlists API
  slug: open-stocktwits-watchlists-api
common:
- group: docs
  href: https://artifacts.apis.io/stocktwits/openapi/_original/stocktwits-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/stocktwits-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/stocktwits/agentic-access/stocktwits-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stocktwits-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/stocktwits/packages/stocktwits-packages.yml
  title: ''
  type: Packages
  url: packages/stocktwits-packages.yml
- group: agent
  href: https://artifacts.apis.io/stocktwits/well-known/stocktwits-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stocktwits-well-known.yml
- group: agent
  href: https://artifacts.apis.io/stocktwits/mcp/stocktwits-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stocktwits-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stocktwits/llms/stocktwits-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stocktwits-llms.txt
- group: other
  href: https://artifacts.apis.io/stocktwits/overlays/stocktwits-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stocktwits-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/stocktwits/conformance/stocktwits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stocktwits-conformance.yml
- group: design
  href: https://artifacts.apis.io/stocktwits/errors/stocktwits-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stocktwits-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stocktwits/lifecycle/stocktwits-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stocktwits-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stocktwits/conventions/stocktwits-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stocktwits-conventions.yml
- group: design
  href: https://artifacts.apis.io/stocktwits/data-model/stocktwits-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stocktwits-data-model.yml
- group: design
  href: https://artifacts.apis.io/stocktwits/components/stocktwits-components.yml
  title: ''
  type: Components
  url: components/stocktwits-components.yml
- group: agent
  href: https://artifacts.apis.io/stocktwits/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/stocktwits/security/stocktwits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stocktwits-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stocktwits/scopes/stocktwits-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stocktwits-scopes.yml
- group: auth
  href: https://artifacts.apis.io/stocktwits/authentication/stocktwits-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stocktwits-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://stocktwits.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.stocktwits.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.stocktwits.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.stocktwits.com/developers/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://api.stocktwits.com/developers
- group: operate
  title: ''
  type: Support
  url: https://help.stocktwits.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.stocktwits.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.stocktwits.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stocktwits
- group: start
  title: ''
  type: SignUp
  url: https://stocktwits.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stocktwits.com/about/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stocktwits.com/about/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/stocktwits/terms/stocktwits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stocktwits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stocktwits/privacy/stocktwits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stocktwits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stocktwits/eligibility/stocktwits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stocktwits-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stocktwits/ai-preferences/stocktwits-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stocktwits-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stocktwits/data-license/stocktwits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stocktwits-data-license.yml
created: '2026-07-17'
description: 'StockTwits is a social network for investors and traders, letting members share ideas (twits), follow tickers and people, build watchlists, and read real-time streams of market sentiment. The StockTwits API (v2) exposes this Social Finance graph over a REST/JSON interface at api.stocktwits.com/api/2: symbol/user/home/trending message streams, message create and like, symbol and user search, the social graph (followers/following), watchlist management, account verification, and deletion feeds. Authentication is OAuth 2.0 (authorization code) with app-level access tokens for public endpoints. StockTwits also publishes embeddable widgets, buttons, and message embeds for adding a Social Finance layer to any site. Sector: fintech; backed by Foundry Group.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stocktwits.png
layout: provider
modified: '2026-07-21'
name: StockTwits
nav: Providers
network: true
overview: 'StockTwits publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Deletions API, Friendships API, and 6 more. Tagged areas include Company, Fintech, Social, Stocks, and Trading.


  The StockTwits catalog on APIs.io includes 1 Spectral governance ruleset.


  StockTwits'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 27 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: StockTwits API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 3
  slug: stocktwits-rules
scopes:
- name: StockTwits Scopes
  scope_count: 6
  slug: stocktwits-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.86
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 40.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stocktwits/stocktwits-2026-08-17T082118.png
security:
- kind: authentication
  name: StockTwits Authentication
  slug: stocktwits-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: StockTwits Domain Security
  slug: stocktwits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage a StockTwits watchlist
  slug: stocktwits-manage-watchlist
  url: https://artifacts.apis.io/stocktwits/skills/stocktwits-manage-watchlist.md
- name: Post and engage on StockTwits
  slug: stocktwits-post-and-like
  url: https://artifacts.apis.io/stocktwits/skills/stocktwits-post-and-like.md
- name: Read symbol sentiment from StockTwits
  slug: stocktwits-read-symbol-sentiment
  url: https://artifacts.apis.io/stocktwits/skills/stocktwits-read-symbol-sentiment.md
slug: stocktwits
tags:
- Company
- Fintech
- Social
- Stocks
- Trading
- Investing
- Market Data
- Social Finance
- Watchlist
- Messaging
website: https://stocktwits.com
---
