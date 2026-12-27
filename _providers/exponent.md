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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Exponent API gives applications access to Exponent market prices and rates, wallet positions, and historical data (yield markets, vaults, order books, CLMM markets, tranching markets, managed stra
  name: Exponent API
  slug: exponent-api
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/exponent/integrations/exponent-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exponent-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/exponent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exponent/conventions/exponent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exponent-conventions.yml
- group: design
  href: https://artifacts.apis.io/exponent/errors/exponent-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/exponent-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/exponent/llms/exponent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exponent-llms.txt
- group: other
  href: https://artifacts.apis.io/exponent/a2a/exponent-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exponent-a2a.yml
- group: agent
  href: https://artifacts.apis.io/exponent/mcp/exponent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exponent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exponent/well-known/exponent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exponent-well-known.yml
- group: other
  href: https://artifacts.apis.io/exponent/hosts/exponent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exponent-hosts.yml
- group: other
  href: https://artifacts.apis.io/exponent/vendors/exponent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exponent-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exponent/security/exponent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exponent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exponent.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exponent.finance
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exponent.finance/user-documentation/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.exponent.finance/developers/exponent-developer-docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exponent.finance/api-documentation/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.exponent.finance/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exponent-finance
- group: start
  title: ''
  type: Login
  url: https://app.exponent.finance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.exponent.finance/user-documentation/terms
- group: auth
  title: ''
  type: Security
  url: https://app.exponent.finance/security
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ExponentFinance
created: '2026-12-16'
description: Exponent (Exponent Finance) is an onchain yield exchange built on Solana that connects yield asset issuers with onchain participants. Users can trade interest rates, strip and swap principal and yield tokens, hedge yield risk, provide liquidity through a rate CLMM and order book, take senior or junior risk-tranching positions, and access automated strategy vaults. Developers build on Exponent through its open, audited Solana programs, TypeScript SDKs, and an HTTP API for market data, wallet balances, and position history. Backed by Multicoin Capital.
image: https://framerusercontent.com/images/66R1XjVUm22jlxZj5OtCt1nHMp8.png
layout: provider
mcp_servers:
- description: 'Exponent Docs MCP server: a Mintlify-hosted documentation MCP server advertised in the provider''s /.well-known/mcp.json. It searches and reads the Exponent documentation; it does NOT call the Exponent'
  name: Exponent Docs
  slug: exponent-docs
modified: '2026-12-16'
name: Exponent
nav: Providers
network: true
overview: 'Exponent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Solana, Yield Trading, and Interest Rates.


  Exponent''s developer surface includes documentation, getting-started guide, API reference, engineering blog, and 18 more developer resources.'
plans:
- name: Exponent Plans Pricing
  plan_count: 0
  slug: exponent-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Exponent Rate Limits
  slug: exponent-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 22.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.7
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.4
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Exponent Authentication
  slug: exponent-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Exponent Domain Security
  slug: exponent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: exponent-sdk
  slug: exponent-sdk
  url: https://artifacts.apis.io/exponent/skills/exponent-sdk.md
slug: exponent
tags:
- Company
- DeFi
- Solana
- Yield Trading
- Interest Rates
- Blockchain
- Cryptocurrency
- Market Data
website: https://www.exponent.finance
---
