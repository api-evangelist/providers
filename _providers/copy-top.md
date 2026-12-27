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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 3
  name: copy.top Agentic Access
  operation_count: 79
  slug: copy-top-agentic-access
  summary_line: 79 operations · 21 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The account API from copy.top, for account.
  name: copy.top Account API
  slug: copy-top-account-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The agent API from copy.top, for agent.
  name: copy.top Agent API
  slug: copy-top-agent-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The coins API from copy.top, for coins.
  name: copy.top Coins API
  slug: copy-top-coins-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The feed API from copy.top, for feed.
  name: copy.top Feed API
  slug: copy-top-feed-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The hyperliquid API from copy.top, for hyperliquid.
  name: copy.top Hyperliquid API
  slug: copy-top-hyperliquid-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The signals API from copy.top, for signals.
  name: copy.top Signals API
  slug: copy-top-signals-api
- baseURL: https://copy.top/v1
  baseurl_source: declared
  description: The traders API from copy.top, for traders.
  name: copy.top Traders API
  slug: copy-top-traders-api
artifact_total: 19
asyncapis:
- description: ''
  name: Copy Top Webhooks
  slug: copy-top-webhooks
common:
- group: build
  href: https://artifacts.apis.io/copy-top/integrations/copy-top-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/copy-top-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/copy-top/agentic-access/copy-top-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/copy-top-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/copy-top/rate-limits/copy-top-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/copy-top-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/copy-top/plans/copy-top-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copy-top-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/copy-top/rules/copy-top-rules.yml
  title: ''
  type: Spectral
  url: rules/copy-top-rules.yml
- group: design
  href: https://artifacts.apis.io/copy-top/vocabulary/copy-top-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/copy-top-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/copy-top/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/copy-top/asyncapi/copy-top-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/copy-top-webhooks.yml
- group: build
  href: https://artifacts.apis.io/copy-top/cli/copy-top-cli.yml
  title: ''
  type: CLI
  url: cli/copy-top-cli.yml
- group: operate
  href: https://artifacts.apis.io/copy-top/changelog/copy-top-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/copy-top-changelog.yml
- group: design
  href: https://artifacts.apis.io/copy-top/conventions/copy-top-conventions.yml
  title: ''
  type: Conventions
  url: conventions/copy-top-conventions.yml
- group: start
  href: https://artifacts.apis.io/copy-top/sandbox/copy-top-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/copy-top-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/copy-top/authentication/copy-top-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copy-top-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://copy.top/v1/status
- group: design
  href: https://artifacts.apis.io/copy-top/lifecycle/copy-top-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/copy-top-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/copy-top/errors/copy-top-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/copy-top-error-codes.yml
- group: design
  href: https://artifacts.apis.io/copy-top/errors/copy-top-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/copy-top-problem-types.yml
- group: design
  href: https://artifacts.apis.io/copy-top/conformance/copy-top-conformance.yml
  title: ''
  type: Conformance
  url: conformance/copy-top-conformance.yml
- group: other
  href: https://artifacts.apis.io/copy-top/overlays/copy-top-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/copy-top-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/copy-top/llms/copy-top-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copy-top-llms.txt
- group: build
  href: https://artifacts.apis.io/copy-top/mcp/copy-top-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/copy-top-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/copy-top/mcp/copy-top-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/copy-top-mcp.yml
- group: agent
  href: https://artifacts.apis.io/copy-top/well-known/copy-top-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copy-top-well-known.yml
- group: other
  href: https://artifacts.apis.io/copy-top/hosts/copy-top-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/copy-top-hosts.yml
- group: other
  href: https://artifacts.apis.io/copy-top/vendors/copy-top-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/copy-top-vendors.yml
- group: build
  href: https://artifacts.apis.io/copy-top/packages/copy-top-packages.yml
  title: ''
  type: SDKs
  url: packages/copy-top-packages.yml
- group: build
  href: https://artifacts.apis.io/copy-top/packages/copy-top-packages.yml
  title: ''
  type: Packages
  url: packages/copy-top-packages.yml
- group: auth
  href: https://artifacts.apis.io/copy-top/security/copy-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copy-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://copy.top
- group: start
  title: ''
  type: DeveloperPortal
  url: https://copy.top/developers
- group: docs
  title: ''
  type: Documentation
  url: https://copy.top/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://copy.top/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://copy.top/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://copy.top/pricing
- group: operate
  title: ''
  type: Support
  url: https://copy.top/help
- group: company
  title: ''
  type: Blog
  url: https://copy.top/blog
- group: company
  title: ''
  type: Newsroom
  url: https://copy.top/press
- group: company
  title: ''
  type: About
  url: https://copy.top/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://copy.top/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/copydottop
- group: other
  title: ''
  type: X
  url: https://x.com/copytop_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@trycopytop
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@trycopytop
- group: commercial
  title: ''
  type: TermsOfService
  url: https://copy.top/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://copy.top/privacy
created: '2026-12-24'
description: 'copy.top is an independent, non-custodial, multichain copy trading web app (not affiliated with fomo or pump.fun). It ranks named traders from the fomo app and from pumpfun on a public leaderboard by realized pnl, shows each trader''s track record, and copies their buys and sells from the user''s own wallet, on Solana, Base, BNB Chain, Ethereum, Robinhood Chain and Arc. Its public developer surface is read-only data: a REST API under https://copy.top/v1 described by an OpenAPI document, and a remote MCP server at https://copy.top/mcp, exposing trader leaderboards, wallet profiles, live trades, hot coins, alerts and Hyperliquid perp trader and market data; basic use needs no key, and a free API key raises limits and adds alert webhooks. Crypto trading is risky and users can lose money.'
image: https://copy.top/landing/brand/copytop-app.png
layout: provider
mcp_servers:
- description: Remote MCP server at copy.top; 46 tools listed.
  name: copy.top MCP server
  slug: copy-top
modified: '2026-12-24'
name: copy.top
nav: Providers
network: true
overview: 'copy.top publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Agent API, Coins API, and 4 more. Tagged areas include Company, Cryptocurrency, Copy Trading, Trading Data, and Solana.


  The copy.top catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  copy.top''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: copy.top Plans Pricing
  plan_count: 5
  slug: copy-top-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 10
  name: copy.top Rate Limits
  slug: copy-top-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: copy.top API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: copy-top-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.63
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 73.8
    discoverability: 76.7
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: copy.top Authentication
  slug: copy-top-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: copy.top Domain Security
  slug: copy-top-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: copytop-signals
  slug: copy-top-copytop-signals
  url: https://artifacts.apis.io/copy-top/skills/copy-top-copytop-signals.md
- name: hyperliquid-trader-research
  slug: copy-top-hyperliquid-trader-research
  url: https://artifacts.apis.io/copy-top/skills/copy-top-hyperliquid-trader-research.md
- name: smart-money-signals
  slug: copy-top-smart-money-signals
  url: https://artifacts.apis.io/copy-top/skills/copy-top-smart-money-signals.md
- name: vet-a-trader
  slug: copy-top-vet-a-trader
  url: https://artifacts.apis.io/copy-top/skills/copy-top-vet-a-trader.md
slug: copy-top
tags:
- Company
- Cryptocurrency
- Copy Trading
- Trading Data
- Solana
- Hyperliquid
- Leaderboards
- MCP
- Blockchain
website: https://copy.top
---
