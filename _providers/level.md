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
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Level-Money/contracts/issues
- group: company
  title: ''
  type: Website
  url: https://www.level.money/
- group: docs
  title: ''
  type: Documentation
  url: https://level-money.gitbook.io/level-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://level-money.gitbook.io/level-documentation/user-guides/how-to-get-lvlusd
- group: other
  title: ''
  type: Application
  url: https://app.level.money/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/levelusd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Level-Money
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Level-Money/contracts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://level-money.gitbook.io/level-documentation/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://level-money.gitbook.io/level-documentation/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://level-money.gitbook.io/level-documentation/technical-documentation/security
- group: auth
  href: https://artifacts.apis.io/level/security/level-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/level-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/level/security/level-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/level-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/level/llms/level-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/level-llms.txt
- group: agent
  href: https://artifacts.apis.io/level/well-known/level-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/level-well-known.yml
- group: design
  href: https://artifacts.apis.io/level/lifecycle/level-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/level-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/level/lifecycle/level-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/level-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/level/conformance/level-conformance.yml
  title: ''
  type: Conformance
  url: conformance/level-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/level/terms/level-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/level-terms-of-service.yml
created: '2026-07-17'
description: 'Level is a stablecoin protocol that issued lvlUSD, a stablecoin fully backed by USDC and USDT which were deployed into blue-chip lending protocols (Aave and the Morpho Steakhouse USDC vault) to generate yield. Lending yield was passed back to holders through an ERC-4626 staking mechanism: lvlUSD could be staked for slvlUSD, a yield-accruing token that appreciates as the protocol distributes yield into the staking contract. Both tokens were transferable and integrated across DeFi venues including Morpho, Pendle, Spectra and Curve, with LayerZero OFT adapters bridging them to Base. Level exposes no public HTTP API — its programmable surface is a set of audited Ethereum mainnet smart contracts (lvlUSD, slvlUSD, LevelMinting, LevelStakingPool, LevelUsdPointsFarm, LevelReserveLens) documented in GitBook and published on GitHub. In September 2025 the team announced it was joining the Sky (fka MakerDAO) ecosystem as part of Grove and that the Level protocol is being sunset: mints
  paused, redemptions made public and fixed 1:1, cooldowns cut to two seconds, final yield distribution on 2025-10-02, and the front end retired on 2025-12-15 with contract-level redemption remaining available indefinitely.'
image: https://www.level.money/favicon.ico
layout: provider
modified: '2026-07-19'
name: Level
nav: Providers
network: true
overview: 'Level is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stablecoins, DeFi, Cryptocurrency, and Financial Services.


  Level''s developer surface includes documentation, getting-started guide, support, and 16 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/level/level-2026-07-25T224942.png
security:
- kind: domain-security
  name: Level Domain Security
  slug: level-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Level Vulnerability Disclosure
  slug: level-vulnerability-disclosure
  summary_line: disclosure policy published
slug: level
tags:
- Company
- Stablecoins
- DeFi
- Cryptocurrency
- Financial Services
- Blockchain
- Ethereum
- Smart Contracts
- Yield
- Defunct
website: https://www.level.money/
---
