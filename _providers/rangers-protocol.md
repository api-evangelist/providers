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
  type: Website
  url: https://www.rangersprotocol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rangersprotocol.gitbook.io/rangersprotocol/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RangersProtocol
- group: other
  title: ''
  type: BlockExplorer
  url: https://scan.rangersprotocol.com/
- group: other
  title: ''
  type: Whitepaper
  url: https://rangersprotocol.gitbook.io/rangersprotocol/tokenomics.md
- group: agent
  href: https://artifacts.apis.io/rangers-protocol/llms/rangers-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rangers-protocol-llms.txt
- group: auth
  href: https://artifacts.apis.io/rangers-protocol/security/rangers-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rangers-protocol-domain-security.yml
created: '2026-07-17'
description: Rangers Protocol is an EVM-compatible Layer 1 blockchain (Chain ID 2025) built for Web3 games and metaverse applications, using a VRF+BLS consensus mechanism to handle high-frequency transactions and a heterogeneous relay chain for true cross-chain interoperability. It features a virtual-machine ("blockchain virtualization") design, an NFT protocol emphasizing data inheritance and reuse, an on-chain oracle, and the Grand Guard Safe security tooling. Its native gas token, RPG (Rangers Protocol Gas), is also issued as ERC20 on Ethereum and BEP20 on BNB Smart Chain. The developer surface is standard Ethereum JSON-RPC plus verification-node operations; it was surfaced as a portfolio company of Pantera Capital and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rangers-protocol.png
layout: provider
modified: '2026-07-20'
name: Rangers Protocol
nav: Providers
network: true
overview: 'Rangers Protocol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Web3, and EVM.


  Rangers Protocol''s developer surface includes documentation and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 4.8
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rangers Protocol Domain Security
  slug: rangers-protocol-domain-security
  summary_line: DMARC
slug: rangers-protocol
tags:
- Company
- Cryptocurrency
- Blockchain
- Web3
- EVM
- Layer 1
- NFT
- Cross-Chain
- Oracle
- Gaming
website: https://www.rangersprotocol.com/
---
