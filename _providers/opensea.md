---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: OpenSea Agentic Access
  operation_count: 84
  slug: opensea-agentic-access
  summary_line: 84 operations · 18 acting
api_count: 1
apis:
- description: Real-time WebSocket event streaming for NFT marketplace activity per collection, including item listed, item sold, item transferred, item metadata updates, item cancelled, item received offer, and ite
  name: OpenSea Stream API
  slug: stream-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Account endpoints to retrieve OpenSea account profiles and resolve identifiers
  name: OpenSea Account Endpoints API
  phrasing_intents:
  - id: get_account
    intent: Get an account profile
    question: What bio and social media links does a wallet address have?
  - id: resolve_account
    intent: Resolve an ENS name or username to an account
    question: How do I turn an ENS name like vitalik.eth into a wallet address?
  - id: get_portfolio_stats
    intent: Get an account's portfolio value and P&L
    question: What is the total value of a wallet's NFT and token holdings?
  - id: get_portfolio_history
    intent: Get an account's net worth over time
    question: How has a wallet's net worth changed over time?
  - id: get_profile_offers_received
    intent: List offers made on items a user owns
    question: Which offers have been made on NFTs I own?
  - id: get_profile_offers
    intent: List offers a user has made
    question: What offers has a wallet address put out?
  - id: get_profile_listings
    intent: List items a user has listed for sale
    question: Which NFTs has a wallet address listed for sale?
  - id: get_profile_favorites
    intent: List items a user has favorited
    question: What items has a wallet address favorited?
  phrasing_ops: 9
  slug: opensea-account-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Analytics endpoints to retrieve events, stats, and trading data
  name: OpenSea Analytics Endpoints API
  phrasing_intents:
  - id: list_events
    intent: List all marketplace events
    question: What trades, bids and offers have happened across the whole marketplace recently?
  - id: list_events_by_collection
    intent: List events for a collection
    question: What has traded in a particular collection?
  - id: list_events_by_nft
    intent: List events for one NFT
    question: What has happened to a specific NFT?
  - id: list_events_by_account
    intent: List an account's events
    question: What's happened on an account's collection recently?
  - id: get_collection_stats
    intent: Get a collection's volume and floor price
    question: What is the total volume and floor price of a collection?
  phrasing_ops: 5
  slug: opensea-analytics-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: The Auth Endpoints API from OpenSea — 1 operation(s) for auth endpoints.
  name: OpenSea Auth Endpoints API
  phrasing_intents:
  - id: create_instant_api_key
    intent: Get a free API key without signing in
    question: Can I get an OpenSea API key right away without logging in?
  phrasing_ops: 1
  slug: opensea-auth-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Chain endpoints to discover supported blockchains and their capabilities
  name: OpenSea Chain Endpoints API
  phrasing_intents:
  - id: get_chains
    intent: List supported blockchains
    question: Which blockchains does OpenSea support?
  phrasing_ops: 1
  slug: opensea-chain-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Collection endpoints to retrieve collection details, traits, and trending data
  name: OpenSea Collection Endpoints API
  phrasing_intents:
  - id: get_collections_batch
    intent: Look up several collections by slug
    question: How do I fetch several NFT collections in one request?
  - id: get_collection_traits
    intent: List a collection's traits and value counts
    question: What traits and trait values exist for a collection?
  - id: list_collections
    intent: List NFT collections
    question: How do I get a list of NFT collections on a blockchain?
  - id: get_collection
    intent: Get one NFT collection
    question: What are the details of a single NFT collection?
  - id: get_collection_stats
    intent: Get a collection's volume and floor price
    question: What is the total volume and floor price of a collection?
  - id: get_collection_offer_aggregates
    intent: Get offer buckets by price level
    question: What price buckets are offers grouped into for a collection?
  - id: get_collection_holders
    intent: List holders of a collection
    question: Who owns the NFTs in a collection?
  - id: get_collection_floor_prices
    intent: Get a collection's floor price history
    question: How has a collection's floor price changed over time?
  phrasing_ops: 11
  slug: opensea-collection-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Contract endpoints to retrieve contract metadata and payment token details
  name: OpenSea Contract Endpoints API
  phrasing_intents:
  - id: get_payment_token
    intent: Get a payment token by contract address
    question: What is the payment token contract address on a given chain?
  - id: get_contract
    intent: Get contract metadata and collection details
    question: What standards and ownership does a contract follow?
  phrasing_ops: 2
  slug: opensea-contract-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for discovering drops, checking mint eligibility, and building mint transactions
  name: OpenSea Drops Endpoints API
  phrasing_intents:
  - id: build_drop_mint_transaction
    intent: Build mint transaction data for a drop
    question: How do I get the transaction data to mint tokens from a drop?
  - id: deploy_drop_contract
    intent: Build transaction data to deploy a drop contract
    question: How do I deploy a new NFT drop contract?
  - id: get_drops
    intent: List NFT drops by type
    question: Which NFT drops are featured, upcoming or recently minted?
  - id: get_drop_by_slug
    intent: Get a drop's stages and supply
    question: What stages and supply does a drop have?
  - id: get_deploy_contract_receipt
    intent: Check a drop contract deployment
    question: Has my drop contract deployment succeeded?
  phrasing_ops: 5
  slug: opensea-drops-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Listing endpoints for creating, fulfilling, and querying listings
  name: OpenSea Listing Endpoints API
  phrasing_intents:
  - id: post_listing
    intent: List an NFT for sale on OpenSea
    question: How do I sell a single ERC721 or ERC1155 NFT on OpenSea?
  - id: sweep_collection
    intent: Buy up to N items from a collection
    question: Can I buy up to 50 items from a collection at once?
  - id: generate_listing_fulfillment_data_v2
    intent: Get onchain data to fulfill a listing
    question: How do I get the signatures needed to buy an NFT onchain?
  - id: generate_cross_chain_listing_fulfillment_data
    intent: Fulfill a listing with a different token
    question: Can I buy an NFT on one chain using a token from another chain?
  - id: create_listing_actions
    intent: Get actions to list NFTs
    question: What approvals and signing payload do I need to list NFTs?
  - id: get_best_listing_nft
    intent: Get the best listing for an NFT
    question: What is the cheapest listing for a specific NFT?
  - id: get_best_listings_collection
    intent: Get the best listings for a collection
    question: Which NFTs in a collection are cheapest?
  - id: list_listings_collection_all
    intent: List all listings for a collection
    question: How do I see every listing for a collection?
  phrasing_ops: 8
  slug: opensea-listing-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: NFT endpoints to retrieve individual NFTs, metadata, ownership, and rarity
  name: OpenSea NFT Endpoints API
  phrasing_intents:
  - id: get_nfts_batch
    intent: Fetch several NFTs by identifier
    question: How do I load metadata for a batch of NFTs from different contracts?
  - id: validate_nft_metadata
    intent: Fetch and validate NFT metadata from the blockchain
    question: How can I check that an NFT's metadata is valid before showing it?
  - id: refresh_nft_metadata
    intent: Queue a metadata refresh for an NFT
    question: How do I force an NFT's metadata to update from the blockchain?
  - id: transfer_assets
    intent: Transfer NFTs or tokens between wallets
    question: How do I send NFTs from one wallet to another?
  - id: get_nft_metadata
    intent: Get an NFT's metadata
    question: What name, description and image does a specific NFT have?
  - id: get_nfts_by_collection
    intent: List NFTs in a collection
    question: Which NFTs are in a particular collection?
  - id: get_nfts_by_contract
    intent: List all NFTs on a contract
    question: What NFTs does a given contract address mint?
  - id: get_nft
    intent: Get one NFT's metadata and ownership
    question: Who owns a specific NFT and what are its traits?
  phrasing_ops: 11
  slug: opensea-nft-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Offer endpoints for building, creating, fulfilling, and querying offers
  name: OpenSea Offer Endpoints API
  phrasing_intents:
  - id: post_offer
    intent: Make an offer to buy an NFT
    question: How do I make an offer to buy a single NFT?
  - id: post_criteria_offer_v2
    intent: Make a collection-wide offer
    question: Can I offer to buy any NFT in a collection that matches a trait?
  - id: generate_offer_fulfillment_data_v2
    intent: Get onchain data to fulfill an offer
    question: How do I get the signatures needed to fulfill an offer onchain?
  - id: build_offer_v2
    intent: Build a criteria offer's consideration
    question: Can I build the consideration item for a collection-wide offer?
  - id: get_offers_collection
    intent: List offers on a collection
    question: What offers have been made on a collection?
  - id: get_offers_collection_trait
    intent: List offers for a trait on a collection
    question: What offers are made for a specific trait value on a collection?
  - id: get_offers_nft
    intent: List offers on an NFT
    question: What offers have been made on a specific NFT?
  - id: get_best_offer_nft
    intent: Get the best offer on an NFT
    question: What is the highest offer on a specific NFT?
  phrasing_ops: 9
  slug: opensea-offer-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Order endpoints for looking up and canceling individual orders
  name: OpenSea Order Endpoints API
  phrasing_intents:
  - id: cancel_order
    intent: Cancel an order by hash
    question: How do I cancel an offer or listing by its order hash?
  - id: get_order
    intent: Get an order by hash
    question: How do I look up a single order by its hash?
  phrasing_ops: 2
  slug: opensea-order-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Search endpoints for discovering collections, tokens, NFTs, and accounts
  name: OpenSea Search Endpoints API
  phrasing_intents:
  - id: search
    intent: Search collections, NFTs and accounts
    question: How do I find NFT collections or tokens by keyword?
  phrasing_ops: 1
  slug: opensea-search-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Swap endpoints for getting token swap quotes with executable transaction data
  name: OpenSea Swap Endpoints API
  phrasing_intents:
  - id: post_swap_execute
    intent: Execute a token swap
    question: How do I swap tokens on OpenSea?
  - id: get_swap_quote
    intent: Get a token swap quote
    question: What will I get for swapping a token?
  phrasing_ops: 2
  slug: opensea-swap-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Token endpoints for getting token details, balances, and trending data
  name: OpenSea Token Endpoints API
  phrasing_intents:
  - id: get_tokens_batch
    intent: Look up several tokens by contract
    question: How do I fetch price and metadata for a list of token contracts in one call?
  - id: get_trending_tokens
    intent: List trending tokens
    question: Which memecoins and new assets are trending right now?
  - id: get_top_tokens
    intent: List tokens by 24-hour volume
    question: Which tokens have the highest 24-hour trading volume?
  - id: get_token_groups
    intent: List token groups by market cap
    question: Which token groups are ranked by market cap?
  - id: get_token_group
    intent: Get a token group
    question: What currencies make up a particular token group?
  - id: get_token
    intent: Get a token's details
    question: What is the name, symbol and decimals of a token?
  - id: get_token_price_history
    intent: Get a token's price history
    question: How has a token's price changed over time?
  - id: get_token_ohlcv
    intent: Get a token's candlestick data
    question: Can I get OHLCV candles for a token?
  phrasing_ops: 12
  slug: opensea-token-endpoints-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: '[Beta] Tool endpoints for discovering and inspecting registered onchain tools. This API is under active development and may change without notice.'
  name: OpenSea Tool Endpoints [Beta] API
  phrasing_intents:
  - id: report_tool_usage
    intent: Report verified tool usage for analytics
    question: How do I send usage metrics for a tool I verified with EIP-3009?
  - id: list_tools
    intent: List verified tool registrations
    question: Which tools are registered on OpenSea?
  - id: get_tool
    intent: Get a registered tool by composite key
    question: How do I look up a tool's pricing recipients and NFT collection info by registry address?
  - id: search_tools
    intent: Search registered tools
    question: Can I search tools by name or creator?
  phrasing_ops: 4
  slug: opensea-tool-endpoints-beta-api
- baseURL: https://api.opensea.io/api/v2
  baseurl_source: declared
  description: Transaction endpoints for checking transaction receipts and status
  name: OpenSea Transaction Endpoints API
  phrasing_intents:
  - id: get_transaction_receipt
    intent: Get a transaction receipt
    question: Has my cross-chain buy or sweep transaction gone through?
  phrasing_ops: 1
  slug: opensea-transaction-endpoints-api
artifact_total: 413
collections:
- collection_type: open
  name: OpenSea Account Endpoints API
  slug: open-opensea-account-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Analytics Endpoints API
  slug: open-opensea-analytics-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Auth Endpoints API
  slug: open-opensea-auth-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Chain Endpoints API
  slug: open-opensea-chain-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Collection Endpoints API
  slug: open-opensea-collection-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Contract Endpoints API
  slug: open-opensea-contract-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Drops Endpoints API
  slug: open-opensea-drops-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Listing Endpoints API
  slug: open-opensea-listing-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints NFT Endpoints API
  slug: open-opensea-nft-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Offer Endpoints API
  slug: open-opensea-offer-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Order Endpoints API
  slug: open-opensea-order-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Search Endpoints API
  slug: open-opensea-search-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Swap Endpoints API
  slug: open-opensea-swap-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Token Endpoints API
  slug: open-opensea-token-endpoints-api
- collection_type: open
  name: OpenSea Account Endpoints Tool Endpoints [Beta] API
  slug: open-opensea-tool-endpoints-beta-api
- collection_type: open
  name: OpenSea Account Endpoints Transaction Endpoints API
  slug: open-opensea-transaction-endpoints-api
common:
- group: agent
  href: https://artifacts.apis.io/opensea/mcp/opensea-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opensea-mcp.yml
- group: build
  href: https://artifacts.apis.io/opensea/packages/opensea-packages.yml
  title: ''
  type: Packages
  url: packages/opensea-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.opensea.io/changelog
- group: design
  href: https://artifacts.apis.io/opensea/rules/opensea-rules.yml
  title: ''
  type: Spectral
  url: rules/opensea-rules.yml
- group: design
  href: https://artifacts.apis.io/opensea/rules/opensea-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/opensea-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/opensea/json-ld/opensea-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opensea-context.jsonld
- group: design
  href: https://artifacts.apis.io/opensea/vocabulary/opensea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opensea-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opensea/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opensea/data-model/opensea-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opensea-data-model.yml
- group: build
  href: https://artifacts.apis.io/opensea/cli/opensea-cli.yml
  title: ''
  type: CLI
  url: cli/opensea-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/opensea
- group: design
  href: https://artifacts.apis.io/opensea/errors/opensea-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opensea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opensea/conformance/opensea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opensea-conformance.yml
- group: other
  href: https://artifacts.apis.io/opensea/overlays/opensea-account-endpoints-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opensea-account-endpoints-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opensea/llms/opensea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opensea-llms.txt
- group: auth
  href: https://artifacts.apis.io/opensea/well-known/opensea-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opensea-support-security.txt
- group: auth
  href: https://artifacts.apis.io/opensea/well-known/opensea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opensea-security.txt
- group: agent
  href: https://artifacts.apis.io/opensea/well-known/opensea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opensea-well-known.yml
- group: other
  href: https://artifacts.apis.io/opensea/hosts/opensea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opensea-hosts.yml
- group: build
  href: https://artifacts.apis.io/opensea/integrations/opensea-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/opensea-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opensea/vendors/opensea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opensea-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProjectOpenSea
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opensea.io/docs/part-1-setup
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opensea.io/changelog/new-api-endpoints.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/opensea/overview
- group: other
  href: https://artifacts.apis.io/opensea/capabilities/opensea-capability-edges.yml
  title: OpenSea Business Capability Map
  type: CapabilityMap
  url: capabilities/opensea-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.opensea.io/
- group: other
  href: https://artifacts.apis.io/opensea/a2a/opensea-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/opensea-a2a.yml
- group: agent
  href: https://artifacts.apis.io/opensea/agentic-access/opensea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opensea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opensea/security/opensea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opensea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opensea/security/opensea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opensea/authentication/opensea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opensea-authentication.yml
- group: auth
  title: ''
  type: Authentication
  url: https://docs.opensea.io/reference/api-keys
- group: commercial
  href: https://artifacts.apis.io/opensea/plans/opensea-plans.yml
  title: ''
  type: Plans
  url: plans/opensea-plans.yml
- group: operate
  href: https://artifacts.apis.io/opensea/rate-limits/opensea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opensea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opensea/finops/opensea-finops.yml
  title: ''
  type: FinOps
  url: finops/opensea-finops.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ProjectOpenSea/opensea-sdk
- group: build
  title: ''
  type: CLI
  url: https://github.com/ProjectOpenSea/opensea-cli
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/ProjectOpenSea/api-types/main/opensea-api.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensea.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensea.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opensea.io
- group: operate
  title: ''
  type: Support
  url: https://support.opensea.io
- group: company
  title: ''
  type: Blog
  url: https://opensea.io/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.opensea.io/
- group: commercial
  href: https://artifacts.apis.io/opensea/terms/opensea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opensea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opensea/privacy/opensea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opensea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opensea/eligibility/opensea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opensea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opensea/ai-preferences/opensea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opensea-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opensea/data-license/opensea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opensea-data-license.yml
created: '2026-06-13'
description: OpenSea is the world's largest NFT marketplace, offering a REST API for querying NFT collections, listings, offers, orders, and events, and for managing programmatic NFT trading across 27+ blockchain chains including Ethereum, Polygon, Base, Solana, Arbitrum, and more.
examples:
- key_count: 5
  name: Build_Drop_Mint_Transaction
  slug: build_drop_mint_transaction
- key_count: 5
  name: Build_Offer_V2
  slug: build_offer_v2
- key_count: 5
  name: Cancel_Order
  slug: cancel_order
- key_count: 5
  name: Create_Instant_Api_Key
  slug: create_instant_api_key
- key_count: 5
  name: Create_Listing_Actions
  slug: create_listing_actions
- key_count: 5
  name: Deploy_Drop_Contract
  slug: deploy_drop_contract
- key_count: 5
  name: Generate_Cross_Chain_Listing_Fulfillment_Data
  slug: generate_cross_chain_listing_fulfillment_data
- key_count: 5
  name: Generate_Listing_Fulfillment_Data_V2
  slug: generate_listing_fulfillment_data_v2
- key_count: 5
  name: Generate_Offer_Fulfillment_Data_V2
  slug: generate_offer_fulfillment_data_v2
- key_count: 5
  name: Get_Account
  slug: get_account
- key_count: 5
  name: Get_Best_Listing_Nft
  slug: get_best_listing_nft
- key_count: 5
  name: Get_Best_Listings_Collection
  slug: get_best_listings_collection
- key_count: 5
  name: Get_Best_Offer_Nft
  slug: get_best_offer_nft
- key_count: 5
  name: Get_Chains
  slug: get_chains
- key_count: 5
  name: Get_Collection
  slug: get_collection
- key_count: 5
  name: Get_Collection_Floor_Prices
  slug: get_collection_floor_prices
- key_count: 5
  name: Get_Collection_Holders
  slug: get_collection_holders
- key_count: 5
  name: Get_Collection_Offer_Aggregates
  slug: get_collection_offer_aggregates
- key_count: 5
  name: Get_Collection_Stats
  slug: get_collection_stats
- key_count: 5
  name: Get_Collection_Traits
  slug: get_collection_traits
- key_count: 5
  name: Get_Collections_Batch
  slug: get_collections_batch
- key_count: 5
  name: Get_Contract
  slug: get_contract
- key_count: 5
  name: Get_Deploy_Contract_Receipt
  slug: get_deploy_contract_receipt
- key_count: 5
  name: Get_Drop_By_Slug
  slug: get_drop_by_slug
- key_count: 5
  name: Get_Drops
  slug: get_drops
- key_count: 5
  name: Get_Nft
  slug: get_nft
- key_count: 5
  name: Get_Nft_Analytics
  slug: get_nft_analytics
- key_count: 5
  name: Get_Nft_Collection
  slug: get_nft_collection
- key_count: 5
  name: Get_Nft_Metadata
  slug: get_nft_metadata
- key_count: 5
  name: Get_Nft_Owners
  slug: get_nft_owners
- key_count: 5
  name: Get_Nfts_Batch
  slug: get_nfts_batch
- key_count: 5
  name: Get_Nfts_By_Account
  slug: get_nfts_by_account
- key_count: 5
  name: Get_Nfts_By_Collection
  slug: get_nfts_by_collection
- key_count: 5
  name: Get_Nfts_By_Contract
  slug: get_nfts_by_contract
- key_count: 5
  name: Get_Offers_Collection
  slug: get_offers_collection
- key_count: 5
  name: Get_Offers_Collection_Trait
  slug: get_offers_collection_trait
- key_count: 5
  name: Get_Offers_Nft
  slug: get_offers_nft
- key_count: 5
  name: Get_Order
  slug: get_order
- key_count: 5
  name: Get_Payment_Token
  slug: get_payment_token
- key_count: 5
  name: Get_Portfolio_History
  slug: get_portfolio_history
- key_count: 5
  name: Get_Portfolio_Stats
  slug: get_portfolio_stats
- key_count: 5
  name: Get_Profile_Collections
  slug: get_profile_collections
- key_count: 5
  name: Get_Profile_Favorites
  slug: get_profile_favorites
- key_count: 5
  name: Get_Profile_Listings
  slug: get_profile_listings
- key_count: 5
  name: Get_Profile_Offers
  slug: get_profile_offers
- key_count: 5
  name: Get_Profile_Offers_Received
  slug: get_profile_offers_received
- key_count: 5
  name: Get_Swap_Quote
  slug: get_swap_quote
- key_count: 5
  name: Get_Token
  slug: get_token
- key_count: 5
  name: Get_Token_Activity
  slug: get_token_activity
- key_count: 5
  name: Get_Token_Balances_By_Account
  slug: get_token_balances_by_account
- key_count: 5
  name: Get_Token_Group
  slug: get_token_group
- key_count: 5
  name: Get_Token_Groups
  slug: get_token_groups
- key_count: 5
  name: Get_Token_Holders
  slug: get_token_holders
- key_count: 5
  name: Get_Token_Liquidity_Pools
  slug: get_token_liquidity_pools
- key_count: 5
  name: Get_Token_Ohlcv
  slug: get_token_ohlcv
- key_count: 5
  name: Get_Token_Price_History
  slug: get_token_price_history
- key_count: 5
  name: Get_Tokens_Batch
  slug: get_tokens_batch
- key_count: 5
  name: Get_Tool
  slug: get_tool
- key_count: 5
  name: Get_Top_Collections
  slug: get_top_collections
- key_count: 5
  name: Get_Top_Tokens
  slug: get_top_tokens
- key_count: 5
  name: Get_Transaction_Receipt
  slug: get_transaction_receipt
- key_count: 5
  name: Get_Trending_Collections
  slug: get_trending_collections
- key_count: 5
  name: Get_Trending_Tokens
  slug: get_trending_tokens
- key_count: 5
  name: List_Collections
  slug: list_collections
- key_count: 5
  name: List_Events
  slug: list_events
- key_count: 5
  name: List_Events_By_Account
  slug: list_events_by_account
- key_count: 5
  name: List_Events_By_Collection
  slug: list_events_by_collection
- key_count: 5
  name: List_Events_By_Nft
  slug: list_events_by_nft
- key_count: 5
  name: List_Listings_Collection_All
  slug: list_listings_collection_all
- key_count: 5
  name: List_Offers_Collection_All
  slug: list_offers_collection_all
- key_count: 5
  name: List_Tools
  slug: list_tools
- key_count: 5
  name: Post_Criteria_Offer_V2
  slug: post_criteria_offer_v2
- key_count: 5
  name: Post_Listing
  slug: post_listing
- key_count: 5
  name: Post_Offer
  slug: post_offer
- key_count: 5
  name: Post_Swap_Execute
  slug: post_swap_execute
- key_count: 5
  name: Refresh_Nft_Metadata
  slug: refresh_nft_metadata
- key_count: 5
  name: Report_Tool_Usage
  slug: report_tool_usage
- key_count: 5
  name: Resolve_Account
  slug: resolve_account
- key_count: 5
  name: Search
  slug: search
- key_count: 5
  name: Search_Tools
  slug: search_tools
- key_count: 5
  name: Sweep_Collection
  slug: sweep_collection
- key_count: 5
  name: Transfer_Assets
  slug: transfer_assets
- key_count: 5
  name: Validate_Nft_Metadata
  slug: validate_nft_metadata
finops:
- has_sources: true
  method: generated
  name: OpenSea Finops
  primary_unit: ''
  service_category: NFT Marketplace
  slug: opensea-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountResolveResponse
  property_count: 3
  slug: AccountResolveResponse
- name: AccountResponse
  property_count: 8
  slug: AccountResponse
- name: AccountSearchResponse
  property_count: 4
  slug: AccountSearchResponse
- name: AdditionalRecipient
  property_count: 5
  slug: AdditionalRecipient
- name: Address
  property_count: 2
  slug: Address
- name: AdvancedOrder
  property_count: 8
  slug: AdvancedOrder
- name: AgentBindingResponse
  property_count: 4
  slug: AgentBindingResponse
- name: AgentNftResponse
  property_count: 3
  slug: AgentNftResponse
- name: AssetEventsResponse
  property_count: 2
  slug: AssetEventsResponse
- name: AssetIdentifierResponse
  property_count: 3
  slug: AssetIdentifierResponse
- name: AssetMetadataResponse
  property_count: 6
  slug: AssetMetadataResponse
- name: AssetQuantityInput
  property_count: 4
  slug: AssetQuantityInput
- name: AssetReceiptResponse
  property_count: 3
  slug: AssetReceiptResponse
- name: BasicOrderParameters
  property_count: 21
  slug: BasicOrderParameters
- name: BatchCollectionsRequest
  property_count: 1
  slug: BatchCollectionsRequest
- name: BatchNftsRequest
  property_count: 1
  slug: BatchNftsRequest
- name: BatchTokensRequest
  property_count: 1
  slug: BatchTokensRequest
- name: BidderResponse
  property_count: 2
  slug: BidderResponse
- name: BuildOfferRequest
  property_count: 5
  slug: BuildOfferRequest
- name: BuildOfferResponse
  property_count: 3
  slug: BuildOfferResponse
- name: CancelRequest
  property_count: 1
  slug: CancelRequest
- name: CancelResponse
  property_count: 1
  slug: CancelResponse
- name: ChainIdentifier
  property_count: 0
  slug: ChainIdentifier
- name: ChainListResponse
  property_count: 1
  slug: ChainListResponse
- name: ChainResponse
  property_count: 6
  slug: ChainResponse
- name: CollectionBatchResponse
  property_count: 1
  slug: CollectionBatchResponse
- name: CollectionCriteria
  property_count: 1
  slug: CollectionCriteria
- name: CollectionDetailedResponse
  property_count: 28
  slug: CollectionDetailedResponse
- name: CollectionHolderResponse
  property_count: 3
  slug: CollectionHolderResponse
- name: CollectionHoldersPaginatedResponse
  property_count: 2
  slug: CollectionHoldersPaginatedResponse
- name: CollectionInner
  property_count: 1
  slug: CollectionInner
- name: CollectionObject
  property_count: 1
  slug: CollectionObject
- name: CollectionOfferAggregateResponse
  property_count: 4
  slug: CollectionOfferAggregateResponse
- name: CollectionOfferAggregatesPaginatedResponse
  property_count: 2
  slug: CollectionOfferAggregatesPaginatedResponse
- name: CollectionPaginatedResponse
  property_count: 2
  slug: CollectionPaginatedResponse
- name: CollectionRarity
  property_count: 5
  slug: CollectionRarity
- name: CollectionResponse
  property_count: 20
  slug: CollectionResponse
- name: CollectionSearchResponse
  property_count: 6
  slug: CollectionSearchResponse
- name: CollectionStatsResponse
  property_count: 2
  slug: CollectionStatsResponse
- name: Consideration
  property_count: 6
  slug: Consideration
- name: ConsiderationItem
  property_count: 6
  slug: ConsiderationItem
- name: ConsiderationObject
  property_count: 2
  slug: ConsiderationObject
- name: Contract
  property_count: 2
  slug: Contract
- name: ContractCriteria
  property_count: 1
  slug: ContractCriteria
- name: ContractInner
  property_count: 1
  slug: ContractInner
- name: ContractResponse
  property_count: 5
  slug: ContractResponse
- name: CreateListingActionsRequest
  property_count: 4
  slug: CreateListingActionsRequest
- name: CreateListingActionsResponse
  property_count: 1
  slug: CreateListingActionsResponse
- name: Criteria
  property_count: 5
  slug: Criteria
- name: CriteriaObject
  property_count: 4
  slug: CriteriaObject
- name: CriteriaRequest
  property_count: 5
  slug: CriteriaRequest
- name: CriteriaResolver
  property_count: 8
  slug: CriteriaResolver
- name: CrossChainFulfillmentRequest
  property_count: 4
  slug: CrossChainFulfillmentRequest
- name: CrossChainFulfillmentResponse
  property_count: 1
  slug: CrossChainFulfillmentResponse
- name: CrossChainPaymentToken
  property_count: 2
  slug: CrossChainPaymentToken
- name: DropDeployReceiptResponse
  property_count: 4
  slug: DropDeployReceiptResponse
- name: DropDeployRequest
  property_count: 6
  slug: DropDeployRequest
- name: DropDeployResponse
  property_count: 4
  slug: DropDeployResponse
- name: DropDetailedResponse
  property_count: 13
  slug: DropDetailedResponse
- name: DropMintRequest
  property_count: 2
  slug: DropMintRequest
- name: DropMintResponse
  property_count: 4
  slug: DropMintResponse
- name: DropPaginatedResponse
  property_count: 2
  slug: DropPaginatedResponse
- name: DropResponse
  property_count: 10
  slug: DropResponse
- name: DropStageResponse
  property_count: 8
  slug: DropStageResponse
- name: Eip3009Fields
  property_count: 9
  slug: Eip3009Fields
- name: Event
  property_count: 0
  slug: Event
- name: EventBase
  property_count: 7
  slug: EventBase
- name: Fee
  property_count: 3
  slug: Fee
- name: FloorPriceHistoryResponse
  property_count: 1
  slug: FloorPriceHistoryResponse
- name: FloorPricePointResponse
  property_count: 5
  slug: FloorPricePointResponse
- name: FulfillAdvancedOrder
  property_count: 4
  slug: FulfillAdvancedOrder
- name: FulfillAvailableAdvancedOrders
  property_count: 7
  slug: FulfillAvailableAdvancedOrders
- name: FulfillAvailableOrders
  property_count: 5
  slug: FulfillAvailableOrders
- name: FulfillBasicOrder
  property_count: 1
  slug: FulfillBasicOrder
- name: FulfillListingResponse
  property_count: 2
  slug: FulfillListingResponse
- name: FulfillOrder
  property_count: 2
  slug: FulfillOrder
- name: FulfillerObject
  property_count: 1
  slug: FulfillerObject
- name: Fulfillment
  property_count: 5
  slug: Fulfillment
- name: FulfillmentComponent
  property_count: 5
  slug: FulfillmentComponent
- name: FulfillmentData
  property_count: 2
  slug: FulfillmentData
- name: FullfillListingRequest
  property_count: 6
  slug: FullfillListingRequest
- name: FullfillmentDataRequest
  property_count: 5
  slug: FullfillmentDataRequest
- name: GetOrderResponse
  property_count: 1
  slug: GetOrderResponse
- name: InstantApiKeyResponse
  property_count: 5
  slug: InstantApiKeyResponse
- name: IntervalStat
  property_count: 3
  slug: IntervalStat
- name: Item
  property_count: 5
  slug: Item
- name: JsonNode
  property_count: 0
  slug: JsonNode
- name: Listing
  property_count: 10
  slug: Listing
- name: ListingItem
  property_count: 7
  slug: ListingItem
- name: ListingObject
  property_count: 3
  slug: ListingObject
- name: ListingOrOffer
  property_count: 0
  slug: ListingOrOffer
- name: ListingPrice
  property_count: 1
  slug: ListingPrice
- name: ListingsResponse
  property_count: 2
  slug: ListingsResponse
- name: MatchAdvancedOrders
  property_count: 4
  slug: MatchAdvancedOrders
- name: MatchOrders
  property_count: 2
  slug: MatchOrders
- name: MetadataIngestionError
  property_count: 4
  slug: MetadataIngestionError
- name: Nft
  property_count: 17
  slug: Nft
- name: NftAnalyticsResponse
  property_count: 2
  slug: NftAnalyticsResponse
- name: NftBatchResponse
  property_count: 1
  slug: NftBatchResponse
- name: NftDetailed
  property_count: 24
  slug: NftDetailed
- name: NftIdentifierInput
  property_count: 3
  slug: NftIdentifierInput
- name: NftListResponse
  property_count: 2
  slug: NftListResponse
- name: NftResponse
  property_count: 1
  slug: NftResponse
- name: NftSalePointResponse
  property_count: 5
  slug: NftSalePointResponse
- name: NftSearchResponse
  property_count: 6
  slug: NftSearchResponse
- name: NumericTraitCriteria
  property_count: 3
  slug: NumericTraitCriteria
- name: NumericTraitData
  property_count: 3
  slug: NumericTraitData
- name: Offer
  property_count: 10
  slug: Offer
- name: OfferAggregatePriceResponse
  property_count: 4
  slug: OfferAggregatePriceResponse
- name: OfferItem
  property_count: 5
  slug: OfferItem
- name: OfferObject
  property_count: 3
  slug: OfferObject
- name: OfferWithCriteriaRequest
  property_count: 3
  slug: OfferWithCriteriaRequest
- name: OffersResponse
  property_count: 2
  slug: OffersResponse
- name: OhlcvCandleResponse
  property_count: 6
  slug: OhlcvCandleResponse
- name: OhlcvResponse
  property_count: 1
  slug: OhlcvResponse
- name: Order
  property_count: 7
  slug: Order
- name: OrderAsset
  property_count: 2
  slug: OrderAsset
- name: OrderData
  property_count: 2
  slug: OrderData
- name: OrderEvent
  property_count: 16
  slug: OrderEvent
- name: OrderParameters
  property_count: 14
  slug: OrderParameters
- name: Owner
  property_count: 3
  slug: Owner
- name: OwnersPaginatedResponse
  property_count: 2
  slug: OwnersPaginatedResponse
- name: Parameters
  property_count: 12
  slug: Parameters
- name: PartialParameters
  property_count: 3
  slug: PartialParameters
- name: Payment
  property_count: 4
  slug: Payment
- name: PaymentToken
  property_count: 8
  slug: PaymentToken
- name: PortfolioHistoryDataPoint
  property_count: 4
  slug: PortfolioHistoryDataPoint
- name: PortfolioHistoryResponse
  property_count: 2
  slug: PortfolioHistoryResponse
- name: PortfolioStatsResponse
  property_count: 6
  slug: PortfolioStatsResponse
- name: Price
  property_count: 3
  slug: Price
- name: PriceHistoryPointResponse
  property_count: 2
  slug: PriceHistoryPointResponse
- name: PriceHistoryResponse
  property_count: 1
  slug: PriceHistoryResponse
- name: PriceResponse
  property_count: 3
  slug: PriceResponse
- name: PricingCurrencies
  property_count: 2
  slug: PricingCurrencies
- name: ProfileCollectionResponse
  property_count: 23
  slug: ProfileCollectionResponse
- name: ProfileCollectionsResponse
  property_count: 2
  slug: ProfileCollectionsResponse
- name: ProtocolData
  property_count: 2
  slug: ProtocolData
- name: Rarity
  property_count: 3
  slug: Rarity
- name: RateLimitsResponse
  property_count: 3
  slug: RateLimitsResponse
- name: RegisteredToolResponse
  property_count: 21
  slug: RegisteredToolResponse
- name: SaleEvent
  property_count: 12
  slug: SaleEvent
- name: SeaportCall
  property_count: 0
  slug: SeaportCall
- name: SeaportParameters
  property_count: 12
  slug: SeaportParameters
- name: SeaportProtocolDataModel
  property_count: 2
  slug: SeaportProtocolDataModel
- name: SeaportRequest
  property_count: 3
  slug: SeaportRequest
- name: SearchResponse
  property_count: 1
  slug: SearchResponse
- name: SearchResultResponse
  property_count: 5
  slug: SearchResultResponse
- name: SocialMediaAccount
  property_count: 2
  slug: SocialMediaAccount
- name: SubscriptionInfoResponse
  property_count: 3
  slug: SubscriptionInfoResponse
- name: SwapAssetInput
  property_count: 3
  slug: SwapAssetInput
- name: SwapCostResponse
  property_count: 2
  slug: SwapCostResponse
- name: SwapExecuteRequest
  property_count: 5
  slug: SwapExecuteRequest
- name: SwapExecuteResponse
  property_count: 2
  slug: SwapExecuteResponse
- name: SwapPriceImpact
  property_count: 2
  slug: SwapPriceImpact
- name: SwapQuoteDetails
  property_count: 10
  slug: SwapQuoteDetails
- name: SwapQuoteInput
  property_count: 2
  slug: SwapQuoteInput
- name: SwapQuoteResponse
  property_count: 2
  slug: SwapQuoteResponse
- name: SwapRouteErrorResponse
  property_count: 1
  slug: SwapRouteErrorResponse
- name: SwapTransactionResponse
  property_count: 4
  slug: SwapTransactionResponse
- name: SweepCollectionRequest
  property_count: 6
  slug: SweepCollectionRequest
- name: SweepCollectionResponse
  property_count: 2
  slug: SweepCollectionResponse
- name: SweepError
  property_count: 1
  slug: SweepError
- name: TokenAmountResponse
  property_count: 5
  slug: TokenAmountResponse
- name: TokenBalancePaginatedResponse
  property_count: 2
  slug: TokenBalancePaginatedResponse
- name: TokenBalanceResponse
  property_count: 13
  slug: TokenBalanceResponse
- name: TokenBaseResponse
  property_count: 8
  slug: TokenBaseResponse
- name: TokenBatchResponse
  property_count: 1
  slug: TokenBatchResponse
- name: TokenContractInput
  property_count: 2
  slug: TokenContractInput
- name: TokenDetailedResponse
  property_count: 12
  slug: TokenDetailedResponse
- name: TokenGroupCurrencyResponse
  property_count: 7
  slug: TokenGroupCurrencyResponse
- name: TokenGroupPaginatedResponse
  property_count: 2
  slug: TokenGroupPaginatedResponse
- name: TokenGroupResponse
  property_count: 12
  slug: TokenGroupResponse
- name: TokenGroupRollingStatsResponse
  property_count: 6
  slug: TokenGroupRollingStatsResponse
- name: TokenGroupSocialsResponse
  property_count: 6
  slug: TokenGroupSocialsResponse
- name: TokenGroupStatsResponse
  property_count: 7
  slug: TokenGroupStatsResponse
- name: TokenHolderDistributionResponse
  property_count: 4
  slug: TokenHolderDistributionResponse
- name: TokenHolderResponse
  property_count: 5
  slug: TokenHolderResponse
- name: TokenHoldersResponse
  property_count: 4
  slug: TokenHoldersResponse
- name: TokenLiquidityPoolResponse
  property_count: 10
  slug: TokenLiquidityPoolResponse
- name: TokenLiquidityPoolsResponse
  property_count: 2
  slug: TokenLiquidityPoolsResponse
- name: TokenPaginatedResponse
  property_count: 2
  slug: TokenPaginatedResponse
- name: TokenResponse
  property_count: 11
  slug: TokenResponse
- name: TokenSearchResponse
  property_count: 8
  slug: TokenSearchResponse
- name: TokenSocialsResponse
  property_count: 4
  slug: TokenSocialsResponse
- name: TokenStatsResponse
  property_count: 10
  slug: TokenStatsResponse
- name: TokenSwapActivityPaginatedResponse
  property_count: 2
  slug: TokenSwapActivityPaginatedResponse
- name: TokenSwapActivityResponse
  property_count: 9
  slug: TokenSwapActivityResponse
- name: ToolAccessResponse
  property_count: 3
  slug: ToolAccessResponse
- name: ToolCollectionResponse
  property_count: 5
  slug: ToolCollectionResponse
- name: ToolListItemResponse
  property_count: 12
  slug: ToolListItemResponse
- name: ToolListPaginatedResponse
  property_count: 2
  slug: ToolListPaginatedResponse
- name: ToolPaymentStatsResponse
  property_count: 5
  slug: ToolPaymentStatsResponse
- name: ToolPricingRecipientResponse
  property_count: 6
  slug: ToolPricingRecipientResponse
- name: ToolRequirementResponse
  property_count: 11
  slug: ToolRequirementResponse
- name: ToolSearchPaginatedResponse
  property_count: 2
  slug: ToolSearchPaginatedResponse
- name: ToolSearchResultResponse
  property_count: 14
  slug: ToolSearchResultResponse
- name: ToolUsageRequest
  property_count: 7
  slug: ToolUsageRequest
- name: ToolUsageResponse
  property_count: 3
  slug: ToolUsageResponse
- name: Total
  property_count: 5
  slug: Total
- name: TotalSpentResponse
  property_count: 1
  slug: TotalSpentResponse
- name: Trait
  property_count: 4
  slug: Trait
- name: TraitCriteria
  property_count: 2
  slug: TraitCriteria
- name: TraitData
  property_count: 2
  slug: TraitData
- name: TraitObject
  property_count: 2
  slug: TraitObject
- name: TransactionData
  property_count: 5
  slug: TransactionData
- name: TransactionIdentifierInput
  property_count: 3
  slug: TransactionIdentifierInput
- name: TransactionReceiptRequest
  property_count: 4
  slug: TransactionReceiptRequest
- name: TransactionReceiptResponse
  property_count: 7
  slug: TransactionReceiptResponse
- name: TransferAsset
  property_count: 4
  slug: TransferAsset
- name: TransferEvent
  property_count: 12
  slug: TransferEvent
- name: TransferRequest
  property_count: 3
  slug: TransferRequest
- name: TransferResponse
  property_count: 1
  slug: TransferResponse
- name: Type
  property_count: 2
  slug: Type
- name: Uint256
  property_count: 3
  slug: Uint256
- name: V1ErrorWrapper
  property_count: 1
  slug: V1ErrorWrapper
- name: ValidateMetadataAssetIdentifier
  property_count: 3
  slug: ValidateMetadataAssetIdentifier
- name: ValidateMetadataAttribute
  property_count: 3
  slug: ValidateMetadataAttribute
- name: ValidateMetadataDetails
  property_count: 9
  slug: ValidateMetadataDetails
- name: ValidateMetadataResponse
  property_count: 4
  slug: ValidateMetadataResponse
- name: X402SettlementFields
  property_count: 3
  slug: X402SettlementFields
- name: AccountResolveResponse
  property_count: 3
  slug: opensea-account-resolve-response
- name: AccountResponse
  property_count: 8
  slug: opensea-account-response
- name: AssetEventsResponse
  property_count: 2
  slug: opensea-asset-events-response
- name: AssetMetadataResponse
  property_count: 6
  slug: opensea-asset-metadata-response
- name: BatchCollectionsRequest
  property_count: 1
  slug: opensea-batch-collections-request
- name: BatchNftsRequest
  property_count: 1
  slug: opensea-batch-nfts-request
- name: BuildOfferRequest
  property_count: 5
  slug: opensea-build-offer-request
- name: BuildOfferResponse
  property_count: 3
  slug: opensea-build-offer-response
- name: CancelRequest
  property_count: 1
  slug: opensea-cancel-request
- name: CancelResponse
  property_count: 1
  slug: opensea-cancel-response
- name: ChainListResponse
  property_count: 1
  slug: opensea-chain-list-response
- name: CollectionDetailedResponse
  property_count: 28
  slug: opensea-collection-detailed-response
- name: CollectionHoldersPaginatedResponse
  property_count: 2
  slug: opensea-collection-holders-paginated-response
- name: CollectionOfferAggregatesPaginatedResponse
  property_count: 2
  slug: opensea-collection-offer-aggregates-paginated-response
- name: CollectionStatsResponse
  property_count: 2
  slug: opensea-collection-stats-response
- name: ContractResponse
  property_count: 5
  slug: opensea-contract-response
- name: CreateListingActionsRequest
  property_count: 4
  slug: opensea-create-listing-actions-request
- name: CrossChainFulfillmentRequest
  property_count: 4
  slug: opensea-cross-chain-fulfillment-request
- name: DropDeployReceiptResponse
  property_count: 4
  slug: opensea-drop-deploy-receipt-response
- name: DropDeployRequest
  property_count: 6
  slug: opensea-drop-deploy-request
- name: DropDeployResponse
  property_count: 4
  slug: opensea-drop-deploy-response
- name: DropDetailedResponse
  property_count: 13
  slug: opensea-drop-detailed-response
- name: DropMintResponse
  property_count: 4
  slug: opensea-drop-mint-response
- name: DropPaginatedResponse
  property_count: 2
  slug: opensea-drop-paginated-response
- name: FloorPriceHistoryResponse
  property_count: 1
  slug: opensea-floor-price-history-response
- name: FullfillListingRequest
  property_count: 6
  slug: opensea-fullfill-listing-request
- name: FullfillmentDataRequest
  property_count: 5
  slug: opensea-fullfillment-data-request
- name: GetOrderResponse
  property_count: 1
  slug: opensea-get-order-response
- name: InstantApiKeyResponse
  property_count: 5
  slug: opensea-instant-api-key-response
- name: Listing
  property_count: 10
  slug: opensea-listing
- name: ListingsResponse
  property_count: 2
  slug: opensea-listings-response
- name: NftAnalyticsResponse
  property_count: 2
  slug: opensea-nft-analytics-response
- name: Offer
  property_count: 10
  slug: opensea-offer
- name: OfferWithCriteriaRequest
  property_count: 3
  slug: opensea-offer-with-criteria-request
- name: PaymentToken
  property_count: 8
  slug: opensea-payment-token
- name: PortfolioHistoryResponse
  property_count: 2
  slug: opensea-portfolio-history-response
- name: PortfolioStatsResponse
  property_count: 6
  slug: opensea-portfolio-stats-response
- name: ProfileCollectionsResponse
  property_count: 2
  slug: opensea-profile-collections-response
- name: RegisteredToolResponse
  property_count: 21
  slug: opensea-registered-tool-response
- name: SeaportRequest
  property_count: 3
  slug: opensea-seaport-request
- name: SearchResponse
  property_count: 1
  slug: opensea-search-response
- name: SwapExecuteRequest
  property_count: 5
  slug: opensea-swap-execute-request
- name: SwapExecuteResponse
  property_count: 2
  slug: opensea-swap-execute-response
- name: SwapQuoteResponse
  property_count: 2
  slug: opensea-swap-quote-response
- name: SweepCollectionRequest
  property_count: 6
  slug: opensea-sweep-collection-request
- name: SweepCollectionResponse
  property_count: 2
  slug: opensea-sweep-collection-response
- name: TokenBalancePaginatedResponse
  property_count: 2
  slug: opensea-token-balance-paginated-response
- name: TokenDetailedResponse
  property_count: 12
  slug: opensea-token-detailed-response
- name: TokenGroupResponse
  property_count: 12
  slug: opensea-token-group-response
- name: TokenHoldersResponse
  property_count: 4
  slug: opensea-token-holders-response
- name: TokenLiquidityPoolsResponse
  property_count: 2
  slug: opensea-token-liquidity-pools-response
- name: TokenSwapActivityPaginatedResponse
  property_count: 2
  slug: opensea-token-swap-activity-paginated-response
- name: ToolListPaginatedResponse
  property_count: 2
  slug: opensea-tool-list-paginated-response
- name: ToolSearchPaginatedResponse
  property_count: 2
  slug: opensea-tool-search-paginated-response
- name: ToolUsageRequest
  property_count: 7
  slug: opensea-tool-usage-request
- name: ToolUsageResponse
  property_count: 3
  slug: opensea-tool-usage-response
- name: TransactionReceiptResponse
  property_count: 7
  slug: opensea-transaction-receipt-response
- name: TransferRequest
  property_count: 3
  slug: opensea-transfer-request
- name: TransferResponse
  property_count: 1
  slug: opensea-transfer-response
- name: ValidateMetadataResponse
  property_count: 4
  slug: opensea-validate-metadata-response
jsonld:
- class_count: 120
  name: Opensea Context
  property_count: 265
  slug: opensea-context
- class_count: 0
  name: Opensea Context
  property_count: 0
  slug: opensea
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.opensea.io over HTTP; 1 tool listed.
  name: OpenSea Data API
  slug: opensea-data-api
modified: '2026-06-13'
name: OpenSea
nav: Providers
network: true
overview: 'OpenSea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account Endpoints API, Analytics Endpoints API, Auth Endpoints API, and 14 more. Tagged areas include NFT, Marketplace, Web3, Blockchain, and Trading.


  The OpenSea catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  OpenSea''s developer surface includes changelog, CLI, getting-started guide, API reference, authentication, support, engineering blog, and 43 more developer resources.'
plans:
- name: OpenSea Plans
  plan_count: 2
  slug: opensea-plans
random_paper: 27
rate_limits:
- limit_count: 4
  name: OpenSea Rate Limits
  slug: opensea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenSea — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: opensea-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: OpenSea API Rules
  rule_count: 69
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 14
  slug: opensea-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.75
  coverage:
    artifact_dirs: 44
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 75.0
    discoverability: 85.0
    operational_transparency: 50.0
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opensea/opensea-2026-06-20T191039.png
security:
- kind: authentication
  name: OpenSea Authentication
  slug: opensea-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenSea Domain Security
  slug: opensea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenSea Vulnerability Disclosure
  slug: opensea-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 5
skills:
- name: opensea-collect-collection-details
  slug: opensea-collect-collection-details
  url: https://artifacts.apis.io/opensea/skills/opensea-collect-collection-details.md
- name: opensea-create-listing
  slug: opensea-create-listing
  url: https://artifacts.apis.io/opensea/skills/opensea-create-listing.md
- name: opensea-make-an-offer
  slug: opensea-make-an-offer
  url: https://artifacts.apis.io/opensea/skills/opensea-make-an-offer.md
- name: opensea-order-cancel-and-verify
  slug: opensea-order-cancel-and-verify
  url: https://artifacts.apis.io/opensea/skills/opensea-order-cancel-and-verify.md
- name: opensea-transfer-nft
  slug: opensea-transfer-nft
  url: https://artifacts.apis.io/opensea/skills/opensea-transfer-nft.md
slug: opensea
tags:
- NFT
- Marketplace
- Web3
- Blockchain
- Trading
- Digital Assets
- A2A
- Ethereum
website: https://www.opensea.io/
---
