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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Bitview Agentic Access
  operation_count: 108
  slug: bitview-space-agentic-access
  summary_line: 108 operations · 2 acting
api_count: 1
apis:
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Address balances, transaction history and UTXOs. Supports P2PKH, P2SH, P2WPKH, P2WSH, P2TR and P2A addresses, and P2PK public keys in hex (33 or 65 bytes). *[Mempool.space](https://mempool.space/docs/
  name: Bitview Addresses API
  slug: bitview-space-addresses-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: 'Blocks by hash or height: headers, transaction lists and raw block bytes. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*'
  name: Bitview Blocks API
  slug: bitview-space-blocks-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Fee estimation and projected mempool blocks. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: Bitview Fees API
  slug: bitview-space-fees-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Difficulty adjustments and BTC/USD price data. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: Bitview General API
  slug: bitview-space-general-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Mempool statistics, transaction IDs, fee histogram and recent transactions. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*
  name: Bitview Mempool API
  slug: bitview-space-mempool-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Mining statistics including pool distribution, hashrate, difficulty adjustments, block rewards, and fee rates across configurable time periods. *[Mempool.space](https://mempool.space/docs/api/rest) co
  name: Bitview Mining API
  slug: bitview-space-mining-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: 'On-chain BTC/USD price derived purely from round-dollar payment patterns in transaction outputs, with no external price feed. Payment activity is binned on a log scale, and a smoothed EMA over recent '
  name: Bitview Oracle API
  slug: bitview-space-oracle-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: Thousands of historical Bitcoin series across calendar, block and entity indexes, as JSON or CSV. Series are renamed only in releases, each rename listed in the changelog.
  name: Bitview Series API
  slug: bitview-space-series-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: API metadata, health monitoring, and OpenAPI specifications.
  name: Bitview Server API
  slug: bitview-space-server-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: 'BIP352 silent payments for light wallets: BlindBit oracle v1''s HTTP API (what spdk and Dana, Bull Bitcoin and blindbitd speak) under `/blindbit/mainnet/`, the public oracle''s paths, so a wallet switch'
  name: Bitview Silent Payments API
  slug: bitview-space-silent-payments-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: 'Transactions by txid: details, confirmation status, raw hex, merkle proofs and output spends. *[Mempool.space](https://mempool.space/docs/api/rest) compatible.*'
  name: Bitview Transactions API
  slug: bitview-space-transactions-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: UTXO Realized Price Distribution. For each (cohort, block) pair, supply is grouped by the price at which each UTXO was last moved. Distributions are reconstructed from the UTXO set's history on demand
  name: Bitview URPD API
  slug: bitview-space-urpd-api
- baseURL: https://bitview.space/api/
  baseurl_source: declared
  description: 'The UTXO set by creation height: what remains unspent of each block''s outputs after a block or a UTC day, and what a block or a day changed. Reconstructed from the UTXO set''s history on demand. Suppli'
  name: Bitview UTXO Set API
  slug: bitview-space-utxo-set-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/bitview-space/capabilities/bitview-space-capability-edges.yml
  title: Bitview Business Capability Map
  type: CapabilityMap
  url: capabilities/bitview-space-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitview-space/agentic-access/bitview-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitview-space-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitview-space/rules/bitview-space-rules.yml
  title: ''
  type: Spectral
  url: rules/bitview-space-rules.yml
- group: design
  href: https://artifacts.apis.io/bitview-space/json-ld/bitview-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitview-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitview-space/vocabulary/bitview-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitview-space-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bitview-space/data-model/bitview-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitview-space-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitview-space/errors/bitview-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitview-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitview-space/conformance/bitview-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitview-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitview-space/llms/bitview-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitview-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitview-space/well-known/bitview-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitview-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitview-space/hosts/bitview-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitview-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitview-space/vendors/bitview-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitview-space-vendors.yml
- group: build
  href: https://artifacts.apis.io/bitview-space/packages/bitview-space-packages.yml
  title: ''
  type: SDKs
  url: packages/bitview-space-packages.yml
- group: build
  href: https://artifacts.apis.io/bitview-space/packages/bitview-space-packages.yml
  title: ''
  type: Packages
  url: packages/bitview-space-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitview-space/security/bitview-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitview-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitview.space/
- group: docs
  title: ''
  type: APIReference
  url: https://bitview.space/api/
- group: operate
  title: ''
  type: Support
  url: https://bitview.space/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitview.space/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitview.space/terms/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bitview.space/.well-known/agent-skills/index.json
created: '2026-11-16'
description: Bitview provides a comprehensive Bitcoin data platform offering real‑time blockchain analytics, charting tools, and developer APIs. Users can explore blocks, transactions, mempool activity, fees, and various on‑chain metrics through a web UI and programmatic endpoints. The service is open‑source, licensed under MIT for code and CC BY‑4.0 for data, encouraging community contributions and transparent research. Bitview aims to empower developers, researchers, and enthusiasts with reliable, high‑quality Bitcoin data and visualizations.
image: https://bitview.space/assets/home/og.jpg
json_schemas:
- name: BlockFeeRatesEntry
  property_count: 9
  slug: bitview-space-block-fee-rates-entry
- name: BlockInfoV1
  property_count: 15
  slug: bitview-space-block-info-v1
- name: BlockTemplate
  property_count: 19
  slug: bitview-space-block-template
- name: DifficultyAdjustment
  property_count: 12
  slug: bitview-space-difficulty-adjustment
- name: OracleBlock
  property_count: 9
  slug: bitview-space-oracle-block
- name: Transaction
  property_count: 11
  slug: bitview-space-transaction
jsonld:
- class_count: 120
  name: Bitview Space Context
  property_count: 283
  slug: bitview-space-context
layout: provider
modified: '2026-11-16'
name: Bitview
nav: Providers
network: true
overview: 'Bitview publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Addresses API, Blocks API, Fees API, and 10 more. Tagged areas include Company.


  The Bitview catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bitview''s developer surface includes API reference, support, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Bitview API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 12
  slug: bitview-space-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.1
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Bitview Domain Security
  slug: bitview-space-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitview-space
tags:
- Company
website: https://bitview.space/
---
