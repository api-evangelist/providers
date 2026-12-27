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
- group: company
  title: ''
  type: Website
  url: https://hourglass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hourglass.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hourglass.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pitch-foundation
- group: auth
  title: ''
  type: Security
  url: https://docs.hourglass.com/security/immunefi-bug-bounty
- group: build
  href: https://artifacts.apis.io/hourglass/packages/hourglass-packages.yml
  title: ''
  type: SDKs
  url: packages/hourglass-packages.yml
- group: build
  href: https://artifacts.apis.io/hourglass/packages/hourglass-packages.yml
  title: ''
  type: Packages
  url: packages/hourglass-packages.yml
- group: agent
  href: https://artifacts.apis.io/hourglass/llms/hourglass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hourglass-llms.txt
- group: agent
  href: https://artifacts.apis.io/hourglass/well-known/hourglass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hourglass-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hourglass/security/hourglass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hourglass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hourglass/security/hourglass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hourglass-vulnerability-disclosure.yml
created: '2026-07-17'
description: Hourglass is a DeFi protocol and time-bound token (TBT) infrastructure that invented a primitive for tokenizing staked, locked, or time-committed on-chain assets, letting holders trade their place in a lock-up queue for early liquidity. Its products include an RFQ marketplace built on OpenSea's Seaport for trading time-bound tokens, non-custodial on-chain vaults (including the Pre-iUSDT stable vault and the sunset Hourglass Boost product), and institutional-grade yield infrastructure that bridges on-chain DeFi capital with traditional capital markets. TBTs are semi-fungible ERC-1155 tokens issued by Hourglass custodian smart contracts on Ethereum. Launch partners included Lido, Frax, and Convex. Founded in 2022 and backed by a $4.2M seed round led by Electric Capital, with Coinbase Ventures, Circle Ventures, and others participating.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hourglass.png
layout: provider
modified: '2026-07-19'
name: Hourglass
nav: Providers
network: true
overview: 'Hourglass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Blockchain, Ethereum, and Tokenization.


  Hourglass'' developer surface includes documentation and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hourglass/hourglass-2026-07-25T221517.png
security:
- kind: domain-security
  name: Hourglass Domain Security
  slug: hourglass-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hourglass Vulnerability Disclosure
  slug: hourglass-vulnerability-disclosure
  summary_line: disclosure policy published
slug: hourglass
tags:
- Company
- DeFi
- Blockchain
- Ethereum
- Tokenization
- Yield
- Marketplace
- Smart Contracts
- Web3
website: https://hourglass.com/
---
