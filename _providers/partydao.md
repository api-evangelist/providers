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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PartyDAO/party-protocol/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PartyDAO/party-protocol/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/PartyDAO/party-protocol/blob/main/CONTRIBUTING.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/PartyDAO/party-protocol/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/partydao/security/partydao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partydao-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.party.app
- group: agent
  href: https://artifacts.apis.io/partydao/llms/partydao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partydao-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.partydao.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PartyDAO
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/PartyDAO/party-protocol
- group: company
  title: ''
  type: Blog
  url: https://party.mirror.xyz/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/zUeXpDX8HA
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/prtydao
created: '2026-07-17'
description: 'PartyDAO is the decentralized autonomous organization behind Party Protocol, an open, GPL-3.0 protocol for on-chain group coordination that aims to make Ethereum "multiplayer." Party Protocol lets groups form a Party (a shared Ethereum account with members, an inventory, and governance), collectively crowdfund to acquire assets, govern shared holdings, and distribute value to members — all through audited Solidity smart contracts rather than a hosted HTTP API. PartyDAO also ships Party (party.app), a consumer application built on the protocol. The developer surface is entirely on-chain: smart contracts, deployed contract addresses, and technical documentation for integrating via web3 libraries and direct contract calls. There is no REST/HTTP API, hosted SDK, or OAuth surface; integration happens by calling the deployed contracts.'
image: https://raw.githubusercontent.com/api-evangelist/partydao/refs/heads/main/partydao-logo.png
layout: provider
modified: '2026-07-20'
name: PartyDAO
nav: Providers
network: true
overview: 'PartyDAO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Ethereum, and Smart Contracts.


  PartyDAO''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 28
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
    - against: base
      contribution: 4.01
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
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
screenshot: https://apis.io/screenshots/partydao/partydao-2026-08-07T191529.png
security:
- kind: domain-security
  name: PartyDAO Domain Security
  slug: partydao-domain-security
  summary_line: TLSv1.3
slug: partydao
tags:
- Company
- Web3
- Blockchain
- Ethereum
- Smart Contracts
- Decentralized Governance
- Crowdfunding
- DAO
- On-Chain Coordination
- Protocol
website: https://www.party.app
---
