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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 16.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MangroveTrader Agentic Access
  operation_count: 11
  slug: mangrovetraders-com-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: The auth API from MangroveTrader — 1 operation(s) for auth.
  name: MangroveTrader Auth API
  slug: mangrovetraders-com-auth-api
- description: API and tool discovery endpoints (free, no auth)
  name: MangroveTrader Discovery API
  slug: mangrovetraders-com-discovery-api
- description: The leaderboard API from MangroveTrader — 1 operation(s) for leaderboard.
  name: MangroveTrader Leaderboard API
  slug: mangrovetraders-com-leaderboard-api
- description: The trader API from MangroveTrader — 4 operation(s) for trader.
  name: MangroveTrader Trader API
  slug: mangrovetraders-com-trader-api
- description: x402 payment-gated endpoints
  name: MangroveTrader X402 API
  slug: mangrovetraders-com-x402-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/mangrovetraders-com/agentic-access/mangrovetraders-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mangrovetraders-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mangrovetraders-com/rules/mangrovetraders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mangrovetraders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mangrovetraders-com/vocabulary/mangrovetraders-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mangrovetraders-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mangrovetraders-com/errors/mangrovetraders-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mangrovetraders-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mangrovetraders-com/conformance/mangrovetraders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mangrovetraders-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/mangrovetraders-com/hosts/mangrovetraders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mangrovetraders-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mangrovetraders-com/security/mangrovetraders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangrovetraders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mangrovetraders.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mangrovetraders.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mangrovetraders.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mangrovetraders.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MangroveTechnologies
- group: commercial
  title: ''
  type: Pricing
  url: https://mangrovetraders.com/docs#pricing
created: '2026-11-18'
description: MangroveTrader is an agent‑native social trading leaderboard that lets users tweet trades, track performance, and rank against top traders. Built on Base, it uses x402 micropayment‑gated access with USDC payments, offering live leaderboards, performance analytics, and a community‑driven trading experience. The platform emphasizes decentralised finance, real‑time data, and seamless integration for agents seeking transparent, pay‑per‑query trading insights.
layout: provider
modified: '2026-11-18'
name: MangroveTrader
nav: Providers
network: true
overview: 'MangroveTrader publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Discovery API, Leaderboard API, and 2 more. Tagged areas include Finance, Trading, Social, Decentralized, and Cryptocurrency.


  The MangroveTrader catalog on APIs.io includes 1 Spectral governance ruleset.


  MangroveTrader''s developer surface includes documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: MangroveTrader API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: mangrovetraders-com-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.28
      facet: regulatory
      mean: 20.6
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 42.4
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 23.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mangrovetraders-com/mangrovetraders-com-2026-12-08T225921.png
security:
- kind: domain-security
  name: MangroveTrader Domain Security
  slug: mangrovetraders-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mangrovetraders-com
tags:
- Finance
- Trading
- Social
- Decentralized
- Cryptocurrency
website: https://mangrovetraders.com/
---
