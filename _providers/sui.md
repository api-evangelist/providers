---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Sui Agentic Access
  operation_count: 56
  slug: sui-agentic-access
  summary_line: 56 operations · 56 acting
api_count: 1
apis:
- description: 'A generally available RPC service for flexible reads, transaction submission, and simulation backed by the Sui General-Purpose Indexer, Consistent Store, full nodes, and Archival Service. Best suited '
  name: Sui GraphQL RPC
  slug: sui-graphql-rpc
- description: The legacy JSON-RPC API for interacting with Sui full nodes, providing methods for querying objects, transactions, checkpoints, events, balances, and coin metadata. This interface is deprecated and wi
  name: Sui JSON-RPC API (Deprecated)
  slug: sui-json-rpc-api-deprecated
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The Coin Query API API from Sui — 6 operation(s) for coin query api.
  name: Sui Coin Query API
  slug: sui-coin-query-api-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: Extended query methods (suix_ prefix)
  name: Sui Extended API
  slug: sui-extended-api-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The Governance Read API API from Sui — 6 operation(s) for governance read api.
  name: Sui Governance Read API
  slug: sui-governance-read-api-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The Move Utils API from Sui — 5 operation(s) for move utils.
  name: Sui Move Utils API
  slug: sui-move-utils-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The PubSub API from Sui — 2 operation(s) for pubsub.
  name: Sui PubSub API
  slug: sui-pubsub-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: Methods for reading blockchain state
  name: Sui Read API
  slug: sui-read-api-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The Transaction Builder API API from Sui — 13 operation(s) for transaction builder api.
  name: Sui Transaction Builder API
  slug: sui-transaction-builder-api-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: The Websocket API from Sui — 2 operation(s) for websocket.
  name: Sui Websocket API
  slug: sui-websocket-api
- baseURL: https://fullnode.mainnet.sui.io:443
  baseurl_source: declared
  description: Methods for submitting transactions
  name: Sui Write API
  slug: sui-write-api-api
artifact_total: 42
collections:
- collection_type: open
  name: Sui JSON-RPC Coin Query API API
  slug: open-sui-coin-query-api-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Extended API API
  slug: open-sui-extended-api-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Governance Read API API
  slug: open-sui-governance-read-api-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Move Utils API
  slug: open-sui-move-utils-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API PubSub API
  slug: open-sui-pubsub-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Read API API
  slug: open-sui-read-api-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Transaction Builder API API
  slug: open-sui-transaction-builder-api-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Websocket API
  slug: open-sui-websocket-api
- collection_type: open
  name: Sui JSON-RPC Coin Query API Write API API
  slug: open-sui-write-api-api
common:
- group: agent
  href: https://artifacts.apis.io/sui/agentic-access/sui-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sui-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sui/security/sui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sui-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/sui/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/sui/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/sui/refs/heads/main/finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://sui.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sui.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/MystenLabs/sui
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mystenlabs.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mystenlabs.com/legal/terms
- group: company
  title: ''
  type: Blog
  url: https://blog.sui.io
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sui
- group: operate
  title: ''
  type: Forums
  url: https://forums.sui.io
- group: other
  title: ''
  type: X
  url: https://x.com/SuiNetwork
- group: build
  title: ''
  type: SDKs
  url: https://sdk.mystenlabs.com/sui/clients
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sui.io/references/sui-api/beta-graph-ql/
- group: docs
  title: ''
  type: MigrationGuide
  url: https://docs.sui.io/references/sui-api/json-rpc-migration
created: '2026-06-13'
description: Sui is a next-generation Move-based blockchain developed by Mysten Labs, designed for high throughput, low latency, and an asset-oriented programming model. It provides gRPC, GraphQL, and legacy JSON-RPC interfaces for querying objects, transactions, checkpoints, events, and balances on the Sui network. The gRPC API is the current recommended interface, replacing the deprecated JSON-RPC, while GraphQL RPC offers flexible reads for frontends and dashboards.
examples:
- key_count: 40
  name: All Methods
  slug: all-methods
- key_count: 3
  name: Checkpoints
  slug: checkpoints
- key_count: 5
  name: Coins
  slug: coins
- key_count: 2
  name: Events
  slug: events
- key_count: 5
  name: Move
  slug: move
- key_count: 6
  name: Objects
  slug: objects
- key_count: 3
  name: Staking
  slug: staking
- key_count: 7
  name: Transactions
  slug: transactions
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: 'The Sui GraphQL RPC is a generally available read/write interface for the Sui blockchain, backed by the Sui General-Purpose Indexer, Consistent Store, full nodes, and Archival Service. It exposes the '
  name: Sui GraphQL API
  slug: sui-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sui.png
json_schemas:
- name: Balance
  property_count: 5
  slug: Balance
- name: Checkpoint
  property_count: 11
  slug: Checkpoint
- name: Coin
  property_count: 6
  slug: Coin
- name: CommitteeInfo
  property_count: 2
  slug: CommitteeInfo
- name: DelegatedStake
  property_count: 3
  slug: DelegatedStake
- name: TransactionBlockResponse
  property_count: 12
  slug: TransactionBlockResponse
- name: Sui JSON-RPC Schemas
  property_count: 0
  slug: sui-schemas
layout: provider
modified: '2026-09-16'
name: Sui
nav: Providers
network: true
overview: 'Sui publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Coin Query API, Extended API, Governance Read API, and 8 more. Tagged areas include Blockchain, Move, Web3, Cryptocurrency, and Smart Contracts.


  The Sui catalog on APIs.io includes 1 Spectral governance ruleset.


  Sui''s developer surface includes documentation, GitHub presence, engineering blog, changelog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Sui — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: sui-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 56.2
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sui/sui-2026-06-20T194741.png
security:
- kind: domain-security
  name: Sui Domain Security
  slug: sui-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sui
tags:
- Blockchain
- Move
- Web3
- Cryptocurrency
- Smart Contracts
- Sui
website: https://sui.io
---
