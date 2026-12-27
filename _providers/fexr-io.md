---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote MCP server ("Read & plan") exposing Fexr market data, signals, token unlocks, smart-money flow, AI research and signed-in account tools as typed tools with per-call prices embedded; free tools '
  name: Fexr Intelligence MCP Server
  slug: fexr-intelligence-mcp
- description: Remote MCP server that lets an AI assistant start and stop strategies, close positions it opened, set stops, place its own orders when allowed and pause trading, all inside a user-set mandate; require
  name: Fexr Trading MCP Server
  slug: fexr-trading-mcp
- description: REST API for the Fexr account, orders, limits and market intelligence catalog, with signed webhooks for trading events; basic endpoints take an API key as a bearer token, wallet and execution calls re
  name: Fexr API
  slug: fexr-api
artifact_total: 11
asyncapis:
- description: ''
  name: Fexr Io Webhooks
  slug: fexr-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/fexr-io/rate-limits/fexr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fexr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fexr-io/plans/fexr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fexr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fexr-io/asyncapi/fexr-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fexr-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fexr-io/conventions/fexr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fexr-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fexr-io/sandbox/fexr-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fexr-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/security/fexr-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fexr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/authentication/fexr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fexr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/scopes/fexr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fexr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/fexr-io/conformance/fexr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fexr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fexr-io/llms/fexr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fexr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/fexr-io/a2a/fexr-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fexr-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/fexr-io/mcp/fexr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fexr-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/well-known/fexr-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fexr-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fexr-io/well-known/fexr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fexr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fexr-io/hosts/fexr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fexr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fexr-io/integrations/fexr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fexr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fexr-io/vendors/fexr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fexr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/security/fexr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fexr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fexr-io/security/fexr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fexr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fexr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fexr.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.fexr.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fexr.io/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.fexr.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.fexr.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fexr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fexr.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://fexr.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://fexr.io/questions
- group: company
  title: ''
  type: Blog
  url: https://fexr.io/insights-and-announcements
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getfexr
- group: company
  title: ''
  type: Twitter
  url: https://x.com/getfexr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getfexr/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fexr.io/privacy-policy
created: '2026-12-24'
description: Fexr is a self-custody crypto wallet with an AI trading agent built in. Users trade perpetuals and spot on Hyperliquid from their own account, swap and bridge via LI.FI, and run strategies inside spending caps and pre-trade checks. For developers and agents Fexr publishes remote MCP servers for market intelligence and mandate-bound trading, a REST API with signed webhooks and DPoP-bound authentication, a JavaScript/TypeScript SDK, and Market Signals products callable per request via x402 micropayments in USDC on Base.
image: https://fexr.io/assets/img/og/page/home.png?v=b871ff1c
layout: provider
mcp_servers:
- description: Remote MCP server at api.fexr.io requiring OAuth; 46 tools listed.
  name: Fexr MCP servers
  slug: fexr-intelligence
modified: '2026-12-24'
name: Fexr
nav: Providers
network: true
overview: 'Fexr is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Trading, Wallets, and AI Agents.


  The Fexr catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Fexr''s developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, support, and 27 more developer resources.'
plans:
- name: Fexr Plans Pricing
  plan_count: 3
  slug: fexr-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Fexr Rate Limits
  slug: fexr-io-rate-limits
scopes:
- name: Fexr Scopes
  scope_count: 3
  slug: fexr-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 19.5
      score: 40.2
      weight: 0.15
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 90.0
    operational_transparency: 50.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fexr Authentication
  slug: fexr-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Fexr Domain Security
  slug: fexr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fexr Vulnerability Disclosure
  slug: fexr-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fexr-io
tags:
- Company
- Cryptocurrency
- Trading
- Wallets
- AI Agents
- MCP
- Market Data
- x402
- Webhook
- DeFi
website: https://fexr.io/
---
