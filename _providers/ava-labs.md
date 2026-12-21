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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Ava Labs Agentic Access
  operation_count: 141
  slug: ava-labs-agentic-access
  summary_line: 141 operations · 11 acting
api_count: 2
apis:
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 0
  description: Find information about AVAX supply.
  name: Ava Labs AVAX Supply API
  slug: ava-labs-avax-supply-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get network level staking and usage metrics.
  name: Ava Labs Chain Metrics API
  slug: ava-labs-chain-metrics-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get throughput metrics for a given chain.
  name: Ava Labs Chain Throughput API
  slug: ava-labs-chain-throughput-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get cumulative metrics for a given chain.
  name: Ava Labs Cumulative API
  slug: ava-labs-cumulative-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Usage metrics and logs for the Data API.
  name: Ava Labs Data API Usage Metrics API
  slug: ava-labs-data-api-usage-metrics-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about balances on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Balances API
  slug: ava-labs-evm-balances-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about blocks on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Blocks API
  slug: ava-labs-evm-blocks-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 4
  description: Find information about indexed EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Chains API
  slug: ava-labs-evm-chains-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about contracts on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Contracts API
  slug: ava-labs-evm-contracts-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about transactions on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Ava Labs EVM Transactions API
  slug: ava-labs-evm-transactions-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  conformant_ops: 1
  description: The Health Check API from Ava Labs — 2 operation(s) for health check.
  name: Ava Labs Health Check API
  slug: ava-labs-health-check-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about Interchain Messaging transactions.
  name: Ava Labs Interchain Messaging API
  slug: ava-labs-interchain-messaging-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get network level l1 validator metrics.
  name: Ava Labs L1 Validator Metrics API
  slug: ava-labs-l1-validator-metrics-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Looking Glass is a tool that allows users to look up information for future airdrops.
  name: Ava Labs Looking Glass API
  slug: ava-labs-looking-glass-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The Operations API from Ava Labs — 2 operation(s) for operations.
  name: Ava Labs Operations API
  slug: ava-labs-operations-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The Primary Network API from Ava Labs — 11 operation(s) for primary network.
  name: Ava Labs Primary Network API
  slug: ava-labs-primary-network-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about balances on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Balances API
  slug: ava-labs-primary-network-balances-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about blocks on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Blocks API
  slug: ava-labs-primary-network-blocks-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about rewards on Avalanche's Primary Network.
  name: Ava Labs Primary Network Rewards API
  slug: ava-labs-primary-network-rewards-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about transactions on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network Transactions API
  slug: ava-labs-primary-network-transactions-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about utxos on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Ava Labs Primary Network UTXOs API
  slug: ava-labs-primary-network-utxos-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about vertices on Avalanche's X-Chain.
  name: Ava Labs Primary Network Vertices API
  slug: ava-labs-primary-network-vertices-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Request signatures for a Warp message from Subnet validators
  name: Ava Labs Signature Aggregator API
  slug: ava-labs-signature-aggregator-api
- baseURL: https://metrics.avax.network
  baseurl_source: contract
  description: Get staking information for a given chain.
  name: Ava Labs Staking Information API
  slug: ava-labs-staking-information-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Find information about Teleporter transactions.
  name: Ava Labs Teleporter API
  slug: ava-labs-teleporter-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: Manage webhooks and get notified for various onchain activities.
  name: Ava Labs Webhooks API
  slug: ava-labs-webhooks-api
- baseURL: https://api.avax.network/ext/bc
  baseurl_source: declared
  description: The Data API API from Ava Labs — 0 operation(s) for data api.
  name: Ava Labs Data API
  slug: ava-labs-data-api-api
- baseURL: https://glacier-api.avax.network
  baseurl_source: declared
  description: The NFTs API from Ava Labs — 3 operation(s) for nfts.
  name: Ava Labs NF Ts API
  slug: ava-labs-nfts-api
artifact_total: 64
asyncapis:
- description: ''
  name: Ava Labs Webhooks
  slug: ava-labs-webhooks
collections:
- collection_type: open
  name: Data AVAX Supply API
  slug: open-ava-labs-avax-supply-api
- collection_type: open
  name: Data AVAX Supply Chain Metrics API
  slug: open-ava-labs-chain-metrics-api
- collection_type: open
  name: Data AVAX Supply Chain Throughput API
  slug: open-ava-labs-chain-throughput-api
- collection_type: open
  name: Data AVAX Supply Cumulative API
  slug: open-ava-labs-cumulative-api
- collection_type: open
  name: Data AVAX Supply Data API Usage Metrics API
  slug: open-ava-labs-data-api-usage-metrics-api
- collection_type: open
  name: Data AVAX Supply EVM Balances API
  slug: open-ava-labs-evm-balances-api
- collection_type: open
  name: Data AVAX Supply EVM Blocks API
  slug: open-ava-labs-evm-blocks-api
- collection_type: open
  name: Data AVAX Supply EVM Chains API
  slug: open-ava-labs-evm-chains-api
- collection_type: open
  name: Data AVAX Supply EVM Contracts API
  slug: open-ava-labs-evm-contracts-api
- collection_type: open
  name: Data AVAX Supply EVM Transactions API
  slug: open-ava-labs-evm-transactions-api
- collection_type: open
  name: Data AVAX Supply Health Check API
  slug: open-ava-labs-health-check-api
- collection_type: open
  name: Data AVAX Supply Interchain Messaging API
  slug: open-ava-labs-interchain-messaging-api
- collection_type: open
  name: Data AVAX Supply L1 Validator Metrics API
  slug: open-ava-labs-l1-validator-metrics-api
- collection_type: open
  name: Data AVAX Supply Looking Glass API
  slug: open-ava-labs-looking-glass-api
- collection_type: open
  name: Data AVAX Supply NFTs API
  slug: open-ava-labs-nfts-api
- collection_type: open
  name: Data AVAX Supply Operations API
  slug: open-ava-labs-operations-api
- collection_type: open
  name: Data AVAX Supply platform API
  slug: open-ava-labs-platform-api
- collection_type: open
  name: Data AVAX Supply Primary Network API
  slug: open-ava-labs-primary-network-api
- collection_type: open
  name: Data AVAX Supply Primary Network Balances API
  slug: open-ava-labs-primary-network-balances-api
- collection_type: open
  name: Data AVAX Supply Primary Network Blocks API
  slug: open-ava-labs-primary-network-blocks-api
- collection_type: open
  name: Data AVAX Supply Primary Network Rewards API
  slug: open-ava-labs-primary-network-rewards-api
- collection_type: open
  name: Data AVAX Supply Primary Network Transactions API
  slug: open-ava-labs-primary-network-transactions-api
- collection_type: open
  name: Data AVAX Supply Primary Network UTXOs API
  slug: open-ava-labs-primary-network-utxos-api
- collection_type: open
  name: Data AVAX Supply Primary Network Vertices API
  slug: open-ava-labs-primary-network-vertices-api
- collection_type: open
  name: Data AVAX Supply Signature Aggregator API
  slug: open-ava-labs-signature-aggregator-api
- collection_type: open
  name: Data AVAX Supply Staking Information API
  slug: open-ava-labs-staking-information-api
- collection_type: open
  name: Data AVAX Supply Teleporter API
  slug: open-ava-labs-teleporter-api
- collection_type: open
  name: Data AVAX Supply Webhooks API
  slug: open-ava-labs-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ava-labs/capabilities/ava-labs-capability-edges.yml
  title: Ava Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/ava-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ava-labs/overlays/ava-labs-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ava-labs-platform-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://avalabs.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.avacloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.avacloud.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.avacloud.io/data-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.avacloud.io/data-api/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ava-labs
- group: company
  title: ''
  type: Blog
  url: https://www.avax.network/blog
- group: start
  title: ''
  type: SignUp
  url: https://avacloud.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avax.network
- group: operate
  href: https://artifacts.apis.io/ava-labs/changelog/ava-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ava-labs-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avalabs.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avalabs.org/privacy-policy
- group: agent
  href: https://artifacts.apis.io/ava-labs/llms/ava-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ava-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/ava-labs/packages/ava-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ava-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ava-labs/packages/ava-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/ava-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/ava-labs/cli/ava-labs-cli.yml
  title: ''
  type: CLI
  url: cli/ava-labs-cli.yml
- group: start
  href: https://artifacts.apis.io/ava-labs/sandbox/ava-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ava-labs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/mcp/ava-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ava-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/well-known/ava-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ava-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ava-labs/authentication/ava-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ava-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/conventions/ava-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ava-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/errors/ava-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ava-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/lifecycle/ava-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ava-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/conformance/ava-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ava-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/data-model/ava-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ava-labs-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ava-labs/security/ava-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ava-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ava-labs/agentic-access/ava-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ava-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ava-labs/asyncapi/ava-labs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ava-labs-webhooks.yml
created: '2026-07-17'
description: 'Ava Labs is the company behind Avalanche, a high-throughput, low-latency smart-contract blockchain platform. Through AvaCloud it ships a public developer surface for building on Avalanche and its L1s (subnets): a Data API (glacier-api.avax.network) for balances, tokens, transactions, blocks, NFTs and Interchain Messaging; a Metrics API for chain performance and staking analytics; a Webhooks API for real-time address-activity events; and standard JSON-RPC access to the Primary Network''s P-Chain, X-Chain and C-Chain. First-party SDKs (AvaCloud SDK for TypeScript, AvalancheJS, AvalancheGo in Go) and the Avalanche-CLI round out the toolchain. This profile was enriched from Ava Labs'' published OpenAPI specs and docs.'
image: https://avatars.githubusercontent.com/u/44277073?v=4
layout: provider
modified: '2026-07-18'
name: Ava Labs
nav: Providers
network: true
overview: 'Ava Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including AVAX Supply API, Chain Metrics API, Chain Throughput API, and 25 more. Tagged areas include Company, Cryptocurrency, Blockchain, Avalanche, and Web3.


  The Ava Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ava Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, changelog, CLI, and 24 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ava Labs API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 11
  slug: ava-labs-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.2
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ava-labs/ava-labs-2026-07-25T201903.png
security:
- kind: authentication
  name: Ava Labs Authentication
  slug: ava-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ava Labs Domain Security
  slug: ava-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Monitor addresses with AvaCloud webhooks
  slug: ava-labs-address-webhooks
- name: Pull chain and staking metrics
  slug: ava-labs-chain-metrics
- name: Look up an address's wallet portfolio and history
  slug: ava-labs-wallet-portfolio
slug: ava-labs
tags:
- Company
- Cryptocurrency
- Blockchain
- Avalanche
- Web3
- Data API
- Developer Platform
- Infrastructure
website: https://avalabs.org/
---
