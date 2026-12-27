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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Keyed REST feed of scored English-language crypto headlines, newest first, each with its score (-1 to 1) and type (proactive or reactive). One endpoint, GET https://katelabs.io/api/v1/news (asset, lim
  name: katelabs News API
  slug: news-api
- description: The real-time news scores and news index over plain HTTP, paid per call with x402 (USDC on Base, no account) - GET https://katelabs.io/api/x402/news ($0.05, asset, limit, before) and GET https://katel
  name: katelabs x402 Pay-Per-Request API
  slug: x402-api
- description: The free katelabs News Sentiment Index (0-100, 50 neutral) as JSON, no key, 6 hours behind real time.
  name: katelabs Free Market Index
  slug: public-index
- description: Remote MCP server (Streamable HTTP, no account) listed as io.katelabs/crypto-news, with free tools describe_data, sample_news and sample_index (6 hours behind) and paid real-time tools latest_news_sco
  name: katelabs MCP Server
  slug: mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/katelabs-io/rate-limits/katelabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/katelabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/katelabs-io/plans/katelabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katelabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/katelabs-io/conventions/katelabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/katelabs-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/katelabs-io/authentication/katelabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/katelabs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/katelabs-io/lifecycle/katelabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/katelabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/katelabs-io/errors/katelabs-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/katelabs-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/katelabs-io/conformance/katelabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/katelabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/katelabs-io/llms/katelabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katelabs-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/katelabs-io/mcp/katelabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/katelabs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/katelabs-io/hosts/katelabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/katelabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/katelabs-io/integrations/katelabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/katelabs-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/katelabs-io/vendors/katelabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/katelabs-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/katelabs-io/security/katelabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katelabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://katelabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://katelabs.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://katelabs.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://katelabs.io/research/news-for-trading-agents
- group: company
  title: ''
  type: Blog
  url: https://katelabs.io/research
- group: company
  title: ''
  type: About
  url: https://katelabs.io/about
- group: company
  title: ''
  type: Newsroom
  url: https://katelabs.io/news
- group: agent
  title: ''
  type: LLMsTxt
  url: https://katelabs.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/l3xxxy
- group: other
  title: ''
  type: Dataset
  url: https://huggingface.co/datasets/katelabs/crypto-news-scored
- group: commercial
  title: ''
  type: TermsOfService
  url: https://katelabs.io/policies/katelabs-data-licence.en.pdf
- group: auth
  title: ''
  type: Security
  url: https://katelabs.io/policies/katelabs-information-security.en.pdf
- group: operate
  title: ''
  type: Support
  url: mailto:s@katelabs.io
created: '2026-12-25'
description: katelabs is a one-person research project by software engineer Aleksandr Senkevich that publishes point-in-time LLM sentiment data for crypto news. English-language crypto headlines are scored from -1 to 1 for their expected effect on an asset's price and typed as proactive or reactive within minutes of publication, and the scores are never revised, so backtests carry no look-ahead. From those scores it builds a 0-100 news index for the whole market and per asset. Access is offered as a free delayed index on the site, a keyed REST API (/api/v1/news), pay-per-call x402 endpoints settled in USDC on Base, a remote MCP server for AI agents, an open sample on Hugging Face and full-history data licences.
image: https://katelabs.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 'Remote MCP server (Streamable HTTP, no account) for katelabs point-in-time crypto news sentiment scores and the 0-100 news index. Free tools are 6 hours behind real time; real-time tools are paid per '
  name: katelabs MCP Server
  slug: katelabs-mcp-server
modified: '2026-12-25'
name: katelabs
nav: Providers
network: true
overview: 'katelabs is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, News, Sentiment Analysis, and Market Data.


  katelabs'' developer surface includes authentication, documentation, pricing, getting-started guide, engineering blog, support, and 20 more developer resources.'
plans:
- name: katelabs Plans Pricing
  plan_count: 7
  slug: katelabs-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: katelabs Rate Limits
  slug: katelabs-io-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 20.6
      score: 25.8
      weight: 0.15
    base: 32.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 81.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: katelabs Authentication
  slug: katelabs-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: katelabs Domain Security
  slug: katelabs-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: katelabs-io
tags:
- Company
- Cryptocurrency
- News
- Sentiment Analysis
- Market Data
- Financial Data
- MCP
- x402
- AI Agents
website: https://katelabs.io/
---
