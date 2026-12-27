---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://rpc.cosmos.network
  baseurl_source: declared
  description: ABCI APIs
  name: Tendermint ABCI API
  slug: tendermint-abci-api
- baseURL: https://rpc.cosmos.network
  baseurl_source: declared
  description: Informations about the node APIs
  name: Tendermint Info API
  slug: tendermint-info-api
- baseURL: https://rpc.cosmos.network
  baseurl_source: declared
  description: Transactions broadcast APIs
  name: Tendermint Tx API
  slug: tendermint-tx-api
- baseURL: https://rpc.cosmos.network
  baseurl_source: declared
  description: Unsafe APIs
  name: Tendermint Unsafe API
  slug: tendermint-unsafe-api
- baseURL: https://rpc.cosmos.network
  baseurl_source: declared
  description: Subscribe/unsubscribe are reserved for websocket events.
  name: Tendermint Websocket API
  slug: tendermint-websocket-api
artifact_total: 17
asyncapis:
- description: ''
  name: Tendermint Events Webhooks
  slug: tendermint-events-webhooks
collections:
- collection_type: open
  name: Tendermint RPC ABCI API
  slug: open-tendermint-abci-api
- collection_type: open
  name: Tendermint RPC ABCI Info API
  slug: open-tendermint-info-api
- collection_type: open
  name: Tendermint RPC ABCI Tx API
  slug: open-tendermint-tx-api
- collection_type: open
  name: Tendermint RPC ABCI Unsafe API
  slug: open-tendermint-unsafe-api
- collection_type: open
  name: Tendermint RPC ABCI Websocket API
  slug: open-tendermint-websocket-api
common:
- group: other
  href: https://artifacts.apis.io/tendermint/overlays/tendermint-rpc-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tendermint-rpc-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tendermint/security/tendermint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendermint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tendermint.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tendermint.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tendermint.com/master/rpc/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tendermint.com/master/introduction/quick-start.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tendermint
- group: company
  title: ''
  type: Blog
  url: https://medium.com/tendermint
- group: operate
  title: ''
  type: Support
  url: https://forum.cosmos.network/c/tendermint
- group: build
  href: https://artifacts.apis.io/tendermint/packages/tendermint-packages.yml
  title: ''
  type: Packages
  url: packages/tendermint-packages.yml
- group: build
  href: https://artifacts.apis.io/tendermint/packages/tendermint-packages.yml
  title: ''
  type: SDKs
  url: packages/tendermint-packages.yml
- group: build
  href: https://artifacts.apis.io/tendermint/cli/tendermint-cli.yml
  title: ''
  type: CLI
  url: cli/tendermint-cli.yml
- group: agent
  href: https://artifacts.apis.io/tendermint/mcp/tendermint-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tendermint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tendermint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tendermint/llms/tendermint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tendermint-llms.txt
- group: auth
  href: https://artifacts.apis.io/tendermint/authentication/tendermint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tendermint-authentication.yml
- group: design
  href: https://artifacts.apis.io/tendermint/conventions/tendermint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tendermint-conventions.yml
- group: design
  href: https://artifacts.apis.io/tendermint/errors/tendermint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tendermint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tendermint/data-model/tendermint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tendermint-data-model.yml
- group: design
  href: https://artifacts.apis.io/tendermint/conformance/tendermint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tendermint-conformance.yml
- group: design
  href: https://artifacts.apis.io/tendermint/lifecycle/tendermint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tendermint-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tendermint/lifecycle/tendermint-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tendermint-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tendermint/changelog/tendermint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tendermint-changelog.yml
- group: design
  href: https://artifacts.apis.io/tendermint/asyncapi/tendermint-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tendermint-events-webhooks.yml
- group: other
  href: https://artifacts.apis.io/tendermint/grpc/tendermint-abci.proto
  title: ''
  type: Protobuf
  url: grpc/tendermint-abci.proto
- group: auth
  href: https://artifacts.apis.io/tendermint/security/tendermint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tendermint-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/tendermint/tendermint/blob/main/SECURITY.md
created: '2026-07-17'
description: Tendermint is a core contributor to the Cosmos Network and the original developer of Tendermint Core, a best-in-class Byzantine Fault Tolerant (BFT) consensus engine for state-machine replication, alongside the Cosmos SDK blockchain application framework and the IBC inter-blockchain communication protocol. Its primary developer-facing API is the Tendermint RPC — a JSONRPC 2.0 interface (also exposed as a REST-URI form and over websockets) for querying chain state, blocks, transactions and validators, and broadcasting transactions to a node. Tendermint Core has since been renamed to CometBFT, which is the actively maintained successor.
image: https://raw.githubusercontent.com/api-evangelist/tendermint/main/apis.yml
layout: provider
modified: '2026-07-21'
name: Tendermint
nav: Providers
network: true
overview: 'Tendermint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including ABCI API, Info API, Tx API, and 2 more. Tagged areas include Company, Infrastructure, Blockchain, Consensus, and Cosmos.


  The Tendermint catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tendermint''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tendermint API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: tendermint-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 39.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.5
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 41.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tendermint/tendermint-2026-08-17T082310.png
security:
- kind: authentication
  name: Tendermint Authentication
  slug: tendermint-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Tendermint Domain Security
  slug: tendermint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tendermint Vulnerability Disclosure
  slug: tendermint-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: Broadcast and track a transaction
  slug: tendermint-broadcast-and-track-transaction
  url: https://artifacts.apis.io/tendermint/skills/tendermint-broadcast-and-track-transaction.md
- name: Query Tendermint chain state
  slug: tendermint-query-chain-state
  url: https://artifacts.apis.io/tendermint/skills/tendermint-query-chain-state.md
slug: tendermint
tags:
- Company
- Infrastructure
- Blockchain
- Consensus
- Cosmos
- Web3
- JSON-RPC
- Node
website: https://tendermint.com
---
