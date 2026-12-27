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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Infura Agentic Access
  operation_count: 1
  slug: infura-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://{network}.infura.io/v3/{apiKey}
  baseurl_source: declared
  description: Multi-chain JSON-RPC over HTTPS and WebSockets across 23+ networks (Ethereum, Linea, Polygon, Arbitrum, Optimism, Base, Avalanche, BNB, Scroll, Mantle, Blast, Starknet, etc.).
  name: Infura JSON-RPC API
  slug: json-rpc
- description: Solana JSON-RPC and WebSocket endpoints.
  name: Infura Solana JSON-RPC
  slug: solana-rpc
- description: REST API for EIP-1559 gas estimation, gas prices, and base-fee history across supported chains.
  name: Infura Gas API
  slug: gas-api
- description: REST API for pinning and retrieving content on IPFS.
  name: Infura IPFS API
  slug: ipfs
- description: REST API for NFT metadata, ownership, and collection data on EVM chains.
  name: Infura NFT API
  slug: nft-api
- baseURL: https://{network}.infura.io/v3/{apiKey}
  baseurl_source: declared
  description: The Infura (MetaMask Developer) JSON RPC API API from Infura — 1 operation(s) for infura (metamask developer) json rpc api.
  name: Infura (MetaMask Developer) JSON RPC API
  slug: infura-infura-metamask-developer-json-rpc-api-api
artifact_total: 16
asyncapis:
- description: AsyncAPI specification for Infura's (now MetaMask Developer Services) Ethereum-compatible WebSocket JSON-RPC subscription interface. Infura now defers its Ethereum reference documentation to the MetaM
  name: Infura (MetaMask Developer) WebSocket Subscription API
  slug: infura-asyncapi
collections:
- collection_type: open
  name: Infura (MetaMask Developer) JSON-RPC Infura (MetaMask Developer) JSON RPC API API
  slug: open-infura-infura-metamask-developer-json-rpc-api-api
- collection_type: open
  name: Infura (MetaMask Developer) JSON-RPC API
  slug: open-infura
common:
- group: agent
  href: https://artifacts.apis.io/infura/agentic-access/infura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/infura/security/infura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/infura/authentication/infura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infura-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/INFURA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infuraio
- group: company
  title: ''
  type: Website
  url: https://www.infura.io/
- group: commercial
  href: https://artifacts.apis.io/infura/plans/infura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/infura/rate-limits/infura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infura-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infura/finops/infura-finops.yml
  title: ''
  type: FinOps
  url: finops/infura-finops.yml
created: '2026-05-08'
description: Infura (now MetaMask Developer) is a Web3 RPC provider operated by ConsenSys/MetaMask offering JSON-RPC and REST APIs for 23+ blockchain networks including Ethereum, Linea, Polygon, Arbitrum, Optimism, Base, Avalanche, BNB, Solana, Starknet, plus IPFS and a Gas API. Backed by the Decentralized Infrastructure Network (DIN) for failover.
finops:
- has_sources: true
  method: generated
  name: Infura Finops
  primary_unit: ''
  service_category: Web3
  slug: infura-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infura.png
layout: provider
modified: '2026-09-16'
name: Infura
nav: Providers
network: true
overview: 'Infura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including JSON-RPC API, (MetaMask Developer) JSON RPC API, and 4 more. Tagged areas include Web3, Blockchain, RPC, Infrastructure, and MetaMask.


  The Infura catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Infura''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: Infura Plans Pricing
  plan_count: 4
  slug: infura-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Infura Rate Limits
  slug: infura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Infura — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: infura-asyncapi-spectral-rules
score:
  band: thin
  composite: 28.0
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
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.99
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/infura/infura-2026-06-20T183349.png
security:
- kind: authentication
  name: Infura Authentication
  slug: infura-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Infura Domain Security
  slug: infura-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: infura
tags:
- Web3
- Blockchain
- RPC
- Infrastructure
- MetaMask
- ConsenSys
- Real-Time
- Ethereum
website: https://www.infura.io/
---
