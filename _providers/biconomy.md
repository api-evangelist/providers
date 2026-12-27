---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Biconomy Agentic Access
  operation_count: 6
  slug: biconomy-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 2
apis:
- description: Biconomy's open-source ERC-4337 TypeScript Bundler. Implements eth_sendUserOperation, eth_estimateUserOperationGas, eth_getUserOperationByHash, eth_getUserOperationReceipt, and eth_supportedEntryPoint
  name: Biconomy Bundler API
  slug: biconomy-bundler-api
- description: ERC-4337 paymaster service that fronts gas on behalf of end users so dApps can offer gasless UX. Two modes — full sponsorship (developer pays gas, post-paid invoiced monthly) and pay-in-tokens (user p
  name: Biconomy Sponsorship Paymaster
  slug: biconomy-sponsorship-paymaster
- description: Nexus is Biconomy's ERC-7579 modular smart contract account, audited by CodeHawks-Cyfrin (Sept 2024), Spearbit (Oct/Nov 2024), Zenith (Mar 2025), and Pashov (Mar 2025), and pre-deployed across 20+ EVM
  name: Biconomy Nexus Smart Account
  slug: biconomy-nexus-smart-account
- description: Smart Sessions is a delegated-execution framework layered on Nexus. A session key is granted a scoped set of policies (Sudo, Universal Action, Time Range, Usage Limit) that bound what an agent or auto
  name: Biconomy Smart Sessions API
  slug: biconomy-smart-sessions-api
- description: AbstractJS (@biconomy/abstractjs) is Biconomy's TypeScript-first SDK with a Viem-inspired API. Wraps the Supertransaction API and Nexus smart account operations, exposing createMeeClient, getQuote, ex
  name: Biconomy AbstractJS SDK
  slug: biconomy-abstractjs-sdk
- baseURL: https://api.biconomy.io
  baseurl_source: declared
  description: The instructions API from Biconomy — 2 operation(s) for instructions.
  name: Biconomy Instructions API
  phrasing_intents:
  - id: hyperliquidDeposit
    intent: Build deposit instructions to Hyperliquid
    question: How do I deposit USDC from Arbitrum into Hyperliquid?
  - id: buildCcip
    intent: Build cross-chain token bridge instructions
    question: How do I bridge tokens from one chain to another with CCIP?
  phrasing_ops: 2
  slug: biconomy-instructions-api
- baseURL: https://api.biconomy.io
  baseurl_source: declared
  description: The mee API from Biconomy — 1 operation(s) for mee.
  name: Biconomy Mee API
  phrasing_intents:
  - id: getOrchestrator
    intent: Get MEE orchestrator addresses
    question: What are the MEE orchestrator addresses for my wallet on each chain?
  - id: upgrade
    intent: Quote an MEE account upgrade
    question: How much will it cost to upgrade my Nexus accounts to v2.2.1?
  phrasing_ops: 2
  slug: biconomy-mee-api
- baseURL: https://api.biconomy.io
  baseurl_source: declared
  description: The root API from Biconomy — 2 operation(s) for root.
  name: Biconomy Root API
  phrasing_intents:
  - id: quote
    intent: Compose and quote a multichain supertransaction
    question: How do I get a quote for a multichain transaction before sending it?
  - id: execute
    intent: Execute a signed supertransaction
    question: How do I submit a signed multichain transaction for execution?
  phrasing_ops: 2
  slug: biconomy-root-api
- description: GET /api/public/projects/me/supertransactions returns a project's full supertransaction history for reporting, reconciliation and gas-spend accounting. Each item carries the supertransaction hash, exe
  name: Biconomy Dashboard Public API
  slug: biconomy-dashboard-public-api
- description: 'Status and tracking surface for a submitted supertransaction. GET /v1/explorer/{supertxHash} returns the terminal execution state (SUCCESS, FAILED) with execution details, authenticated with the same '
  name: Biconomy MEE Explorer API
  slug: biconomy-mee-explorer-api
artifact_total: 32
collections:
- collection_type: open
  name: Supertransaction instructions API
  slug: open-biconomy-instructions-api
- collection_type: open
  name: Supertransaction instructions mee API
  slug: open-biconomy-mee-api
- collection_type: open
  name: Supertransaction instructions root API
  slug: open-biconomy-root-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.biconomy.io/
- group: agent
  href: https://artifacts.apis.io/biconomy/agentic-access/biconomy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/biconomy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/biconomy/security/biconomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biconomy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/biconomy/authentication/biconomy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/biconomy-authentication.yml
- group: start
  title: Biconomy
  type: Portal
  url: https://www.biconomy.io
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.biconomy.io
- group: docs
  title: LLMs.txt Index
  type: Documentation
  url: https://docs.biconomy.io/llms.txt
- group: other
  title: Biconomy Dashboard
  type: Dashboard
  url: https://dashboard.biconomy.io
- group: other
  title: MEEScan Explorer
  type: Explorer
  url: https://meescan.biconomy.io
- group: build
  title: bcnmy GitHub Organization
  type: SourceCode
  url: https://github.com/bcnmy
- group: build
  title: Nexus Smart Account
  type: SourceCode
  url: https://github.com/bcnmy/nexus
- group: build
  title: AbstractJS SDK
  type: SourceCode
  url: https://github.com/bcnmy/abstractjs
- group: build
  title: 4337 TypeScript Bundler
  type: SourceCode
  url: https://github.com/bcnmy/bundler
- group: build
  title: Biconomy Paymasters
  type: SourceCode
  url: https://github.com/bcnmy/biconomy-paymasters
- group: build
  title: MEE Contracts
  type: SourceCode
  url: https://github.com/bcnmy/mee-contracts
- group: build
  title: Cross-chain Supertransaction Contracts
  type: SourceCode
  url: https://github.com/bcnmy/stx-contracts
- group: build
  title: ERC-8211 Contracts
  type: SourceCode
  url: https://github.com/bcnmy/erc8211-contracts
- group: build
  title: 4337 Gas Estimations SDK
  type: SourceCode
  url: https://github.com/bcnmy/entry-point-gas-estimations
- group: build
  title: Smart Sessions Intents Demo
  type: SourceCode
  url: https://github.com/bcnmy/session-permissioned-intents
- group: docs
  title: Awesome Biconomy
  type: Documentation
  url: https://github.com/bcnmy/awesome-biconomy
- group: build
  title: '@biconomy/abstractjs on npm'
  type: SDKs
  url: https://www.npmjs.com/package/@biconomy/abstractjs
- group: docs
  title: AbstractJS SDK Reference
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference
- group: docs
  title: Account Functions
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/account
- group: docs
  title: Client Methods
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/client
- group: docs
  title: Instructions
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/instructions
- group: docs
  title: Runtime Functions
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/runtime
- group: docs
  title: Conditions
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/conditions
- group: docs
  title: Smart Sessions API
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/sessions
- group: docs
  title: Utilities
  type: Documentation
  url: https://docs.biconomy.io/sdk-reference/utilities
- group: docs
  title: Wallet Integrations
  type: Documentation
  url: https://docs.biconomy.io/wallet-integrations
- group: docs
  title: Privy Integration
  type: Documentation
  url: https://docs.biconomy.io/wallet-integrations/privy/api
- group: docs
  title: Turnkey Integration
  type: Documentation
  url: https://docs.biconomy.io/wallet-integrations/turnkey/api
- group: docs
  title: Para Integration
  type: Documentation
  url: https://docs.biconomy.io/wallet-integrations/para/api
- group: docs
  title: External Wallets Integration
  type: Documentation
  url: https://docs.biconomy.io/wallet-integrations/external-wallets/api
- group: docs
  title: Swaps and Trading
  type: Documentation
  url: https://docs.biconomy.io/swaps-trading
- group: docs
  title: Gasless Swap
  type: Documentation
  url: https://docs.biconomy.io/swaps-trading/gasless-swap
- group: docs
  title: Cross-Chain Swap
  type: Documentation
  url: https://docs.biconomy.io/swaps-trading/cross-chain-swap
- group: docs
  title: Limit Orders
  type: Documentation
  url: https://docs.biconomy.io/swaps-trading/limit-order
- group: docs
  title: Zaps (DeFi Vaults)
  type: Documentation
  url: https://docs.biconomy.io/zaps
- group: docs
  title: Agents and Automation
  type: Documentation
  url: https://docs.biconomy.io/agents-automation
- group: docs
  title: Gasless Apps
  type: Documentation
  url: https://docs.biconomy.io/gasless-apps
- group: docs
  title: Sponsorship
  type: Documentation
  url: https://docs.biconomy.io/gasless-apps/sponsorship
- group: docs
  title: Pay In Tokens
  type: Documentation
  url: https://docs.biconomy.io/gasless-apps/pay-in-tokens
- group: docs
  title: Contracts and Audits
  type: Documentation
  url: https://docs.biconomy.io/contracts-and-audits
- group: docs
  title: Supported Chains
  type: Documentation
  url: https://docs.biconomy.io/contracts-and-audits/supported-chains
- group: company
  title: Blog
  type: Blog
  url: https://blog.biconomy.io
- group: company
  title: Blog RSS
  type: BlogRSS
  url: https://blog.biconomy.io/rss/
- group: company
  title: X / Twitter
  type: Twitter
  url: https://x.com/biconomy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biconomy
- group: operate
  title: Discord
  type: Support
  url: https://discord.gg/biconomy
- group: commercial
  href: https://artifacts.apis.io/biconomy/plans/biconomy-plans-pricing.yml
  title: Plans
  type: Plans
  url: plans/biconomy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/biconomy/rate-limits/biconomy-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/biconomy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/biconomy/finops/biconomy-finops.yml
  title: FinOps
  type: FinOps
  url: finops/biconomy-finops.yml
- group: design
  href: https://artifacts.apis.io/biconomy/vocabulary/biconomy-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/biconomy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/biconomy/rules/biconomy-rules.yml
  title: Spectral Rules
  type: Rules
  url: rules/biconomy-rules.yml
- group: build
  href: https://artifacts.apis.io/biconomy/packages/biconomy-packages.yml
  title: Client Packages
  type: Packages
  url: packages/biconomy-packages.yml
- group: build
  href: https://artifacts.apis.io/biconomy/packages/biconomy-packages.yml
  title: Official SDKs
  type: SDKs
  url: packages/biconomy-packages.yml
- group: agent
  href: https://artifacts.apis.io/biconomy/well-known/biconomy-well-known.yml
  title: Well-Known Documents
  type: WellKnown
  url: well-known/biconomy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/biconomy/mcp/biconomy-mcp.yml
  title: Biconomy Docs MCP Server
  type: MCPServer
  url: mcp/biconomy-mcp.yml
- group: build
  href: https://artifacts.apis.io/biconomy/mcp/biconomy-tool-crosswalk.yml
  title: MCP to REST Tool Crosswalk
  type: ToolCrosswalk
  url: mcp/biconomy-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/biconomy/a2a/biconomy-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/biconomy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/biconomy/llms/biconomy-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/biconomy-llms.txt
- group: agent
  href: https://artifacts.apis.io/biconomy/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/biconomy/conformance/biconomy-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/biconomy-conformance.yml
- group: design
  href: https://artifacts.apis.io/biconomy/errors/biconomy-problem-types.yml
  title: Error Catalog
  type: ErrorCatalog
  url: errors/biconomy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/biconomy/lifecycle/biconomy-lifecycle.yml
  title: Lifecycle and Versioning
  type: Lifecycle
  url: lifecycle/biconomy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/biconomy/lifecycle/biconomy-lifecycle.yml
  title: Deprecation and Migration Policy
  type: Deprecation
  url: lifecycle/biconomy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/biconomy/conventions/biconomy-conventions.yml
  title: API Conventions and Reversibility
  type: Conventions
  url: conventions/biconomy-conventions.yml
- group: start
  href: https://artifacts.apis.io/biconomy/sandbox/biconomy-sandbox.yml
  title: Testnets and Simulation
  type: Sandbox
  url: sandbox/biconomy-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/biconomy/changelog/biconomy-changelog.yml
  title: Change Log
  type: ChangeLog
  url: changelog/biconomy-changelog.yml
- group: design
  href: https://artifacts.apis.io/biconomy/data-model/biconomy-data-model.yml
  title: Data Model
  type: DataModel
  url: data-model/biconomy-data-model.yml
- group: agent
  title: Biconomy Docs MCP endpoint
  type: MCPServer
  url: https://docs.biconomy.io/mcp
- group: other
  title: Published A2A Agent Card
  type: AgentCard
  url: https://docs.biconomy.io/.well-known/agent-card.json
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.biconomy.io/overview/introduction
- group: docs
  title: API Reference
  type: APIReference
  url: https://docs.biconomy.io/overview/supertransaction-api
- group: start
  title: Developer Portal
  type: DeveloperPortal
  url: https://docs.biconomy.io
- group: build
  title: bcnmy on GitHub
  type: GitHubOrganization
  url: https://github.com/bcnmy
- group: docs
  title: Published OpenAPI (docs host)
  type: OpenAPI
  url: https://docs.biconomy.io/supertransaction-api/openapi.yaml
created: '2026-05-25'
description: 'Biconomy is the onchain orchestration layer for multi-chain applications, founded in 2019 and headquartered in Singapore. Its Modular Execution Environment (MEE) composes multi-step, cross-chain blockchain workflows — swaps, bridges, DeFi vault deposits, arbitrary contract calls — into a single user signature across 20+ EVM mainnets, handling sequencing, runtime parameter injection, bridge timing, gas abstraction, simulation-based async execution and failure recovery on the developer''s behalf. The commercial surface is a REST Supertransaction API (POST /v1/quote, POST /v1/execute) plus the TypeScript AbstractJS SDK, both sitting on the same engine and the same project API key. Underneath, Biconomy ships open-source account-abstraction infrastructure: an ERC-4337 bundler, ERC-4337 paymasters for gas sponsorship and pay-in-token flows, and Nexus, an ERC-7579 modular smart account audited by Cyfrin, Spearbit, Zenith and Pashov. Smart Sessions layers scoped, time-limited, revocable
  on-chain delegation on top, which is how AI agents and automations transact on a user''s behalf without holding their key. Biconomy also authored ERC-8211 for composable batching.'
examples:
- key_count: 3
  name: Biconomy Execute Example
  slug: biconomy-execute-example
- key_count: 3
  name: Biconomy Quote Eoa 7702 Example
  slug: biconomy-quote-eoa-7702-example
finops:
- has_sources: true
  method: derived
  name: Biconomy Finops
  primary_unit: supertransaction
  service_category: ''
  slug: biconomy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/biconomy.png
json_schemas:
- name: Biconomy MEE Quote Request
  property_count: 8
  slug: biconomy-quote-request
- name: Biconomy MEE Quote Response
  property_count: 3
  slug: biconomy-quote-response
json_structures:
- name: Biconomy Supertransaction Structure
  property_count: 1
  slug: biconomy-supertransaction-structure
jsonld:
- class_count: 24
  name: Biconomy Context
  property_count: 3
  slug: biconomy-context
layout: provider
mcp_servers:
- description: 'Biconomy runs a hosted, anonymous-access MCP server on its documentation host. It is a DOCUMENTATION server, not an execution server: the three tools search, browse and give feedback on the docs corpu'
  name: Biconomy Docs MCP Server
  slug: biconomy-docs-mcp-server
modified: '2026-08-24'
name: Biconomy
nav: Providers
network: true
overview: 'Biconomy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Instructions API, Mee API, Root API, and 7 more. Tagged areas include Account Abstraction, Blockchain, Bundler, Cross-Chain, and DeFi.


  The Biconomy catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Biconomy''s developer surface includes authentication, developer portal, documentation, engineering blog, support, sandbox, changelog, and 71 more developer resources.'
plans:
- name: Biconomy Plans Pricing
  plan_count: 2
  slug: biconomy-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Biconomy Rate Limits
  slug: biconomy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Biconomy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: biconomy-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Biconomy API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 2
  slug: biconomy-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.28
  coverage:
    artifact_dirs: 39
    catalog_earned: 81.0
    catalog_earned_first_party: 20.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 45.5
    contract_quality: 79.3
    developer_ergonomics: 77.2
    discoverability: 66.7
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/biconomy/biconomy-2026-06-20T173223.png
security:
- kind: authentication
  name: Biconomy Authentication
  slug: biconomy-authentication
  summary_line: apiKey/http-bearer · 3 schemes
- kind: domain-security
  name: Biconomy Domain Security
  slug: biconomy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: biconomy-compose-and-execute-supertransaction
  slug: biconomy-compose-and-execute-supertransaction
  url: https://artifacts.apis.io/biconomy/skills/biconomy-compose-and-execute-supertransaction.md
- name: biconomy-delegate-to-an-agent-with-smart-sessions
  slug: biconomy-delegate-to-an-agent-with-smart-sessions
  url: https://artifacts.apis.io/biconomy/skills/biconomy-delegate-to-an-agent-with-smart-sessions.md
- name: Biconomy
  slug: biconomy-published-skill
  url: https://artifacts.apis.io/biconomy/skills/biconomy-published-skill.md
- name: biconomy-upgrade-legacy-account
  slug: biconomy-upgrade-legacy-account
  url: https://artifacts.apis.io/biconomy/skills/biconomy-upgrade-legacy-account.md
slug: biconomy
tags:
- Account Abstraction
- Blockchain
- Bundler
- Cross-Chain
- DeFi
- ERC-4337
- ERC-7579
- ERC-7702
- Ethereum
- Gas Abstraction
- Gasless Transactions
- MEE
- Paymaster
- Smart Accounts
- Smart Sessions
- Wallets
- Web3
- A2A
website: https://www.biconomy.io/
---
