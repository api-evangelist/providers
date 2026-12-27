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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Alchemy Agentic Access
  operation_count: 23
  slug: alchemy-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 2
apis:
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Multi-chain JSON-RPC over HTTPS and WebSockets covering standard eth_*, solana, and other chain methods, plus Alchemy-enhanced subscriptions (alchemy_minedTransactions, alchemy_pendingTransactions).
  name: Alchemy Node API (JSON-RPC)
  slug: node-rpc
- description: REST endpoints for NFT ownership, metadata, floor price, sales, contract metadata, and transfers across EVM chains and Solana.
  name: Alchemy NFT API
  slug: nft-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: REST endpoints for paginated address-level transfer history (external, internal, ERC-20, ERC-721, ERC-1155).
  name: Alchemy Transfers API
  phrasing_intents:
  - id: getAssetTransfers
    intent: Get asset transfers
    question: How do I pull ETH, ERC-20, ERC-721 and ERC-1155 transfers from a wallet?
  phrasing_ops: 1
  slug: transfers-api
- description: REST endpoints aggregating multi-chain wallet balances, NFTs, and tokens in a single call.
  name: Alchemy Portfolio API
  slug: portfolio-api
- description: REST endpoints for token spot and historical pricing.
  name: Alchemy Prices API
  slug: prices-api
- description: REST API for managing webhook subscriptions (mined / dropped transactions, address activity, NFT activity, custom).
  name: Alchemy Webhooks (Notify)
  slug: webhooks-notify
- description: JSON-RPC bundler endpoints for ERC-4337 user operations (eth_sendUserOperation, eth_estimateUserOperationGas, alchemy_*).
  name: Alchemy Bundler API (ERC-4337)
  slug: bundler
- description: REST/JSON-RPC API for simulating transactions and asset changes before broadcasting.
  name: Alchemy Simulation API
  slug: simulation-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Sponsor user operations via ERC-4337 paymaster endpoints.
  name: Alchemy Paymaster API
  phrasing_intents:
  - id: sponsorUserOperation
    intent: Sponsor gas for a user operation
    question: How do I let users pay for gas with ERC-20 tokens?
  phrasing_ops: 1
  slug: alchemy-paymaster-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Create and manage gas sponsorship policies.
  name: Alchemy Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List gas sponsorship policies
    question: Which gas sponsorship policies are set up for my app?
  - id: createPolicy
    intent: Create a gas sponsorship policy
    question: How do I sponsor gas fees for users on a specific network?
  - id: getPolicy
    intent: Get a gas sponsorship policy
    question: What are the spend limits and status of one gas policy?
  phrasing_ops: 3
  slug: alchemy-policies-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Retrieve ERC-20 token balances for wallet addresses.
  name: Alchemy Token Balances API
  phrasing_intents:
  - id: getTokenBalances
    intent: Get a wallet's ERC-20 token balances
    question: What token balances does a wallet hold across all chains?
  phrasing_ops: 1
  slug: alchemy-token-balances-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Retrieve metadata for ERC-20 tokens.
  name: Alchemy Token Metadata API
  phrasing_intents:
  - id: getTokenMetadata
    intent: Get ERC-20 token metadata
    question: What name, symbol and decimals does a token contract have?
  phrasing_ops: 1
  slug: alchemy-token-metadata-api
- baseURL: https://www.alchemy.com
  baseurl_source: declared
  description: Markdown twins and machine-readable indexes of the site's content.
  name: Alchemy Content API
  phrasing_intents:
  - id: getHomepageMarkdown
    intent: Get the homepage as markdown
    question: What does the homepage say about Alchemy, its products and chains?
  - id: getBlogMarkdown
    intent: Get a blog post as markdown
    question: Can I read a blog post as markdown?
  - id: getOverviewsMarkdown
    intent: Get an overview page as markdown
    question: Can I read an overview page as markdown?
  - id: getCaseStudiesMarkdown
    intent: Get a case study as markdown
    question: Can I read a case study as markdown?
  - id: getSupportMarkdown
    intent: Get a support page as markdown
    question: Can I read a support page as markdown?
  - id: getTermsConditionsMarkdown
    intent: Get a terms or conditions page as markdown
    question: Can I read the terms of service as markdown?
  - id: getRpcMarkdown
    intent: Get an RPC reference page as markdown
    question: Can I read the RPC reference pages as markdown?
  - id: getLlmsTxt
    intent: List every page on the site
    question: What pages are on the Alchemy site, grouped by section?
  phrasing_ops: 10
  slug: alchemy-content-api
- baseURL: https://www.alchemy.com
  baseurl_source: declared
  description: 'Testnet faucet: request funds and follow the resulting transaction.'
  name: Alchemy Faucets API
  phrasing_intents:
  - id: sendFaucetFunds
    intent: Request testnet funds
    question: How do I get testnet ETH for a wallet address?
  - id: getFaucetTransactionStatus
    intent: Check a faucet transaction
    question: Has my faucet transaction been mined?
  phrasing_ops: 2
  slug: alchemy-faucets-api
- baseURL: https://www.alchemy.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints backing the website itself.
  name: Alchemy Site API
  phrasing_intents:
  - id: getSiteSearchIndex
    intent: Search the site's blog, guides and case studies
    question: How do I search the Alchemy blog, guides and case studies from my app?
  - id: getClientIp
    intent: Get the caller's IP address
    question: What IP address did the CDN see for my request?
  - id: getOpenApiDocument
    intent: Get the site API's OpenAPI document
    question: Where is the OpenAPI description of the site API?
  - id: getUnmatchedApiPath
    intent: Handle an unknown API endpoint
    question: What does a 404 on an API path return?
  phrasing_ops: 4
  slug: alchemy-site-api
artifact_total: 101
asyncapis:
- description: AsyncAPI definition for Alchemy's JSON-RPC WebSocket subscription API. Clients open a `wss://` connection to a per-network Alchemy endpoint and use the standard Ethereum `eth_subscribe` / `eth_unsubsc
  name: Alchemy WebSocket Subscription API
  slug: alchemy-asyncapi
- description: ''
  name: Alchemy Webhooks
  slug: alchemy-webhooks
collections:
- collection_type: open
  name: Alchemy Gas Manager API
  slug: open-alchemy-gas-manager-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster API
  slug: open-alchemy-paymaster-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Policies API
  slug: open-alchemy-policies-api
- collection_type: open
  name: Alchemy Token API
  slug: open-alchemy-token-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Token Balances API
  slug: open-alchemy-token-balances-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Token Metadata API
  slug: open-alchemy-token-metadata-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Transfers API
  slug: open-alchemy-transfers-api
common:
- group: design
  href: https://artifacts.apis.io/alchemy/rules/alchemy-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alchemy-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alchemy/rules/alchemy-rules.yml
  title: ''
  type: Spectral
  url: rules/alchemy-rules.yml
- group: design
  href: https://artifacts.apis.io/alchemy/rules/alchemy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alchemy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alchemy/rules/alchemy-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alchemy-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alchemy/json-ld/alchemy-transfers-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alchemy-transfers-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/alchemy/json-ld/alchemy-token-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alchemy-token-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/alchemy/json-ld/alchemy-gas-manager-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alchemy-gas-manager-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/alchemy/json-ld/alchemy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alchemy-context.jsonld
- group: design
  href: https://artifacts.apis.io/alchemy/vocabulary/alchemy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alchemy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alchemy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alchemy/asyncapi/alchemy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alchemy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alchemy/data-model/alchemy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alchemy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/alchemy/changelog/alchemy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alchemy-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.alchemy.com/security
- group: design
  href: https://artifacts.apis.io/alchemy/errors/alchemy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alchemy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alchemy/conformance/alchemy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alchemy-conformance.yml
- group: other
  href: https://artifacts.apis.io/alchemy/overlays/alchemy-content-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alchemy-content-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alchemy/llms/alchemy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alchemy-llms.txt
- group: agent
  href: https://artifacts.apis.io/alchemy/mcp/alchemy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alchemy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alchemy/well-known/alchemy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alchemy-well-known.yml
- group: other
  href: https://artifacts.apis.io/alchemy/hosts/alchemy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alchemy-hosts.yml
- group: build
  href: https://artifacts.apis.io/alchemy/integrations/alchemy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alchemy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alchemy/vendors/alchemy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alchemy-vendors.yml
- group: build
  href: https://artifacts.apis.io/alchemy/packages/alchemy-packages.yml
  title: ''
  type: SDKs
  url: packages/alchemy-packages.yml
- group: build
  href: https://artifacts.apis.io/alchemy/packages/alchemy-packages.yml
  title: ''
  type: Packages
  url: packages/alchemy-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.alchemy.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alchemy.com/docs/wallets/resources/terms
- group: operate
  title: ''
  type: Support
  url: https://support.alchemy.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alchemy.com/
- group: auth
  title: ''
  type: Security
  url: https://www.alchemy.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.alchemy.com/sandbox
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alchemy.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.alchemy.com/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.alchemy.com/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.alchemy.com/docs/reference/trace-api-quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alchemy.com\
- group: docs
  title: ''
  type: APIReference
  url: https://www.alchemy.com/llms.txt
- group: other
  href: https://artifacts.apis.io/alchemy/capabilities/alchemy-capability-edges.yml
  title: Alchemy Business Capability Map
  type: CapabilityMap
  url: capabilities/alchemy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alchemy/agentic-access/alchemy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alchemy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alchemy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alchemy-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.alchemy.com
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/authentication/alchemy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alchemy-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.alchemy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alchemyplatform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alchemyinc
- group: company
  title: ''
  type: Website
  url: https://www.alchemy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alchemy.com/
- group: commercial
  href: https://artifacts.apis.io/alchemy/plans/alchemy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alchemy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alchemy/rate-limits/alchemy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alchemy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alchemy/finops/alchemy-finops.yml
  title: ''
  type: FinOps
  url: finops/alchemy-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.alchemy.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://alchemy.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alchemyplatform/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alchemyplatform/alchemy-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alchemyplatform/pinata-openclaw-agent-template
created: '2026-05-08'
description: Alchemy is a Web3 developer platform offering blockchain JSON-RPC, Data APIs (NFT, Token, Transfers, Portfolio, Prices, Webhooks/Notify, Simulation), Smart Wallets / Account Abstraction (Bundler, Gas Manager), and dedicated Rollup infrastructure across 50+ chains including Ethereum, Polygon, Arbitrum, Optimism, Base, and Solana.
examples:
- key_count: 4
  name: Alchemy Gas Manager Api Create Policy Request Example
  slug: alchemy-gas-manager-api-create-policy-request-example
- key_count: 6
  name: Alchemy Gas Manager Api Policy Example
  slug: alchemy-gas-manager-api-policy-example
- key_count: 1
  name: Alchemy Gas Manager Api Policy List Response Example
  slug: alchemy-gas-manager-api-policy-list-response-example
- key_count: 4
  name: Alchemy Gas Manager Api Sponsor User Operation Request Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-request-example
- key_count: 3
  name: Alchemy Gas Manager Api Sponsor User Operation Response Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-response-example
- key_count: 4
  name: Alchemy Gas Manager Api Sponsor User Operation Result Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-result-example
- key_count: 3
  name: Alchemy Token Api Token Balance Example
  slug: alchemy-token-api-token-balance-example
- key_count: 3
  name: Alchemy Token Api Token Balances Response Example
  slug: alchemy-token-api-token-balances-response-example
- key_count: 3
  name: Alchemy Token Api Token Balances Result Example
  slug: alchemy-token-api-token-balances-result-example
- key_count: 4
  name: Alchemy Token Api Token Metadata Example
  slug: alchemy-token-api-token-metadata-example
- key_count: 3
  name: Alchemy Token Api Token Metadata Response Example
  slug: alchemy-token-api-token-metadata-response-example
- key_count: 8
  name: Alchemy Transfers Api Asset Transfer Example
  slug: alchemy-transfers-api-asset-transfer-example
- key_count: 3
  name: Alchemy Transfers Api Asset Transfers Response Example
  slug: alchemy-transfers-api-asset-transfers-response-example
- key_count: 2
  name: Alchemy Transfers Api Asset Transfers Result Example
  slug: alchemy-transfers-api-asset-transfers-result-example
- key_count: 1
  name: Alchemy Transfers Api Transfer Metadata Example
  slug: alchemy-transfers-api-transfer-metadata-example
finops:
- has_sources: true
  method: generated
  name: Alchemy Finops
  primary_unit: ''
  service_category: Web3
  slug: alchemy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alchemy.png
json_schemas:
- name: Asset Transfers Response
  property_count: 3
  slug: alchemy-asset-transfers-response
- name: Create Policy Request
  property_count: 4
  slug: alchemy-create-policy-request
- name: FaucetSendRequest
  property_count: 2
  slug: alchemy-faucet-send-request
- name: FaucetSendSuccess
  property_count: 6
  slug: alchemy-faucet-send-success
- name: FaucetTransactionStatus
  property_count: 7
  slug: alchemy-faucet-transaction-status
- name: Create Policy Request
  property_count: 4
  slug: alchemy-gas-manager-api-create-policy-request
- name: Policy List Response
  property_count: 1
  slug: alchemy-gas-manager-api-policy-list-response
- name: Gas Manager Policy
  property_count: 6
  slug: alchemy-gas-manager-api-policy
- name: Sponsor User Operation Request
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-request
- name: Sponsor User Operation Response
  property_count: 3
  slug: alchemy-gas-manager-api-sponsor-user-operation-response
- name: Sponsor User Operation Result
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-result
- name: JSON-RPC Request
  property_count: 4
  slug: alchemy-json-rpc-request
- name: Policy List Response
  property_count: 1
  slug: alchemy-policy-list-response
- name: Gas Manager Policy
  property_count: 6
  slug: alchemy-policy
- name: SearchGroup
  property_count: 2
  slug: alchemy-search-group
- name: Sponsor User Operation Request
  property_count: 4
  slug: alchemy-sponsor-user-operation-request
- name: Sponsor User Operation Response
  property_count: 3
  slug: alchemy-sponsor-user-operation-response
- name: Token Balance
  property_count: 3
  slug: alchemy-token-api-token-balance
- name: Token Balances Response
  property_count: 3
  slug: alchemy-token-api-token-balances-response
- name: Token Balances Result
  property_count: 3
  slug: alchemy-token-api-token-balances-result
- name: Token Metadata Response
  property_count: 3
  slug: alchemy-token-api-token-metadata-response
- name: Token Metadata
  property_count: 4
  slug: alchemy-token-api-token-metadata
- name: Token Balances Response
  property_count: 3
  slug: alchemy-token-balances-response
- name: Token Metadata Response
  property_count: 3
  slug: alchemy-token-metadata-response
- name: Asset Transfer
  property_count: 8
  slug: alchemy-transfers-api-asset-transfer
- name: Asset Transfers Response
  property_count: 3
  slug: alchemy-transfers-api-asset-transfers-response
- name: Asset Transfers Result
  property_count: 2
  slug: alchemy-transfers-api-asset-transfers-result
- name: Transfer Metadata
  property_count: 1
  slug: alchemy-transfers-api-transfer-metadata
json_structures:
- name: Alchemy Gas Manager Api Create Policy Request Structure
  property_count: 4
  slug: alchemy-gas-manager-api-create-policy-request-structure
- name: Alchemy Gas Manager Api Policy List Response Structure
  property_count: 1
  slug: alchemy-gas-manager-api-policy-list-response-structure
- name: Alchemy Gas Manager Api Policy Structure
  property_count: 6
  slug: alchemy-gas-manager-api-policy-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Request Structure
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-request-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Response Structure
  property_count: 3
  slug: alchemy-gas-manager-api-sponsor-user-operation-response-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Result Structure
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-result-structure
- name: Alchemy Token Api Token Balance Structure
  property_count: 3
  slug: alchemy-token-api-token-balance-structure
- name: Alchemy Token Api Token Balances Response Structure
  property_count: 3
  slug: alchemy-token-api-token-balances-response-structure
- name: Alchemy Token Api Token Balances Result Structure
  property_count: 3
  slug: alchemy-token-api-token-balances-result-structure
- name: Alchemy Token Api Token Metadata Response Structure
  property_count: 3
  slug: alchemy-token-api-token-metadata-response-structure
- name: Alchemy Token Api Token Metadata Structure
  property_count: 4
  slug: alchemy-token-api-token-metadata-structure
- name: Alchemy Transfers Api Asset Transfer Structure
  property_count: 8
  slug: alchemy-transfers-api-asset-transfer-structure
- name: Alchemy Transfers Api Asset Transfers Response Structure
  property_count: 3
  slug: alchemy-transfers-api-asset-transfers-response-structure
- name: Alchemy Transfers Api Asset Transfers Result Structure
  property_count: 2
  slug: alchemy-transfers-api-asset-transfers-result-structure
- name: Alchemy Transfers Api Transfer Metadata Structure
  property_count: 1
  slug: alchemy-transfers-api-transfer-metadata-structure
jsonld:
- class_count: 26
  name: Alchemy Context
  property_count: 58
  slug: alchemy-context
- class_count: 7
  name: Alchemy Gas Manager Api Context
  property_count: 15
  slug: alchemy-gas-manager-api-context
- class_count: 6
  name: Alchemy Token Api Context
  property_count: 12
  slug: alchemy-token-api-context
- class_count: 4
  name: Alchemy Transfers Api Context
  property_count: 14
  slug: alchemy-transfers-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alchemy.com over HTTP.
  name: Alchemy MCP Server
  slug: alchemy
modified: '2026-08-07'
name: Alchemy
nav: Providers
network: true
overview: 'Alchemy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Node API (JSON-RPC), Transfers API, Paymaster API, and 12 more. Tagged areas include Web3, Blockchain, RPC, NFT, and Indexing.


  The Alchemy catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 4 JSON-LD contexts, and 4 Spectral governance rulesets.


  Alchemy''s developer surface includes changelog, support, sandbox, pricing, getting-started guide, API reference, authentication, and 50 more developer resources.'
plans:
- name: Alchemy Plans Pricing
  plan_count: 4
  slug: alchemy-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Alchemy Rate Limits
  slug: alchemy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Alchemy — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: alchemy-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Alchemy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: alchemy-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Alchemy API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: alchemy-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Alchemy API Rules
  rule_count: 37
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 19
  slug: alchemy-spectral-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.57
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 45.5
    contract_quality: 50.4
    developer_ergonomics: 76.0
    discoverability: 76.7
    operational_transparency: 57.1
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alchemy/alchemy-2026-06-20T171514.png
security:
- kind: authentication
  name: Alchemy Authentication
  slug: alchemy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Alchemy Domain Security
  slug: alchemy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alchemy Vulnerability Disclosure
  slug: alchemy-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Alchemy Trust Center
  slug: alchemy-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: alchemy-create-get-list-policies
  slug: alchemy-create-get-list-policies
  url: https://artifacts.apis.io/alchemy/skills/alchemy-create-get-list-policies.md
- name: alchemy-request-faucet-funds
  slug: alchemy-request-faucet-funds
  url: https://artifacts.apis.io/alchemy/skills/alchemy-request-faucet-funds.md
slug: alchemy
tags:
- Web3
- Blockchain
- RPC
- NFT
- Indexing
- Account Abstraction
- Real-Time
- Ethereum
website: https://www.alchemy.com
---
