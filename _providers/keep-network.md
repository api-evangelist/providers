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
- group: auth
  href: https://artifacts.apis.io/keep-network/security/keep-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keep-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keep.network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keep-network
- group: company
  title: ''
  type: Blog
  url: https://blog.keep.network
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/Threshold
- group: build
  href: https://artifacts.apis.io/keep-network/packages/keep-network-packages.yml
  title: ''
  type: Packages
  url: packages/keep-network-packages.yml
- group: build
  href: https://artifacts.apis.io/keep-network/packages/keep-network-packages.yml
  title: ''
  type: SDKs
  url: packages/keep-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/keep-network/well-known/keep-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keep-network-well-known.yml
- group: auth
  href: https://artifacts.apis.io/keep-network/well-known/keep-network-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keep-network-security.txt
- group: auth
  href: https://artifacts.apis.io/keep-network/security/keep-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keep-network-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/threshold-network/solidity-contracts/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/keep-network/llms/keep-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keep-network-llms.txt
created: '2026-07-17'
description: Keep Network is a privacy-focused blockchain infrastructure project that merged with NuCypher in 2021 to form the Threshold Network. Its flagship product is tBTC, a decentralized, trust-minimized bridge that tokenizes Bitcoin as the TBTC ERC-20 token so it can be used across Ethereum DeFi without centralized custodians. Keep originally provided off-chain "keeps" — private data containers secured by a threshold ECDSA signing network and a random beacon — enabling confidential data to be used on public protocols. The developer surface is on-chain Solidity smart contracts plus first-party JavaScript/TypeScript client libraries published under the @keep-network npm scope; there is no hosted REST API. This profile was surfaced as a VC portfolio company and enriched from the project's public GitHub org, npm packages, blog, and security.txt.
image: https://github.com/keep-network.png
layout: provider
modified: '2026-07-19'
name: Keep Network
nav: Providers
network: true
overview: 'Keep Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Bitcoin, and Ethereum.


  Keep Network''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 9.0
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
screenshot: https://apis.io/screenshots/keep-network/keep-network-2026-07-25T223548.png
security:
- kind: domain-security
  name: Keep Network Domain Security
  slug: keep-network-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Keep Network Vulnerability Disclosure
  slug: keep-network-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: keep-network
tags:
- Company
- Blockchain
- Cryptocurrency
- Bitcoin
- Ethereum
- DeFi
- Smart Contracts
- Web3
- Cryptography
- Decentralized Finance
website: https://keep.network
---
