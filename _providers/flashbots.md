---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Flashbots Agentic Access
  operation_count: 1
  slug: flashbots-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: JSON-RPC endpoint for submitting bundles and private transactions to the Flashbots block builder. Supports eth_sendBundle, eth_callBundle, eth_cancelBundle, eth_sendPrivateTransaction, eth_cancelPriva
  name: Flashbots Auction Relay (JSON-RPC)
  slug: auction-relay
- description: Sepolia testnet instance of the Flashbots Auction JSON-RPC relay for bundle submission and testing without mainnet ETH.
  name: Flashbots Auction Relay (Sepolia Testnet)
  slug: auction-relay-sepolia
- description: Public-facing Ethereum JSON-RPC endpoint that routes transactions through Flashbots' private mempool to provide frontrunning protection, potential MEV and gas refunds via MEV-Share, and failed transac
  name: Flashbots Protect RPC
  slug: protect-rpc
- description: Public API for the MEV-Share node, an open-source protocol that lets users, wallets, and apps internalize MEV. Users send private transactions to the node, which selectively shares orderflow with sear
  name: MEV-Share Node API
  slug: mev-share-node
- description: Public Flashbots-operated relay used by MEV-Boost middleware. Aggregates blocks from many builders and presents the most profitable one to the proposing validator. Used by validators running the open-
  name: MEV-Boost Relay
  slug: mev-boost-relay
- description: 'Single Unifying Auction for Value Expression - an Ethereum-native, MEV-aware, privacy-first encrypted mempool and decentralized block building network. Provides a testnet, SDKs, and reference clients '
  name: SUAVE
  slug: suave
- baseURL: https://relay.flashbots.net
  baseurl_source: declared
  description: The Flashbots Auction & MEV Share Relay (JSON RPC) API from Flashbots — 1 operation(s) for flashbots auction & mev share relay (json rpc).
  name: Flashbots Auction & MEV Share Relay (JSON RPC) API
  slug: flashbots-flashbots-auction-mev-share-relay-json-rpc-api
artifact_total: 17
collections:
- collection_type: open
  name: Flashbots Auction & MEV-Share Relay (JSON-RPC) Flashbots Auction & MEV Share Relay (JSON RPC) Flashbots Auction & MEV Share Relay (JSON RPC) Flashbots Auction & MEV Share Relay (JSON RPC) API
  slug: open-flashbots-flashbots-auction-mev-share-relay-json-rpc-api
- collection_type: open
  name: Flashbots Auction & MEV-Share Relay (JSON-RPC)
  slug: open-flashbots
common:
- group: commercial
  href: https://artifacts.apis.io/flashbots/plans/flashbots-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashbots-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flashbots/rate-limits/flashbots-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flashbots-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flashbots/finops/flashbots-finops.yml
  title: ''
  type: FinOps
  url: finops/flashbots-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flashbots/rpc-endpoint/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/flashbots/rpc-endpoint/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/flashbots/rpc-endpoint/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/flashbots/agentic-access/flashbots-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flashbots-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flashbots/security/flashbots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashbots-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flashbots/authentication/flashbots-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flashbots-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.flashbots.net
- group: start
  title: ''
  type: Portal
  url: https://docs.flashbots.net
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flashbots.net
- group: company
  title: ''
  type: Blog
  url: https://writings.flashbots.net
- group: build
  title: ''
  type: GitHub
  url: https://github.com/flashbots
- group: operate
  title: ''
  type: Forums
  url: https://collective.flashbots.net
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/flashbots
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/flashbots
- group: other
  title: ''
  type: Research
  url: https://www.flashbots.net/research
- group: commercial
  title: ''
  type: TermsOfService
  url: https://writings.flashbots.net/legal
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/flashbots/relay-specs/blob/a4e0a50d9d46bfe881fd74cc7e0db366371f4eed/.spectral.yml
created: '2026-05-23'
description: 'Flashbots is a research and development organization focused on mitigating the negative externalities of Maximal Extractable Value (MEV) on stateful blockchains, starting with Ethereum. Flashbots maintains and operates a set of public infrastructure: the Flashbots Auction JSON-RPC relay for bundle submission, Flashbots Protect RPC for private mempool transactions, the MEV-Share node and protocol for orderflow sharing, MEV-Boost middleware for validators, and SUAVE - an Ethereum-native, MEV-aware, privacy-first encrypted mempool.'
finops:
- has_sources: false
  method: generated
  name: Flashbots Finops
  primary_unit: ''
  service_category: API
  slug: flashbots-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flashbots.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flashbots.net over HTTP.
  name: Flashbots MCP Server
  slug: flashbots
modified: '2026-09-16'
name: Flashbots
nav: Providers
network: true
overview: 'Flashbots publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auction & MEV Share Relay (JSON RPC) API, and 6 more. Tagged areas include MEV, Ethereum, Blockchain, JSON-RPC, and Relay.


  The Flashbots catalog on APIs.io includes 1 Spectral governance ruleset.


  Flashbots'' developer surface includes authentication, developer portal, documentation, engineering blog, GitHub presence, and 15 more developer resources.'
plans:
- name: Flashbots Plans Pricing
  plan_count: 1
  slug: flashbots-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Flashbots Rate Limits
  slug: flashbots-rate-limits
rules:
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: Flashbots — relay specs rules
  rule_count: 2
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 0
  slug: flashbots-relay-specs-spectral-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: base
      contribution: -2.41
      facet: open_source
      score: 15.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.0
    catalog_earned_first_party: 15.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 45.5
    contract_quality: 60.0
    developer_ergonomics: 48.8
    discoverability: 68.3
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 15.0
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/flashbots/flashbots-2026-06-20T181301.png
security:
- kind: authentication
  name: Flashbots Authentication
  slug: flashbots-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flashbots Domain Security
  slug: flashbots-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: flashbots
tags:
- MEV
- Ethereum
- Blockchain
- JSON-RPC
- Relay
- MEV-Boost
- MEV-Share
- Flashbots Protect
- SUAVE
- Block Builders
- Validator
website: https://www.flashbots.net
---
