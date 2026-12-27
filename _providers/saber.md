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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://app.saber.so/blog/
- group: company
  title: ''
  type: Website
  url: https://saber.so
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.saber.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saber.so
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saber-hq
- group: build
  href: https://artifacts.apis.io/saber/packages/saber-packages.yml
  title: ''
  type: Packages
  url: packages/saber-packages.yml
- group: build
  href: https://artifacts.apis.io/saber/packages/saber-packages.yml
  title: ''
  type: SDKs
  url: packages/saber-packages.yml
- group: agent
  href: https://artifacts.apis.io/saber/llms/saber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saber-llms.txt
- group: auth
  href: https://artifacts.apis.io/saber/security/saber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saber-domain-security.yml
created: '2026-07-17'
description: Saber is a decentralized automated market maker (AMM) on the Solana blockchain, optimized for trading and providing liquidity between mean-reverting assets such as stablecoins and wrapped or pegged tokens. Its StableSwap program delivers low-slippage swaps and capital-efficient liquidity pools. Saber does not expose a REST/HTTP API; developers integrate through its on-chain StableSwap program using first-party TypeScript SDKs (the @saberhq/* packages on npm) and Rust crates (crates.io) that construct and submit Solana transactions. The project also maintains open-source Solana tooling, an asset/pool registry, and on-chain governance. Saber was surfaced as a portfolio company of Multicoin Capital.
image: https://app.saber.so/favicon.ico
layout: provider
modified: '2026-10-06'
name: Saber
nav: Providers
network: true
overview: 'Saber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Solana, Decentralized Finance, and Stablecoins.


  Saber''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saber/saber-2026-09-02T154234.png
security:
- kind: domain-security
  name: Saber Domain Security
  slug: saber-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: saber
tags:
- Company
- Web3
- Solana
- Decentralized Finance
- Stablecoins
- Automated Market Maker
- Blockchain
- SDK
- Cryptocurrency
website: https://saber.so
---
