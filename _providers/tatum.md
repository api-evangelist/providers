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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tatum Agentic Access
  operation_count: 5
  slug: tatum-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: JSON-RPC over HTTPS to 130+ blockchain networks (Ethereum, Bitcoin, Solana, Polygon, BNB, Avalanche, Algorand, Tron, etc.).
  name: Tatum RPC Gateway
  slug: rpc-gateway
- description: REST API for indexed multi-chain blockchain data (balances, NFTs, tokens, transactions, blocks).
  name: Tatum Data API
  slug: data-api
- description: REST API for managing webhook subscriptions for blockchain events.
  name: Tatum Notifications API
  slug: notifications
- description: REST API for NFT minting, transfers, metadata, and ownership queries on multiple chains.
  name: Tatum NFT API
  slug: nft-api
- description: REST API to generate wallets, derive addresses, build/sign transactions across many chains.
  name: Tatum Wallet API
  slug: wallet-api
- description: REST API to deploy, invoke, and read smart contracts on EVM and other chains.
  name: Tatum Smart Contract API
  slug: smart-contract-api
- description: REST API for off-chain virtual account ledger with deposit address allocation, transfers, and reconciliation.
  name: Tatum Virtual Accounts (Ledger)
  slug: virtual-accounts
- baseURL: https://api.tatum.io/v3/blockchain/node/{chain}/{apiKey}
  baseurl_source: declared
  description: The Data API from Tatum — 4 operation(s) for data.
  name: Tatum Data API
  slug: tatum-data-api
- baseURL: https://api.tatum.io/v3/blockchain/node/{chain}/{apiKey}
  baseurl_source: declared
  description: The Rates API from Tatum — 1 operation(s) for rates.
  name: Tatum Rates API
  slug: tatum-rates-api
artifact_total: 21
collections:
- collection_type: open
  name: Tatum Data API
  slug: open-tatum-data-api
- collection_type: open
  name: Tatum Data Rates API
  slug: open-tatum-rates-api
- collection_type: open
  name: Tatum Data API
  slug: open-tatum
common:
- group: agent
  href: https://artifacts.apis.io/tatum/agentic-access/tatum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tatum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tatum/security/tatum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tatum-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tatum/security/tatum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tatum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tatum/authentication/tatum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tatum-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://tatum.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tatumio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tatumio
- group: company
  title: ''
  type: Website
  url: https://tatum.io/
- group: commercial
  href: https://artifacts.apis.io/tatum/plans/tatum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tatum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tatum/rate-limits/tatum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tatum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tatum/finops/tatum-finops.yml
  title: ''
  type: FinOps
  url: finops/tatum-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tatum.io/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tatumio/tatum-integration-skill
created: '2026-05-08'
description: Tatum is a multi-chain Web3 platform offering an RPC Gateway across 130+ blockchains, indexed Data APIs, Notifications/Webhooks, NFT/Wallet APIs, Smart Contract APIs, Virtual Accounts, and a Key Management System (KMS). Both REST and JSON-RPC interfaces are available.
finops:
- has_sources: true
  method: generated
  name: Tatum Finops
  primary_unit: ''
  service_category: Web3
  slug: tatum-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tatum.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tatum.io over HTTP; 7 tools listed.
  name: Tatum MCP Server
  slug: tatum
modified: '2026-05-08'
name: Tatum
nav: Providers
network: true
overview: 'Tatum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data API, Rates API, and 7 more. Tagged areas include Web3, Blockchain, RPC, Multi-Chain, and Wallets.


  The Tatum catalog on APIs.io includes 1 Spectral governance ruleset.


  Tatum''s developer surface includes authentication, engineering blog, and 11 more developer resources.'
plans:
- name: Tatum Plans Pricing
  plan_count: 5
  slug: tatum-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Tatum Rate Limits
  slug: tatum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Tatum API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: tatum-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 19.5
      score: 13.4
      weight: 0.15
    base: 32.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tatum/tatum-2026-06-20T194929.png
security:
- kind: authentication
  name: Tatum Authentication
  slug: tatum-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tatum Domain Security
  slug: tatum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Tatum Trust Center
  slug: tatum-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tatum
tags:
- Web3
- Blockchain
- RPC
- Multi-Chain
- Wallets
- NFT
website: https://tatum.io/
---
