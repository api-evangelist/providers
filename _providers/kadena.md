---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Kadena Agentic Access
  operation_count: 38
  slug: kadena-agentic-access
  summary_line: 38 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: These endpoints return whole blocks, headers and payloads, from the chain database. Generally, blocks are returned in ascending order and include orphaned blocks. For only querying blocks that are inc
  name: Kadena Block API
  slug: kadena-block-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: These endpoints return block hashes from the chain database. Generally, block hashes are returned in ascending order and include hashes from orphaned blocks. For only querying blocks that are included
  name: Kadena Blockhash API
  slug: kadena-blockhash-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The config API from Kadena — 1 operation(s) for config.
  name: Kadena Config API
  slug: kadena-config-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: A cut represents a distributed state of a chainweb. It references one block header for each chain, such that those blocks are pairwise concurrent. Two blocks from two different chains are said to be c
  name: Kadena Cut API
  slug: kadena-cut-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-listen API from Kadena — 1 operation(s) for endpoint-listen.
  name: Kadena Endpoint Listen API
  slug: kadena-endpoint-listen-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-local API from Kadena — 1 operation(s) for endpoint-local.
  name: Kadena Endpoint Local API
  slug: kadena-endpoint-local-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-poll API from Kadena — 1 operation(s) for endpoint-poll.
  name: Kadena Endpoint Poll API
  slug: kadena-endpoint-poll-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-private API from Kadena — 1 operation(s) for endpoint-private.
  name: Kadena Endpoint Private API
  slug: kadena-endpoint-private-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-send API from Kadena — 1 operation(s) for endpoint-send.
  name: Kadena Endpoint Send API
  slug: kadena-endpoint-send-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The endpoint-spv API from Kadena — 1 operation(s) for endpoint-spv.
  name: Kadena Endpoint Spv API
  slug: kadena-endpoint-spv-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: These endpoints return block headers from the chain database. Similar to the block endpoints, block headers are generally returned in ascending order and include headers of orphaned blocks. For only q
  name: Kadena Header API
  slug: kadena-header-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: Mempool P2P endpoints for communication between mempools. Endusers are not supposed to use these endpoints directly. Instead, the respective Pact endpoints should be used for submitting transactions i
  name: Kadena Mempool API
  slug: kadena-mempool-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The Mining API of Chainweb node is disabled by default. It can be enabled and configured in the configuration file. The mining API consists of the following endpoints that are described in detail on t
  name: Kadena Mining API
  slug: kadena-mining-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The misc API from Kadena — 7 operation(s) for misc.
  name: Kadena Misc API
  slug: kadena-misc-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: Raw literal Block Payloads in the form in which they are stored on the chain. By default only the payload data is returned which is sufficient for validating the blockchain Merkle Tree. It is also suf
  name: Kadena Payload API
  slug: kadena-payload-api
- baseURL: https://api.chainweb.com/chainweb/0.0/mainnet01
  baseurl_source: declared
  description: The P2P communication between chainweb-nodes is sharded into several independent P2P network. The `cut` network is exchanging consensus state. There is also one mempool P2P network for each chain.
  name: Kadena Peer API
  slug: kadena-peer-api
artifact_total: 35
collections:
- collection_type: open
  name: Kadena Chainweb Node block API
  slug: open-kadena-block-api
- collection_type: open
  name: Kadena Chainweb Node block blockhash API
  slug: open-kadena-blockhash-api
- collection_type: open
  name: Kadena Chainweb Node block config API
  slug: open-kadena-config-api
- collection_type: open
  name: Kadena Chainweb Node block cut API
  slug: open-kadena-cut-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-listen API
  slug: open-kadena-endpoint-listen-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-local API
  slug: open-kadena-endpoint-local-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-poll API
  slug: open-kadena-endpoint-poll-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-private API
  slug: open-kadena-endpoint-private-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-send API
  slug: open-kadena-endpoint-send-api
- collection_type: open
  name: Kadena Chainweb Node block endpoint-spv API
  slug: open-kadena-endpoint-spv-api
- collection_type: open
  name: Kadena Chainweb Node block header API
  slug: open-kadena-header-api
- collection_type: open
  name: Kadena Chainweb Node block mempool API
  slug: open-kadena-mempool-api
- collection_type: open
  name: Kadena Chainweb Node block mining API
  slug: open-kadena-mining-api
- collection_type: open
  name: Kadena Chainweb Node block misc API
  slug: open-kadena-misc-api
- collection_type: open
  name: Kadena Chainweb Node block payload API
  slug: open-kadena-payload-api
- collection_type: open
  name: Kadena Chainweb Node block peer API
  slug: open-kadena-peer-api
common:
- group: agent
  href: https://artifacts.apis.io/kadena/agentic-access/kadena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kadena-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kadena/security/kadena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kadena.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kadena.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kadena.io
- group: docs
  title: ''
  type: APIReference
  url: https://kadena-io.github.io/chainweb-openapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kadena.io/build/quickstart
- group: company
  title: ''
  type: Blog
  url: https://medium.com/kadena-io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kadena-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kadena.io/changelogs/chainweb-node
- group: operate
  href: https://artifacts.apis.io/kadena/changelog/kadena-changelog.yml
  title: Kadena changelog artifact
  type: ChangeLog
  url: changelog/kadena-changelog.yml
- group: build
  href: https://artifacts.apis.io/kadena/packages/kadena-packages.yml
  title: ''
  type: Packages
  url: packages/kadena-packages.yml
- group: build
  href: https://artifacts.apis.io/kadena/packages/kadena-packages.yml
  title: ''
  type: SDKs
  url: packages/kadena-packages.yml
- group: build
  href: https://artifacts.apis.io/kadena/cli/kadena-cli.yml
  title: ''
  type: CLI
  url: cli/kadena-cli.yml
- group: agent
  href: https://artifacts.apis.io/kadena/mcp/kadena-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kadena-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kadena/llms/kadena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kadena-llms.txt
- group: other
  href: https://artifacts.apis.io/kadena/overlays/kadena-chainweb-overlay.yaml
  title: Chainweb Node API overlay
  type: Overlay
  url: overlays/kadena-chainweb-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kadena/overlays/kadena-pact-overlay.yaml
  title: Pact REST API overlay
  type: Overlay
  url: overlays/kadena-pact-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kadena/conformance/kadena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kadena-conformance.yml
- group: design
  href: https://artifacts.apis.io/kadena/errors/kadena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kadena-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kadena/lifecycle/kadena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kadena-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kadena/conventions/kadena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kadena-conventions.yml
- group: start
  href: https://artifacts.apis.io/kadena/sandbox/kadena-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kadena-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kadena/data-model/kadena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kadena-data-model.yml
created: '2026-07-17'
description: 'Kadena was a layer-1 Proof-of-Work blockchain platform built around Chainweb, a braided, parallelized Nakamoto-consensus protocol that scales Bitcoin-style security across many chains for high transaction throughput, together with Pact, its human-readable, Turing-incomplete smart-contract language. Kadena exposed two primary public APIs: the Chainweb Node API (P2P and service endpoints for cuts, blocks, headers, payloads, the mempool, mining, and node info) and the Pact REST API (local, send, poll, listen, spv) for submitting and querying smart-contract transactions on mainnet and testnet. The developer surface includes the kadena.js TypeScript client libraries, the pactjs CLI for type generation, and extensive docs at docs.kadena.io. Kadena Eco supported an ecosystem of dApps, the Marmalade NFT standard, and tooling. NOTE: Kadena the company announced it would cease operations on 2025-10-21; Kadena Mainnet stopped producing blocks on 2025-11-15 and the kadena-io GitHub organization
  was archived on 2025-12-23. A community edition (kda-community) forked from mainnet on 2025-11-08 and continues the open-source protocol. This profile documents the public API surface as published.'
image: https://cdn.sanity.io/images/agrhq0bu/production/73f06e78e066f86e21cb84f82292494fe04b9be8-1438x472.png
layout: provider
modified: '2026-07-19'
name: Kadena
nav: Providers
network: true
overview: 'Kadena publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Block API, Blockhash API, Config API, and 13 more. Tagged areas include Company, Web3, Blockchain, Smart Contracts, and Proof of Work.


  The Kadena catalog on APIs.io includes 1 Spectral governance ruleset.


  Kadena''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, CLI, sandbox, and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kadena API Rules
  rule_count: 46
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 10
  slug: kadena-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 62.5
      derived: 0
      marker_coverage: 62.5
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kadena/kadena-2026-07-25T223401.png
security:
- kind: domain-security
  name: Kadena Domain Security
  slug: kadena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kadena
tags:
- Company
- Web3
- Blockchain
- Smart Contracts
- Proof of Work
- Layer 1
- Cryptocurrency
- Developer Tools
- Decentralized
website: https://kadena.io
---
