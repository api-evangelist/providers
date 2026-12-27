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
- group: auth
  href: https://artifacts.apis.io/anchor-protocol/security/anchor-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchor-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anchorprotocol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anchorprotocol.com/anchor-2
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.anchorprotocol.com/anchor-2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Anchor-Protocol
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Anchor-Protocol
- group: build
  href: https://artifacts.apis.io/anchor-protocol/packages/anchor-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/anchor-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/anchor-protocol/packages/anchor-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/anchor-protocol-packages.yml
- group: agent
  href: https://artifacts.apis.io/anchor-protocol/llms/anchor-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anchor-protocol-llms.txt
created: '2026-07-17'
description: Anchor Protocol is a Terra-based decentralized finance (DeFi) savings protocol that offered a low-volatility yield on Terra stablecoin (UST) deposits, borrowing against bonded-asset (bAsset) collateral such as bLUNA and bETH, and cross-chain access through EthAnchor and xAnchor. Its developer surface is a set of first-party JavaScript/TypeScript SDKs (Anchor.js and Anchor Earn) plus on-chain CosmWasm smart contracts rather than a REST or OpenAPI web API. The project is part of the Terra ecosystem and is backed by Pantera Capital; its main web application deployment is currently disabled, though its developer documentation and npm SDK packages remain published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anchor-protocol.png
layout: provider
modified: '2026-07-17'
name: Anchor Protocol
nav: Providers
network: true
overview: 'Anchor Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Blockchain, and Web3.


  Anchor Protocol''s developer surface includes documentation and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.51
  coverage:
    artifact_dirs: 7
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
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/anchor-protocol/anchor-protocol-2026-07-25T200202.png
security:
- kind: domain-security
  name: Anchor Protocol Domain Security
  slug: anchor-protocol-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anchor-protocol
tags:
- Company
- Cryptocurrency
- DeFi
- Blockchain
- Web3
- Savings
- Lending
- Terra
- Smart Contracts
website: https://anchorprotocol.com/
---
