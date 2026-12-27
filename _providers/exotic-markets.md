---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/exotic-markets/security/exotic-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exotic-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exotic.markets
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exotic.markets/exotic-markets-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exotic.markets/exotic-markets-v2/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exotic-markets
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/invite/exoticmarkets
- group: other
  title: ''
  type: X
  url: https://x.com/ExoticMarkets
- group: agent
  href: https://artifacts.apis.io/exotic-markets/llms/exotic-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exotic-markets-llms.txt
created: '2026-07-17'
description: 'Exotic Markets is a decentralized options and structured-products protocol on the Solana blockchain, describing itself as the #1 options protocol on Solana and backed by Multicoin Capital. The platform lets users earn yield or buy call/put options through flexible structured products, including baskets of tokens, accumulators, and capital-preservation strategies with customizable payoffs and maturities. Access is on-chain via a Solana wallet (Phantom, Solflare) and the $EXO token powers staking, points, and protocol utility. Exotic Markets is a smart-contract DeFi protocol rather than a REST/HTTP API provider: there is no public OpenAPI, gateway, or hosted developer API surface; developer materials are limited to GitBook documentation, a GitHub organization, and community channels.'
image: https://exotic.markets/favicon.ico
layout: provider
modified: '2026-07-19'
name: Exotic Markets
nav: Providers
network: true
overview: 'Exotic Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Solana, and Options.


  Exotic Markets'' developer surface includes documentation, getting-started guide, support, and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exotic-markets/exotic-markets-2026-07-25T213907.png
security:
- kind: domain-security
  name: Exotic Markets Domain Security
  slug: exotic-markets-domain-security
  summary_line: TLSv1.3
slug: exotic-markets
tags:
- Company
- Web3
- DeFi
- Solana
- Options
- Structured Products
- Derivatives
- Blockchain
- Cryptocurrency
website: https://exotic.markets
---
