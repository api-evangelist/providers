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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/betdex/security/betdex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betdex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betdex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.betdex.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.betdex.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MonacoProtocol
- group: build
  href: https://artifacts.apis.io/betdex/packages/betdex-packages.yml
  title: ''
  type: Packages
  url: packages/betdex-packages.yml
- group: build
  href: https://artifacts.apis.io/betdex/packages/betdex-packages.yml
  title: ''
  type: SDKs
  url: packages/betdex-packages.yml
- group: agent
  href: https://artifacts.apis.io/betdex/llms/betdex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betdex-llms.txt
created: '2026-07-17'
description: 'Betdex Labs is the team behind BetDEX, a decentralized sports betting exchange, and the Monaco Protocol — an open-source, permissionless liquidity and betting-exchange protocol built on the Solana blockchain. Rather than a traditional REST API, Betdex exposes an on-chain integration surface: Solana programs plus first-party TypeScript client libraries (@monaco-protocol/client and @monaco-protocol/admin-client on npm) that let developers create markets, place and match orders, and settle outcomes directly against the protocol. Developer resources are published at betdex.com/developers with source under the MonacoProtocol GitHub organization.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betdex.png
layout: provider
modified: '2026-07-18'
name: Betdex
nav: Providers
network: true
overview: 'Betdex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports Betting, Betting Exchange, Blockchain, and Solana.


  Betdex''s developer surface includes documentation and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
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
  previous_composite: 9.3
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
screenshot: https://apis.io/screenshots/betdex/betdex-2026-07-25T202800.png
security:
- kind: domain-security
  name: Betdex Domain Security
  slug: betdex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: betdex
tags:
- Company
- Sports Betting
- Betting Exchange
- Blockchain
- Solana
- Web3
- Decentralized Finance
- SDK
- Cryptocurrency
website: https://www.betdex.com
---
