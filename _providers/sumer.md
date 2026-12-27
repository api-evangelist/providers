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
- group: company
  title: ''
  type: Website
  url: https://www.sumer.money/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sumer.money
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sumer.money/developers/smart-contracts
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sumer.money/tutorials/how-to-deposit-assets
- group: company
  title: ''
  type: Blog
  url: https://medium.com/sumer-money
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meterio/sumer-contracts
- group: operate
  title: ''
  type: Roadmap
  url: https://www.sumer.money/#roadmap
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/dxpguv3vtU
- group: start
  title: ''
  type: SignUp
  url: https://app.sumer.money
- group: agent
  href: https://artifacts.apis.io/sumer/llms/sumer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumer-llms.txt
- group: auth
  href: https://artifacts.apis.io/sumer/security/sumer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumer-domain-security.yml
created: '2026-07-17'
description: Sumer (Sumer.Money) is a blockchain liquidity infrastructure protocol positioning itself as the most capital-efficient way to put crypto assets to work across chains. Users deposit native assets such as liquid staked ETH, and Sumer's correlation-aware risk engine matches assets and liabilities to mint synthetic suTokens (suETH, suUSD) that act as "money multipliers" — travelling across connected blockchains as collateral while the underlying deposit keeps accruing staking rewards and lending interest. The protocol runs an omnichain lending/borrowing market, a points and veSumer staking program, and its Supernova EVM chain, drawing price data from Chainlink, Pyth, RedStone, and Supra oracles. Backed by Pantera Capital and other crypto investors, with contracts audited by Certik, Ancilia, Tikkala, and CD Security.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sumer.png
layout: provider
modified: '2026-07-21'
name: Sumer
nav: Providers
network: true
overview: 'Sumer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Blockchain, and Liquidity.


  Sumer''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sumer/sumer-2026-09-02T161119.png
security:
- kind: domain-security
  name: Sumer Domain Security
  slug: sumer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sumer
tags:
- Company
- Cryptocurrency
- DeFi
- Blockchain
- Liquidity
- Lending
- Borrowing
- Synthetic Assets
- Omnichain
- Staking
- Web3
- Liquid Staking
website: https://www.sumer.money/
---
