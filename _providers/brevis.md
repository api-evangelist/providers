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
  type: BlogRSS
  url: https://blog.brevis.network/feed/
- group: company
  title: ''
  type: Website
  url: https://brevis.network
- group: docs
  title: ''
  type: Documentation
  url: https://coprocessor-docs.brevis.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coprocessor-docs.brevis.network/developer-resources
- group: docs
  title: ''
  type: APIReference
  url: https://coprocessor-docs.brevis.network/developer-resources/circuit-sdk-reference/circuit-api
- group: start
  title: ''
  type: GettingStarted
  url: https://coprocessor-docs.brevis.network/developer-guide/tutorial/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brevis-network
- group: company
  title: ''
  type: Blog
  url: https://blog.brevis.network/
- group: other
  title: ''
  type: Whitepaper
  url: https://brevis.network/whitepaper/provernet.pdf
- group: build
  href: https://artifacts.apis.io/brevis/packages/brevis-packages.yml
  title: ''
  type: Packages
  url: packages/brevis-packages.yml
- group: build
  href: https://artifacts.apis.io/brevis/packages/brevis-packages.yml
  title: ''
  type: SDKs
  url: packages/brevis-packages.yml
- group: agent
  href: https://artifacts.apis.io/brevis/llms/brevis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brevis-llms.txt
- group: auth
  href: https://artifacts.apis.io/brevis/security/brevis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brevis-domain-security.yml
created: '2026-07-17'
description: Brevis is a highly efficient ZK coprocessor and zkVM that empowers smart contracts to read from the full historical on-chain data across all supported blockchains and run customizable computations in a completely trust-free way. Developers build application circuits with the Brevis SDK (available in Go and TypeScript), implementing a Data Access Module to specify the historical blockchain data needed, an App Circuit for the computation logic, and an App Contract to receive ZK-verified or coChain-verified results on-chain. Brevis also operates ProverNet, an open marketplace for zero-knowledge proofs, and Pico, an open-source high-performance zkVM. Backed by Polychain.
image: https://brevis.network/favicon.svg
layout: provider
modified: '2026-10-06'
name: Brevis
nav: Providers
network: true
overview: 'Brevis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Zk Coprocessor, Zero-Knowledge Proofs, zkVM, and Blockchain.


  Brevis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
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
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.8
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
screenshot: https://apis.io/screenshots/brevis/brevis-2026-07-25T203804.png
security:
- kind: domain-security
  name: Brevis Domain Security
  slug: brevis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: brevis
tags:
- Company
- Zk Coprocessor
- Zero-Knowledge Proofs
- zkVM
- Blockchain
- Smart Contracts
- Cryptography
- SDK
- Web3
website: https://brevis.network
---
