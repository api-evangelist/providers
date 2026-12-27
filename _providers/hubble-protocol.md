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
  type: Blog
  url: https://app.hubbleprotocol.io/blog/
- group: auth
  href: https://artifacts.apis.io/hubble-protocol/security/hubble-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubble-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hubbleprotocol.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hubbleprotocol.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hubbleprotocol.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hubbleprotocol.io/overview
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/hubbleprotocol/hubble-common/blob/master/packages/hubble-sdk/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hubbleprotocol
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/b4XqQbbSBk
- group: build
  href: https://artifacts.apis.io/hubble-protocol/packages/hubble-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/hubble-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/hubble-protocol/packages/hubble-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/hubble-protocol-packages.yml
- group: agent
  href: https://artifacts.apis.io/hubble-protocol/llms/hubble-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubble-protocol-llms.txt
- group: auth
  href: https://artifacts.apis.io/hubble-protocol/security/hubble-protocol-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubble-protocol-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hubble-protocol/security/hubble-protocol-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hubble-protocol-vulnerability-disclosure.yml
created: '2026-07-17'
description: Hubble Protocol is a Solana-based decentralized finance (DeFi) protocol that lets users borrow the USDH stablecoin against multiple crypto collateral assets (SOL, mSOL, stSOL, ETH, BTC and more) with interest-free, fixed-fee loans held open for unlimited time. The protocol pairs a Stability Vault, a Peg Stability Module, a hybrid liquidation model, and native yield on deposited collateral. Developers integrate with Hubble on-chain through its Anchor programs (IDLs published on GitHub) and the open-source "@hubbleprotocol/hubble-sdk" TypeScript client, which exposes borrowing market states, HBB staking and USDH stability-pool data, user loans, treasury and circulating-supply metrics, and peg-stability swaps. Hubble published security audits (Arcadia, Kudelski, Smart State, Sec3) and runs a funded bug-bounty program; its core contributors later built Kamino Finance.
image: https://app.hubbleprotocol.io/Hubble-URL-Banner.png
layout: provider
modified: '2026-10-06'
name: Hubble Protocol
nav: Providers
network: true
overview: 'Hubble Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Solana, and Stablecoins.


  Hubble Protocol''s developer surface includes engineering blog, documentation, getting-started guide, API reference, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.19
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
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/hubble-protocol/hubble-protocol-2026-07-25T221606.png
security:
- kind: domain-security
  name: Hubble Protocol Domain Security
  slug: hubble-protocol-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hubble Protocol Vulnerability Disclosure
  slug: hubble-protocol-vulnerability-disclosure
  summary_line: contact published
slug: hubble-protocol
tags:
- Company
- Web3
- DeFi
- Solana
- Stablecoins
- Lending
- Borrowing
- Blockchain
- SDK
- Cryptocurrency
website: https://hubbleprotocol.io
---
