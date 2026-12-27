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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API money managers use to run their FBYT vaults from code: vault state and quotes, spot swaps through Jupiter, conditional orders, DCA/grid/rebalancing strategy bots, Kamino lending, Phoenix perp'
  name: FBYT Bot API
  slug: fbyt-bot-api
- description: 'Official Model Context Protocol server over the FBYT Bot API for AI trading agents such as Claude, Codex and Cursor: read vault state, quote and execute swaps, manage orders and strategy bots, lend, t'
  name: FBYT MCP Server
  slug: fbyt-mcp-server
- description: HMAC-SHA256 signed JSON POST notifications for orders and trades, strategy bots, perps, lending, vault flows, execution wallet and API key events and platform halts, delivered at least once with retri
  name: FBYT Webhooks
  slug: fbyt-webhooks
artifact_total: 10
asyncapis:
- description: ''
  name: Fbyt Io Webhooks
  slug: fbyt-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/fbyt-io/rate-limits/fbyt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fbyt-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fbyt-io/asyncapi/fbyt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fbyt-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/fbyt-io/changelog/fbyt-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fbyt-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fbyt-io/conventions/fbyt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fbyt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fbyt-io/conventions/fbyt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fbyt-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fbyt-io/sandbox/fbyt-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fbyt-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fbyt-io/authentication/fbyt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fbyt-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/fbyt-io/lifecycle/fbyt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fbyt-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/fbyt-io/llms/fbyt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fbyt-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fbyt-io/mcp/fbyt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fbyt-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/fbyt-io/hosts/fbyt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fbyt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fbyt-io/integrations/fbyt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fbyt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fbyt-io/vendors/fbyt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fbyt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fbyt-io/packages/fbyt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fbyt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fbyt-io/packages/fbyt-io-packages.yml
  title: ''
  type: Packages
  url: packages/fbyt-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://fbyt.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fbyt.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fbyt.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://app.fbyt.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://app.fbyt.io/developers/quickstart
- group: company
  title: ''
  type: Blog
  url: https://fbyt.io/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://fbyt.io/roadmap
- group: auth
  title: ''
  type: Security
  url: https://fbyt.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fbyt.io/terms-and-conditions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fbyt.io/automated-trading-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fbyt.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.fbyt.io/
- group: other
  title: ''
  type: Leadership
  url: https://fbyt.io/team
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/fbyt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fbyt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fbyt.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fbyt-io/security/fbyt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fbyt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fbyt-io/security/fbyt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fbyt-io-domain-security.yml
created: '2026-12-25'
description: FBYT is a non-custodial, on-chain asset management platform on Solana, operated by Rockwell Technologies Ltd. Money managers run trading strategies inside public smart-contract vaults and investors deposit into a vault, receive shares and can follow every trade on-chain. Managers can run their vaults from code or an AI agent through the FBYT Bot API (REST, X-API-Key with read, trade, lend and perps scopes), an official MCP server offered both hosted and as an npm stdio package, and HMAC-signed webhooks, covering spot swaps through Jupiter, conditional orders, strategy bots, Kamino lending, Phoenix perpetuals and reporting. No API route can send vault funds to an outside address.
image: https://fbyt.io/_next/static/media/opengraph-image.0_05n-it_ia5f.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fbyt.io requiring an API key; 64 tools listed.
  name: FBYT MCP server
  slug: fbyt-mcp-server
modified: '2026-12-25'
name: FBYT
nav: Providers
network: true
overview: 'FBYT is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Bot API, and 2 more. Tagged areas include Company, Cryptocurrency, DeFi, Solana, and Asset Management.


  The FBYT catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  FBYT''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: FBYT Plans Pricing
  plan_count: 0
  slug: fbyt-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: FBYT Rate Limits
  slug: fbyt-io-rate-limits
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 20.6
      score: 34.7
      weight: 0.15
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 81.7
    operational_transparency: 64.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FBYT Authentication
  slug: fbyt-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: FBYT Domain Security
  slug: fbyt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FBYT Vulnerability Disclosure
  slug: fbyt-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: fbyt-io
tags:
- Company
- Cryptocurrency
- DeFi
- Solana
- Asset Management
- Trading
- Vault
- MCP
- Webhook
- Perpetual Futures
website: https://fbyt.io/
---
