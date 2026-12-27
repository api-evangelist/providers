---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: MetaLend Agentic Access
  operation_count: 17
  slug: metalend-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Machine-readable flow guide for AI agents — signing formats, wizard flows, and integration gotchas
  name: MetaLend AI Agent Guide API
  phrasing_intents:
  - id: getSkillMd
    intent: Read the AI agent flow guide
    question: What authentication flow and signing formats does MetaLend expect for AI agents?
  phrasing_ops: 1
  slug: metalend-ai-agent-guide-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Get challenge / verify challenge authentication
  name: MetaLend Auth API
  phrasing_intents:
  - id: createAuthChallenge
    intent: Issue a wallet challenge for SIWE signing
    question: How does a user sign in to MetaLend by signing a SIWE challenge?
  - id: verifyAuthChallenge
    intent: Verify a signed wallet challenge and issue a JWT
    question: How do I turn a signed SIWE challenge into a JWT?
  phrasing_ops: 2
  slug: metalend-auth-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Balance queries across pools and protocols
  name: MetaLend Balances API
  phrasing_intents:
  - id: getRebalancerBalances
    intent: Get rebalancer balances across protocols
    question: How much does my MetaLend rebalancer wallet hold across all protocols?
  - id: getBridgeBalances
    intent: Get bridge balances for a wallet
    question: What balances are sitting in the bridge for my wallet?
  phrasing_ops: 2
  slug: metalend-balances-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Deposit operations for rebalancing
  name: MetaLend Deposits API
  phrasing_intents:
  - id: createDeposit
    intent: Deposit funds into a DeFi protocol
    question: How do I move my funds into the best DeFi protocol on a given chain?
  - id: getDepositStatus
    intent: Check a deposit's status
    question: Has my deposit been processed yet?
  phrasing_ops: 2
  slug: metalend-deposits-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Protocol and pool information
  name: MetaLend Pools API
  phrasing_intents:
  - id: getPools
    intent: List DeFi rebalancing pools and yields
    question: Which DeFi protocols and tokens does MetaLend support for rebalancing?
  phrasing_ops: 1
  slug: metalend-pools-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Reward aggregation and claim data
  name: MetaLend Rewards API
  phrasing_intents:
  - id: getRewards
    intent: Get cross-protocol rewards for a wallet
    question: How much rebalancing reward is owed to my wallet?
  phrasing_ops: 1
  slug: metalend-rewards-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: The Services API from MetaLend — 1 operation(s) for services.
  name: MetaLend Services API
  phrasing_intents:
  - id: getV1Services
    intent: List MetaLend API services
    question: Which MetaLend API services are available and where are their docs?
  phrasing_ops: 1
  slug: metalend-services-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Transaction cost queries
  name: MetaLend Transaction Costs API
  phrasing_intents:
  - id: getTransactionCosts
    intent: Get gas and deposit costs per chain
    question: What is the gas fee and minimum deposit for a token on each chain?
  phrasing_ops: 1
  slug: metalend-transaction-costs-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: User rebalancer configuration management
  name: MetaLend User Configuration API
  phrasing_intents:
  - id: updateConfig
    intent: Configure rebalancing for a token
    question: How do I set up rebalancing for a token across Aave, Morpho and Euler?
  - id: getConfig
    intent: Get rebalancing config for a wallet
    question: What rebalancing configuration is set for my wallet?
  - id: getDefaultConfig
    intent: Get default pool config for a token
    question: What pools does the rebalancer default to for a token?
  phrasing_ops: 3
  slug: metalend-user-configuration-api
- baseURL: https://api.metalend.tech
  baseurl_source: declared
  description: Withdrawal operations from pools
  name: MetaLend Withdrawals API
  phrasing_intents:
  - id: createWithdrawal
    intent: Withdraw rebalancer-held funds to my wallet
    question: How do I pull tokens back from my rebalancer contract to my wallet?
  - id: getV1WithdrawalsByTrackingId
    intent: Check a withdrawal's status
    question: Has my rebalancer withdrawal gone through yet?
  - id: getWithdrawalVersion
    intent: Get the rebalancing withdrawal contract version
    question: Which version of the rebalancer contract do I need to sign withdrawals against?
  phrasing_ops: 3
  slug: metalend-withdrawals-api
artifact_total: 24
collections:
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide API
  slug: open-metalend-ai-agent-guide-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Auth API
  slug: open-metalend-auth-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Balances API
  slug: open-metalend-balances-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Deposits API
  slug: open-metalend-deposits-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Pools API
  slug: open-metalend-pools-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Rewards API
  slug: open-metalend-rewards-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Services API
  slug: open-metalend-services-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Transaction Costs API
  slug: open-metalend-transaction-costs-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide User Configuration API
  slug: open-metalend-user-configuration-api
- collection_type: open
  name: MetaLend Rebalancing AI Agent Guide Withdrawals API
  slug: open-metalend-withdrawals-api
common:
- group: agent
  href: https://artifacts.apis.io/metalend/agentic-access/metalend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metalend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metalend/authentication/metalend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metalend-authentication.yml
- group: auth
  href: https://artifacts.apis.io/metalend/security/metalend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metalend-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/metalend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/metalend/mcp/metalend-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metalend-mcp.yml
- group: design
  href: https://artifacts.apis.io/metalend/errors/metalend-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/metalend-error-codes.yml
- group: design
  href: https://artifacts.apis.io/metalend/conventions/metalend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metalend-conventions.yml
- group: design
  href: https://artifacts.apis.io/metalend/lifecycle/metalend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metalend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/metalend/conformance/metalend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metalend-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://metalend-inc.gitbook.io/litepaper/security-audits-with-sherlock
- group: design
  href: https://artifacts.apis.io/metalend/data-model/metalend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metalend-data-model.yml
- group: start
  href: https://artifacts.apis.io/metalend/sandbox/metalend-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/metalend-sandbox.yml
- group: other
  href: https://artifacts.apis.io/metalend/overlays/metalend-rebalancing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/metalend-rebalancing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/metalend/llms/metalend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metalend-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.metalend.tech
- group: docs
  title: ''
  type: Documentation
  url: https://metalend-inc.gitbook.io/litepaper
- group: docs
  title: ''
  type: APIReference
  url: https://api.metalend.tech/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://api.metalend.tech/SKILL.md
- group: commercial
  title: ''
  type: Pricing
  url: https://metalend-inc.gitbook.io/litepaper/metalend-litepaper/apy-and-fees
- group: operate
  title: ''
  type: Roadmap
  url: https://metalend-inc.gitbook.io/litepaper/metalend-litepaper/roadmap
- group: operate
  title: ''
  type: Support
  url: https://metalend-inc.gitbook.io/litepaper/metalend-litepaper/support
- group: company
  title: ''
  type: Blog
  url: https://medium.com/metalend
- group: start
  title: ''
  type: SignUp
  url: https://developer.metalend.tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metalend-inc.gitbook.io/litepaper/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metalend-inc.gitbook.io/litepaper/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/MetaLend_DeFi
- group: company
  title: ''
  type: Website
  url: https://metalend.tech/
- group: other
  href: https://artifacts.apis.io/metalend/compliance/metalend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metalend-compliance.yml
created: '2026-07-17'
description: 'MetaLend is a DeFi "earn and spend" platform that aggregates lending pools across protocols (Aave, Morpho, Euler) and chains (Base, Ethereum, Polygon, Arbitrum, Linea) behind a single cross-chain Rebalancing API. It continuously repositions user-approved, self-custodied capital into the best-yielding pools while keeping funds instantly spendable via a debit card. The API is notably agent-native: it serves an AI agent flow guide at GET /SKILL.md, ships SIWE challenge/verify JWT auth with EIP-191/EIP-712/EIP-3009 wallet signing, and gates its services directory behind an x402 (HTTP 402) micropayment in USDC on Base. Smart contracts are audited by Sherlock. Backed by Pantera Capital.'
image: https://d26nkljutfj8pz.cloudfront.net/images/metalend-share.png
layout: provider
modified: '2026-07-20'
name: MetaLend
nav: Providers
network: true
overview: 'MetaLend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI Agent Guide API, Auth API, Balances API, and 7 more. Tagged areas include Company, Cryptocurrency, DeFi, Lending, and Yield.


  The MetaLend catalog on APIs.io includes 1 Spectral governance ruleset.


  MetaLend''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, pricing, support, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: MetaLend API Rules
  rule_count: 71
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 8
  slug: metalend-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.36
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metalend/metalend-2026-08-07T172645.png
security:
- kind: authentication
  name: MetaLend Authentication
  slug: metalend-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: MetaLend Domain Security
  slug: metalend-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: metalend
tags:
- Company
- Cryptocurrency
- DeFi
- Lending
- Yield
- Rebalancing
- Web3
- Stablecoins
- Payments
- Agent-Native
- Blockchain
website: https://metalend.tech/
---
