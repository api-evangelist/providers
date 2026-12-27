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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://makerdao.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.makerdao.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.makerdao.com/build/developer-guides-and-tutorials.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.makerdao.com/getting-started/maker-protocol-101.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sky-ecosystem
- group: company
  title: ''
  type: Blog
  url: https://blog.makerdao.com
- group: operate
  title: ''
  type: Support
  url: https://forum.makerdao.com
- group: build
  href: https://artifacts.apis.io/makerdao/packages/makerdao-packages.yml
  title: ''
  type: SDKs
  url: packages/makerdao-packages.yml
- group: build
  href: https://artifacts.apis.io/makerdao/packages/makerdao-packages.yml
  title: ''
  type: Packages
  url: packages/makerdao-packages.yml
- group: agent
  href: https://artifacts.apis.io/makerdao/llms/makerdao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makerdao-llms.txt
- group: build
  href: https://artifacts.apis.io/makerdao/cli/makerdao-cli.yml
  title: ''
  type: CLI
  url: cli/makerdao-cli.yml
- group: design
  href: https://artifacts.apis.io/makerdao/lifecycle/makerdao-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makerdao-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/makerdao/lifecycle/makerdao-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/makerdao-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.makerdao.com/security/security.makerdao.com.md
- group: auth
  href: https://artifacts.apis.io/makerdao/security/makerdao-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makerdao-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makerdao/security/makerdao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makerdao-domain-security.yml
- group: other
  title: ''
  type: Governance
  url: https://vote.makerdao.com
- group: start
  title: ''
  type: Portal
  url: https://developers.skyeco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.skyeco.com/
- group: company
  title: ''
  type: Blog
  url: https://sky.money/blog
created: '2026-07-17'
description: MakerDAO is the decentralized autonomous organization behind the Maker Protocol, an Ethereum-based smart-contract system that lets anyone, anywhere generate the Dai (DAI) stablecoin by locking crypto collateral into Vaults. The protocol governs collateral types, stability fees, the Dai Savings Rate (DSR), collateral liquidation auctions, and oracle price feeds through on-chain governance by MKR token holders. Rather than a hosted REST API, developers integrate directly with the Maker Protocol smart contracts and through the official Dai.js JavaScript / TypeScript SDK, the multicall state-management library, and published developer guides. MakerDAO has since rebranded to the Sky Ecosystem (USDS / SKY). Surfaced as a portfolio company of Paradigm and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/makerdao.png
layout: provider
modified: '2026-07-20'
name: MakerDAO
nav: Providers
network: true
overview: 'MakerDAO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Defi, DeFi, Stablecoins, and Ethereum.


  MakerDAO''s developer surface includes documentation, getting-started guide, engineering blog, support, CLI, developer portal, and 14 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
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
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/makerdao/makerdao-2026-07-25T225943.png
security:
- kind: domain-security
  name: MakerDAO Domain Security
  slug: makerdao-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MakerDAO Vulnerability Disclosure
  slug: makerdao-vulnerability-disclosure
  summary_line: disclosure policy published
slug: makerdao
tags:
- Company
- Crypto Defi
- DeFi
- Stablecoins
- Ethereum
- Smart Contracts
- Blockchain
- Governance
- DAI
website: https://makerdao.com
---
