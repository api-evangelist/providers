---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Litecoin Agentic Access
  operation_count: 61
  slug: litecoin-agentic-access
  summary_line: 61 operations · 2 acting
api_count: 3
apis:
- description: 'A real-time WebSocket API provided by Litecoin Space (litecoinspace.org) for subscribing to live Litecoin network events. Clients connect to the WebSocket endpoint and subscribe to channels including '
  name: Litecoin Space WebSocket API
  slug: litecoin-space-websocket-api
- baseURL: https://litecoinspace.org/api
  baseurl_source: contract
  description: Address lookup, transaction history, and UTXO endpoints
  name: Litecoin Addresses API
  slug: litecoin-addresses-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  description: Chain state information endpoints
  name: Litecoin Blockchain API
  slug: litecoin-blockchain-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  description: Block and header retrieval endpoints
  name: Litecoin Blocks API
  slug: litecoin-blocks-api
- baseURL: https://litecoinspace.org/api
  baseurl_source: contract
  conformant_ops: 2
  description: Fee estimation and recommendation endpoints
  name: Litecoin Fees API
  slug: litecoin-fees-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  description: Litecoin Core JSON-RPC 2.0 interface. All methods are accessed via a single POST endpoint using the method field to select the operation.
  name: Litecoin JSON-RPC API
  slug: litecoin-json-rpc-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  conformant_ops: 2
  description: Mempool state and contents endpoints
  name: Litecoin Mempool API
  slug: litecoin-mempool-api
- baseURL: https://litecoinspace.org/api
  baseurl_source: contract
  conformant_ops: 1
  description: Mining pool statistics, hashrate, and difficulty endpoints
  name: Litecoin Mining API
  slug: litecoin-mining-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  conformant_ops: 3
  description: Transaction retrieval endpoints
  name: Litecoin Transactions API
  slug: litecoin-transactions-api
- baseURL: http://localhost:9332
  baseurl_source: declared
  description: Unspent transaction output query endpoints
  name: Litecoin UTXO API
  slug: litecoin-utxo-api
artifact_total: 35
collections:
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses API
  slug: open-litecoin-addresses-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Blockchain API
  slug: open-litecoin-blockchain-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Blocks API
  slug: open-litecoin-blocks-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Fees API
  slug: open-litecoin-fees-api
- collection_type: open
  name: Litecoin Core Addresses JSON-RPC API
  slug: open-litecoin-json-rpc-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Mempool API
  slug: open-litecoin-mempool-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Mining API
  slug: open-litecoin-mining-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses Transactions API
  slug: open-litecoin-transactions-api
- collection_type: open
  name: Litecoin Core JSON-RPC Addresses UTXO API
  slug: open-litecoin-utxo-api
common:
- group: commercial
  href: https://artifacts.apis.io/litecoin/plans/litecoin-core-json-rpc.yml
  title: ''
  type: Plans
  url: plans/litecoin-core-json-rpc.yml
- group: operate
  href: https://artifacts.apis.io/litecoin/rate-limits/litecoin-core-json-rpc.yml
  title: ''
  type: RateLimits
  url: rate-limits/litecoin-core-json-rpc.yml
- group: commercial
  href: https://artifacts.apis.io/litecoin/finops/litecoin-core-json-rpc.yml
  title: ''
  type: FinOps
  url: finops/litecoin-core-json-rpc.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/litecoin-project/litecoin/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/litecoin/agentic-access/litecoin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/litecoin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/litecoin/security/litecoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/litecoin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/litecoin/authentication/litecoin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/litecoin-authentication.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/litecoin/refs/heads/main/json-ld/litecoin.json
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/litecoin-project
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/litecoin-foundation
- group: company
  title: ''
  type: Website
  url: https://litecoin.org
- group: company
  title: ''
  type: Blog
  url: https://blog.litecoin.org
- group: other
  title: ''
  type: Explorer
  url: https://litecoinspace.org
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/litecoin-project/litecoin
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/litecoin-project/litecoin/releases
created: '2026-06-14'
description: Litecoin is a peer-to-peer cryptocurrency network based on the Bitcoin protocol, offering faster block times (2.5 minutes) and lower transaction fees. It exposes a JSON-RPC interface via Litecoin Core for direct node interaction, a built-in unauthenticated REST interface for public blockchain queries, and a Litecoin Space block explorer REST and WebSocket API (mempool.space-compatible) for querying transactions, addresses, blocks, UTXO data, mempool state, and fee estimates.
finops:
- has_sources: false
  method: generated
  name: Litecoin Core Json Rpc
  primary_unit: ''
  service_category: ''
  slug: litecoin-core-json-rpc
  template: true
- has_sources: false
  method: generated
  name: Litecoin Core Rest
  primary_unit: ''
  service_category: ''
  slug: litecoin-core-rest
  template: true
- has_sources: false
  method: generated
  name: Litecoin Space Rest
  primary_unit: ''
  service_category: ''
  slug: litecoin-space-rest
  template: true
- has_sources: false
  method: generated
  name: Litecoin Space Websocket
  primary_unit: ''
  service_category: ''
  slug: litecoin-space-websocket
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/litecoin.png
layout: provider
modified: '2026-06-14'
name: Litecoin
nav: Providers
network: true
overview: 'Litecoin publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Addresses API, Blockchain API, Blocks API, and 7 more. Tagged areas include Cryptocurrency, Blockchain, Litecoin, LTC, and Payments.


  The Litecoin catalog on APIs.io includes 1 Spectral governance ruleset.


  Litecoin''s developer surface includes authentication, engineering blog, changelog, and 12 more developer resources.'
plans:
- name: Litecoin Core Json Rpc
  plan_count: 1
  slug: litecoin-core-json-rpc
- name: Litecoin Core Rest
  plan_count: 1
  slug: litecoin-core-rest
- name: Litecoin Space Rest
  plan_count: 2
  slug: litecoin-space-rest
- name: Litecoin Space Websocket
  plan_count: 2
  slug: litecoin-space-websocket
random_paper: 15
rate_limits:
- limit_count: 0
  name: Litecoin Core Json Rpc
  slug: litecoin-core-json-rpc
- limit_count: 0
  name: Litecoin Core Rest
  slug: litecoin-core-rest
- limit_count: 0
  name: Litecoin Space Rest
  slug: litecoin-space-rest
- limit_count: 0
  name: Litecoin Space Websocket
  slug: litecoin-space-websocket
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Litecoin API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: litecoin-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 22.1
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/litecoin/litecoin-2026-06-20T184600.png
security:
- kind: authentication
  name: Litecoin Authentication
  slug: litecoin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Litecoin Domain Security
  slug: litecoin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: litecoin
tags:
- Cryptocurrency
- Blockchain
- Litecoin
- LTC
- Payments
- Decentralized Finance
- Block Explorer
- JSON-RPC
website: https://litecoin.org
---
