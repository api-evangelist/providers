---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Hiro Agentic Access
  operation_count: 159
  slug: hiro-agentic-access
  summary_line: 159 operations · 10 acting
api_count: 4
apis:
- description: REST API for Chainhook predicate registration and event streaming for Bitcoin and Stacks.
  name: Hiro Chainhooks API
  slug: chainhooks-api
- description: REST API to programmatically manage Hiro Platform devnets and chainhooks.
  name: Hiro Platform API
  slug: platform-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Read-only endpoints to obtain Stacks account details
  name: Hiro Accounts API
  slug: hiro-accounts-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Operations related to the Atlas global namespace.
  name: Hiro Atlas API
  slug: hiro-atlas-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 3
  description: The Blocks API from Hiro — 37 operation(s) for blocks.
  name: Hiro Blocks API
  slug: hiro-blocks-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 1
  description: The Blocks Proposals API from Hiro — 2 operation(s) for blocks proposals.
  name: Hiro Blocks Proposals API
  slug: hiro-blocks-proposals-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 1
  description: Read-only endpoints to obtain burn block details
  name: Hiro Burn Blocks API
  slug: hiro-burn-blocks-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Endpoints to request STX or BTC tokens (not possible on Mainnet)
  name: Hiro Faucets API
  slug: hiro-faucets-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 0
  description: Read-only endpoints to obtain fee details
  name: Hiro Fees API
  slug: hiro-fees-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: The Fungible Tokens API from Hiro — 1 operation(s) for fungible tokens.
  name: Hiro Fungible Tokens API
  slug: hiro-fungible-tokens-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 4
  description: Read-only endpoints to obtain network, Proof-of-Transfer, Stacking, STX token, and node information
  name: Hiro Info API
  slug: hiro-info-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints to obtain Mempool information
  name: Hiro Mempool API
  slug: hiro-mempool-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Endpoints related to Stacks block production and mining.
  name: Hiro Mining API
  slug: hiro-mining-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Read-only endpoints realted to the Blockchain Naming System on Stacks
  name: Hiro Names API
  slug: hiro-names-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Read-only endpoints to obtain non-fungible token details
  name: Hiro Non-Fungible Tokens API
  slug: hiro-non-fungible-tokens-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints to get information about the Proof of Transfer consensus mechanism
  name: Hiro Proof of Transfer API
  slug: hiro-proof-of-transfer-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Read-only endpoints to search for accounts, blocks, smart contracts, and transactions
  name: Hiro Search API
  slug: hiro-search-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: The Signers API from Hiro — 4 operation(s) for signers.
  name: Hiro Signers API
  slug: hiro-signers-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Read-only endpoints to obtain Clarity smart contract details
  name: Hiro Smart Contracts API
  slug: hiro-smart-contracts-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: Endpoints for interacting with StackerDB instances.
  name: Hiro StackerDB API
  slug: hiro-stackerdb-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  description: The Stacking API from Hiro — 4 operation(s) for stacking.
  name: Hiro Stacking API
  slug: hiro-stacking-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 2
  description: Read-only endpoints to obtain Stacking reward details
  name: Hiro Stacking Rewards API
  slug: hiro-stacking-rewards-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 2
  description: Service status endpoints
  name: Hiro Status API
  slug: hiro-status-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 1
  description: Token metadata endpoints
  name: Hiro Tokens API
  slug: hiro-tokens-api
- baseURL: https://api.mainnet.hiro.so
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints to obtain transaction details and to broadcast transactions to the network
  name: Hiro Transactions API
  slug: hiro-transactions-api
- baseURL: https://api.platform.hiro.so
  baseurl_source: declared
  description: Read-only endpoints to obtain microblocks details
  name: Hiro Micro Blocks API
  slug: hiro-micro-blocks-api
artifact_total: 57
collections:
- collection_type: open
  name: Signer Metrics Accounts API
  slug: open-hiro-accounts-api
- collection_type: open
  name: Signer Metrics Accounts Atlas API
  slug: open-hiro-atlas-api
- collection_type: open
  name: Signer Metrics Accounts Blocks API
  slug: open-hiro-blocks-api
- collection_type: open
  name: Signer Metrics Accounts Blocks Proposals API
  slug: open-hiro-blocks-proposals-api
- collection_type: open
  name: Signer Metrics Accounts Burn Blocks API
  slug: open-hiro-burn-blocks-api
- collection_type: open
  name: Signer Metrics Accounts Faucets API
  slug: open-hiro-faucets-api
- collection_type: open
  name: Signer Metrics Accounts Fees API
  slug: open-hiro-fees-api
- collection_type: open
  name: Signer Metrics Accounts Fungible Tokens API
  slug: open-hiro-fungible-tokens-api
- collection_type: open
  name: Signer Metrics Accounts Info API
  slug: open-hiro-info-api
- collection_type: open
  name: Signer Metrics Accounts Mempool API
  slug: open-hiro-mempool-api
- collection_type: open
  name: Signer Metrics Accounts Microblocks API
  slug: open-hiro-microblocks-api
- collection_type: open
  name: Signer Metrics Accounts Mining API
  slug: open-hiro-mining-api
- collection_type: open
  name: Signer Metrics Accounts Names API
  slug: open-hiro-names-api
- collection_type: open
  name: Signer Metrics Accounts Non-Fungible Tokens API
  slug: open-hiro-non-fungible-tokens-api
- collection_type: open
  name: Signer Metrics Accounts Proof of Transfer API
  slug: open-hiro-proof-of-transfer-api
- collection_type: open
  name: Signer Metrics Accounts Search API
  slug: open-hiro-search-api
- collection_type: open
  name: Signer Metrics Accounts Signers API
  slug: open-hiro-signers-api
- collection_type: open
  name: Signer Metrics Accounts Smart Contracts API
  slug: open-hiro-smart-contracts-api
- collection_type: open
  name: Signer Metrics Accounts StackerDB API
  slug: open-hiro-stackerdb-api
- collection_type: open
  name: Signer Metrics Accounts Stacking API
  slug: open-hiro-stacking-api
- collection_type: open
  name: Signer Metrics Accounts Stacking Rewards API
  slug: open-hiro-stacking-rewards-api
- collection_type: open
  name: Signer Metrics Accounts Status API
  slug: open-hiro-status-api
- collection_type: open
  name: Signer Metrics Accounts Tokens API
  slug: open-hiro-tokens-api
- collection_type: open
  name: Signer Metrics Accounts Transactions API
  slug: open-hiro-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/hiro/capabilities/hiro-capability-edges.yml
  title: Hiro Business Capability Map
  type: CapabilityMap
  url: capabilities/hiro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hiro/agentic-access/hiro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hiro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hiro/security/hiro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hiro/authentication/hiro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiro-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hiro.so/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hirosystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hiro-systems
- group: company
  title: ''
  type: Website
  url: https://www.hiro.so/
- group: commercial
  href: https://artifacts.apis.io/hiro/plans/hiro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hiro/rate-limits/hiro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hiro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hiro/finops/hiro-finops.yml
  title: ''
  type: FinOps
  url: finops/hiro-finops.yml
created: '2026-05-08'
description: Hiro builds developer tooling for Bitcoin and the Stacks layer. Provides REST APIs (Stacks Blockchain API, Token Metadata API, Signer Metrics API, Chainhooks API, Platform API), Stacks Node JSON-RPC, plus the Hiro Platform for managing devnets and chainhooks.
finops:
- has_sources: true
  method: generated
  name: Hiro Finops
  primary_unit: ''
  service_category: Web3
  slug: hiro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hiro.png
layout: provider
modified: '2026-05-08'
name: Hiro
nav: Providers
network: true
overview: 'Hiro publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Accounts API, Atlas API, Blocks API, and 23 more. Tagged areas include Web3, Blockchain, Bitcoin, Stacks, and sBTC.


  The Hiro catalog on APIs.io includes 1 Spectral governance ruleset.


  Hiro''s developer surface includes authentication, engineering blog, and 9 more developer resources.'
plans:
- name: Hiro Plans Pricing
  plan_count: 3
  slug: hiro-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Hiro Rate Limits
  slug: hiro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Hiro API Rules
  rule_count: 51
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 12
  slug: hiro-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.6
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hiro/hiro-2026-06-20T182757.png
security:
- kind: authentication
  name: Hiro Authentication
  slug: hiro-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hiro Domain Security
  slug: hiro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hiro
tags:
- Web3
- Blockchain
- Bitcoin
- Stacks
- sBTC
- Indexing
website: https://www.hiro.so/
---
