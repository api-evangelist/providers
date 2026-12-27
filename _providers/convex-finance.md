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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Subgraph-based GraphQL API for querying Convex Finance on-chain data including pools, deposits, withdrawals, revenue, and user activity via The Graph protocol.
  name: Convex Finance GraphQL API
  slug: convex-finance-graphql-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://convexfinance.com
- group: auth
  href: https://artifacts.apis.io/convex-finance/security/convex-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convex-finance-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/@convexfinance
created: '2026-06-14'
description: Convex Finance is a DeFi protocol that boosts Curve Finance liquidity provider and CRV staker yields through its CVX token and pooled staking mechanism. It allows users to earn boosted CRV rewards and CVX without locking CRV directly.
graphqls:
- description: Convex Finance is a DeFi yield-boosting protocol built on top of Curve Finance. It allows liquidity providers and CRV stakers to earn boosted rewards via pooled CVX staking without individually lockin
  name: Convex Finance GraphQL API
  slug: convex-finance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convex-finance.png
layout: provider
modified: '2026-09-16'
name: Convex Finance
nav: Providers
network: true
overview: 'Convex Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Curve Finance, Yield Boosting, Liquidity Mining, and Ethereum.


  Convex Finance''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convex-finance/convex-finance-2026-07-25T210351.png
security:
- kind: domain-security
  name: Convex Finance Domain Security
  slug: convex-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: convex-finance
tags:
- DeFi
- Curve Finance
- Yield Boosting
- Liquidity Mining
- Ethereum
- GraphQL
- The Graph
website: https://convexfinance.com
---
