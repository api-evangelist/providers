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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatic trading on Public — manage brokerage accounts, pull portfolio and transaction history, retrieve market data (quotes, bars, option chains, greeks), and place, replace, and can
  name: Public Trading API
  slug: public-trading-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/public/security/public-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/public-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://public.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://public.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://public.com/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://public.com/api/docs/quickstart
- group: operate
  href: https://artifacts.apis.io/public/changelog/public-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/public-changelog.yml
- group: start
  title: ''
  type: SignUp
  url: https://public.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://public.com/disclosures/fee-schedule
- group: commercial
  title: ''
  type: TermsOfService
  url: https://public.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://public.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.public.com
- group: company
  title: ''
  type: Blog
  url: https://public.com/learn
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PublicDotCom
- group: build
  href: https://artifacts.apis.io/public/packages/public-packages.yml
  title: ''
  type: Packages
  url: packages/public-packages.yml
- group: build
  href: https://artifacts.apis.io/public/packages/public-packages.yml
  title: ''
  type: SDKs
  url: packages/public-packages.yml
- group: build
  href: https://artifacts.apis.io/public/cli/public-cli.yml
  title: ''
  type: CLI
  url: cli/public-cli.yml
- group: agent
  href: https://artifacts.apis.io/public/mcp/public-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/public-mcp.yml
- group: agent
  href: https://artifacts.apis.io/public/well-known/public-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/public-well-known.yml
- group: agent
  href: https://artifacts.apis.io/public/llms/public-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/public-llms.txt
- group: auth
  href: https://artifacts.apis.io/public/authentication/public-authentication.yml
  title: ''
  type: Authentication
  url: authentication/public-authentication.yml
- group: auth
  href: https://artifacts.apis.io/public/scopes/public-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/public-scopes.yml
- group: design
  href: https://artifacts.apis.io/public/conventions/public-conventions.yml
  title: ''
  type: Conventions
  url: conventions/public-conventions.yml
- group: design
  href: https://artifacts.apis.io/public/conformance/public-conformance.yml
  title: ''
  type: Conformance
  url: conformance/public-conformance.yml
- group: design
  href: https://artifacts.apis.io/public/lifecycle/public-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/public-lifecycle.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/PublicDotCom/postman-collection
- group: commercial
  href: https://artifacts.apis.io/public/terms/public-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/public-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/public/privacy/public-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/public-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/public/eligibility/public-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/public-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/public/ai-preferences/public-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/public-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/public/data-license/public-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/public-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/publicdotcom/claw-skill-public-dot-com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/publicdotcom/publicdotcom-perplexity-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/publicdotcom/publicdotcom-agent-skill
created: '2026-07-17'
description: Public (Public Holdings, Inc.) is a multi-asset investing platform where people can trade stocks, ETFs, options, index options, crypto, bonds, and treasuries, and hold IRAs, direct indexing, high-yield cash, and margin in one account. Public positions itself as an "agentic brokerage" and ships a public Trading API (api.public.com) that lets developers programmatically manage accounts, pull market data, and place equity, crypto, and options orders with commission-free execution and options rebates. It also operates a hosted, OAuth-secured MCP server (mcp.public.com) so AI assistants like Claude and ChatGPT can query portfolios and trade on a user's behalf, alongside an official Python SDK, command-line interface, and Postman collection. Backed by Accel.
image: https://public.com/favicon.ico
layout: provider
mcp_servers:
- description: Public's hosted, remote MCP server — described by Public as part of "the world's first agentic brokerage." Lets AI assistants query portfolios and place trades on a connected Public account across sto
  name: Public MCP Server
  slug: public
modified: '2026-07-20'
name: Public
nav: Providers
network: true
overview: 'Public is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Investing, Brokerage, and Trading.


  Public''s developer surface includes documentation, getting-started guide, changelog, signup flow, pricing, support, engineering blog, and 26 more developer resources.'
random_paper: 39
scopes:
- name: Public Scopes
  scope_count: 4
  slug: public-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.0
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 39.6
  provenance:
    conformance: first-party
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/public/public-2026-09-02T152315.png
security:
- kind: authentication
  name: Public Authentication
  slug: public-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Public Domain Security
  slug: public-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: public
tags:
- Company
- Consumer
- Investing
- Brokerage
- Trading
- Fintech
- Stocks
- Options
- Cryptocurrency
- Market Data
- AI Agents
- MCP
- Financial Services
website: https://public.com
---
