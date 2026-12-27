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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Meter Agentic Access
  operation_count: 28
  slug: meter-agentic-access
  summary_line: 28 operations · 11 acting
api_count: 1
apis:
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to account objects
  name: Meter Accounts API
  slug: meter-accounts-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to blocks
  name: Meter Blocks API
  slug: meter-blocks-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Debug utilities
  name: Meter Debug API
  slug: meter-debug-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to event & transfer logs
  name: Meter Logs API
  slug: meter-logs-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to node status info
  name: Meter Node API
  slug: meter-node-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to staking data
  name: Meter Staking API
  slug: meter-staking-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Subscribe interested subjects
  name: Meter Subscriptions API
  slug: meter-subscriptions-api
- baseURL: https://mainnet.meter.io
  baseurl_source: declared
  description: Access to transactions
  name: Meter Transactions API
  slug: meter-transactions-api
artifact_total: 23
asyncapis:
- description: 'Real-time WebSocket subscription channels of the Meter native node API, generated from the /subscriptions/* GET (websocket-upgrade) operations declared in the Meter RESTful OpenAPI (Meterest v1.2.2). '
  name: Meter Subscriptions (WebSocket)
  slug: meter-subscriptions-asyncapi
collections:
- collection_type: open
  name: Meterest Accounts API
  slug: open-meter-accounts-api
- collection_type: open
  name: Meterest Accounts Blocks API
  slug: open-meter-blocks-api
- collection_type: open
  name: Meterest Accounts Debug API
  slug: open-meter-debug-api
- collection_type: open
  name: Meterest Accounts Logs API
  slug: open-meter-logs-api
- collection_type: open
  name: Meterest Accounts Node API
  slug: open-meter-node-api
- collection_type: open
  name: Meterest Accounts Staking API
  slug: open-meter-staking-api
- collection_type: open
  name: Meterest Accounts Subscriptions API
  slug: open-meter-subscriptions-api
- collection_type: open
  name: Meterest Accounts Transactions API
  slug: open-meter-transactions-api
common:
- group: docs
  href: https://artifacts.apis.io/meter/openapi/_original/meter-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/meter-openapi-original.yml
- group: docs
  href: https://artifacts.apis.io/meter/asyncapi/meter-subscriptions-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/meter-subscriptions-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/meter/asyncapi/meter-subscriptions-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/meter-subscriptions-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/meter/agentic-access/meter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/meter/security/meter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meter-domain-security.yml
- group: build
  href: https://artifacts.apis.io/meter/packages/meter-packages.yml
  title: ''
  type: Packages
  url: packages/meter-packages.yml
- group: build
  href: https://artifacts.apis.io/meter/packages/meter-packages.yml
  title: ''
  type: SDKs
  url: packages/meter-packages.yml
- group: agent
  href: https://artifacts.apis.io/meter/mcp/meter-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/meter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meter/llms/meter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meter-llms.txt
- group: other
  href: https://artifacts.apis.io/meter/overlays/meter-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meter-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/meter/conventions/meter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meter-conventions.yml
- group: design
  href: https://artifacts.apis.io/meter/data-model/meter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meter-data-model.yml
- group: design
  href: https://artifacts.apis.io/meter/conformance/meter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meter-conformance.yml
- group: design
  href: https://artifacts.apis.io/meter/lifecycle/meter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meter-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/meter/lifecycle/meter-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/meter-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/meter/changelog/meter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meter-changelog.yml
- group: start
  href: https://artifacts.apis.io/meter/sandbox/meter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meter-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/meter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meter.io/developer-documentation/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meter.io/developer-documentation/meterify-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meter.io/developer-documentation/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meterio
- group: company
  title: ''
  type: Blog
  url: https://medium.com/meter-io
- group: operate
  title: ''
  type: Support
  url: https://forum.meter.io/
- group: start
  title: ''
  type: SignUp
  url: https://wallet.meter.io/
- group: company
  title: ''
  type: Website
  url: https://www.meter.io/
created: '2026-07-17'
description: Meter is a high-performance, EVM-compatible Layer-1 blockchain and cross-chain infrastructure network built for the Web3 economy, backed by General Catalyst and Pantera Capital. Its HotStuff-based hybrid PoV consensus delivers thousands of TPS with instant finality, MEV/censorship resistance, and a metastable gas currency (MTR) pegged to energy alongside the MTRG governance token. Developers reach Meter through a standard Ethereum JSON-RPC endpoint (rpc.meter.io) that works with web3.js, ethers.js, Hardhat, Remix and MetaMask, and through a native RESTful node API ("Meterest") covering accounts, blocks, transactions, event/transfer logs, node status, staking and WebSocket subscriptions. The Meter Passport bridge provides generic cross-chain messaging and asset transfer, and the meterify library gives a web3.js-style adaptor to the native API.
image: https://avatars.githubusercontent.com/u/50934298?v=4
layout: provider
modified: '2026-07-20'
name: Meter
nav: Providers
network: true
overview: 'Meter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Blocks API, Debug API, and 5 more. Tagged areas include Blockchain, Web3, Cryptocurrency, Layer 1, and EVM.


  The Meter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Meter''s developer surface includes changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, support, and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Meter API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 4
  slug: meter-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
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
    contract_governance: 18.2
    contract_quality: 45.8
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meter/meter-2026-08-07T172700.png
security:
- kind: domain-security
  name: Meter Domain Security
  slug: meter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Filter and stream Meter logs
  slug: meter-filter-logs
  url: https://artifacts.apis.io/meter/skills/meter-filter-logs.md
- name: Query a Meter account
  slug: meter-query-account
  url: https://artifacts.apis.io/meter/skills/meter-query-account.md
- name: Submit a Meter transaction
  slug: meter-submit-transaction
  url: https://artifacts.apis.io/meter/skills/meter-submit-transaction.md
slug: meter
tags:
- Blockchain
- Web3
- Cryptocurrency
- Layer 1
- EVM
- Cross-Chain Bridge
- Staking
- Developer Tools
- Real-Time
website: https://www.meter.io/
---
