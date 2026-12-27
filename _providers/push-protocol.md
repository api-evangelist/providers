---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: JavaScript/TypeScript SDK (@pushchain/core) for the Push Chain Universal Layer 1 blockchain. Exposes PushChain.initialize(signer, {network}) for client setup, pushChainClient.universal.sendTransaction
  name: Push Chain Core SDK
  slug: push-chain-sdk
- description: Push Chain is 100% EVM-compatible; developers can initialize standard Ethers v6 or Viem clients against Push Chain RPC endpoints without modifying existing Solidity ABIs, bytecodes, or on-chain logic.
  name: Push Chain EVM Client
  slug: push-chain-evm-client
- description: On-chain contract helpers deployed at 0x00000000000000000000000000000000000000eA (UEAFactory). getOriginForUEA(address) returns the UniversalAccountId and isUEA flag for any Push Chain address. getUEA
  name: Push Chain Contract Helpers (UEAFactory)
  slug: push-chain-contract-helpers
- description: Public testnet faucet at faucet.push.org for the Push Chain Donut Testnet. Delivers 1 PC (native gas token) per wallet address per 6 hours. Rate-limited and CAPTCHA-gated. Supports multi-chain testing
  name: Push Chain Testnet Faucet
  slug: push-chain-faucet
- description: 'React UI component library providing PushUniversalWalletProvider and PushUniversalAccountButton for abstracting wallet connection and universal signer creation in web applications. Supports MetaMask, '
  name: Push Chain UI Kit
  slug: push-chain-ui-kit
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/push-protocol/plans/push-protocol-plans.yml
  title: ''
  type: Plans
  url: plans/push-protocol-plans.yml
- group: auth
  href: https://artifacts.apis.io/push-protocol/security/push-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/push-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://push.org
- group: start
  title: ''
  type: Portal
  url: https://push.org/docs
- group: docs
  title: ''
  type: Documentation
  url: https://push.org/docs/chain
- group: start
  title: ''
  type: GettingStarted
  url: https://push.org/docs/chain/quickstart
- group: learn
  title: ''
  type: Tutorials
  url: https://push.org/docs/chain/tutorials
- group: other
  title: ''
  type: Faucet
  url: https://faucet.push.org
- group: commercial
  title: ''
  type: Pricing
  url: https://push.org
- group: operate
  title: ''
  type: RateLimits
  url: https://push.org/docs/chain/setup/faucets
- group: commercial
  title: ''
  type: FinOps
  url: https://push.org
- group: build
  title: ''
  type: Github
  url: https://github.com/pushchain
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/pushprotocol
- group: company
  title: ''
  type: Twitter
  url: https://x.com/pushprotocol
- group: company
  title: ''
  type: Blog
  url: https://push.org/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://push.org/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://push.org/privacy
- group: commercial
  href: https://artifacts.apis.io/push-protocol/terms/push-protocol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/push-protocol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/push-protocol/privacy/push-protocol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/push-protocol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/push-protocol/eligibility/push-protocol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/push-protocol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/push-protocol/ai-preferences/push-protocol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/push-protocol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/push-protocol/data-license/push-protocol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/push-protocol-data-license.yml
description: Push Protocol (formerly EPNS) is a Web3 communication and Layer 1 blockchain protocol that enables universal applications deployable once and accessible from any chain. Push Chain is the first true Universal Layer 1 blockchain offering 100% EVM compatibility, 4.2k TPS, 1-second native block time, and instant finality. The platform provides a JavaScript/TypeScript SDK (@pushchain/core) that wraps universal signing, cross-chain transaction routing, multichain execution, message signing, smart contract helpers, and utility functions. Developers can send universal transactions from Ethereum, Solana, BNB Chain, Base, and Arbitrum to Push Chain via a single SDK call, with fee abstraction allowing gas payment in any supported token (ETH, SOL, USDC, USDT). Push Chain also offers a testnet faucet (faucet.push.org) delivering 1 PC per address per 6 hours, and a UI Kit for React-based wallet and signer abstraction.
finops:
- has_sources: true
  method: generated
  name: Push Protocol Finops
  primary_unit: transaction
  service_category: Blockchain Infrastructure
  slug: push-protocol-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/push-protocol.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.push.org over HTTP; 4 tools listed.
  name: Push Protocol MCP Server
  slug: push-protocol
modified: '2026-06-13'
name: Push Protocol
nav: Providers
network: true
overview: 'Push Protocol is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Web3, Blockchain, Layer 1, Universal Apps, and Cross-Chain.


  Push Protocol''s developer surface includes developer portal, documentation, getting-started guide, pricing, GitHub presence, engineering blog, and 16 more developer resources.'
plans:
- name: Push Protocol Plans
  plan_count: 1
  slug: push-protocol-plans
random_paper: 15
rate_limits:
- limit_count: 3
  name: Push Protocol Rate Limits
  slug: push-protocol-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 71.7
    operational_transparency: 7.1
  previous_composite: 24.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/push-protocol/push-protocol-2026-06-20T192317.png
security:
- kind: domain-security
  name: Push Protocol Domain Security
  slug: push-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: push-protocol
tags:
- Web3
- Blockchain
- Layer 1
- Universal Apps
- Cross-Chain
- EVM
- Solana
- Notification
- Messaging
- Wallet Abstraction
- Fee Abstraction
- DeFi
website: https://push.org
---
