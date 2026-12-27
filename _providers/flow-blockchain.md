---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Flow Agentic Access
  operation_count: 22
  slug: flow-blockchain-agentic-access
  summary_line: 22 operations · 2 acting
api_count: 1
apis:
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Accounts API from Flow — 4 operation(s) for accounts.
  name: Flow Accounts API
  slug: flow-blockchain-accounts-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Blocks API from Flow — 3 operation(s) for blocks.
  name: Flow Blocks API
  slug: flow-blockchain-blocks-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Collections API from Flow — 1 operation(s) for collections.
  name: Flow Collections API
  slug: flow-blockchain-collections-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Events API from Flow — 1 operation(s) for events.
  name: Flow Events API
  slug: flow-blockchain-events-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Execution Receipts API from Flow — 2 operation(s) for execution receipts.
  name: Flow Execution Receipts API
  slug: flow-blockchain-execution-receipts-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Execution Results API from Flow — 2 operation(s) for execution results.
  name: Flow Execution Results API
  slug: flow-blockchain-execution-results-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Network API from Flow — 1 operation(s) for network.
  name: Flow Network API
  slug: flow-blockchain-network-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The NodeVersionInfo API from Flow — 1 operation(s) for nodeversioninfo.
  name: Flow NodeVersionInfo API
  slug: flow-blockchain-nodeversioninfo-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Scripts API from Flow — 1 operation(s) for scripts.
  name: Flow Scripts API
  slug: flow-blockchain-scripts-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Subscribe events API from Flow — 1 operation(s) for subscribe events.
  name: Flow Subscribe events API
  slug: flow-blockchain-subscribe-events-api
- baseURL: https://rest-mainnet.onflow.org/v1
  baseurl_source: declared
  description: The Transactions API from Flow — 4 operation(s) for transactions.
  name: Flow Transactions API
  slug: flow-blockchain-transactions-api
artifact_total: 38
collections:
- collection_type: open
  name: Access Accounts API
  slug: open-flow-blockchain-accounts-api
- collection_type: open
  name: Access Accounts Blocks API
  slug: open-flow-blockchain-blocks-api
- collection_type: open
  name: Access Accounts Collections API
  slug: open-flow-blockchain-collections-api
- collection_type: open
  name: Access Accounts Events API
  slug: open-flow-blockchain-events-api
- collection_type: open
  name: Access Accounts Execution Receipts API
  slug: open-flow-blockchain-execution-receipts-api
- collection_type: open
  name: Access Accounts Execution Results API
  slug: open-flow-blockchain-execution-results-api
- collection_type: open
  name: Access Accounts Network API
  slug: open-flow-blockchain-network-api
- collection_type: open
  name: Access Accounts NodeVersionInfo API
  slug: open-flow-blockchain-nodeversioninfo-api
- collection_type: open
  name: Access Accounts Scripts API
  slug: open-flow-blockchain-scripts-api
- collection_type: open
  name: Access Accounts Subscribe events API
  slug: open-flow-blockchain-subscribe-events-api
- collection_type: open
  name: Access Accounts Transactions API
  slug: open-flow-blockchain-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/flow-blockchain/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/flow-blockchain/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flow-blockchain/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://flow.com
- group: agent
  href: https://artifacts.apis.io/flow-blockchain/agentic-access/flow-blockchain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flow-blockchain-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flow-blockchain/security/flow-blockchain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-blockchain-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://flow.com/blog
created: '2026-06-13'
description: Flow is a developer-friendly Layer 1 proof-of-stake blockchain built for consumer applications, NFTs, games, AI agents, and DeFi at scale. The Flow REST API (Access API) enables developers to query accounts, blocks, collections, events, and transactions, execute Cadence scripts, and submit signed transactions to the network. Flow supports both native Cadence smart contracts and EVM-compatible Solidity deployments.
examples:
- key_count: 6
  name: Account
  slug: account
- key_count: 4
  name: Block
  slug: block
- key_count: 5
  name: Event
  slug: event
- key_count: 9
  name: Submit Transaction
  slug: submit-transaction
- key_count: 13
  name: Transaction
  slug: transaction
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://developers.flow.com/img/flow-docs-logo.png
json_schemas:
- name: Account
  property_count: 6
  slug: account
- name: Block
  property_count: 5
  slug: block
- name: Event
  property_count: 5
  slug: event
- name: Transaction
  property_count: 13
  slug: transaction
jsonld:
- class_count: 30
  name: context Context
  property_count: 77
  slug: context
layout: provider
modified: '2026-09-16'
name: Flow
nav: Providers
network: true
overview: 'Flow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Blocks API, Collections API, and 8 more. Tagged areas include Blockchain, NFT, Games, DeFi, and Layer 1.


  The Flow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flow''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 3
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Flow — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: flow-blockchain-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 56.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flow-blockchain/flow-blockchain-2026-06-20T181322.png
security:
- kind: domain-security
  name: Flow Domain Security
  slug: flow-blockchain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flow-blockchain
tags:
- Blockchain
- NFT
- Games
- DeFi
- Layer 1
- Cadence
- Smart Contracts
- Web3
website: https://flow.com
---
