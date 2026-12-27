---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  - '{''url'': ''https://tryliquid.xyz'', ''status'': 307, ''note'': ''declared website redirects to https://www.liquid.trade/ — a different registrable domain (tryliquid.xyz -> liquid.trade), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Co-Invest is Liquid delivered as a remote Model Context Protocol (MCP) server. Once connected, an MCP client can research markets (live prices, funding rates, open interest, whale positioning, liquida
  name: Liquid Co-Invest MCP
  slug: co-invest-mcp
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/liquid/security/liquid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryliquid.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.liquid.trade/coinvest
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liquid.trade
- group: docs
  title: ''
  type: APIReference
  url: https://www.liquid.trade/coinvest-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryliquid.xyz/about-liquid/quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://www.liquid.trade/support
- group: company
  title: ''
  type: Blog
  url: https://www.liquid.trade/learn
- group: start
  title: ''
  type: SignUp
  url: https://app.liquid.trade/?login=true
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.tryliquid.xyz/trading/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liquid.trade/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liquid.trade/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.liquid.trade/changelog
- group: operate
  href: https://artifacts.apis.io/liquid/changelog/liquid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liquid-changelog.yml
- group: auth
  title: ''
  type: SecurityAudit
  url: https://www.liquid.trade/audits
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/liquidtrading
- group: other
  title: ''
  type: Telegram
  url: https://t.me/liquid_perps
- group: company
  title: ''
  type: Twitter
  url: https://x.com/liquidtrading
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/107723236
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Liquid-Perps
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/liquid
- group: other
  title: ''
  type: BrandKit
  url: https://www.liquid.trade/brand
- group: agent
  href: https://artifacts.apis.io/liquid/mcp/liquid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liquid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/liquid/well-known/liquid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/liquid/llms/liquid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquid-llms.txt
- group: auth
  href: https://artifacts.apis.io/liquid/scopes/liquid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liquid-scopes.yml
- group: auth
  href: https://artifacts.apis.io/liquid/authentication/liquid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liquid-authentication.yml
- group: design
  href: https://artifacts.apis.io/liquid/conventions/liquid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liquid-conventions.yml
- group: design
  href: https://artifacts.apis.io/liquid/conformance/liquid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liquid-conformance.yml
- group: design
  href: https://artifacts.apis.io/liquid/lifecycle/liquid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liquid-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/liquid/sandbox/liquid-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liquid-sandbox.yml
- group: build
  href: https://artifacts.apis.io/liquid/packages/liquid-packages.yml
  title: ''
  type: Packages
  url: packages/liquid-packages.yml
- group: agent
  href: https://artifacts.apis.io/liquid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/liquid/terms/liquid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liquid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liquid/privacy/liquid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liquid/eligibility/liquid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liquid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liquid/ai-preferences/liquid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liquid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/liquid/data-license/liquid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liquid-data-license.yml
created: '2026-07-17'
description: Liquid (liquid.trade, formerly tryliquid.xyz) is a perpetual-futures trading platform and perp-DEX aggregator that lets retail traders go long or short on 500+ markets — crypto perps, US and international equities, commodities, FX, indices, pre-IPO names such as OpenAI, Anthropic and SpaceX, and event/prediction contracts — 24/7 with up to 50x multipliers, routing orders through venues including Hyperliquid while keeping funds in the user's own non-custodial wallet. Its programmable surface is Co-Invest, a published remote Model Context Protocol (MCP) server at coinvest.liquid.trade that puts market research, portfolio state and confirmed trade execution inside Claude, ChatGPT, Cursor and any MCP-compatible client, secured with OAuth 2.1 (PKCE + dynamic client registration) and two scopes, read and trade. Liquid raised an $18M Series Seed led by Neo and Left Lane Capital in April 2026, following a $7.6M seed led by Paradigm.
image: https://www.liquid.trade/images/liquid-icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at coinvest.liquid.trade over HTTP.
  name: Liquid Co-Invest
  slug: liquid-co-invest
modified: '2026-07-19'
name: Liquid
nav: Providers
network: true
overview: 'Liquid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Defi, Trading, Perpetual Futures, and Prediction Markets.


  Liquid''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 31 more developer resources.'
random_paper: 8
scopes:
- name: Liquid Scopes
  scope_count: 2
  slug: liquid-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 20.6
      score: 34.9
      weight: 0.15
    base: 34.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 36.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquid/liquid-2026-07-25T225311.png
security:
- kind: authentication
  name: Liquid Authentication
  slug: liquid-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Liquid Domain Security
  slug: liquid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Connect the Liquid Co-Invest MCP server
  slug: liquid-connect-co-invest
  url: https://artifacts.apis.io/liquid/skills/liquid-connect-co-invest.md
- name: Dry-run the Liquid workflow in paper mode
  slug: liquid-paper-trade-dry-run
  url: https://artifacts.apis.io/liquid/skills/liquid-paper-trade-dry-run.md
- name: Propose and place a confirmed trade on Liquid
  slug: liquid-place-a-confirmed-trade
  url: https://artifacts.apis.io/liquid/skills/liquid-place-a-confirmed-trade.md
- name: Research a Liquid market before trading it
  slug: liquid-research-a-market
  url: https://artifacts.apis.io/liquid/skills/liquid-research-a-market.md
slug: liquid
tags:
- Company
- Crypto Defi
- Trading
- Perpetual Futures
- Prediction Markets
- Fintech
- MCP
- Agentic Commerce
- OAuth
- Authentication
website: https://tryliquid.xyz
---
