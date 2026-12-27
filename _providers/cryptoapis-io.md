---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: Crypto APIs Agentic Access
  operation_count: 195
  slug: cryptoapis-io-agentic-access
  summary_line: 195 operations · 71 acting
api_count: 1
apis:
- description: Official hosted remote MCP server aggregating the Crypto APIs MCP tool packages behind one Streamable HTTP endpoint, with product-scoped endpoints at /mcp/{product}; authenticated with the x-api-key h
  name: Crypto APIs MCP Server
  slug: crypto-apis-mcp-server
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Activate a new Tron address so it exists on chain and can send transactions. Quote the activation, create it from the quote, then read the order back by its id.
  name: Crypto APIs Account Activations API
  slug: cryptoapis-io-account-activations-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Verify whether an address is flagged or sanctioned, who it belongs to, and whether it received funds traceable to flagged addresses (exposure), with the transaction trails as evidence.
  name: Crypto APIs Address AML API
  slug: cryptoapis-io-address-aml-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: We support ERC-20, ERC-721 standards on Ethereum. You can see the full list on [our website](https://cryptoapis.io/).
  name: Crypto APIs Address History API
  slug: cryptoapis-io-address-history-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address history EVM API from Crypto APIs, for address history evm.
  name: Crypto APIs Address history EVM API
  slug: cryptoapis-io-address-history-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address history UTXOs API from Crypto APIs, for address history utxos.
  name: Crypto APIs Address history UTXOs API
  slug: cryptoapis-io-address-history-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address latest EVM API from Crypto APIs, for address latest evm.
  name: Crypto APIs Address latest EVM API
  slug: cryptoapis-io-address-latest-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address latest Kaspa API from Crypto APIs, for address latest kaspa.
  name: Crypto APIs Address latest Kaspa API
  slug: cryptoapis-io-address-latest-kaspa-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address latest Solana API from Crypto APIs, for address latest solana.
  name: Crypto APIs Address latest Solana API
  slug: cryptoapis-io-address-latest-solana-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address latest UTXOs API from Crypto APIs, for address latest utxos.
  name: Crypto APIs Address latest UTXOs API
  slug: cryptoapis-io-address-latest-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Address latest XRP API from Crypto APIs, for address latest xrp.
  name: Crypto APIs Address latest XRP API
  slug: cryptoapis-io-address-latest-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Put the energy a token transfer needs on an address before it sends it, activating it first if needed; for USDT on mainnet the order also includes 1,000 bandwidth when the address's remaining bandwidt
  name: Crypto APIs Address Preparations API
  slug: cryptoapis-io-address-preparations-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The AML API from Crypto APIs, for aml.
  name: Crypto APIs AML API
  slug: cryptoapis-io-aml-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Through these endpoints customers can obtain detailed information about assets supported by Crypto APIs, bot crypto and fiat. This is part of the Market Data product.
  name: Crypto APIs Assets API
  slug: cryptoapis-io-assets-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees EVM API from Crypto APIs, for blockchain fees evm.
  name: Crypto APIs Blockchain Fees EVM API
  slug: cryptoapis-io-blockchain-fees-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees Kaspa API from Crypto APIs, for blockchain fees kaspa.
  name: Crypto APIs Blockchain Fees Kaspa API
  slug: cryptoapis-io-blockchain-fees-kaspa-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees Solana API from Crypto APIs, for blockchain fees solana.
  name: Crypto APIs Blockchain Fees Solana API
  slug: cryptoapis-io-blockchain-fees-solana-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees Tezos API from Crypto APIs, for blockchain fees tezos.
  name: Crypto APIs Blockchain Fees Tezos API
  slug: cryptoapis-io-blockchain-fees-tezos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees UTXOs API from Crypto APIs, for blockchain fees utxos.
  name: Crypto APIs Blockchain Fees UTXOs API
  slug: cryptoapis-io-blockchain-fees-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blockchain Fees XRP API from Crypto APIs, for blockchain fees xrp.
  name: Crypto APIs Blockchain Fees XRP API
  slug: cryptoapis-io-blockchain-fees-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blocks EVM API from Crypto APIs, for blocks evm.
  name: Crypto APIs Blocks EVM API
  slug: cryptoapis-io-blocks-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blocks UTXOs API from Crypto APIs, for blocks utxos.
  name: Crypto APIs Blocks UTXOs API
  slug: cryptoapis-io-blocks-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Blocks XRP API from Crypto APIs, for blocks xrp.
  name: Crypto APIs Blocks XRP API
  slug: cryptoapis-io-blocks-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Broadcast Locally Sign Transactions API from Crypto APIs, for broadcast locally sign transactions.
  name: Crypto APIs Broadcast Locally Sign Transactions API
  slug: cryptoapis-io-broadcast-locally-sign-transactions-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Contracts EVM API from Crypto APIs, for contracts evm.
  name: Crypto APIs Contracts EVM API
  slug: cryptoapis-io-contracts-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Contracts Solana API from Crypto APIs, for contracts solana.
  name: Crypto APIs Contracts Solana API
  slug: cryptoapis-io-contracts-solana-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: With Crypto APIs and Blockchain Events you can set up subscriptions to receive a callback whenever a specific events occurs. Various endpoints are available for callback subscription. Callback subscri
  name: Crypto APIs Create Subscriptions for API
  slug: cryptoapis-io-create-subscriptions-for-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: List and read back every Tron Energy order (activation, rental, sponsored broadcast or address preparation), whichever route created it.
  name: Crypto APIs Energy Orders API
  slug: cryptoapis-io-energy-orders-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Rent ENERGY or BANDWIDTH to a Tron address for a fixed duration, charged (or counted) for the whole rental whether or not it is used. Quote the rental, create it from the quote, then read the order ba
  name: Crypto APIs Energy Rentals API
  slug: cryptoapis-io-energy-rentals-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Use these endpoints to obtain information about cryptocurrency and blockchain exchange rates. This is part of the Market Data product.
  name: Crypto APIs Exchange Rates API
  slug: cryptoapis-io-exchange-rates-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Features API from Crypto APIs, for features.
  name: Crypto APIs Features API
  slug: cryptoapis-io-features-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The HD wallet API from Crypto APIs, for hd wallet.
  name: Crypto APIs HD wallet API
  slug: cryptoapis-io-hd-wallet-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The HD Wallet Data EVM API from Crypto APIs, for hd wallet data evm.
  name: Crypto APIs HD Wallet Data EVM API
  slug: cryptoapis-io-hd-wallet-data-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The HD Wallet Data UTXO API from Crypto APIs, for hd wallet data utxo.
  name: Crypto APIs HD Wallet Data UTXO API
  slug: cryptoapis-io-hd-wallet-data-utxo-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The HD Wallet Data XRP API from Crypto APIs, for hd wallet data xrp.
  name: Crypto APIs HD Wallet Data XRP API
  slug: cryptoapis-io-hd-wallet-data-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Manage addresses API from Crypto APIs, for manage addresses.
  name: Crypto APIs Manage addresses API
  slug: cryptoapis-io-manage-addresses-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Manage HD wallet API from Crypto APIs, for manage hd wallet.
  name: Crypto APIs Manage HD wallet API
  slug: cryptoapis-io-manage-hd-wallet-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Manage subscriptions set for event callbacks. These could include listing subscriptions set for the user, deleting subscriptions, etc. Note, that a Callback will be sent only when the event occurs. In
  name: Crypto APIs Manage Subscriptions API
  slug: cryptoapis-io-manage-subscriptions-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Here customers can list meta information about supported assets, both crypto and fiat. This is part of the Market Data product.
  name: Crypto APIs Metadata API
  slug: cryptoapis-io-metadata-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Read how many of the account's free Nile testnet requests are left today and when the quota resets at 00:00 UTC.
  name: Crypto APIs Nile Free Quota API
  slug: cryptoapis-io-nile-free-quota-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Prepare Transactions EVMs API from Crypto APIs, for prepare transactions evms.
  name: Crypto APIs Prepare Transactions EVMs API
  slug: cryptoapis-io-prepare-transactions-evms-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Through these endpoints you can prepare an unsigned Kaspa (KAS) transaction from an address, ready to be signed and broadcast.
  name: Crypto APIs Prepare Transactions Kaspa API
  slug: cryptoapis-io-prepare-transactions-kaspa-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Through these endpoints you can prepare an unsigned Solana (SOL) transaction from an address — native SOL transfers and SPL token transfers — ready to be signed and broadcast.
  name: Crypto APIs Prepare Transactions Solana API
  slug: cryptoapis-io-prepare-transactions-solana-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Through these endpoints you can prepare an unsigned Tezos (XTZ) operation from an address — native XTZ transfers and FA1.2 / FA2 token transfers — ready to be signed and broadcast.
  name: Crypto APIs Prepare Transactions Tezos API
  slug: cryptoapis-io-prepare-transactions-tezos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Prepare Transactions UTXO API from Crypto APIs, for prepare transactions utxo.
  name: Crypto APIs Prepare Transactions UTXO API
  slug: cryptoapis-io-prepare-transactions-utxo-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Through these endpoints you can prepare an unsigned XRP (Ripple) transaction from an address, ready to be signed and broadcast.
  name: Crypto APIs Prepare Transactions XRP API
  slug: cryptoapis-io-prepare-transactions-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Simulate Transactions EVM API from Crypto APIs, for simulate transactions evm.
  name: Crypto APIs Simulate Transactions EVM API
  slug: cryptoapis-io-simulate-transactions-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: 'Broadcast a client-signed Tron transaction without TRX for fees: the sender is lent exactly the energy and bandwidth it is short of, then the transaction is broadcast for it. Quote the broadcast, crea'
  name: Crypto APIs Sponsored Broadcasts API
  slug: cryptoapis-io-sponsored-broadcasts-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Tools API from Crypto APIs, for tools.
  name: Crypto APIs Tools API
  slug: cryptoapis-io-tools-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Tools EVM API from Crypto APIs, for tools evm.
  name: Crypto APIs Tools EVM API
  slug: cryptoapis-io-tools-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Tools UTXOs API from Crypto APIs, for tools utxos.
  name: Crypto APIs Tools UTXOs API
  slug: cryptoapis-io-tools-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Tools XRP API from Crypto APIs, for tools xrp.
  name: Crypto APIs Tools XRP API
  slug: cryptoapis-io-tools-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Check whether a transaction involves flagged or sanctioned addresses, or participants that received funds traceable to them.
  name: Crypto APIs Transaction AML API
  slug: cryptoapis-io-transaction-aml-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Transactions Data EVM API from Crypto APIs, for transactions data evm.
  name: Crypto APIs Transactions Data EVM API
  slug: cryptoapis-io-transactions-data-evm-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Transactions Data Kaspa API from Crypto APIs, for transactions data kaspa.
  name: Crypto APIs Transactions Data Kaspa API
  slug: cryptoapis-io-transactions-data-kaspa-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Transactions Data Solana API from Crypto APIs, for transactions data solana.
  name: Crypto APIs Transactions Data Solana API
  slug: cryptoapis-io-transactions-data-solana-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Transactions Data UTXOs API from Crypto APIs, for transactions data utxos.
  name: Crypto APIs Transactions Data UTXOs API
  slug: cryptoapis-io-transactions-data-utxos-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Transactions Data XRP API from Crypto APIs, for transactions data xrp.
  name: Crypto APIs Transactions Data XRP API
  slug: cryptoapis-io-transactions-data-xrp-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The Tron Energy API from Crypto APIs, for tron energy.
  name: Crypto APIs Tron Energy API
  slug: cryptoapis-io-tron-energy-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: Crypto APIs useful features and tools for blockchain and crypto operations. Users can utilize these endpoints to validate addresses, broadcast transactions and more.
  name: Crypto APIs Utils API
  slug: cryptoapis-io-utils-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: The x402 API from Crypto APIs, for x402.
  name: Crypto APIs X402 API
  slug: cryptoapis-io-x402-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: x402 Buyer Payments turns a merchant's payment challenge into the exact payload your client signs locally, checking the wallet's spending policy along the way.
  name: Crypto APIs x402 Buyer Payments API
  slug: cryptoapis-io-x402-buyer-payments-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: 'x402 Buyer Wallets register and manage the agent wallets that pay for x402-gated endpoints: create a wallet, list or fetch one, update its spending limits, and read its payment history.'
  name: Crypto APIs x402 Buyer Wallets API
  slug: cryptoapis-io-x402-buyer-wallets-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: 'x402 Merchant Discovery is public and unauthenticated: it lists the scheme/network pairs the facilitator settles and the catalogue of known paid resources, so a merchant or buyer can check compatibili'
  name: Crypto APIs x402 Merchant Discovery API
  slug: cryptoapis-io-x402-merchant-discovery-api
- baseURL: https://rest.cryptoapis.io
  baseurl_source: declared
  description: x402 Merchant Payments verifies a buyer's signed payment against the merchant's requirements and, once accepted, settles it on-chain with the facilitator's gas wallet.
  name: Crypto APIs x402 Merchant Payments API
  slug: cryptoapis-io-x402-merchant-payments-api
artifact_total: 88
asyncapis:
- description: ''
  name: Cryptoapis Io Webhooks
  slug: cryptoapis-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cryptoapis-io/agentic-access/cryptoapis-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptoapis-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cryptoapis-io/rate-limits/cryptoapis-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptoapis-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptoapis-io/plans/cryptoapis-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptoapis-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/rules/cryptoapis-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptoapis-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/json-ld/cryptoapis-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptoapis-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/vocabulary/cryptoapis-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptoapis-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cryptoapis-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/asyncapi/cryptoapis-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cryptoapis-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/data-model/cryptoapis-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptoapis-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/cryptoapis-io/cli/cryptoapis-io-cli.yml
  title: ''
  type: CLI
  url: cli/cryptoapis-io-cli.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/conventions/cryptoapis-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cryptoapis-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/cryptoapis-io/sandbox/cryptoapis-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cryptoapis-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cryptoapis.io/security
- group: auth
  href: https://artifacts.apis.io/cryptoapis-io/security/cryptoapis-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cryptoapis-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cryptoapis-io/security/cryptoapis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptoapis-io-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/lifecycle/cryptoapis-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cryptoapis-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/errors/cryptoapis-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptoapis-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptoapis-io/conformance/cryptoapis-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptoapis-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cryptoapis-io/overlays/cryptoapis-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cryptoapis-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cryptoapis-io/llms/cryptoapis-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptoapis-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cryptoapis-io/mcp/cryptoapis-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cryptoapis-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cryptoapis-io/mcp/cryptoapis-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cryptoapis-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/cryptoapis-io/hosts/cryptoapis-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cryptoapis-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cryptoapis-io/integrations/cryptoapis-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cryptoapis-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cryptoapis-io/vendors/cryptoapis-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cryptoapis-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cryptoapis-io/packages/cryptoapis-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cryptoapis-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cryptoapis-io/packages/cryptoapis-io-packages.yml
  title: ''
  type: Packages
  url: packages/cryptoapis-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cryptoapis-io/authentication/cryptoapis-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptoapis-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cryptoapis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cryptoapis.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cryptoapis.io/v-2.2024-12-12-175/RESTapis/general-information/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cryptoapis.io/v-2.2024-12-12-175/RESTapis/general-information/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://cryptoapis.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://cryptoapis.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptoapis.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptoapis.io/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://app.cryptoapis.io/auth/register
- group: operate
  title: ''
  type: Support
  url: https://support.cryptoapis.io/portal/en/kb
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CryptoAPIs-io
- group: auth
  title: ''
  type: Security
  url: https://cryptoapis.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cryptoapis.io
- group: design
  title: ''
  type: Webhooks
  url: https://developers.cryptoapis.io/v-2.2024-12-12-175/RESTapis/general-information/callbacks
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developers.cryptoapis.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cryptoapis.io/privacy-policy
created: '2026-12-24'
description: Crypto APIs (cryptoapis.io) is a blockchain infrastructure provider offering a unified REST API for blockchain data, address and transaction history, HD wallet (xPub) tracking, fee estimation, transaction preparation, simulation and broadcast, blockchain event webhooks and market data across Bitcoin, Ethereum, Solana, XRP, Tron and other networks. It also runs an AML/KYT screening API, a Tron Energy rental API, x402 pay-per-request payment facilitation for apps and AI agents, a hosted remote MCP server and open-source MCP servers, CLI and SDKs on npm.
image: https://cryptoapis.io/cryptoapis/images/logo-big.jpg
json_schemas:
- name: CreateX402BuyerWalletRB
  property_count: 2
  slug: cryptoapis-io-create-x402-buyer-wallet-rb
- name: PrepareAFungibleTokenTransferFromAddressEVMRB
  property_count: 2
  slug: cryptoapis-io-prepare-afungible-token-transfer-from-address-evmrb
- name: PrepareANonFungibleTokenTransferFromAddressEVMRB
  property_count: 2
  slug: cryptoapis-io-prepare-anon-fungible-token-transfer-from-address-evmrb
- name: PrepareTransactionFromAddressEVMRB
  property_count: 2
  slug: cryptoapis-io-prepare-transaction-from-address-evmrb
- name: SettleX402PaymentRB
  property_count: 2
  slug: cryptoapis-io-settle-x402-payment-rb
- name: VerifyX402PaymentRB
  property_count: 2
  slug: cryptoapis-io-verify-x402-payment-rb
jsonld:
- class_count: 120
  name: Cryptoapis Io Context
  property_count: 44
  slug: cryptoapis-io-context
layout: provider
mcp_servers:
- description: Crypto APIs documents an official remote MCP server at https://ai.cryptoapis.io/mcp (Streamable HTTP, x-api-key header) that aggregates its MCP tool packages, plus product-scoped endpoints at /mcp/{pr
  name: Crypto APIs MCP Server
  slug: cryptoapis-mcp-http-server
modified: '2026-12-24'
name: Crypto APIs
nav: Providers
network: true
overview: 'Crypto APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account Activations API, Address AML API, Address History API, and 62 more. Tagged areas include Company, Blockchain, Cryptocurrency, Web3, and AML.


  The Crypto APIs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Crypto APIs'' developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, pricing, engineering blog, and 37 more developer resources.'
plans:
- name: Crypto APIs Plans Pricing
  plan_count: 12
  slug: cryptoapis-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: Crypto APIs Rate Limits
  slug: cryptoapis-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Crypto APIs API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 11
  slug: cryptoapis-io-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.0
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 64
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Crypto APIs Authentication
  slug: cryptoapis-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Crypto APIs Domain Security
  slug: cryptoapis-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Crypto APIs Trust Center
  slug: cryptoapis-io-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 7
skills:
- name: cryptoapis-api
  slug: cryptoapis-io-api-skill
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-api-skill.md
- name: cryptoapis-io-check-address-balance
  slug: cryptoapis-io-check-address-balance
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-check-address-balance.md
- name: cryptoapis-cli
  slug: cryptoapis-io-cli-skill
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-cli-skill.md
- name: cryptoapis-mcp
  slug: cryptoapis-io-mcp-skill
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-mcp-skill.md
- name: cryptoapis-io-prepare-and-broadcast-evm-transfer
  slug: cryptoapis-io-prepare-and-broadcast-evm-transfer
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-prepare-and-broadcast-evm-transfer.md
- name: cryptoapis-io-screen-address-aml
  slug: cryptoapis-io-screen-address-aml
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-screen-address-aml.md
- name: cryptoapis-io-subscribe-to-address-events
  slug: cryptoapis-io-subscribe-to-address-events
  url: https://artifacts.apis.io/cryptoapis-io/skills/cryptoapis-io-subscribe-to-address-events.md
slug: cryptoapis-io
tags:
- Company
- Blockchain
- Cryptocurrency
- Web3
- AML
- Payments
- x402
- MCP
- Webhook
- Market Data
website: https://cryptoapis.io/
---
