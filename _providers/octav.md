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
    cli: three_quarters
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Octav Agentic Access
  operation_count: 25
  slug: octav-agentic-access
  summary_line: 25 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Airdrop eligibility endpoints
  name: Octav Airdrops API
  phrasing_intents:
  - id: getAirdrop
    intent: Check airdrop eligibility for a Solana wallet
    question: Am I eligible for the airdrop on Solana?
  phrasing_ops: 1
  slug: octav-airdrops-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Token approval endpoints
  name: Octav Approvals API
  phrasing_intents:
  - id: getApprovals
    intent: Get token approvals for a wallet
    question: Which tokens has a wallet approved on a given chain?
  phrasing_ops: 1
  slug: octav-approvals-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Ethereum beacon chain validator endpoints — details, rewards, withdrawals, and deposits (mainnet only)
  name: Octav Beacon Validators API
  phrasing_intents:
  - id: getValidatorDetailsByIndex
    intent: Get a validator's balance and withdrawal key by index
    question: What balance does a validator have and when can it withdraw?
  - id: getValidatorDetailsByPubkey
    intent: Get a validator's state and balance
    question: What epoch is my validator at now?
  - id: getValidatorRewardsByIndex
    intent: Get a validator's rewards over a time range
    question: How much has a validator earned in rewards over a period?
  - id: getValidatorRewardsByPubkey
    intent: Get validator rewards by pubkey over a range
    question: How much has the validator with a given BLS pubkey earned in rewards over a period?
  - id: getValidatorWithdrawalsByIndex
    intent: List a validator's withdrawals by index
    question: Which withdrawals have been processed for a validator?
  - id: getValidatorWithdrawalsByPubkey
    intent: List withdrawals for a validator by pubkey
    question: Has the validator with this BLS pubkey received any withdrawals yet?
  - id: getValidatorDepositsByIndex
    intent: List a validator's deposits by index
    question: Which deposits were made to a validator?
  - id: getValidatorDepositsByPubkey
    intent: List a validator's deposits
    question: Which deposits were made to my validator?
  phrasing_ops: 8
  slug: octav-beacon-validators-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Blockchain network and protocol endpoints
  name: Octav Chains API
  phrasing_intents:
  - id: getChains
    intent: List supported blockchains
    question: Which blockchain networks does Octav support?
  - id: getProtocols
    intent: List DeFi protocols on a chain
    question: Which DeFi protocols are available on Ethereum?
  phrasing_ops: 2
  slug: octav-chains-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Resolve a contract address to its DeFi protocol
  name: Octav Contract Protocol API
  phrasing_intents:
  - id: getContractProtocol
    intent: Look up which DeFi protocol a contract belongs to
    question: Which DeFi protocol is a given contract address on?
  phrasing_ops: 1
  slug: octav-contract-protocol-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Credit balance endpoints
  name: Octav Credits API
  phrasing_intents:
  - id: getCredits
    intent: Check my API credit balance
    question: How many API credits do I have left?
  phrasing_ops: 1
  slug: octav-credits-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Net Asset Value endpoints
  name: Octav Nav API
  phrasing_intents:
  - id: getNav
    intent: Get the net asset value of an address
    question: What is the net asset value of a wallet address?
  phrasing_ops: 1
  slug: octav-nav-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Portfolio and holdings endpoints
  name: Octav Portfolio API
  phrasing_intents:
  - id: getPortfolio
    intent: Get portfolio holdings across wallets and DeFi
    question: How do I see all my wallet holdings across DeFi protocols?
  - id: getPortfolioAtBlock
    intent: Value a wallet's portfolio at a past block
    question: How do I value a wallet's holdings at a specific historical block?
  - id: getHistoricalPortfolio
    intent: Get a portfolio snapshot for a date
    question: How do I see a wallet's portfolio snapshot for a past date?
  phrasing_ops: 3
  slug: octav-portfolio-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Status check endpoints
  name: Octav Status API
  phrasing_intents:
  - id: getStatus
    intent: Check sync status for addresses
    question: Is my wallet address synced with the latest blockchain data?
  phrasing_ops: 1
  slug: octav-status-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Data synchronization endpoints
  name: Octav Sync API
  phrasing_intents:
  - id: syncWallet
    intent: Sync a wallet's transactions
    question: How do I get a wallet's transaction history into Octav?
  phrasing_ops: 1
  slug: octav-sync-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Token data endpoints
  name: Octav Tokens API
  phrasing_intents:
  - id: getTokenOverview
    intent: Get a token portfolio overview for a date
    question: What does a user hold across DeFi protocols on a given date?
  phrasing_ops: 1
  slug: octav-tokens-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Transaction history endpoints
  name: Octav Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Search a wallet's transaction history
    question: How do I see every transaction a wallet made on a blockchain?
  phrasing_ops: 1
  slug: octav-transactions-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Virtual user management and portfolio endpoints (Pro only)
  name: Octav Virtual Users API
  phrasing_intents:
  - id: listVirtualUsers
    intent: List my virtual users
    question: Which virtual users have I created in Octav Pro?
  - id: getVirtualUsersPortfolio
    intent: Get portfolios for virtual users
    question: How do I see the portfolio of a virtual user?
  phrasing_ops: 2
  slug: octav-virtual-users-api
- baseURL: https://api.octav.fi/v1
  baseurl_source: declared
  description: Wallet information endpoints
  name: Octav Wallet API
  phrasing_intents:
  - id: getWallet
    intent: Get a wallet's balance and info
    question: How much native and token balance does a wallet hold?
  phrasing_ops: 1
  slug: octav-wallet-api
artifact_total: 37
collections:
- collection_type: open
  name: Octav Airdrops API
  slug: open-octav-airdrops-api
- collection_type: open
  name: Octav Airdrops Approvals API
  slug: open-octav-approvals-api
- collection_type: open
  name: Octav Airdrops Beacon Validators API
  slug: open-octav-beacon-validators-api
- collection_type: open
  name: Octav Airdrops Chains API
  slug: open-octav-chains-api
- collection_type: open
  name: Octav Airdrops Contract Protocol API
  slug: open-octav-contract-protocol-api
- collection_type: open
  name: Octav Airdrops Credits API
  slug: open-octav-credits-api
- collection_type: open
  name: Octav Airdrops Nav API
  slug: open-octav-nav-api
- collection_type: open
  name: Octav Airdrops Portfolio API
  slug: open-octav-portfolio-api
- collection_type: open
  name: Octav Airdrops Status API
  slug: open-octav-status-api
- collection_type: open
  name: Octav Airdrops Sync API
  slug: open-octav-sync-api
- collection_type: open
  name: Octav Airdrops Tokens API
  slug: open-octav-tokens-api
- collection_type: open
  name: Octav Airdrops Transactions API
  slug: open-octav-transactions-api
- collection_type: open
  name: Octav Airdrops Virtual Users API
  slug: open-octav-virtual-users-api
- collection_type: open
  name: Octav Airdrops Wallet API
  slug: open-octav-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/octav/capabilities/octav-capability-edges.yml
  title: Octav Business Capability Map
  type: CapabilityMap
  url: capabilities/octav-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/octav/plans/octav-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octav-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://octav.fi/blog
- group: auth
  href: https://artifacts.apis.io/octav/security/octav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octav-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/octav/agentic-access/octav-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octav-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/octav/authentication/octav-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octav-authentication.yml
- group: docs
  href: https://artifacts.apis.io/octav/openapi/_original/octav-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/octav-openapi-original.json
- group: other
  href: https://artifacts.apis.io/octav/overlays/octav-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/octav-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/octav/mcp/octav-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/octav-mcp.yml
- group: build
  href: https://artifacts.apis.io/octav/packages/octav-packages.yml
  title: ''
  type: Packages
  url: packages/octav-packages.yml
- group: build
  href: https://artifacts.apis.io/octav/cli/octav-cli.yml
  title: ''
  type: CLI
  url: cli/octav-cli.yml
- group: agent
  href: https://artifacts.apis.io/octav/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/octav/llms/octav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octav-llms.txt
- group: design
  href: https://artifacts.apis.io/octav/conventions/octav-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octav-conventions.yml
- group: design
  href: https://artifacts.apis.io/octav/errors/octav-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/octav-problem-types.yml
- group: design
  href: https://artifacts.apis.io/octav/lifecycle/octav-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/octav-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/octav/conformance/octav-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octav-conformance.yml
- group: auth
  href: https://artifacts.apis.io/octav/conformance/octav-conformance.yml
  title: ''
  type: Compliance
  url: conformance/octav-conformance.yml
- group: design
  href: https://artifacts.apis.io/octav/data-model/octav-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octav-data-model.yml
- group: agent
  href: https://artifacts.apis.io/octav/well-known/octav-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octav-well-known.yml
- group: operate
  href: https://artifacts.apis.io/octav/changelog/octav-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octav-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.octav.fi/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.octav.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.octav.fi
- group: docs
  title: ''
  type: APIReference
  url: https://docs.octav.fi/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.octav.fi/api/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.octav.fi/api/pricing
- group: start
  title: ''
  type: SignUp
  url: https://data.octav.fi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octav.fi/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octav.fi/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Octav-Labs
- group: operate
  title: ''
  type: Support
  url: https://docs.octav.fi/docs/contact-us
- group: company
  title: ''
  type: Website
  url: https://octav.fi
- group: commercial
  href: https://artifacts.apis.io/octav/terms/octav-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octav-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/octav/privacy/octav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octav-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octav/eligibility/octav-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/octav-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/octav/ai-preferences/octav-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/octav-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/octav/data-license/octav-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/octav-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octav-labs/octav-api-skill
created: '2026-07-17'
description: Octav is a cryptocurrency portfolio intelligence platform that provides real-time, multi-chain portfolio data, transaction history, DeFi protocol positions, and historical snapshots across 65+ blockchain networks and 2M+ tokens. Its credit-based, read-only REST API lets developers and AI agents build portfolio dashboards, tax tools, NAV reporting, alerting, and analytics applications, with decoded DeFi positions (lending, LPs, staking, vaults, perps), Solana and EVM address support, Ethereum Beacon validator data, and drop-in migration guides from DeBank, Zerion, Zapper, Nansen, Covalent, and others. Octav is SOC 2 Type 1 & 2 certified and ships official MCP server, Rust CLI, and Agent Skill tooling. Backed by Speedinvest.
finops:
- has_sources: true
  method: derived
  name: Octav Finops
  primary_unit: credit package
  service_category: ''
  slug: octav-finops
  template: false
image: https://framerusercontent.com/images/mzciJN6fJmiKcfU39pZcq3Zn3z4.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 14 tools listed.
  name: Octav MCP Server
  slug: octav-api-mcp
modified: '2026-10-06'
name: Octav
nav: Providers
network: true
overview: 'Octav publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Airdrops API, Approvals API, Beacon Validators API, and 11 more. Tagged areas include Company, Cryptocurrency, Blockchain, Portfolio, and DeFi.


  The Octav catalog on APIs.io includes 1 Spectral governance ruleset.


  Octav''s developer surface includes engineering blog, authentication, CLI, changelog, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Octav Plans Pricing
  plan_count: 5
  slug: octav-plans-pricing
- name: Octav Price Estimates
  plan_count: 0
  slug: octav-price-estimates
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Octav API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: octav-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.73
      facet: regulatory
      mean: 19.5
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.81
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 55.5
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/octav/octav-2026-08-07T185936.png
security:
- kind: authentication
  name: Octav Authentication
  slug: octav-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Octav Domain Security
  slug: octav-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: octav-api
  slug: octav-api-skill
  url: https://artifacts.apis.io/octav/skills/octav-api-skill.md
slug: octav
tags:
- Company
- Cryptocurrency
- Blockchain
- Portfolio
- DeFi
- Analytics
- Web3
- Financial Data
- Wallets
website: https://octav.fi
---
