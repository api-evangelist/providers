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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fhenix.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://fhenix.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cofhe-docs.fhenix.zone/
- group: docs
  title: ''
  type: Documentation
  url: https://cofhe-docs.fhenix.zone/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.fhenix.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fhenixprotocol
- group: company
  title: ''
  type: Blog
  url: https://www.fhenix.io/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/FuVgxrvJMY
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fhenix.zone/
- group: build
  href: https://artifacts.apis.io/fhenix/packages/fhenix-packages.yml
  title: ''
  type: Packages
  url: packages/fhenix-packages.yml
- group: build
  href: https://artifacts.apis.io/fhenix/packages/fhenix-packages.yml
  title: ''
  type: SDKs
  url: packages/fhenix-packages.yml
- group: agent
  href: https://artifacts.apis.io/fhenix/llms/fhenix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fhenix-llms.txt
- group: design
  href: https://artifacts.apis.io/fhenix/lifecycle/fhenix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fhenix-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fhenix/security/fhenix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fhenix-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fhenixprotocol/fhenix-toolkit
created: '2026-07-17'
description: 'Fhenix is a blockchain R&D company building confidential computing for EVM-compatible chains using Fully Homomorphic Encryption (FHE). Its CoFHE (FHE Coprocessor) lets Solidity smart contracts compute directly on encrypted data — encrypt inputs client-side, operate on ciphertexts on-chain via the FHE.sol Solidity libraries, and unseal results through a threshold decryption network, so sensitive state stays private without ever being decrypted on-chain. The developer stack is a smart-contract-plus-client-library surface (not a REST API): the cofhejs TypeScript SDK, Hardhat/Foundry plugins and starters, the fhenix-contracts Solidity libraries, and mock contracts for local testing. CoFHE is live on public testnets (Ethereum Sepolia, Arbitrum Sepolia, Base Sepolia) with mainnet planned. Fhenix is backed by Multicoin Capital.'
image: https://cdn.prod.website-files.com/6864e9aed9e0a3fac7810db8/68ad4072103ad564b44f3854_Slide%2016_9%20-%20145.jpg
layout: provider
modified: '2026-10-06'
name: Fhenix
nav: Providers
network: true
overview: 'Fhenix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Fully Homomorphic Encryption, and Confidential Computing.


  Fhenix''s developer surface includes documentation, getting-started guide, engineering blog, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 38.8
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/fhenix/fhenix-2026-07-25T214400.png
security:
- kind: domain-security
  name: Fhenix Domain Security
  slug: fhenix-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fhenix
tags:
- Company
- Web3
- Blockchain
- Fully Homomorphic Encryption
- Confidential Computing
- Ethereum
- Privacy
- Smart Contracts
- DeFi
website: https://fhenix.io
---
