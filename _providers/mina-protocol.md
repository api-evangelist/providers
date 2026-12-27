---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 8.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Native GraphQL API served by the Mina daemon (default port 3085) to query blockchain data — accounts, blocks, transactions, pending pool, daemon status — and submit signed transactions including zkApp
  name: Mina GraphQL API
  slug: mina-graphql-api
- description: First-party implementation of the Coinbase Rosetta API (Data API + Construction API) for blockchain integration, historical data queries, and exchange support.
  name: Mina Rosetta API
  slug: mina-rosetta-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://minaprotocol.com/blog
- group: auth
  href: https://artifacts.apis.io/mina-protocol/security/mina-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mina-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minaprotocol.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.minaprotocol.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minaprotocol.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.minaprotocol.com/node-operators/validator-node/querying-data
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.minaprotocol.com/zkapps/writing-a-zkapp/introduction-to-zkapps/getting-started-zkapps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MinaProtocol
- group: operate
  href: https://artifacts.apis.io/mina-protocol/changelog/mina-protocol-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mina-protocol-changelog.yml
- group: build
  href: https://artifacts.apis.io/mina-protocol/packages/mina-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/mina-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/mina-protocol/packages/mina-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/mina-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/mina-protocol/cli/mina-protocol-cli.yml
  title: ''
  type: CLI
  url: cli/mina-protocol-cli.yml
- group: start
  href: https://artifacts.apis.io/mina-protocol/sandbox/mina-protocol-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mina-protocol-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mina-protocol/conventions/mina-protocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mina-protocol-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mina-protocol/authentication/mina-protocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mina-protocol-authentication.yml
- group: design
  href: https://artifacts.apis.io/mina-protocol/conformance/mina-protocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mina-protocol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mina-protocol/llms/mina-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mina-protocol-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/minaprotocol/mina-mcp-server
created: '2026-07-17'
description: Mina Protocol is a lightweight, layer-1 blockchain powered by zero-knowledge proofs (zk-SNARKs) that maintains a constant ~22KB chain size regardless of usage, using the Ouroboros Samasika proof-of-stake consensus. Developers build privacy-preserving smart contracts called zkApps in TypeScript with the o1js framework, sign transactions with mina-signer, scaffold and deploy projects with the zkApp CLI, and integrate with the network through the Mina daemon's native GraphQL API and a first-party Coinbase Rosetta API implementation for exchanges and data indexing. Originally surfaced as a portfolio company of Multicoin Capital and enriched here from Mina's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mina-protocol.png
layout: provider
modified: '2026-10-06'
name: Mina Protocol
nav: Providers
network: true
overview: 'Mina Protocol is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Zero-Knowledge Proofs, and zk-SNARKs.


  Mina Protocol''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, CLI, sandbox, and 11 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 27.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 80.7
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 27.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mina-protocol/mina-protocol-2026-08-07T172922.png
security:
- kind: authentication
  name: Mina Protocol Authentication
  slug: mina-protocol-authentication
  summary_line: signature · 2 schemes
- kind: domain-security
  name: Mina Protocol Domain Security
  slug: mina-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mina-protocol
tags:
- Company
- Web3
- Blockchain
- Zero-Knowledge Proofs
- zk-SNARKs
- Smart Contracts
- GraphQL
- Rosetta API
- Developer Tools
- Cryptocurrency
website: https://minaprotocol.com
---
