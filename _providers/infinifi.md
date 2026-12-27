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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://infinifi.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.infinifi.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infinifi.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infinifi.xyz/dev-docs/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infinifi.xyz/deposit-quickstart
- group: other
  title: ''
  type: Whitepaper
  url: https://docs.infinifi.xyz/whitepaper
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InfiniFi-Labs
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/infinifi
- group: company
  title: ''
  type: Twitter
  url: https://x.com/infinifi
- group: start
  title: ''
  type: SignUp
  url: https://app.infinifi.xyz
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.infinifi.xyz/dev-docs/changelog
- group: operate
  href: https://artifacts.apis.io/infinifi/changelog/infinifi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infinifi-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.infinifi.xyz/audits
- group: auth
  href: https://artifacts.apis.io/infinifi/security/infinifi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infinifi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infinifi/security/infinifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinifi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/infinifi/llms/infinifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinifi-llms.txt
created: '2026-07-17'
description: infiniFi (InfiniFi Labs) is a DeFi protocol that amplifies returns on existing DeFi yield platforms — Pendle, Ethena, AAVE, and others it calls "farms" — by applying fractional-reserve banking principles on-chain. Users deposit USDC to mint iUSD (a receipt token), then stake it for siUSD (liquid yield) or lock it for liUSD (illiquid yield plus governance). liUSD holders govern capital allocation across liquid, maturity, and protocol farms through allocation voting weighted by locked amount and unwinding period. The protocol is a set of timelock-governed, audited Solidity smart contracts (Core, Gateway, Funding, Locking, YieldSharing, FarmRegistry) on Ethereum, backed by Electric Capital.
image: https://mintcdn.com/infinifilabs/JYcLgE1IiIxtnYkz/logo/light.svg
layout: provider
modified: '2026-07-19'
name: Infinifi
nav: Providers
network: true
overview: 'Infinifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Stablecoins, Yield, and Ethereum.


  Infinifi''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, changelog, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.37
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
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinifi/infinifi-2026-07-25T222400.png
security:
- kind: domain-security
  name: Infinifi Domain Security
  slug: infinifi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Infinifi Vulnerability Disclosure
  slug: infinifi-vulnerability-disclosure
  summary_line: contact published
slug: infinifi
tags:
- Company
- DeFi
- Stablecoins
- Yield
- Ethereum
- Smart Contracts
- Fractional Reserve
- Governance
- Pendle
- Ethena
website: https://infinifi.xyz/
---
