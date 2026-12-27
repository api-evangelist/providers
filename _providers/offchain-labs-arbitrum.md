---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://offchainlabs.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.offchain.io/ — a different registrable domain (offchainlabs.com -> offchain.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://www.offchain.io/blog
- group: company
  title: ''
  type: Website
  url: https://offchainlabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arbitrum.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arbitrum.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arbitrum.io/arbitrum-essentials/arbitrum-vs-ethereum/rpc-methods
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arbitrum.io/build-decentralized-apps/quickstart-solidity-remix
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OffchainLabs
- group: company
  title: ''
  type: Blog
  url: https://blog.arbitrum.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arbitrum.io/
- group: agent
  href: https://artifacts.apis.io/offchain-labs-arbitrum/llms/offchain-labs-arbitrum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offchain-labs-arbitrum-llms.txt
- group: build
  href: https://artifacts.apis.io/offchain-labs-arbitrum/packages/offchain-labs-arbitrum-packages.yml
  title: ''
  type: Packages
  url: packages/offchain-labs-arbitrum-packages.yml
- group: build
  href: https://artifacts.apis.io/offchain-labs-arbitrum/packages/offchain-labs-arbitrum-packages.yml
  title: ''
  type: SDKs
  url: packages/offchain-labs-arbitrum-packages.yml
- group: build
  href: https://artifacts.apis.io/offchain-labs-arbitrum/cli/offchain-labs-arbitrum-cli.yml
  title: ''
  type: CLI
  url: cli/offchain-labs-arbitrum-cli.yml
- group: operate
  href: https://artifacts.apis.io/offchain-labs-arbitrum/changelog/offchain-labs-arbitrum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/offchain-labs-arbitrum-changelog.yml
- group: design
  href: https://artifacts.apis.io/offchain-labs-arbitrum/lifecycle/offchain-labs-arbitrum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/offchain-labs-arbitrum-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/offchain-labs-arbitrum/security/offchain-labs-arbitrum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offchain-labs-arbitrum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/offchain-labs-arbitrum/security/offchain-labs-arbitrum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/offchain-labs-arbitrum-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://immunefi.com/bug-bounty/arbitrum/
created: '2026-07-17'
description: 'Offchain Labs is the team behind Arbitrum, a suite of Ethereum Layer 2 scaling technologies (Arbitrum One and Arbitrum Nova) built on the Nitro tech stack and the AnyTrust and Rollup protocols. Rather than a traditional REST API, Arbitrum exposes an Ethereum-compatible JSON-RPC interface plus Arbitrum-specific precompiles and the NodeInterface, and ships first-party developer tooling: the TypeScript Arbitrum SDK for bridging and cross-chain messaging, the Orbit SDK for launching custom Arbitrum chains, and the Stylus SDK (Rust/Wasm) with the cargo-stylus CLI for writing EVM-compatible smart contracts. This profile was seeded as a pantera-capital portfolio lead and enriched from Arbitrum''s public developer surface.'
image: https://github.com/OffchainLabs.png
layout: provider
modified: '2026-10-06'
name: Offchain Labs (Arbitrum)
nav: Providers
network: true
overview: 'Offchain Labs (Arbitrum) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Ethereum, and Layer 2.


  Offchain Labs (Arbitrum)''s developer surface includes engineering blog, documentation, API reference, getting-started guide, CLI, changelog, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 21.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 40.5
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offchain-labs-arbitrum/offchain-labs-arbitrum-2026-08-07T190017.png
security:
- kind: domain-security
  name: Offchain Labs (Arbitrum) Domain Security
  slug: offchain-labs-arbitrum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Offchain Labs (Arbitrum) Vulnerability Disclosure
  slug: offchain-labs-arbitrum-vulnerability-disclosure
  summary_line: disclosure policy published
slug: offchain-labs-arbitrum
tags:
- Company
- Cryptocurrency
- Blockchain
- Ethereum
- Layer 2
- Rollup
- Web3
- Smart Contracts
- Developer Tools
- Stylus
website: https://offchainlabs.com/
---
